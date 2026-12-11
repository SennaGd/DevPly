<script lang="ts">
    import { getUser } from "#lib/utils/user/get_user_info.ts";
	import { page } from "$app/state"
    import { onMount, setContext } from "svelte";
    import { writable } from "svelte/store";

	let loginState = writable(false)
	let loggedIn = $state(false)
	let data = $state([]) 
	onMount(async () => {
		const res = await getUser()
		if (!res) {}
		else {
			loggedIn=true; 
			data = await res.json()
		}
	})

</script>
<div class="header-fresh-teal">
  <div class="left">
    <div class="brand">
      <div class="devply-folded-layers-mark">
        <div class="vector"></div>
        <div class="vector_02"></div>
      </div>
      <a href="/"><span class="brandname_span">DevPly</span></a>
    </div>
	{#if loggedIn == false}
    <div class="primarynav">
        <a class="inactivebutton" 
		class:activebutton={page.url.pathname === "/"}

		href="/"><span class="home_span">Home</span></a>
        <a class="inactivebutton" 

		class:activebutton={page.url.pathname === "/about"}
		href="/about"><span class="about_span">About</span></a>
    </div>
	{:else}

    <div class="primarynav">
		 <a class="inactivebutton" 
		class:activebutton={page.url.pathname === "/"}
		href="/"><span class="home_span">Home</span></a>

        <a class="inactivebutton" 
		class:activebutton={page.url.pathname === "/dashboard"}
		href="/dashboard"><span class="about_span">Projects</span></a>

        <a class="inactivebutton" 
		class:activebutton={page.url.pathname === "/invites"}
		href="/invites"><span class="about_span">Invites</span></a>
	</div>
	{/if}
  </div>
  <div class="right">

	{#if loggedIn == false}
      <a class="signinbutton" href="/auth/login"><span class="signin_span">Sign in</span></a>
      <a class="signupbutton" href="/auth/register"><span class="signup_span">Sign up</span></a>
	{:else}
      <a class="signinbutton" href="/account"><span class="signin_span">Account</span></a>
	  <div>{data?.username}</div>

	{/if}
  </div>
</div>

<style>
.vector {
  width: 24px;
  height: 28px;
  left: 6px;
  top: 4px;
  position: absolute;
  background: #145D48;
}

.vector_02 {
  width: 12px;
  height: 9px;
  left: 12px;
  top: 17px;
  position: absolute;
  background: #82E4B5;
}

.brandname_span {
  color: #102D29;
  font-size: 22px;
  font-family: Manrope;
  font-weight: 700;
  word-wrap: break-word;
}

.home_span {
  color: #14634D;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.about_span {
  color: #52645F;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.signin_span {
  color: #233E36;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.signup_span {
  color: white;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.activebutton {
  height: 40px;
  padding-left: 18px;
  padding-right: 18px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: #EAF6F0;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.inactivebutton {
  height: 40px;
  padding-left: 18px;
  padding-right: 18px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.signinbutton {
  height: 40px;
  padding-left: 18px;
  padding-right: 18px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.signupbutton {
  height: 40px;
  padding-left: 22px;
  padding-right: 22px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: #145D48;
  box-shadow: 0px 2px 4px rgba(20, 93, 72, 0.12);
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.devply-folded-layers-mark {
  width: 36px;
  height: 36px;
  position: relative;
  overflow: hidden;
}

.primarynav {
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.right {
  align-self: stretch;
  overflow: hidden;
  justify-content: flex-end;
  align-items: center;
  gap: 12px;
  display: flex;
}

.brand {
  justify-content: flex-start;
  align-items: center;
  gap: 12px;
  display: flex;
}

.left {
  align-self: stretch;
  overflow: hidden;
  justify-content: flex-start;
  align-items: center;
  gap: 56px;
  display: flex;
}

.header-fresh-teal {
  width: 100vw;
  height: 96px;
  padding-left: 120px;
  padding-right: 120px;
  background: white;
  overflow: hidden;
  border-bottom: 1px #E4EBE8 solid;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}
</style>
