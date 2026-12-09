<script>
    import Projectheader from "#lib/components/projectheader.svelte";
    import Projectnavigation from "#lib/components/projectnavigation.svelte";
	import { page } from "$app/state"

	let project_id = $derived(page.params.projectId ?? page.params.id ?? "")
</script>


<div class="main">
	<Projectheader project_id={project_id}/>
	<Projectnavigation project_id={project_id}/>	
</div>

<style>
	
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

