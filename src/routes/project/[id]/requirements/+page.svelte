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
		<ProjectBigCard id="1" title="exterminate your mother" description="your mom is an imposter who is hired by Frank Aukema. He is a very evil person who likes to eat poop" status=1/>
		<ProjectBigCard id="1" title="exterminate your mother" description="your mom is an imposter who is hired by Frank Aukema. He is a very evil person who likes to eat poop" status=1/>
		<ProjectBigCard id="1" title="exterminate your mother" description="your mom is an imposter who is hired by Frank Aukema. He is a very evil person who likes to eat poop" status=1/>
		<ProjectBigCard id="1" title="exterminate your mother" description="your mom is an imposter who is hired by Frank Aukema. He is a very evil person who likes to eat poop" status=1/>
		<ProjectBigCard id="1" title="exterminate your mother" description="your mom is an imposter who is hired by Frank Aukema. He is a very evil person who likes to eat poop" status=1/>
		<ProjectBigCard id="1" title="exterminate your mother" description="your mom is an imposter who is hired by Frank Aukema. He is a very evil person who likes to eat poop" status=1/>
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
padding: 32px;
flex-direction: column;
align-items: flex-start;
gap: 24px;
flex: 1 0 0;
align-self: stretch;

}
</style>

