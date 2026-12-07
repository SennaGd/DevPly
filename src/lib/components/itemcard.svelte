<script lang="ts">
	let { children, title = "title" } = $props()
</script>
<div class="requirements_01">
  <div class="column-header">
	<div><span class="title_01_span">{title}</span></div>
	<div class="count-badge">
	  <div><span class="count_span">len</span></div>
	</div>
  </div>

  <div class="column-body">

	{#if !children}
		<div class="empty-card">
		  <div class="copy">
			<div class="title_02"><span class="title_02_span">No requirements yet</span></div>
			<div class="description"><span class="description_span">Define what Project 1 needs to deliver.</span></div>
		  </div>
		  <div class="add_01">
			<div class="icon_02">
			  <div class="path_02"></div>
			</div>
			<div><span class="label_04_span">Add requirement</span></div>
		  </div>
		</div>
	{:else}
	  {@render children?.()}
	{/if}
	<div class="view">
	  <div><span class="label_05_span">View {title}</span></div>
	  <div class="icon_03">
		<div class="path_03"></div>
	  </div>
	</div>
  </div>
</div>

<style>
.content {
  align-self: stretch;
  padding: 32px;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 16px;
  display: inline-flex;
}


.requirements_01 {
  flex: 1 1 0;
  background: #EDF3EF;
  overflow: hidden;
  border-radius: 14px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  display: inline-flex;
}

.column-header {
  align-self: stretch;
  height: 54px;
  padding-left: 14px;
  padding-right: 14px;
  padding-top: 10px;
  padding-bottom: 10px;
  overflow: hidden;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}

.title_01_span {
  color: #102D29;
  font-size: 15px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 21px;
  word-wrap: break-word;
}

.count-badge {
  width: 24px;
  height: 24px;
  background: #DFEBE4;
  overflow: hidden;
  border-radius: 12px;
  justify-content: center;
  align-items: center;
  display: flex;
}

.count_span {
  color: #14634D;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 16px;
  word-wrap: break-word;
}
.column-body {
	gap:12px;
  align-self: stretch;
  flex: 1 1 0;
  padding-bottom: 12px;
  padding-left: 12px;
  padding-right: 12px;
  flex-direction: column;
  justify-content: space-between;
  align-items: flex-start;
  display: flex;
}
.empty-card {
  align-self: stretch;
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 24px;
  padding-bottom: 24px;
  background: white;
  overflow: hidden;
  border-radius: 10px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 16px;
  display: flex;
}
.copy {
  align-self: stretch;
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 8px;
  display: flex;
}
.title_02 {
  align-self: stretch;
}

.description {
  align-self: stretch;
}

.description_span {
  color: #52645F;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 21px;
  word-wrap: break-word;
}

.path_02 {
  width: 8.17px;
  height: 8.17px;
  left: 2.92px;
  top: 2.92px;
  position: absolute;
  outline: 2px #14634D solid;
  outline-offset: -1px;
}

.label_04_span {
  color: #14634D;
  font-size: 13px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 19px;
  word-wrap: break-word;
}

.label_05_span {
  color: #14634D;
  font-size: 13px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 19px;
  word-wrap: break-word;
}

.path_03 {
  width: 8.17px;
  height: 8.17px;
  left: 2.92px;
  top: 2.92px;
  position: absolute;
  outline: 1.50px #14634D solid;
  outline-offset: -0.75px;
}

.add_01 {
  align-self: stretch;
  padding-left: 12px;
  padding-right: 12px;
  padding-top: 10px;
  padding-bottom: 10px;
  background: white;
  overflow: hidden;
  border-radius: 10px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: center;
  align-items: center;
  gap: 8px;
  display: inline-flex;
}

.view {
  align-self: stretch;
  padding-left: 4px;
  padding-right: 4px;
  padding-top: 8px;
  padding-bottom: 8px;
  overflow: hidden;
  border-radius: 10px;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}

.requirements_01 {
  flex: 1 1 0;
  background: #EDF3EF;
  overflow: hidden;
  border-radius: 14px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  display: inline-flex;
}

.content {
	width: 100%;
  align-self: stretch;
  justify-content: flex-start;
  align-items: flex-start;
  display: inline-flex;
}

</style>
