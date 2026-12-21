<script lang="ts">
	import Projectheader from "#lib/components/projectheader.svelte";
	import Projectnavigation from "#lib/components/projectnavigation.svelte";
	import { fetch_request } from "#lib/core/fetch";
	import { page } from "$app/state";
	import { onMount } from "svelte";

	interface McpConnection {
		id: number;
		project_id: number;
		name: string;
		url: string;
		created_at: string;
	}

	interface ReleaseStatus {
		project_id: number;
		release_version: string;
		ready_for_release: boolean;
		summary: string;
	}

	let project_id = $derived(page.params.id ?? "");

	// Project release status
	let releaseStatus = $state<ReleaseStatus | null>(null);
	let loadingRelease = $state(false);
	let releaseError = $state("");

	// External MCP connection form
	let name = $state("");
	let url = $state("");
	let apiKey = $state("");
	let saving = $state(false);
	let formError = $state("");
	let connections = $state<McpConnection[]>([]);

	// Local fastapi-mcp server info
	let localMcpUrl = $state("http://localhost:8000/mcp");
	let copied = $state(false);

	let mcpConfig = $derived(
		JSON.stringify(
			{
				mcpServers: {
					devply: {
						url: localMcpUrl,
						transport: "sse"
					}
				}
			},
			null,
			2
		)
	);

	async function loadConnections() {
		if (!project_id) return;
		try {
			const res = await fetch_request(`/mcp-connections/project/${project_id}`, "GET", true);
			if (res.ok) {
				const data = await res.json();
				connections = data.connections ?? [];
			}
		} catch (err) {
			console.error("Failed to load MCP connections", err);
		}
	}

	onMount(() => {
		loadConnections();
	});

	async function connectExternalMcp(e: Event) {
		e.preventDefault();
		formError = "";
		if (!name.trim() || !url.trim()) {
			formError = "Name and External MCP URL are required.";
			return;
		}

		saving = true;
		try {
			const res = await fetch_request("/mcp-connections/connect", "POST", true, {
				project_id: Number(project_id),
				name: name.trim(),
				url: url.trim(),
				api_key: apiKey.trim()
			});
			if (res.ok) {
				name = "";
				url = "";
				apiKey = "";
				await loadConnections();
			} else {
				formError = `Failed to connect (status ${res.status})`;
			}
		} catch (err) {
			formError = "Could not save MCP connection.";
		} finally {
			saving = false;
		}
	}

	async function disconnectMcp(connectionId: number) {
		try {
			const res = await fetch_request(`/mcp-connections/${connectionId}`, "DELETE", true);
			if (res.ok) {
				connections = connections.filter((c) => c.id !== connectionId);
			}
		} catch (err) {
			console.error("Failed to disconnect MCP", err);
		}
	}

	async function fetchReleaseStatus() {
		if (!project_id) return;
		loadingRelease = true;
		releaseError = "";
		try {
			const res = await fetch_request(`/mcp-connections/project/${project_id}/release-status`, "GET", true);
			if (res.ok) {
				releaseStatus = await res.json();
			} else {
				const errData = await res.json().catch(() => null);
				releaseError = errData?.detail ?? `Failed to fetch release status (${res.status})`;
			}
		} catch (err) {
			releaseError = "Could not fetch release status.";
		} finally {
			loadingRelease = false;
		}
	}

	async function copyConfig() {
		try {
			await navigator.clipboard.writeText(mcpConfig);
			copied = true;
			setTimeout(() => (copied = false), 2000);
		} catch (err) {
			console.error("Failed to copy config", err);
		}
	}
</script>

<div class="main">
	<Projectheader {project_id} />
	<Projectnavigation {project_id} />

	<div class="content">
		<div class="card">
			<div class="label-row">
				<h2 class="title">Project Release Status (MCP)</h2>
				<button class="btn-primary" onclick={fetchReleaseStatus} disabled={loadingRelease}>
					{loadingRelease ? "Fetching..." : "Fetch Release Status"}
				</button>
			</div>
			<p class="subtitle">
				Fetches the full project status across requirements, tasks, and tests (also exposed as the
				<code>get_project_release_status</code> MCP tool) and computes the release version.
			</p>
			{#if releaseStatus}
				<div class="release-box">
					<div class="release-version">
						<span class="version-tag">v{releaseStatus.release_version}</span>
						<span class="release-badge">
							{releaseStatus.ready_for_release ? "Ready for Release" : "In Progress"}
						</span>
					</div>
					<div class="release-stats">
						<span>{releaseStatus.summary}</span>
					</div>
				</div>
			{:else if releaseError}
				<p class="status-err">{releaseError}</p>
			{/if}
		</div>

		<div class="card">
			<h2 class="title">Connect External MCP Source</h2>
			<p class="subtitle">
				Attach external MCP servers (e.g. GitHub, Linear, Jira, or custom MCP endpoints) to Project #{project_id}.
			</p>

			<form class="form" onsubmit={connectExternalMcp}>
				<div class="field-group">
					<label class="label" for="mcp-name">Source Name</label>
					<input id="mcp-name" class="input" type="text" placeholder="e.g. GitHub MCP" bind:value={name} />
				</div>

				<div class="field-group">
					<label class="label" for="mcp-url">External MCP URL</label>
					<input id="mcp-url" class="input" type="url" placeholder="https://example.com/mcp" bind:value={url} />
				</div>

				<div class="field-group">
					<label class="label" for="mcp-key">API Key / Bearer Token (optional)</label>
					<input id="mcp-key" class="input" type="password" placeholder="Optional token" bind:value={apiKey} />
				</div>

				{#if formError}
					<p class="status-err">{formError}</p>
				{/if}

				<div>
					<button class="btn-primary" type="submit" disabled={saving}>
						{saving ? "Connecting..." : "Connect MCP"}
					</button>
				</div>
			</form>
		</div>

		<div class="card">
			<h2 class="title">Connected External MCPs ({connections.length})</h2>
			{#if connections.length === 0}
				<p class="subtitle">No external MCP servers connected to this project yet.</p>
			{:else}
				<div class="list">
					{#each connections as conn}
						<div class="list-item">
							<div class="list-info">
								<span class="item-name">{conn.name}</span>
								<span class="item-url">{conn.url}</span>
							</div>
							<button class="btn-danger" onclick={() => disconnectMcp(conn.id)}>Disconnect</button>
						</div>
					{/each}
				</div>
			{/if}
		</div>

		<div class="card">
			<div class="label-row">
				<h2 class="title">DevPly fastapi-mcp Endpoint</h2>
				<button class="btn-secondary" onclick={copyConfig}>
					{copied ? "Copied!" : "Copy Config"}
				</button>
			</div>
			<p class="subtitle">
				Point external MCP clients to <code>{localMcpUrl}</code> to call DevPly tools such as
				<code>get_requirement_status</code>.
			</p>
			<pre class="code-block">{mcpConfig}</pre>
		</div>
	</div>
</div>

<style>
	.main {
		width: 100vw;
		min-height: 100vh;
		background: white;
		overflow: hidden;
		border-radius: 16px;
		flex-direction: column;
		justify-content: flex-start;
		align-items: center;
		display: inline-flex;
	}

	.content {
		display: flex;
		padding: 20px 128px;
		flex-direction: column;
		align-items: flex-start;
		gap: 24px;
		align-self: stretch;
	}

	.card {
		width: 100%;
		max-width: 720px;
		padding: 24px;
		background: white;
		border-radius: 12px;
		outline: 1px #dde9e2 solid;
		display: flex;
		flex-direction: column;
		gap: 16px;
	}

	.form {
		display: flex;
		flex-direction: column;
		gap: 14px;
	}

	.title {
		color: #102d29;
		font-family: Manrope;
		font-size: 18px;
		font-weight: 700;
		margin: 0;
	}

	.subtitle {
		color: #52645f;
		font-family: Manrope;
		font-size: 14px;
		margin: 0;
		line-height: 1.5;
	}

	.field-group {
		display: flex;
		flex-direction: column;
		gap: 6px;
	}

	.label-row {
		display: flex;
		justify-content: space-between;
		align-items: center;
	}

	.label {
		color: #102d29;
		font-family: Manrope;
		font-size: 13px;
		font-weight: 600;
	}

	.input {
		padding: 8px 12px;
		border-radius: 8px;
		border: 1px solid #dde9e2;
		font-family: Manrope;
		font-size: 14px;
		color: #102d29;
	}

	.btn-primary {
		padding: 8px 16px;
		border-radius: 8px;
		background: #14634d;
		color: white;
		font-family: Manrope;
		font-size: 13px;
		font-weight: 600;
		border: none;
		cursor: pointer;
	}

	.btn-primary:disabled {
		opacity: 0.6;
		cursor: not-allowed;
	}

	.btn-secondary {
		padding: 6px 12px;
		border-radius: 8px;
		background: #dfebe4;
		color: #14634d;
		font-family: Manrope;
		font-size: 12px;
		font-weight: 600;
		border: none;
		cursor: pointer;
	}

	.btn-danger {
		padding: 6px 12px;
		border-radius: 8px;
		background: #fee4e2;
		color: #b42318;
		font-family: Manrope;
		font-size: 12px;
		font-weight: 600;
		border: none;
		cursor: pointer;
	}

	.list {
		display: flex;
		flex-direction: column;
		gap: 10px;
	}

	.list-item {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 12px 14px;
		border-radius: 8px;
		background: #f4f8f6;
		outline: 1px #dde9e2 solid;
	}

	.list-info {
		display: flex;
		flex-direction: column;
		gap: 2px;
	}

	.item-name {
		color: #102d29;
		font-family: Manrope;
		font-size: 14px;
		font-weight: 700;
	}

	.item-url {
		color: #52645f;
		font-family: Manrope;
		font-size: 12px;
	}

	.code-block {
		background: #f4f8f6;
		padding: 14px;
		border-radius: 8px;
		outline: 1px #dde9e2 solid;
		font-size: 13px;
		color: #102d29;
		overflow-x: auto;
		margin: 0;
	}

	.status-err {
		color: #b42318;
		font-family: Manrope;
		font-size: 13px;
		font-weight: 600;
		margin: 0;
	}

	.release-box {
		display: flex;
		flex-direction: column;
		gap: 10px;
		padding: 14px;
		border-radius: 8px;
		background: #f4f8f6;
		outline: 1px #dde9e2 solid;
	}

	.release-version {
		display: flex;
		align-items: center;
		gap: 10px;
	}

	.version-tag {
		font-family: Manrope;
		font-size: 18px;
		font-weight: 800;
		color: #14634d;
	}

	.release-badge {
		font-family: Manrope;
		font-size: 12px;
		font-weight: 600;
		padding: 3px 8px;
		border-radius: 6px;
		background: #dfebe4;
		color: #14634d;
	}

	.release-stats {
		display: flex;
		gap: 16px;
		flex-wrap: wrap;
		font-family: Manrope;
		font-size: 13px;
		font-weight: 600;
		color: #102d29;
	}
</style>
