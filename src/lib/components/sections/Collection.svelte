<script lang="ts">
	import { ResponsiveImage } from '$lib/components';
	import { formatPrice } from '$lib/content';
	import type { CollectionItem, Locale, SectionIntro } from '$lib/types';

	export let intro: SectionIntro;
	export let items: CollectionItem[];
	export let locale: Locale = 'id';

	$: itemCountLabel = locale === 'en' ? `${items.length} scents` : `${items.length} aroma`;
</script>

<section id="collection" class="defer-render border-b border-border/60 bg-background py-14 sm:py-18 lg:py-20">
	<div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
		<div class="grid gap-8 lg:grid-cols-[0.34fr_0.66fr] lg:gap-10">
			<div class="reveal-up lg:sticky lg:top-28 lg:h-fit">
				<p class="text-sm font-semibold uppercase tracking-[0.22em] text-primary">{intro.eyebrow}</p>
				<h2 class="mt-3 max-w-[10ch] font-serif text-4xl font-semibold tracking-tight text-foreground sm:text-5xl">
					{intro.title}
				</h2>
				<p class="mt-5 text-sm font-medium text-muted-foreground">{itemCountLabel}</p>
			</div>

			<div class="space-y-4">
				{#each items as item, index (item.id)}
					<article
						class="group reveal-up overflow-hidden rounded-[2.4rem] border border-border/60 bg-card shadow-sm"
						style={`animation-delay:${index * 70}ms`}
					>
						{#if index % 2 === 0}
							<div class="grid gap-0 md:grid-cols-[0.44fr_0.56fr]">
								<div class="relative min-h-[18rem] overflow-hidden bg-muted">
									{#if item.image}
										<ResponsiveImage src={item.image} alt={item.name} className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-[1.04]" />
									{/if}
								</div>
								<div class="flex flex-col justify-between p-5 sm:p-7">
									<div class="flex items-start justify-between gap-4">
										<p class="text-[11px] font-semibold uppercase tracking-[0.24em] text-muted-foreground">0{index + 1}</p>
										<p class="text-sm font-semibold text-foreground">{formatPrice(item.price, item.currency, locale)}</p>
									</div>
									<div>
										<h3 class="font-serif text-4xl font-semibold tracking-tight text-foreground sm:text-5xl">{item.name}</h3>
										<p class="mt-4 text-sm font-semibold uppercase tracking-[0.24em] text-muted-foreground">{item.desc}</p>
									</div>
								</div>
							</div>
						{:else}
							<div class="grid gap-0 md:grid-cols-[0.56fr_0.44fr]">
								<div class="flex flex-col justify-between p-5 sm:p-7">
									<div class="flex items-start justify-between gap-4">
										<p class="text-[11px] font-semibold uppercase tracking-[0.24em] text-muted-foreground">0{index + 1}</p>
										<p class="text-sm font-semibold text-foreground">{formatPrice(item.price, item.currency, locale)}</p>
									</div>
									<div>
										<h3 class="font-serif text-4xl font-semibold tracking-tight text-foreground sm:text-5xl">{item.name}</h3>
										<p class="mt-4 text-sm font-semibold uppercase tracking-[0.24em] text-muted-foreground">{item.desc}</p>
									</div>
								</div>
								<div class="relative min-h-[18rem] overflow-hidden bg-muted">
									{#if item.image}
										<ResponsiveImage src={item.image} alt={item.name} className="h-full w-full object-cover transition-transform duration-700 group-hover:scale-[1.04]" />
									{/if}
								</div>
							</div>
						{/if}
					</article>
				{/each}
			</div>
		</div>
	</div>
</section>
