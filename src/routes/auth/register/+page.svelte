<script lang="ts">
    import { createAccount } from "#lib/utils/auth/create_account.ts";
	import { magnetic } from "#lib/animations/magnetic";		
    import Inputfield from "#lib/components/inputfield.svelte";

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


<div class="container">
  <div class="frame">
    <div class="overview-intro">

      <div class="title"><span class="createyourdevplyaccount_span">Create your DevPly account</span></div>
      
	  <span class="subtext">
	  Explore all DevPly’s features, including unlimited projects and ease of use powered by an integrated AI model.
	  </span>
    </div>


    <div class="included-features">
      <div class="feature-list">

        <div class="list-item">
          <span class="list-item-bullet">•</span><span class="list-item-text"> Unlimited Projects</span>
        </div>
        <div class="list-item">
          <span class="list-item-bullet">•</span><span class="list-item-text"> Workspace Overview</span>
        </div>
        <div class="list-item">
          <span class="list-item-bullet">•</span><span class="list-item-text"> AI Chat</span>
        </div>

      </div>
    </div>


    <div class="account-exists-container">
      <span class="account-exists-text">Already have an account?</span>
      <a href="/auth/login" class="signin-button">Sign in</a>
    </div>
  </div>


  <div class="frame">
    <div class="form-title-container">

		<span class="form-title">Create your account</span>
		<span class="form-subtitle">Enter your details below to get started with DevPly.</span>
    </div>

	<!-- input fields -->
	<form method="post" onsubmit={handleCreateAccount}>
		<div class="field-container">
			<Inputfield title="Username" subtext="This will appear in your profile and workspace activity.", bind:value={username}/>
			<Inputfield title="Email" subtext="", bind:value={email}/>
			<Inputfield title="Password" subtext="Use at least 8 characters and include a mix of letters and numbers.", bind:value={password} password=true />
		</div>

		<button use:magnetic class="submit-button" type="submit">Create Account</button><br/>
	</form>
  </div>
</div>

<style>

.createyourdevplyaccount_span {
  color: #102D29;
  font-size: 47px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 53px;
  word-wrap: break-word;
}

.title {
  width: 390px;
}

.subtext {
  color: #52645F;
  font-size: 17px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 26px;
  word-wrap: break-word;
}



.list-item-bullet{
  color: #14634D;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.list-item-text{
  color: #102D29;
  padding-left: 8px;
}

.account-exists-container{
  color: #52645F;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 22px;
  word-wrap: break-word;
}


.signin-button {
  color: #145D48;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 700;
  text-decoration: underline;
  line-height: 22px;
  word-wrap: break-word;
}

.form-title{
  color: #102D29;
  font-size: 33px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 42px;
  word-wrap: break-word;
}

.form-subtitle{
  color: #52645F;
  font-size: 15px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 23px;
  word-wrap: break-word;
}

.overview-intro {
  width: 432px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 14px;
  display: flex;
}

.list-item{
  width: 432px;
  height: 43px;
  padding-left: 14px;
  padding-right: 14px;
  background: white;
  border-radius: 10px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  display: inline-flex;
}


.account-exists-container {
  width: 432px;
  height: 24px;
  justify-content: flex-start;
  align-items: center;
  gap: 6px;
  display: inline-flex;
}

.form-title-container {
  width: 432px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 8px;
  display: flex;
}




.submit-button{
  width: 432px;
  height: 48px;
  background: #145D48;
  box-shadow: 0px 2px 4px rgba(20, 93, 72, 0.12);
  border-radius: 10px;
  justify-content: center;
  align-items: center;
  display: inline-flex;
  margin-top: 12px;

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


.feature-list {
  align-self: stretch;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 8px;
  display: flex;
}

.field-container {
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 2px;
  display: flex;
}


.included-features {
  width: 432px;
  opacity: 0.80;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  display: flex;
}

.frame {
  width: 100%;
  height: 714px;
  padding-left: 47px;
  padding-right: 47px;
  padding-top: 40px;
  padding-bottom: 40px;
  background: white;
  box-shadow: 0px 12px 32px rgba(20, 93, 72, 0.08);
  border-radius: 16px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  gap: 24px;
  display: inline-flex;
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
</style>
