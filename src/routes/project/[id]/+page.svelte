<script lang="ts">
	import { fetchProject } from "#lib/utils/projects/fetch_project.ts"
	import { fetchItems } from "#lib/utils/projects/fetch_items.ts"
    import { createItem } from "#lib/utils/projects/create_items.js";
	import { onMount } from "svelte";
	import { page } from "$app/state"
    import { changeState } from "#lib/utils/projects/change_item_state.ts";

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

	async function handleCreateItem()	{
		await createItem({"table":table, "project_id":project_id, "title":title, "description":description, "status":0, "requirement_id":requirement_id})
		console.log(title, description)	
	}
	async function handleChangeState(itemTable: string, itemId: number, state: number) {
		try {
			await changeState({
				"project_id":project_id, "table":itemTable,  "item_id":itemId, "state":state
			})
		} catch (err) {
			console.error(err)
			return
		}

		const updated = await fetchItems({"table":itemTable, "project_id":project_id})
		if (updated) {
			if (itemTable === "requirements") requirements = updated
			else if (itemTable === "tasks") tasks = updated
			else if (itemTable === "tests") tests = updated
		}

		if (itemTable === "tasks") {
			const updatedRequirements = await fetchItems({"table":"requirements", "project_id":project_id})
			if (updatedRequirements) requirements = updatedRequirements
		}
	}

</script>


project name: {project[1]}

<h1>Requirements</h1><br/>


<br/><br/>

<div class="items-container">
	<div>
		{#each requirements as requirement}
			<div>
				id: {requirement[0]}, requirement:{requirement[2]}<br/>
				<div>completed: 
					{#if requirement[4] == 0}
					X 
					{:else}
					V
					{/if}
				</div>
			</div>
		{/each}
	</div>

	<div>
		{#each tasks as task}
			<div>
				id: {task[0]}, task: {task[2]}<br />
				<div>Completed: {task[5] == 0 ? "X" : "V"}</div>

				<button onclick={() => handleChangeState("tasks", task[0], task[5] == 0 ? 1 : 0)}>
					Change State
				</button>
			</div>	
	{/each}
	</div>

	<div>
		{#each tests as test}
			<div>
				test:{test[2]}<br/>
				<div>Completed: {#if test[5] == 0}
					X 
				{:else}
					V
				{/if}</div>

				<button onclick={() => handleChangeState("tests", test[0], test[5] == 0 ? 1 : 0)}>
					Change State
				</button>
			</div>
		{/each}
	</div>
</div>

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

<style>
	.items-container {
		display: flex;
		width: 100vw;
		flex-direction: row;
		gap:128px;
	}

</style>
