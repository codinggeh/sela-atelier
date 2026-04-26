<script lang="ts">
	import type { PageData } from './$types';
	import { Footer, Nav } from '$lib/components';
	import { absoluteUrl } from '$lib/site';
	import { Collection, Details, Gallery, Hero } from '$lib/components/sections';

	let { data }: { data: PageData } = $props();

	const currentLocale = data.locale;
	const content = data.content;
	const canonicalUrl = absoluteUrl('/', { lang: currentLocale });
	const alternateIdUrl = absoluteUrl('/', { lang: 'id' });
	const alternateEnUrl = absoluteUrl('/', { lang: 'en' });
	const ogImageUrl = content.seo.ogImage ? absoluteUrl(content.seo.ogImage) : undefined;
	// eslint-disable-next-line @typescript-eslint/no-unused-vars
	const structuredData = JSON.stringify({
		'@context': 'https://schema.org',
		'@type': 'CollectionPage',
		name: content.brand.name,
		description: content.brand.description,
		url: canonicalUrl,
		image: ogImageUrl,
		mainEntity: {
			'@type': 'ItemList',
			itemListElement: content.collection.map((item, index) => ({
				'@type': 'ListItem',
				position: index + 1,
				item: {
					'@type': 'Product',
					name: item.name,
					description: item.desc,
					image: item.image ? absoluteUrl(item.image) : undefined,
					offers: {
						'@type': 'Offer',
						priceCurrency: item.currency,
						price: item.price,
						availability: 'https://schema.org/InStock'
					}
				}
			}))
		}
	});
</script>

<svelte:head>
	<title>{content.seo.title}</title>
	<meta name="description" content={content.seo.description} />
	<meta name="keywords" content={content.seo.keywords} />
	<meta name="author" content={content.brand.name} />
	<meta name="robots" content="index,follow" />
	<meta property="og:type" content="website" />
	<meta property="og:url" content={canonicalUrl} />
	<meta property="og:title" content={content.seo.title} />
	<meta property="og:description" content={content.seo.description} />
	{#if ogImageUrl}
		<meta property="og:image" content={ogImageUrl} />
		<meta property="twitter:image" content={ogImageUrl} />
	{/if}
	<meta property="og:locale" content={currentLocale === 'id' ? 'id_ID' : 'en_US'} />
	<meta property="twitter:card" content="summary_large_image" />
	<meta property="twitter:title" content={content.seo.title} />
	<meta property="twitter:description" content={content.seo.description} />
	<link rel="canonical" href={canonicalUrl} />
	<link rel="alternate" hreflang="id" href={alternateIdUrl} />
	<link rel="alternate" hreflang="en" href={alternateEnUrl} />
	<link rel="alternate" hreflang="x-default" href={alternateIdUrl} />

	<script type="application/ld+json">{structuredData}</script>
</svelte:head>

<Nav ui={content.ui} brandName={content.brand.name} locale={currentLocale} />

<main id="main-content">
	<Hero content={content.hero} />
	<Collection intro={content.collectionSection} items={content.collection} locale={currentLocale} />
	<Details intro={content.detailsSection} items={content.details} />
	<Gallery intro={content.gallerySection} items={content.gallery} />
</main>

<Footer brand={content.brand} ui={content.ui} locale={currentLocale} />
