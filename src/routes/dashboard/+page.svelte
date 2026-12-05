<script lang="ts">
	import { onMount } from 'svelte';
	import { createProject } from "#lib/utils/projects/create_project.ts"
	import { getProjects } from "#lib/utils/projects/fetch_projects.ts"
    import { getUser } from '#lib/utils/user/get_user_info.ts';
	import { fetchInvites } from '#lib/utils/invites/fetch_invites.ts';
    import Projectcard from '#lib/components/projectcard.svelte';
	
	interface Project {
		id: number
		title: string
		description: string
		creator_id: number
		created_time: string
	}

	interface ProjectsResponse {
		message: Record<number, Project[]>
	}

	let projectData = $state<ProjectsResponse|null>(null)
	async function handleFetchProjects(event?: SubmitEvent) {
		if ( event ) { event.preventDefault() } 
		const res = await getProjects()
		if (res != null && res.ok) {
			projectData = await res.json()
			console.log(projectData)
		}
	}

	let username = $state("")
	let userId = 0

	
	// variables from form
	let title= $state("")
	let desc= $state("")
	async function handleCreateProject(event: SubmitEvent) {
		event.preventDefault()
		if (userId != 0) {
			await createProject({ title:title, description:desc,creator_id:userId })
			handleFetchProjects()
		}
	}

	onMount(async () => {
		let res = await getUser()
		if ( res && res.ok) {
			const data = await res.json();
			username = data.username
			userId = data.id
		}
		handleFetchProjects()
		
		handleFetchInvites()
	})
	let invites = $state([])
	async function handleFetchInvites() {
		invites = await fetchInvites()	
	}
</script>

<div id="container">
	<div class="main">
	  <div class="content">
		<div class="page-header">
		  <div class="title-group">
			<div><span class="title_span">Projects</span></div>
			<div><span class="description_span">Open, compare, and create project workspaces</span></div>
		  </div>
		  <div class="create-project">
			<div><span class="label_span">Create project</span></div>
		  </div>
		</div>
		<div class="project-list">
			{#if projectData?.message}
				{#each projectData.message as [id, title, description, creator_id, created_time] (id)}
					<Projectcard title={title} desc={description} project_id={id}/>
				{/each}
			{/if}
		</div>
	  </div>
	</div>
</div>
<style>
#container {
	width: 100vw;
	height: 100%;
	display:flex;
	justify-content: center;
	padding-left: 128px;
	padding-right: 128px;
}
.title_span {
  color: #102D29;
  font-size: 44px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 53px;
  word-wrap: break-word;
}

.description_span {
  color: #52645F;
  font-size: 16px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 24px;
  word-wrap: break-word;
}

.label_span {
  color: white;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}



.title-group {
  flex: 1 1 0;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 6px;
  display: inline-flex;
}

.create-project {
  padding-left: 18px;
  padding-right: 18px;
  padding-top: 12px;
  padding-bottom: 12px;
  background: #145D48;
  box-shadow: 0px 2px 4px rgba(20, 93, 72, 0.12);
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}


.page-header {
  align-self: stretch;
  height: 94px;
  overflow: hidden;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}


.project-list {
	display: grid;
	row-gap: 16px;
	column-gap: 16px;
	align-self: stretch;
	grid-template-rows: repeat(2,minmax(0,1fr));
	grid-template-columns: repeat(2,minmax(0,1fr));
	grid-auto-flow: row;
}

.content {
  align-self: stretch;
  padding: 24px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 22px;
  display: flex;
}

.main {
  width: 100%;
  align-self: stretch;
  padding-bottom: 12px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: center;
  display: inline-flex;
}
</style>


<!--
<div>
	<p>Your username is '<b>{username}</b>' </p>
	<br/>

	<h1>invites</h1>
	{#each invites as [id, user_id, project_id, status, joined_at] (id)}	
		
		{status}{id}
	{/each}

	<form onsubmit={handleCreateProject}>
		<input bind:value={title} required type="text"/><br/>
		<input bind:value={desc} required type="text"/><br/>

		<input type="submit"/>

	</form>

	<br/><br/>
	<h1>Projects</h1>
	{#if projectData?.message}
		{#each projectData.message as [id, title, description, creator_id, created_time] (id)}
			<div>
				<h3>Project: {title}</h3>
				<p>Description: {description}</p>
				<small>Created by user {creator_id} at {created_time}</small>
				<a href="/project/{id}">{title}</a>
			</div>
		{/each}
	{/if}
</div>

-->
