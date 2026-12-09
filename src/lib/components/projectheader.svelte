<script>
	let {project_id} = $props()
</script>
<div class="project-header">
    <div class="project-info">
      <div class="back">
        <div class="icon">
          <div class="path"></div>
        </div>
        <a href="/dashboard" class="label_span">Back to Projects</a>
      </div>
      <div class="title-group">
        <div><span class="eyebrow_span">Workspace</span></div>
        <div><span class="title_span">{project_id}</span></div>
      </div>
    </div>
    <div class="actions">
      <div class="add">
        <div class="icon_01">
          <div class="path_01"></div>
        </div>
        <a href="/project/{project_id}/create" class="label_01_span">Add item</a>
      </div>
    </div>
  </div>

<style>
.path {
  width: 9.33px;
  height: 9.33px;
  left: 3.33px;
  top: 3.33px;
  position: absolute;
  outline: 2px #14634D solid;
  outline-offset: -1px;
}

.label_span {
  color: #14634D;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.eyebrow_span {
  color: #14634D;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 700;
  text-transform: uppercase;
  line-height: 17px;
  letter-spacing: 0.90px;
  word-wrap: break-word;
}

.title_span {
  color: #102D29;
  font-size: 34px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 43px;
  word-wrap: break-word;
}

.path_01 {
  width: 9.33px;
  height: 9.33px;
  left: 3.33px;
  top: 3.33px;
  position: absolute;
  outline: 2px white solid;
  outline-offset: -1px;
}

.label_01_span {
  color: white;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.title-group {
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 2px;
  display: inline-flex;
}

.icon {
  width: 16px;
  height: 16px;
  position: relative;
  overflow: hidden;
}

.icon_01 {
  width: 16px;
  height: 16px;
  position: relative;
  overflow: hidden;
}

.back {
  padding-left: 14px;
  padding-right: 14px;
  padding-top: 10px;
  padding-bottom: 10px;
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

.add {
  padding-left: 14px;
  padding-right: 14px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: #145D48;
  box-shadow: 0px 2px 4px rgba(20, 93, 72, 0.12);
  overflow: hidden;
  border-radius: 10px;
  justify-content: flex-start;
  align-items: center;
  gap: 8px;
  display: flex;
}

.project-info {
  overflow: hidden;
  justify-content: flex-start;
  align-items: center;
  gap: 20px;
  display: flex;
}

.actions {
  overflow: hidden;
  justify-content: flex-start;
  align-items: center;
  gap: 12px;
  display: flex;
}

.project-header {
  align-self: stretch;
  height: 94px;
  padding-left: 32px;
  padding-right: 32px;
  padding-top: 14px;
  padding-bottom: 14px;
  background: white;
  overflow: hidden;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}


</style>
