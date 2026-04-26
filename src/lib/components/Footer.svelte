<script lang="ts">
	import { resolve } from '$app/paths';
	import type { BrandInfo, Locale, UITranslations } from '$lib/types';

	export let brand: BrandInfo;
	export let ui: UITranslations;
	export let locale: Locale = 'id';

	const year = new Date().getFullYear();

	function getSectionHref(section: 'hero' | 'collection' | 'details') {
		return `${resolve('/')}?lang=${locale}#${section}`;
	}

	function getDisclaimerHref() {
		return `${resolve('/disclaimer')}?lang=${locale}`;
	}
</script>

<footer class="bg-background py-8 sm:py-10">
	<div class="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
		<div class="flex flex-col gap-6 rounded-[2rem] border border-border/60 bg-card/78 p-5 shadow-sm sm:p-6 lg:flex-row lg:items-center lg:justify-between">
			<div class="flex items-center gap-3">
				<img src="/images/sela/mark-sela.svg" alt="" class="h-11 w-11 rounded-2xl border border-white/10 bg-[#19171c] p-1" />
				<div>
					<p class="font-serif text-xl font-semibold tracking-tight text-foreground">{brand.name}</p>
					<p class="text-sm text-muted-foreground">{brand.tagline}</p>
				</div>
			</div>

			<div class="flex flex-wrap gap-4 text-sm font-medium text-muted-foreground">
				<a href={getSectionHref('hero')} class="hover:text-foreground">{ui.nav.home}</a>
				<a href={getSectionHref('collection')} class="hover:text-foreground">{ui.nav.collection}</a>
				<a href={getSectionHref('details')} class="hover:text-foreground">{ui.nav.details}</a>
				<a href={getDisclaimerHref()} class="hover:text-foreground">{ui.nav.disclaimer}</a>
			</div>
		</div>

		<div class="mt-5 text-center text-sm text-muted-foreground">
			<p>© {year} {brand.name}. {ui.footer.allRightsReserved}</p>
		</div>
	</div>
</footer>
