<script lang="ts">
	import { fetchProject } from "#lib/utils/projects/fetch_project.ts"
	import { fetchItems } from "#lib/utils/projects/fetch_items.ts"
    import { createItem } from "#lib/utils/projects/create_items.js";

    import { onMount } from "svelte";
	import { page } from "$app/state"

	// create item form components
	let title = $state("")
	let description= $state("")
	let requirement_id = $state(0)

	let project = $state([]) // project info
	let project_id = $derived(page.params.projectId ?? page.params.id ?? "")

	// project states 
	let requirements = $state([])
	let tasks = $state([])
	let tests = $state([])

	let table = $state("")
	onMount(async () => { 
		let data = await fetchProject({"project_id":project_id})
		if (!data) {
			console.log("project could not be fetched")	
		} else {
			project = data.message
		}

		console.log(project_id)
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

	async function handleCreateItem()	{

		await createItem({"table":table, "project_id":project_id, "title":title, "description":description, "status":0, "requirement_id":requirement_id})
		console.log(title, description)	
	}

	async function handleFetchRequirements(event: SubmitEvent) {
		event.preventDefault()

	}
</script>


project name: {project[1]}

<h1>Requirements</h1><br/>

{#each requirements as requirement}
	<div>{requirement[2]}  </div>
{/each}

<br/><br/>

<div>Selected table: {table}</div>
<form onsubmit={handleCreateItem}>
	<select name="table" bind:value={table}>
	  <option value="requirements">Requirement</option>
	  <option value="tasks">Task</option>
	  <option value="tests">Test</option>
	</select>
	<br/>
	<label>
		{table} Title<br/>
		<input bind:value={title} required type="text"/>
	</label><br/>
	
	<label>
		Description<br/>
		<input bind:value={description} required type="text"/>
	</label><br/>
	<label>
		Requirement Id<br/>
		<input bind:value={requirement_id} required type="text"/>
	</label><br/>

	<input type="submit" value="Create {table}"/>
</form>
