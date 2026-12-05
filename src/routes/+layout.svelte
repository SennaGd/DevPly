<script lang="ts">
	import './layout.css';
	import favicon from '#lib/assets/favicon.svg';
	import type { LayoutProps } from './$types';
	import Header from "#lib/components/header.svelte"
	let { children }: LayoutProps = $props();


</script>
<link href='https://fonts.googleapis.com/css?family=Manrope' rel='stylesheet'>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>


<Header/>
{@render children()}

