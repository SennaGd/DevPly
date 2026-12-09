<script lang="ts">
	import { fetchProject } from "#lib/utils/projects/fetch_project.ts"
	import { fetchItems } from "#lib/utils/projects/fetch_items.ts"
    import { createItem } from "#lib/utils/projects/create_items.js";
	import { onMount } from "svelte";
	import { page } from "$app/state"
    import { changeState } from "#lib/utils/projects/change_item_state.ts";
    import Projectcard from "#lib/components/projectcard.svelte";
    import Cardlist from "#lib/components/cardlist.svelte";
    import Carditem from "#lib/components/carditem.svelte";
    import Projectheader from "#lib/components/projectheader.svelte";
    import Projectnavigation from "#lib/components/projectnavigation.svelte";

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


<div class="main">
	<!-- project info -->
	<Projectheader project_id={project_id}/>
	<Projectnavigation project_id={project_id}/>	


	<div class="content">
		<Cardlist title = "requirement" id={project_id} destination="requirements">
			<Carditem title="requirement 1" id="req - 01"></Carditem>
		</Cardlist>
		<Cardlist title = "tasks" id={project_id} destination="tasks">
			<Carditem title="task 2" id="req - 01"></Carditem>
		</Cardlist>
		<Cardlist title="tests" id={project_id} destination="tests">
			<Carditem title="test 1" id="req - 01"></Carditem>
		</Cardlist>
	</div>
</div>

<style>
.path {
  width: 9.33px;
  height: 9.33px;
  left: 3.33px;
  top: 3.33px;
  position: absolute;
  outline: 2px #14634d solid;
  outline-offset: -1px;
}

.label_span {
  color: #14634d;
  font-size: 14px;
  font-family: manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.eyebrow_span {
  color: #14634d;
  font-size: 12px;
  font-family: manrope;
  font-weight: 700;
  text-transform: uppercase;
  line-height: 17px;
  letter-spacing: 0.90px;
  word-wrap: break-word;
}

.title_span {
  color: #102d29;
  font-size: 34px;
  font-family: manrope;
  font-weight: 700;
  line-height: 43px;
  word-wrap: break-word;
}

.path_01 {
  width: 9.33px;
  height: 9.33px;
  left: 3.33px;
  top: 3.33px;
  position: absolute;
  outline: 2px white solid;
  outline-offset: -1px;
}

.label_01_span {
  color: white;
  font-size: 14px;
  font-family: manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.active-link {
  color: #14634d;
  font-size: 14px;
  font-family: manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.inactive-link {
  color: #14634d;
  font-size: 14px;
  font-family: manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}


.title-group {
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 2px;
  display: inline-flex;
}

.workspace {
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: #dfebe4;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.requirements {
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.tasks {
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.tests {
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.dependencies {
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.invite {
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.icon {
  width: 16px;
  height: 16px;
  position: relative;
  overflow: hidden;
}

.icon_01 {
  width: 16px;
  height: 16px;
  position: relative;
  overflow: hidden;
}

.tabs {
  align-self: stretch;
  height: 60px;
  padding-left: 32px;
  padding-right: 32px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: white;
  overflow: hidden;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: inline-flex;
}

.back {
  padding-left: 14px;
  padding-right: 14px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: white;
  overflow: hidden;
  border-radius: 10px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.add {
  padding-left: 14px;
  padding-right: 14px;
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

.project-info {
  overflow: hidden;
  justify-content: flex-start;
  align-items: center;
  gap: 20px;
  display: flex;
}

.actions {
  overflow: hidden;
  justify-content: flex-start;
  align-items: center;
  gap: 12px;
  display: flex;
}

.project-header {
  align-self: stretch;
  height: 94px;
  padding-left: 32px;
  padding-right: 32px;
  padding-top: 14px;
  padding-bottom: 14px;
  background: white;
  overflow: hidden;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}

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




<!--
project name: {project[1]}

<h1>Requirements</h1><br/>


<br/><br/>

<div class="items-container">
	<div>
		{#each requirements as requirement}
			<div>
				id: {requirement[0]}, title:{requirement[2]}<br/>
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
-->
