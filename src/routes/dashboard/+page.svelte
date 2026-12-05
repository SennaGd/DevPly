<script lang="ts">
	import { onMount } from 'svelte';
	import { createProject } from "#lib/utils/projects/create_project.ts"
	import { getProjects } from "#lib/utils/projects/fetch_projects.ts"
    import { getUser } from '#lib/utils/user/get_user_info.ts';
	import { fetchInvites } from '#lib/utils/invites/fetch_invites.ts';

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

<!-- Project overview -->
<div id="container">
	<div class="info-container">
		<h1 class="info-title">Projects</h1>	
		<p class="info-description">Open, compare, and create project workspaces</p>
		<button class="info-button">Create Project</button>
	</div>

	<div class="project-container">
		{#if projectData?.message}
			{#each projectData.message as [id, title, description, creator_id, created_time] (id)}
					<div class="project-item">
						<h1 class="project-title">{title}</h1>	
						<p class="project-description">{description}</p>
						<a href="/project/{id}" class="project-button">Open</a>
					</div>
			{/each}
		{/if}
	</div>
</div>

<style>
.project-container {
	display: flex;
	height: clamp(100vh, 100%);
	padding-left: 47px;
	padding-right: 47px;
	padding-top: 40px;
	padding-bottom: 40px;
	background: white;
	box-shadow: 0px 12px 32px rgba(20, 93, 72, 0.08);
	border-radius: 16px;
	outline: 1px #DDE9E2 solid;
	outline-offset: -1px;
	flex-direction: column;
	align-items: center;
	gap: 24px;
}

.project-item {
	width: 100%;
	padding: 24px;
	box-shadow: rgba(100, 100, 111, 0.2) 0px 7px 29px 0px;
	border: 1px solid #00000066;
	border-radius: 8px;
	display:grid;
	grid-template-rows: repeat(1, minmax(0,1fr));
	grid-template-columns: minmax(0,2fr) minmax(0,1fr);
	grid-auto-flow:row;
}

.project-title {
	color: #102D29;
  	font-size: 24px;
  	font-family: Manrope;

	grid-column:1;
	grid-row: 1;
}
.project-description {
	color: #012f2f;
  	font-size: 14px;
  	font-family: Manrope;
	grid-column:1;
	grid-row: 2;
}

.project-button {
	align-items:end;
	text-align:end;

	justify-self: end;
	grid-column:2;
	grid-row: 1 / span 2;
}

.project-button{
  background: #145D48;
  height:52px;
  width: 30%;
  box-shadow: 0px 2px 4px rgba(20, 93, 72, 0.12);
  border-radius: 10px;
  justify-content: center;
  align-items: center;
  display: inline-flex;
  margin-top: 12px;

  color: white;
  font-size: 15px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 22px;
  word-wrap: break-word;
}
.project-button:hover{
	background: #187a5e;
}


#container {
	display: flex;
	flex-direction: column;
	width: 100vw;
	gap:24px;
	padding: 12px 124px;


}	

.info-container {
	width: 100%;
	display: grid;
	grid-template-rows: repeat(1,minmax(0,1fr));
	grid-template-columns:   minmax(0,2fr) minmax(0,1fr);
	grid-auto-flow:row;
}

.info-title {
	color: #102D29;
  	font-size: 32px;
  	font-family: Manrope;
	grid-column: 1;
	grid-row: 1;
}

.info-description {
	grid-column: 1;
	grid-row: 2;
}

.info-button {
	grid-column: 2;
	grid-row: 1/ span 2;
	align-items:end;
	text-align:end;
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
