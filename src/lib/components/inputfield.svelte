<script lang="ts">
	let { subtext, title = "title", value = $bindable(""), password = false} = $props()
</script>
<span class="input-field-text">
	{title}*
</span>
<br/>
{#if password == false}
	<input class="input-field"  placeholder={title} bind:value={value} required type="text"/>
{:else}
	<input class="input-field"  placeholder={title} bind:value={value} required type="password"/>
 {/if}

<br/>

{#if subtext != null}
	<span class="input-field-subtext">
		{subtext}
	</span>
{/if}


<style>
.input-field {
  align-self: stretch;
  height: 48px;
  border-radius: 8px;
  justify-content: flex-start;
}

.input-field-text{
  margin-left:2px;
  color: #102D29;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 20px;
  word-wrap: break-word;
}

.input-field-text{
  color: #102D29;
  font-size: 14px;
  font-family: Manrope;
  font-weight: 700;
  line-height: 20px;
  word-wrap: break-word;
  margin-top: 12px;
}


.input-field-subtext{
  opacity: 0.70;
  color: #52645F;
  font-size: 12px;
  font-family: Manrope;
  font-weight: 400;
  word-wrap: break-word;
}
</style>
