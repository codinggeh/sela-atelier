import { test, expect } from '@playwright/test';

test.describe('Landing Page', () => {
	test.beforeEach(async ({ page }) => {
		await page.goto('/');
	});

	test('hero section renders correctly', async ({ page }) => {
		const hero = page.locator('#hero');
		await expect(hero).toBeVisible();

		const headline = page.locator('#hero-headline');
		await expect(headline).toBeVisible();
		await expect(headline).not.toBeEmpty();

		const collectionBtn = page.getByRole('link', { name: /collection|koleksi/i }).first();
		await expect(collectionBtn).toBeVisible();
	});

	test('navigation works correctly', async ({ page }) => {
		const nav = page.locator('nav');
		await expect(nav).toBeVisible();

		const logo = page.locator('nav a').first();
		await expect(logo).toBeVisible();
		await expect(logo).toContainText(/sela atelier/i);
	});

	test('collection section displays items', async ({ page }) => {
		const section = page.locator('#collection');
		await section.scrollIntoViewIfNeeded();
		await expect(section).toBeVisible();

		const cards = section.locator('article');
		expect(await cards.count()).toBeGreaterThan(0);
	});

	test('details section displays format cards', async ({ page }) => {
		const section = page.locator('#details');
		await section.scrollIntoViewIfNeeded();
		await expect(section).toBeVisible();

		const cards = section.locator('article');
		expect(await cards.count()).toBeGreaterThan(0);
	});

	test('theme toggle button exists and is accessible', async ({ page }) => {
		const themeToggle = page.getByRole('button', { name: /theme|tema|light|dark|terang|gelap/i }).first();
		await expect(themeToggle).toBeVisible();
		await themeToggle.click();
		await expect(themeToggle).toBeVisible();
	});

	test('language switcher exists', async ({ page }) => {
		const langId = page.getByRole('link', { name: /bahasa indonesia/i });
		const langEn = page.getByRole('link', { name: /english/i });
		await expect(langId).toBeVisible();
		await expect(langEn).toBeVisible();
	});

	test('page has proper meta tags for SEO', async ({ page }) => {
		const title = await page.title();
		expect(title).toContain('Sela Atelier');

		const metaDesc = page.locator('meta[name="description"]');
		await expect(metaDesc).toHaveAttribute('content', /.+/);

		const ogTitle = page.locator('meta[property="og:title"]');
		await expect(ogTitle).toHaveAttribute('content', /.+/);
	});

	test('skip to content target exists', async ({ page }) => {
		const mainContent = page.locator('#main-content');
		await expect(mainContent).toBeVisible();
	});
});
