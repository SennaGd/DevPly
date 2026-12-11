<script>
    import ProjectBigCard from "#lib/components/projectBigCard.svelte";
    import Projectheader from "#lib/components/projectheader.svelte";
    import Projectnavigation from "#lib/components/projectnavigation.svelte";
	import { page } from "$app/state"

	let project_id = $derived(page.params.projectId ?? page.params.id ?? "")
</script>


<div class="main">
	<Projectheader project_id={project_id}/>
	<Projectnavigation project_id={project_id}/>	
	<div class="cardContainer">
		<ProjectBigCard project_id={project_id} table="requirements" id="1" title="this is a title" description="your mom is an imposter who is hired by Frank Aukema. " status=1 />
	</div>
</div>

<style>
	
.main {
  width: 100vw;
  background: white;
  overflow: hidden;
  border-radius: 16px;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: center;
  display: inline-flex;
}
.cardContainer {
display: flex;
padding: 20px 128px;
flex-direction: column;
align-items: flex-start;
gap: 24px;
flex: 1 0 0;
align-self: stretch;

}
</style>

