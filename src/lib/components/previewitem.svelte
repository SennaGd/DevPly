<script lang="ts">
	let { desc = "desc", title = "title" } = $props()
</script>

<div class="preview_item_box">
	<span class="title_style">{title}</span>
	<span class="description_style">{desc}</span>
</div>

<style>
.preview_item_box {
  align-self: stretch;
  padding: 12px;
  background: white;
  border-radius: 8px;
  outline: 1px #DEE8E1 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 6px;
  display: flex;
}
		
.title_style {
  color: #233E36;
  font-size: 13px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 20px;
  word-wrap: break-word;
}

.description_style {
  color: #63766C;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 400;
  line-height: 18px;
  word-wrap: break-word;
}
.input-field {
  color: #52645F;
  align-self: stretch;
  height: 48px;
  padding-left: 15px;
  padding-right: 15px;
  background: #F5F9F7;
  border-radius: 10px;
  outline: 1px #DDE9E2 solid;
  outline-offset: -1px;
  justify-content: flex-start;
  align-items: center;
  display: inline-flex;
}
</style>
