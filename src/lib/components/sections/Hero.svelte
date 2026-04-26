<script lang="ts">
	import { ArrowRight } from 'lucide-svelte';
	import { ResponsiveImage } from '$lib/components';
	import { Button } from '$lib/components/ui/ui/button';
	import type { HeroContent } from '$lib/types';

	export let content: HeroContent;
</script>

<section id="hero" class="relative overflow-hidden border-b border-border/60">
	<div class="absolute inset-0 bg-[radial-gradient(circle_at_16%_18%,rgba(255,255,255,0.24),transparent_24%),radial-gradient(circle_at_78%_16%,rgba(192,130,84,0.18),transparent_30%),linear-gradient(180deg,transparent,rgba(18,15,17,0.06))]"></div>

	<div class="relative mx-auto max-w-7xl px-4 py-10 sm:px-6 sm:py-14 lg:px-8 lg:py-18">
		<div class="grid gap-8 lg:grid-cols-[0.82fr_1.18fr] lg:items-stretch">
			<div class="flex min-h-[34rem] flex-col justify-between gap-8 lg:min-h-[44rem]">
				<div>
					<p class="reveal-up inline-flex w-fit items-center gap-2 rounded-full border border-border/70 bg-background/88 px-4 py-2 text-sm font-semibold text-foreground shadow-sm backdrop-blur">
						<span class="h-2 w-2 rounded-full bg-primary"></span>
						{content.eyebrow}
					</p>

					<h1 id="hero-headline" class="reveal-up delay-1 mt-5 max-w-[10ch] font-serif text-6xl font-semibold tracking-tight text-foreground sm:text-7xl lg:text-[6.5rem] lg:leading-[0.88]">
						{content.headline}
					</h1>
					<p class="reveal-up delay-2 mt-5 max-w-lg text-base leading-7 text-muted-foreground sm:text-lg sm:leading-8">
						{content.subheadline}
					</p>
				</div>

				<div class="reveal-up delay-3 space-y-5">
					<div class="flex flex-col gap-3 sm:flex-row">
						<Button href={content.ctaPrimaryHref} size="lg" class="rounded-full px-6">
							{content.ctaPrimary}
							<ArrowRight class="h-4 w-4" />
						</Button>
						<Button href={content.ctaSecondaryHref} variant="outline" size="lg" class="rounded-full px-6">
							{content.ctaSecondary}
						</Button>
					</div>

					<div class="grid gap-px overflow-hidden rounded-[2rem] border border-border/60 bg-border sm:grid-cols-3">
						{#each content.stats as stat (`${stat.label}-${stat.value}`)}
							<div class="bg-card/90 p-4 backdrop-blur sm:p-5">
								<p class="text-[11px] font-semibold uppercase tracking-[0.2em] text-muted-foreground">{stat.label}</p>
								<p class="mt-2 text-sm font-semibold text-foreground sm:text-base">{stat.value}</p>
							</div>
						{/each}
					</div>
				</div>
			</div>

			<div class="relative lg:pl-6">
				<div class="reveal-up delay-1 relative isolate min-h-[34rem] overflow-hidden rounded-[3rem] border border-border/70 bg-[linear-gradient(165deg,rgba(255,255,255,0.08),rgba(255,255,255,0.02))] shadow-[0_30px_100px_-42px_rgba(18,12,12,0.52)] sm:min-h-[42rem]">
					<div class="absolute inset-0 bg-[radial-gradient(circle_at_16%_14%,rgba(255,255,255,0.26),transparent_22%),radial-gradient(circle_at_80%_20%,rgba(226,170,118,0.26),transparent_28%),linear-gradient(180deg,rgba(14,12,15,0.08),rgba(14,12,15,0.02))]"></div>
					<div class="absolute inset-x-[8%] top-[7%] h-px bg-gradient-to-r from-transparent via-white/45 to-transparent"></div>
					<div class="absolute bottom-[9%] left-[10%] h-[14rem] w-[14rem] rounded-full bg-white/6 blur-3xl"></div>
					<div class="absolute right-[8%] top-[14%] h-[16rem] w-[16rem] rounded-full bg-amber-200/10 blur-3xl"></div>

					<div class="relative z-10 flex h-full flex-col p-5 sm:p-7">
						<div class="flex items-start justify-between gap-5">
							<div class="rounded-[1.5rem] border border-white/12 bg-black/10 px-4 py-4 text-white shadow-lg backdrop-blur">
								<p class="text-[11px] font-semibold uppercase tracking-[0.28em] text-white/62">Sela Atelier</p>
								<p class="mt-3 font-serif text-3xl font-semibold tracking-tight sm:text-4xl">{content.galleryImages[0]?.label}</p>
								<p class="mt-2 text-xs uppercase tracking-[0.22em] text-white/56">01 / 06 core line</p>
							</div>

							{#if content.galleryImages[2]}
								<div class="float-gentle-slow hidden w-32 overflow-hidden rounded-[1.8rem] border border-white/14 bg-black/12 shadow-xl backdrop-blur sm:block">
									<ResponsiveImage src={content.galleryImages[2].src} alt={content.galleryImages[2].alt} className="aspect-[4/5] h-full w-full object-cover" />
									<div class="border-t border-white/10 px-4 py-3 text-white/72">
										<p class="text-[11px] font-semibold uppercase tracking-[0.22em]">{content.galleryImages[2].label}</p>
									</div>
								</div>
							{/if}
						</div>

						<div class="pointer-events-none absolute inset-x-0 bottom-[3%] top-[14%] z-0 flex items-end justify-center">
							{#if content.galleryImages[0]}
								<ResponsiveImage
									src={content.galleryImages[0].src}
									alt={content.galleryImages[0].alt}
									className="media-pan h-[84%] w-auto max-w-none object-contain drop-shadow-[0_46px_74px_rgba(0,0,0,0.30)] sm:h-[92%]"
									loading="eager"
									fetchpriority="high"
								/>
							{/if}
						</div>

						<div class="mt-auto flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
							{#if content.galleryImages[1]}
								<div class="float-gentle w-full max-w-[17rem] overflow-hidden rounded-[1.8rem] border border-white/14 bg-white/8 shadow-xl backdrop-blur">
									<ResponsiveImage src={content.galleryImages[1].src} alt={content.galleryImages[1].alt} className="aspect-[5/3.4] h-full w-full object-cover" />
									<div class="border-t border-white/10 px-4 py-3 text-white/78 sm:px-5">
										<p class="text-[11px] font-semibold uppercase tracking-[0.24em]">{content.galleryImages[1].label}</p>
									</div>
								</div>
							{/if}

							<div class="rounded-[1.8rem] border border-white/14 bg-black/14 px-4 py-4 text-white shadow-lg backdrop-blur sm:max-w-[15rem] sm:px-5 sm:py-5">
								<p class="text-[11px] font-semibold uppercase tracking-[0.24em] text-white/60">Formats</p>
								<div class="mt-3 space-y-2">
									{#each content.stats.slice(0, 2) as stat (`hero-stage-${stat.label}`)}
										<div>
											<p class="text-sm font-semibold text-white">{stat.value}</p>
											<p class="text-[11px] uppercase tracking-[0.2em] text-white/52">{stat.label}</p>
										</div>
									{/each}
								</div>
							</div>
						</div>
					</div>
				</div>
			</div>
		</div>
	</div>
</section>
