<script lang="ts">
	import type { TestResult } from "#lib/utils/projects/test_results.ts"

	type Test = [number, number, number, string, string, number]

	let {
		test,
		results,
		disabled = false,
		ontoggle,
		onadd,
	}: {
		test: Test
		results: TestResult[]
		disabled?: boolean
		ontoggle: (done: boolean, input: HTMLInputElement) => void
		onadd: (passed: 0 | 1, notes: string) => Promise<void>
	} = $props()

	let open = $state(false)
	let passed = $state<0 | 1>(1)
	let notes = $state("")
	let saving = $state(false)
	let formError = $state("")

	async function submit(event: SubmitEvent) {
		event.preventDefault()
		saving = true
		formError = ""
		try {
			await onadd(Number(passed) === 1 ? 1 : 0, notes.trim())
			notes = ""
			open = false
		} catch (err) {
			formError = err instanceof Error ? err.message : "Could not save test result"
		} finally {
			saving = false
		}
	}
</script>

<div class="test">
	<label class="check">
		<input
			type="checkbox"
			checked={test[5] === 1}
			disabled={disabled}
			onchange={(event) => ontoggle(event.currentTarget.checked, event.currentTarget)}
		/>
		<span>
			<strong>{test[3]}</strong>
			<small>{test[4]}</small>
		</span>
	</label>

	{#if results.length}
		<ul class="results">
			{#each results as result (result[0])}
				<li>
					<span class="pill" class:fail={result[3] !== 1}>{result[3] === 1 ? "Passed" : "Failed"}</span>
					{#if result[4]}<span class="notes">{result[4]}</span>{/if}
					<span class="when">{result[5]}</span>
				</li>
			{/each}
		</ul>
	{/if}

	{#if open}
		<form class="result-form" onsubmit={submit}>
			<select bind:value={passed}>
				<option value={1}>Passed</option>
				<option value={0}>Failed</option>
			</select>
			<input bind:value={notes} type="text" placeholder="What happened?" />
			<button type="submit" disabled={saving}>{saving ? "Saving" : "Save result"}</button>
			{#if formError}<p class="form-error">{formError}</p>{/if}
		</form>
	{:else}
		<button class="text-button" type="button" onclick={() => (open = true)}>Add test result</button>
	{/if}
</div>

<style>
	.test {
		margin-left: 28px;
		padding: 10px 12px;
		background: #f7fbf8;
		border-radius: 10px;
		outline: 1px solid #e0eae3;
	}

	.check {
		display: flex;
		gap: 10px;
		align-items: flex-start;
		cursor: pointer;
	}

	.check input {
		margin-top: 3px;
		accent-color: #145d48;
		width: 16px;
		height: 16px;
	}

	.check strong {
		display: block;
		color: #233e36;
		font-size: 14px;
		font-family: Manrope, sans-serif;
		font-weight: 600;
	}

	.check small {
		display: block;
		color: #63766c;
		font-size: 12px;
		font-family: Manrope, sans-serif;
		line-height: 18px;
	}

	.results {
		list-style: none;
		margin: 10px 0 0;
		padding: 0;
		display: flex;
		flex-direction: column;
		gap: 6px;
	}

	.results li {
		display: flex;
		flex-wrap: wrap;
		gap: 8px;
		align-items: baseline;
	}

	.pill {
		background: #e7f6ee;
		color: #14634d;
		border-radius: 999px;
		padding: 2px 8px;
		font-size: 11px;
		font-family: Manrope, sans-serif;
		font-weight: 700;
	}

	.pill.fail {
		background: #fde8e4;
		color: #9a3412;
	}

	.notes,
	.when {
		color: #52645f;
		font-size: 12px;
		font-family: Manrope, sans-serif;
	}

	.result-form {
		display: flex;
		flex-wrap: wrap;
		gap: 8px;
		margin-top: 10px;
	}

	.result-form select,
	.result-form input {
		height: 36px;
		border-radius: 8px;
		border: 1px solid #dde9e2;
		background: white;
		padding: 0 10px;
		color: #102d29;
		font-family: Manrope, sans-serif;
		font-size: 13px;
	}

	.result-form input {
		flex: 1 1 160px;
	}

	.result-form button,
	.text-button {
		border: 0;
		background: transparent;
		color: #14634d;
		font-family: Manrope, sans-serif;
		font-size: 13px;
		font-weight: 700;
		cursor: pointer;
		padding: 0;
	}

	.result-form button {
		height: 36px;
		padding: 0 12px;
		background: #145d48;
		color: white;
		border-radius: 8px;
	}

	.text-button {
		margin-top: 8px;
	}

	.form-error {
		flex-basis: 100%;
		margin: 0;
		color: #9a3412;
		font-size: 12px;
		font-family: Manrope, sans-serif;
	}
</style>
