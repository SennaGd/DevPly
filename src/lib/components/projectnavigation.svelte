<script>
	let {project_id} = $props()
	import { page } from "$app/state"
	console.log(page.url.pathname === `/project/${project_id}`)
</script>

<div class="tabs">
	  <a href="/project/{project_id}" 
		  class={page.url.pathname === `/project/${project_id}` ? "active-link" : "inactive-link"}>

		  Workspace
	  </a>

	  <a href="/project/{project_id}/requirements" 
			class={page.url.pathname === `/project/${project_id}/requirements` ? "active-link" : "inactive-link"}>

			Requirements 
	  </a>

	  <a href="/project/{project_id}/tasks" 
			class={page.url.pathname === `/project/${project_id}/tasks` ? "active-link" : "inactive-link"}>

			Tasks	
	  </a>
	  <a href="/project/{project_id}/tests" 
			class={page.url.pathname === `/project/${project_id}/tests` ? "active-link" : "inactive-link"}>

			Tests	
	  </a>


	  <a href="/project/{project_id}/dependencies" 
			class={page.url.pathname === `/project/${project_id}/dependencies` ? "active-link" : "inactive-link"}>

			Dependencies	
	  </a>

	  <a href="/project/{project_id}/invites" 
			class={page.url.pathname === `/project/${project_id}/invites` ? "active-link" : "inactive-link"}>

			Invites	
	  </a>
</div>

<style>
.active-link {
  font-family: Manrope;

  color: #14634D;
  font-size: 14px;
  font-weight: 600;
  padding: 10px 16px;
  background: #DFEBE4;

  border-radius: 10px;
}

.inactive-link {
  color: #14634D;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}


.requirements {
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 10px;
  padding-bottom: 10px;

  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}


.tabs {
  align-self: stretch;
  height: 60px;
  padding-left: 32px;
  padding-right: 32px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: white;
  overflow: hidden;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  gap: 16px;
  display: inline-flex;
}

</style>
