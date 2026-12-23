<script lang="ts">
	import Item from "#lib/components/previewitem.svelte"
	import ItemBox from "#lib/components/previewbox.svelte"
    import { onMount } from "svelte"
	import gsap from 'gsap'
	import { TextPlugin } from "gsap/TextPlugin"

	import { magnetic } from "#lib/animations/magnetic"
    import { getUser } from "#lib/utils/user/get_user_info.ts"

	gsap.registerPlugin(TextPlugin)
		
	let loggedIn = $state(false)
	let title = "------";

	onMount(async () => {
		gsap.to(".devply_span", {
		  text: "DevPly", 
		  duration: 0.5,
		  ease: "in"
		});

		  
		const res = await getUser()
		if (res) {
			loggedIn=true
		}
	})
	
</script>

<div class="page-container">
	<div class="devply"><span class="devply_span">{title}</span></div>

		<span class="subtitle-style">
			Plan projects, capture requirements, and organize tasks in one workspace.
		</span>
		{#if loggedIn == false}
			<a use:magnetic href="/auth/register" class="signup_button frame-7">Sign up</a>
		{:else}
			<a use:magnetic href="/dashboard" class="signup_button frame-7">Projects</a>
		{/if}

  <div class="workspace-container">
    <div class="workspace-layout">
        <div class="frame">
          <div><span class="devplyworkspacepreview_span">Checkout Flow Project (Preview)</span></div>
          <div><span class="projectcheckoutflow_span">Showing the users how DevPly works.</span></div>
      </div>

      <div class="preview-workflow">

		<!-- header title -->
		<ItemBox title="Requirements">
			<Item title="REQ-01"desc="Allow checkout without sign-in."/>
			<Item title="REQ-02 · Saved payment methods" desc="Reuse cards from previous orders." />
			<Item title="REQ-03 · Order summary" desc="Show subtotal, tax, and promo before submit." />
		</ItemBox>


		<ItemBox title="Tasks">
			<Item title="TK-01 · Wireframe checkout flow" desc="Created by: Joe" />
			<Item title="TK-02 · Validate payment API" desc="Owner: Backend" />
			<Item title="TK-03 · Add order summary" desc="Owner: Frontend" />
			<Item title="TK-04 · Review accessibility" desc="Owner: QA" />
		</ItemBox>

		<ItemBox title="Tests">
			<Item title="TST-01 · Payment token creation" desc="Verify token is created before submit." />
			<Item title="TST-02 · Error handling" desc="Confirm error states for expired cards." />
		</ItemBox>
      </div>
    </div>
  </div>
</div>

<style>
.devply_span {
  color: #102D29;
  font-size: 64px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 76px;
  word-wrap: break-word;
}

.devply {
  text-align: center;
}

.subtitle-style{
  width: 740px;
  text-align:center;
  color: #52645F;
  font-size: 20px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 30px;
  word-wrap: break-word;
}

.signup_button {
  color: white;
  font-size: 15px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 22px;
  word-wrap: break-word;
}

.devplyworkspacepreview_span {
  color: #102D29;
  font-size: 18px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 26px;
  word-wrap: break-word;
}

.projectcheckoutflow_span {
  color: #52645F;
  font-size: 13px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 20px;
  word-wrap: break-word;
}

.frame-7 {
  width: 144px;
  height: 48px;
  padding-left: 28px;
  padding-right: 28px;
  padding-top: 13px;
  padding-bottom: 13px;
  background: #145D48;
  box-shadow: 0px 2px 4px rgba(20, 93, 72, 0.12);
  overflow: hidden;
  border-radius: 10px;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  gap: 10px;
  display: flex;
}

.frame {
  flex: 1 1 0;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 4px;
  display: inline-flex;
}

.preview-workflow{
  align-self: stretch;
  flex: 1 1 0;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 16px;
  display: inline-flex;
}

.workspace-layout{
  align-self: stretch;
  flex: 1 1 0;
  padding: 24px;
  background: #F5F9F7;
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 20px;
  display: flex;
}

.workspace-container {
  margin-left: 12px;
  margin-right: 12px;
  align-self: stretch;
  height: 512px;
  background: #F5F9F7;
  box-shadow: 0px 12px 32px rgba(20, 93, 72, 0.08);
  overflow: hidden;
  border-radius: 16px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  display: flex;
}

.page-container {
  width: 100vw;
  padding-top: 40px;
  padding-bottom: 32px;
  padding-left: 256px;
  padding-right: 256px;
  background: white;
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: center;
  gap: 24px;
  display: inline-flex;
}
</style>
