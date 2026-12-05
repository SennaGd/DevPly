<script lang="ts">
    import { loginRequest } from "#lib/utils/auth/login.ts";
    import Inputfield from "#lib/components/inputfield.svelte";
    import { magnetic } from "#lib/animations/magnetic";

	let username = $state("") 
	let password= $state("") 
	

	async function handleLoginRequest(event: SubmitEvent) {
		event.preventDefault()
		console.log(username, password)
		await loginRequest({
			username, password
		})
	}
</script>
	
<div class="container">
	<div class="frame">	
	  <span class="title">Sign into DevPly </span>
		<form method="post" onsubmit={handleLoginRequest}>
			<Inputfield title="Username" bind:value={username} />
			<Inputfield title="Password" bind:value={password} password={true} />

			<button use:magnetic class="submit-button" type="submit">Login</button><br/>

		</form>
	</div>
</div>

<style>

.title{
  color: #102D29;
  font-size: 32px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 53px;
  word-wrap: break-word;
}
.container {
  width:100%;
  margin-top: 32px;
  margin-left:auto;
  margin-right:auto;
  background: white;
  justify-content: space-evenly;
  align-items: center;
  gap: 24px;
  display: flex;
}


.frame {
  width: 70%;
  padding-left: 120px;
  padding-right: 120px;
  padding-bottom: 120px;
  background: white;
  box-shadow: 0px 12px 32px rgba(20, 93, 72, 0.08);
  border-radius: 16px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  padding-top: 128px;
  align-items: center;
  gap: 24px;
  display: inline-flex;
}

.submit-button{
	width:100%;
  height: 48px;
  background: #145D48;
  box-shadow: 0px 2px 4px rgba(20, 93, 72, 0.12);
  border-radius: 10px;
  justify-content: center;
  align-items: center;
  display: inline-flex;
  margin-top: 14px;

  color: white;
  font-size: 15px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 22px;
  word-wrap: break-word;
}

.submit-button:hover{
	background: #187a5e;
}
</style>
