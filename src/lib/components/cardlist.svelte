<!-- list block that takes itemcards -->
<script>
	let { children, title = "title", id, destination} = $props()
</script>

<div class="list-container">
  <div class="column-header">
	<a href="/project/{id}/{destination}"class="view">
	  <span>{title}</span>
	</a>
	<div class="count-container">
	  <span class="count_span">1</span>
	</div>

  </div>

  <div class="column-body">
	<div class="list-items">
	  {@render children?.()}
	</div>
  </div>
</div>

<style>

.list-container {
  flex: 1 1 0;
  height: 544px;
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
.count_span {
  color: #14634D;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 16px;
  word-wrap: break-word;
}

.count-container {
  width: 24px;
  height: 24px;
  background: #DFEBE4;
  overflow: hidden;
  border-radius: 12px;
  justify-content: center;
  align-items: center;
  display: flex;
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

.list-items {
  align-self: stretch;
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 10px;
  display: flex;
}

.column-body {
  align-self: stretch;
  flex: 1 1 0;
  min-height: 0;
  overflow-y: scroll;
  padding: 0 12px 12px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  overflow:scroll;
}

</style>
