<script>
    import { fetchItems } from "#lib/utils/projects/fetch_items.ts";
    import { page } from "$app/state";

	let {id, title, description } = $props()
	let state= $state(false)
	


	// fetching current state of item



	function hello() {
		state = !state; // switch bool

		console.log(state)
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


  {#if state}
	checked
  {:else}
	unchecked 
  {/if}
	<input class="checkbox" type="checkbox" onchange={hello} />
</div>

<style>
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
