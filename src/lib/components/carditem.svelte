<!-- item that goes into cardlist -->
<script>
	let { title, id} = $props()
	
</script>
<div class="item-container">
  <div class="item-spacing">
    <span class="item-id">{id}</span>
    <span class="item-title">{title}</span>
  </div>
</div>

<style>
.item-id {
  color: #52645F;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 18px;
  word-wrap: break-word;
}
.item-title {
  color: #102d29;
  font-size: 14px;
  font-family: manrope;
  font-weight: 700;
  line-height: 20px;
  word-wrap: break-word;
}

.item-spacing {
  align-self: stretch;
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 4px;
  display: flex;
}

.item-container {
  align-self: stretch;
  padding-left: 16px;
  padding-right: 16px;
  padding-top: 14px;
  padding-bottom: 14px;
  background: white;
  overflow: hidden;
  border-radius: 10px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 16px;
  display: inline-flex;
}
</style>
