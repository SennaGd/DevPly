<script lang='ts'>
    import { createItem } from "#lib/utils/projects/create_items.ts";
    import { getUser } from "#lib/utils/user/get_user_info.ts";
    import { onMount } from "svelte";
	import { page } from "$app/state";	
    import { fetchItems } from "#lib/utils/projects/fetch_items.ts";

	let title = $state("")
	let description= $state("")
	let requirement_id = $state(0)

	let table = $state("")
	let username, userId = $state("")

	let project_id = $derived(page.params.projectId ?? page.params.id ?? "")
	let message = $state("") 
	let requirements = $state([])	




	onMount(async () => {
		let res = await getUser()
		if ( res && res.ok) {
			const data = await res.json();
			username = data.username
			userId = data.id
		}

		requirements = await fetchItems({"table":"requirements", "project_id":project_id})
	})

	async function handleCreateItem()	{
		console.log(table)
		if (table != "requirements" && requirement_id == 0) {
			message = "No valid requirement chosen, make sure you pick a real requirement"
		} else {
			await createItem({
				"table":table, 
				"project_id":project_id, 
				"title":title,
				"description":description, 
				"status":0,
				"requirement_id":requirement_id
			})
			message = `Created ${table} succesfully!`
		}
	}
</script>
<div>Selected table: {table}</div>
<div>{message}</div>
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
	</label>
	<br/>
	
	<label>
		Description<br/>
		<input bind:value={description} required type="text"/>
	</label>
	<br/>


	{#if table != "requirements"}
		<label>
			Requirement Id <br/>
			<select name=requirement_id bind:value={requirement_id}>
				{#each requirements as requirement}
					<option value={requirement[0]}>{requirement[3]}</option>
				{/each}
			</select>
		</label>
	{/if}
	
	<br/>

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
