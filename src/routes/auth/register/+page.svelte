<script lang="ts">
    import { createAccount } from "#lib/utils/auth/create_account.ts";
	let username = $state("")
	let password = $state("")
	let email = $state("")

	async function handleCreateAccount(event: SubmitEvent) {
		event.preventDefault()

		await createAccount({
			username, email, password, "role_id":0
		})
	}
</script>

<form method="post" onsubmit={handleCreateAccount}>
	<label>username</label><br/>
	<input bind:value={username} required type="text"/><br/>
	<label>email</label><br/>
	<input bind:value={email} type="text"/><br/>
	<label>password</label><br/>
	<input bind:value={password} required type="password"/><br/>
	<input value="login" type="submit"/>
</form>
