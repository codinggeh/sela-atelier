export type Locale = 'en' | 'id';
export type Theme = 'light' | 'dark';

interface CreatorInfo {
	name: string;
	website: string;
	email: string;
	github: string;
}

interface SEOMeta {
	title: string;
	description: string;
	keywords: string;
	ogImage?: string;
}

export interface BrandInfo {
	name: string;
	description: string;
	tagline: string;
	priceRange: string;
	concentration: string;
	sizes: string[];
}

interface HeroStat {
	value: string;
	label: string;
}

interface HeroImage {
	id: string;
	src: string;
	alt: string;
	label?: string;
}

export interface GalleryImageItem {
	id: string;
	src: string;
}

export interface HeroContent {
	eyebrow: string;
	headline: string;
	subheadline: string;
	ctaPrimary: string;
	ctaSecondary: string;
	ctaPrimaryHref: string;
	ctaSecondaryHref: string;
	stats: HeroStat[];
	galleryImages: HeroImage[];
}

export interface SectionIntro {
	eyebrow: string;
	title: string;
	description: string;
}

export interface CollectionItem {
	id: string;
	name: string;
	price: number;
	currency: string;
	desc: string;
	image?: string;
}

export interface DetailCard {
	id: string;
	title: string;
	meta: string;
	description: string;
}

interface DisclaimerContent {
	seoTitle: string;
	seoDescription: string;
	eyebrow: string;
	title: string;
	intro: string;
	items: string[];
	closing: string;
	note: string;
	contactTitle: string;
	contactIntro: string;
}

export interface UITranslations {
	nav: {
		home: string;
		collection: string;
		details: string;
		disclaimer: string;
	};
	common: {
		backHome: string;
		light: string;
		dark: string;
	};
	footer: {
		allRightsReserved: string;
	};
	accessibility: {
		toggleTheme: string;
		switchLanguage: string;
		openNavigation: string;
	};
}

export interface LocaleContent {
	locale: Locale;
	seo: SEOMeta;
	creator: CreatorInfo;
	brand: BrandInfo;
	hero: HeroContent;
	gallerySection: SectionIntro;
	gallery: GalleryImageItem[];
	collectionSection: SectionIntro;
	collection: CollectionItem[];
	detailsSection: SectionIntro;
	details: DetailCard[];
	disclaimer: DisclaimerContent;
	ui: UITranslations;
}
