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


<div id="container">
	<div class="project-container">	
		<div class="workspace-header">
			<div class="project-identity">
				<div class="secondary-action">
					<a href="/dashboard"><span class="back-button">Back to Projects</span></a>
				</div>
				<div class="project-title">
					<div><span class="eyebrow_span">Project:</span></div>
					<div><span class="title_span">{project[1]}</span></div>
				</div>
			</div>

			<div class="workspace-actions">
				<div class="primary-action">
					<button><span class="label_01_span">Add item</span></button>
				</div>
			</div>
		</div>
	</div>
</div>


<style>
#container {
	display: flex;
	justify-content:center;
	width: 100vw;
	height: 100vh;
}

.project-container {
	width: 85%;
	height: 100%;

}

.back-button{
  color: white;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  word-wrap: break-word;
}

.eyebrow_span {
  color: #141414;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.96px;
  word-wrap: break-word;
}

.title_span {
  color: black;
  font-size: 28px;
  font-family: Manrope;
  font-weight: 700;
  word-wrap: break-word;
}

.label_01_span {
  color: white;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 400;
  word-wrap: break-word;
}

.project-title {
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  display: inline-flex;
}


.secondary-action {
  padding-left: 14px;
  padding-right: 14px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: #14634D;
  overflow: hidden;
  border-radius: 4px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.secondary-action:hover {
	background: #187a5e;
}

.primary-action {
  padding-left: 14px;
  padding-right: 14px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: black;
  overflow: hidden;
  border-radius: 4px;
  outline: 1px black solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.project-identity {
  overflow: hidden;
  justify-content: flex-start;
  align-items: center;
  gap: 32px;
  display: flex;
}

.workspace-actions {
  overflow: hidden;
  justify-content: flex-start;
  align-items: center;
  gap: 12px;
  display: flex;
}

.workspace-header {
  width: 100%;
  height: 88px;
  padding-left: 32px;
  padding-right: 32px;
  padding-top: 24px;
  padding-bottom: 24px;
  background: white;
  border-bottom: 1px black solid;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}
</style>
<!-- 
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
-->
