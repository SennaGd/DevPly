<script lang="ts">
    import { fetch_request } from "#lib/core/fetch.js";
	import { fetchProject } from "#lib/utils/projects/fetch_project.ts"
    import { onMount } from "svelte";

	let title = $state("")
	let description= $state("")

	let { data } = $props()
	let project_id = $state("")	
	let project = $state([])


	if ( data.projectId ) {
		project_id = data.projectId
	}
		
	onMount(async () => { 
		let data= await fetchProject({"project_id":project_id})
		if (!data) {
			console.log("project could not be fetched")	
		} else {
			project = data.message
		}
		console.log("project",project)
	} )

	async function createRequirement()	{
		console.log(title, description)	
	}
</script>


project name: {project[1]}

<div>Requirements</div><br/>



<br/><br/>
<form onsubmit={createRequirement}>
	<label>
		Requirement Title<br/>
		<input bind:value={title} required type="text"/>
	</label><br/>
	
	<label>
		Description<br/>
		<input bind:value={description} required type="text"/>
	</label><br/>

	<input type="submit"/>
</form>
