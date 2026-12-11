<script lang='ts'>
    import ProjectBigCard from "#lib/components/projectBigCard.svelte";
    import { fetchInvites } from "#lib/utils/invites/fetch_invites.ts";
    import { onMount } from "svelte";
	let invites = $state([])
	onMount(async () => {
		invites = await fetchInvites()	
		console.log(invites)
	})
</script>

<div class="container">
	<div class="frame">	
	  <span class="title">Invites</span>
	  <div>hi</div>
	  {#each invites as invite}

		  <ProjectBigCard project_id="1" title={invite[1]} description={invite[3]} id="0" table="invites"/>
	  {/each}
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
  padding-top: 32px;
  align-items: center;
  gap: 24px;
  display: inline-flex;
}

</style>
