<script lang="ts">
	let { title, desc, project_id} = $props()
</script>
<div class="project-card">
	<div class="card-header">
	  <div><span class="title_01_span">{title}</span></div>
	  <div class="open">
		<a href="/project/{project_id}" class="label_01_span">Open</a>
	  </div>
	</div>
	<span class="description_01_span">{desc}</span>
</div>

<style>
	
.project-card {
  width:100%;
  padding: 24px;
  background: white;
  box-shadow: 0px 12px 32px rgba(20, 93, 72, 0.08);
  overflow: hidden;
  border-radius: 16px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 10px;
  display: inline-flex;
}

.card-header {
  align-self: stretch;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}

.title_01_span {
  color: #102D29;
  font-size: 26px;
  font-family: Manrope;
  font-weight: 700;
  text-decoration: underline;
  line-height: 35px;
  word-wrap: break-word;
}

.open {
  padding-left: 12px;
  padding-right: 12px;
  padding-top: 8px;
  padding-bottom: 8px;
  background: white;
  overflow: hidden;
  border-radius: 10px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.label_01_span {
  color: #14634D;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.description_01_span {
  color: #52645F;
  font-size: 15px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 22px;
  word-wrap: break-word;
}
</style>
