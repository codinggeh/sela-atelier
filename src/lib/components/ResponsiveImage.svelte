<script lang="ts">
	export let src: string;
	export let alt = '';
	export let className = '';
	export let loading: 'eager' | 'lazy' = 'lazy';
	export let decoding: 'sync' | 'async' | 'auto' = 'async';
	export let fetchpriority: 'high' | 'low' | 'auto' = 'auto';
</script>

<img src={src} alt={alt} class={className} loading={loading} decoding={decoding} fetchpriority={fetchpriority} />
