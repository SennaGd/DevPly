<script lang="ts">
	import { fetchProject } from "#lib/utils/projects/fetch_project.ts"
	import { fetchItems } from "#lib/utils/projects/fetch_items.ts"
	import { onMount } from "svelte"
	import { page } from "$app/state"

	// cardcontainer and cards (showing requirements, etc.)
    import Cardlist from "#lib/components/cardlist.svelte"
    import Carditem from "#lib/components/carditem.svelte"

	// header and navigation
    import Projectheader from "#lib/components/projectheader.svelte"
    import Projectnavigation from "#lib/components/projectnavigation.svelte"

	import { enhance } from '$app/forms';
	let { form } = $props();

	// create item form components
	let project = $state([]) // project info
	let project_id = $derived(page.params.projectId ?? page.params.id ?? "")

	// project states 
	let requirements = $state([])
	let tasks = $state([])
	let tests = $state([])

	
	onMount(async () => { 
		let data = await fetchProject({"project_id":project_id})
		if (!data) { console.log("project could not be fetched") }
		else { project = data.message }

		// fetching project requirements
		requirements = await fetchItems({"table":"requirements", "project_id":project_id})
		console.log("requirements",requirements)

		// fetching project requirements
		tasks = await fetchItems({"table":"tasks", "project_id":project_id})
		console.log("tasks",tasks)

		// fetching project requirements
		tests = await fetchItems({"table":"tests", "project_id":project_id})
		console.log("tests",tests)
	} )
</script>


<div class="main">
	<!-- project info -->
	<Projectheader project_id={project_id}/>
	<Projectnavigation project_id={project_id}/>	
	

	<form method="POST" use:enhance>
		<input type="text" name="prompt" placeholder="Ask something..." />
		<input type="submit" value="Send" />
	</form>

	{#if form?.reply}
		<p>{form.reply}</p>
	{/if}


	<div class="content">
		<Cardlist title = "requirement" id={project_id} destination="requirements">
			{#each requirements as requirement}
				<Carditem title={requirement[2]} id="task"></Carditem>
			{/each}
		</Cardlist>

		<Cardlist title = "tasks" id={project_id} destination="tasks">
		{#each tasks as task}
			<Carditem title={task[3]} id="task"></Carditem>
		{/each}
		</Cardlist>

		<Cardlist title="tests" id={project_id} destination="tests">
			{#each tests as test}
				<Carditem title={test[3]} id="task"></Carditem>
			{/each}
		</Cardlist>
	</div>
</div>

<style>


.content {
  align-self: stretch;
  padding: 32px;
  overflow: hidden;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 16px;
  display: inline-flex;
}

.main {
  width: 100vw;
  background: white;
  overflow: hidden;
  border-radius: 16px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: center;
  display: inline-flex;
}
</style>
