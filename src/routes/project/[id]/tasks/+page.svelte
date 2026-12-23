<script lang='ts'>
    import ProjectBigCard from "#lib/components/projectBigCard.svelte";
    import Projectheader from "#lib/components/projectheader.svelte";
    import Projectnavigation from "#lib/components/projectnavigation.svelte";

    import { fetchItems } from "#lib/utils/projects/fetch_items.ts";
	import { page } from "$app/state"
    import { onMount } from "svelte";

	let project_id = $derived(page.params.projectId ?? page.params.id ?? "")
	let tasks = $state([])
	let requirements = $state([])

	onMount(async () => {
		tasks = await fetchItems({"table":"tasks", "project_id":project_id})
		console.log("requirements",requirements)
	})
	
</script>


<div class="main">
	<Projectheader project_id={project_id}/>
	<Projectnavigation project_id={project_id}/>	
	<div class="cardContainer">
		{#each tasks as task}
			<ProjectBigCard id={task[0]} project_id={project_id} table="tasks" title={task[3]} description={task[4]}  />
		{/each}
	</div>
</div>

<style>
	
.main {
  width: 100vw;
  background: white;
  overflow: hidden;
  border-radius: 16px;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: center;
  display: inline-flex;
}
.cardContainer {
display: flex;

  flex-direction: column;
  justify-content: center;
  align-items: flex-start;
padding: 20px 128px;
flex-direction: column;
align-items: flex-start;
gap: 24px;
flex: 1 0 0;
align-self: stretch;

}
</style>

