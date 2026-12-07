<script lang="ts">
	let {title = "", description = ""} = $props()
</script>

<div class="save-user-credentials">
	<div class="requirement-details">
		<div class="requirement-id"><span class="requirementid_span">{title}</span></div>
		<div class="requirement-title"><span class="requirementtitle_span">{description}</span></div>
	</div>
</div>


<style>
.requirementid_span {
  color: #52645F;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 18px;
  word-wrap: break-word;
}

.requirement-id {
  align-self: stretch;
}

.requirementtitle_span {
  color: #102D29;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 20px;
  word-wrap: break-word;
}

.requirement-title {
  align-self: stretch;
}

.requirement-details {
  align-self: stretch;
  overflow: hidden;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 4px;
  display: flex;
}

.save-user-credentials {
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
