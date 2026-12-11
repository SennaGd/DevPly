<script lang='ts'>
    import { createProject } from "#lib/utils/projects/create_project.ts";
    import { getUser } from "#lib/utils/user/get_user_info.ts";
    import { onMount } from "svelte";
	let username = $state("")
	let userId = 0

	// variables from form
	onMount(async () => {
		let res = await getUser()
		if ( res && res.ok) {
			const data = await res.json();
			username = data.username
			userId = data.id
		}
	})

	let title= $state("")
	let desc= $state("")
	async function handleCreateProject(event: SubmitEvent) {
		event.preventDefault()
		if (userId != 0) {
			await createProject({ title:title, description:desc,creator_id:userId })
		}
	}

</script>
<form onsubmit={handleCreateProject}>
	<input bind:value={title} required type="text"/><br/>
	<input bind:value={desc} required type="text"/><br/>

	<input type="submit"/>
</form>
