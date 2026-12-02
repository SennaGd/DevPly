<script lang="ts">
    import { loginRequest } from "#lib/utils/auth/login.ts";

	let username = $state("")
	let password= $state("")

	async function handleLoginRequest(event: SubmitEvent) {
		event.preventDefault()

		await loginRequest({
			username, password
		})
	}
</script>
	
<form method="post" onsubmit={handleLoginRequest}>
	<label>username</label><br/>
	<input bind:value={username} required type="text"/><br/>

	<label>password</label><br/>
	<input bind:value={password} required type="password"/><br/>
	<input value="login" type="submit"/>
</form>



