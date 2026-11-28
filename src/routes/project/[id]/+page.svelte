<script lang="ts">
    import { fetch_request } from "#lib/core/fetch.js";
	import { fetchProject } from "#lib/utils/projects/fetch_project.ts"
	import { fetchRequirements} from "#lib/utils/projects/fetch_requirements.ts"
    import { onMount } from "svelte";

	let title = $state("")
	let description= $state("")

	let { data } = $props()
	let project_id = $state("")	
	let project = $state([])

	let requirements = $state([])

	if ( data.projectId ) {
		project_id = data.projectId
	}
		
	onMount(async () => { 
		let data = await fetchProject({"project_id":project_id})
		if (!data) {
			console.log("project could not be fetched")	
		} else {
			project = data.message
		}
		console.log("project",project)
		requirements = await fetchRequirements({project_id})
		console.log(requirements[0])
	} )

	async function createRequirement()	{
		console.log(title, description)	
	}

	async function handleFetchRequirements(event: SubmitEvent) {
		event.preventDefault()

	}
</script>


project name: {project[1]}

<div>Requirements</div><br/>
{#each requirements as requirement}
	{requirement[2]} 
	{#if requirement[4] == 0}
		X<br/>
	{:else if requirement[4] == 1}
		V<br/>
	{/if}
{/each}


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
