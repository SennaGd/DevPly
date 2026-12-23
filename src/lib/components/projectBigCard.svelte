<script lang='ts'>
    import { changeState } from "#lib/utils/projects/change_item_state.ts";
    import { fetchItem } from "#lib/utils/projects/fetch_one_item.ts";
    import { onMount } from "svelte";

	let {id, title, description, project_id, table } = $props()
	let state= $state(false)
	let prevstate = $state(false)	
	let message = $state("")
	if (table != "invites") {
		message = "complete "+table.slice(0, -1)
	} else {
		message = "accept invite"
	}

	onMount(async () => {
		console.log(project_id, table, id)
		const item = await fetchItem({project_id, table, "item_id":id, get_table:"status"})
		console.log("item",item)
		
		if (item) {
			if ( item[0] == 0 ) 
			{ prevstate = false } 
			else 
			{ prevstate = true }
		}
		
	console.log(table ,"invites")
		console.log(state)
	})


	// fetching current state of item
	async function hello() {
		let newstate = 0
		state = !state; // switch bool
		if (prevstate) {newstate = 1}
		console.log(newstate)
		let change_state = await changeState({
			project_id, table, 
			"item_id":id, 
			"state":newstate
		}) 
		console.log(change_state)
		if (!change_state) {
			prevstate = false
			message = "complete all tasks first!"
		} 
	}
</script>
<div class="container">
    <div class="id-container">
		<span class="id-test ">{id}</span>
    </div>
    <div class="item-info-container">
		<span class="item-title">{title}</span>
      	<span class="item-description">{description}</span>
    </div>
	<div class="checkbox-container">
		<p class="message">{message}</p>
		<input class="checkbox" type="checkbox" bind:checked={prevstate} onchange={hello} />
	</div>
</div>

<style>
.checkbox-container {
	display: flex;
	flex-direction:column;
	align-items:end;
	gap:8px;
}

.message {
	color: #708580;
	font-family: ManRope;
	font-size: 0.75rem;
}
.id-test  {
  color: #52645F;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 18px;
  word-wrap: break-word;
}

.item-title {
  color: #102D29;
  font-size: 16px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 24px;
  word-wrap: break-word;
}

.item-description {
  color: #52645F;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 500;
  line-height: 20px;
  word-wrap: break-word;
}

.checkbox {
  width: 24px;
  height: 24px;
  border-radius: 4px;
  border: 1.50px #708580 solid;
}

.id-container  {
  padding-left: 10px;
  padding-right: 10px;
  padding-top: 5px;
  padding-bottom: 5px;
  background: #F5F9F7;
  overflow: hidden;
  border-radius: 6px;
  justify-content: flex-start;
  align-items: flex-start;
  display: flex;
}

.item-info-container {
  flex: 1 1 0;
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 4px;
  display: inline-flex;
}

.container {
	margin:auto;
  align-self: stretch;
  padding: 18px 20px;
  background: white;
  overflow: hidden;
  border-radius: 12px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  gap: 16px;
  display: inline-flex;
}
</style>
