<script lang="ts">
	let { children, title = "title" } = $props()
</script>

<div class="requirements">
	<div class="frame_02">
		<div><span class="requirements_01_span">{ title }</span></div>
		<div class="frame_03">
			<div><span class="f_span">{itemCount}</span></div>
		</div>
	</div>

	<div class="frame_04">
	  <!-- items -->
	  {@render children?.()}
	</div>
</div>

<style>
.requirements {
  flex: 1 1 0;
  align-self: stretch;
  padding: 12px;
  background: #EDF3EF;
  overflow: hidden;
  border-radius: 12px;
  outline: 1px #E0EAE3 solid;
  outline-offset: -1px;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 12px;
  display: inline-flex;
}
	
.frame_02 {
  align-self: stretch;
  justify-content: space-between;
  align-items: center;
  display: inline-flex;
}

.requirements_01_span {
  color: #233E36;
  font-size: 13px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 20px;
  word-wrap: break-word;
}

.frame_03 {
  padding-left: 8px;
  padding-right: 8px;
  padding-top: 2px;
  padding-bottom: 2px;
  background: #DFEBE4;
  border-radius: 999px;
  justify-content: flex-start;
  align-items: flex-start;
  display: flex;
}

.f_span {
  color: #14634D;
  font-size: 11px;
  font-family: Manrope;
  font-weight: 600;
  line-height: 18px;
  word-wrap: break-word;
}

.frame_04 {
  align-self: stretch;
  flex: 1 1 0;
  flex-direction: column;
  justify-content: flex-start;
  align-items: flex-start;
  gap: 8px;
  display: flex;
}
</style>
