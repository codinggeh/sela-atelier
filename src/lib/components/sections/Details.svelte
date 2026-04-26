<script lang="ts">
	import type { DetailCard, SectionIntro } from '$lib/types';

	export let intro: SectionIntro;
	export let items: DetailCard[];
</script>

<section id="details" class="border-b border-border/60 bg-muted/16 py-14 sm:py-18 lg:py-20">
	<div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
		<div class="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
			<div class="reveal-up max-w-2xl">
				<p class="text-sm font-semibold uppercase tracking-[0.22em] text-primary">{intro.eyebrow}</p>
				<h2 class="mt-3 font-serif text-3xl font-semibold tracking-tight text-foreground sm:text-4xl">{intro.title}</h2>
			</div>
			{#if intro.description}
				<p class="reveal-up delay-1 max-w-xl text-sm leading-7 text-muted-foreground sm:text-base">{intro.description}</p>
			{/if}
		</div>

		<div class="no-scrollbar -mx-4 mt-8 overflow-x-auto px-4 sm:-mx-6 sm:px-6 lg:-mx-8 lg:px-8">
			<div class="flex w-max gap-4 pb-1">
				{#each items as item, index (item.id)}
					<article
						class={`group reveal-up shrink-0 overflow-hidden rounded-[2.1rem] border border-border/60 shadow-sm ${index === 0 ? 'w-[20rem] bg-foreground text-background' : 'w-[18rem] bg-card text-foreground'}`}
						style={`animation-delay:${index * 80}ms`}
					>
						<div class="p-5 sm:p-6">
							<p class={`text-[11px] font-semibold uppercase tracking-[0.24em] ${index === 0 ? 'text-white/64' : 'text-muted-foreground'}`}>
								{item.meta}
							</p>
							<h3 class="mt-10 font-serif text-5xl font-semibold tracking-tight">{item.title}</h3>
							<p class={`mt-4 text-sm leading-7 ${index === 0 ? 'text-white/76' : 'text-muted-foreground'}`}>
								{item.description}
							</p>
						</div>
					</article>
				{/each}
			</div>
		</div>
	</div>
</section>
