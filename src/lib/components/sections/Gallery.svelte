<script lang="ts">
	import { ResponsiveImage } from '$lib/components';
	import type { GalleryImageItem, SectionIntro } from '$lib/types';

	export let intro: SectionIntro;
	export let items: GalleryImageItem[];

	function cardWidth(index: number) {
		if (index === 0 || index === 3) return 'w-[84vw] max-w-[48rem]';
		if (index === 1 || index === 6) return 'w-[58vw] max-w-[28rem]';
		return 'w-[52vw] max-w-[24rem]';
	}

	function cardAspect(index: number) {
		if (index === 0 || index === 3) return 'aspect-[4/5]';
		if (index % 2 === 0) return 'aspect-[4/4.8]';
		return 'aspect-[4/5.4]';
	}
</script>

<section id="gallery" class="defer-render border-b border-border/60 bg-background py-14 sm:py-18 lg:py-20">
	<div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
		<div class="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
			<div class="reveal-up">
				<p class="text-sm font-semibold uppercase tracking-[0.22em] text-primary">{intro.eyebrow}</p>
				<h2 class="mt-3 font-serif text-3xl font-semibold tracking-tight text-foreground sm:text-4xl">
					{intro.title}
				</h2>
			</div>
			{#if intro.description}
				<p class="reveal-up delay-1 max-w-xl text-sm leading-7 text-muted-foreground sm:text-base">
					{intro.description}
				</p>
			{/if}
		</div>

		<div class="no-scrollbar -mx-4 mt-8 overflow-x-auto px-4 sm:-mx-6 sm:px-6 lg:-mx-8 lg:px-8">
			<div class="flex w-max gap-4 pb-2">
				{#each items as item, index (item.id)}
					<figure
						class={`group reveal-up ${cardWidth(index)} ${cardAspect(index)} shrink-0 overflow-hidden rounded-[2.3rem] border border-border/60 bg-card shadow-sm`}
						style={`animation-delay:${index * 70}ms`}
					>
						<ResponsiveImage
							src={item.src}
							alt=""
							className="media-pan h-full w-full object-cover transition-transform duration-700 group-hover:scale-[1.04]"
						/>
					</figure>
				{/each}
			</div>
		</div>
	</div>
</section>
