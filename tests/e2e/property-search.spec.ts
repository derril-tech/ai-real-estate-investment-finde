import { test, expect } from '@playwright/test';

test.describe('Property Search', () => {
    test.beforeEach(async ({ page }) => {
        // Navigate to the properties page
        await page.goto('/properties');
    });

    test('should display property search interface', async ({ page }) => {
        // Check that the search form is visible
        await expect(page.locator('[data-testid="property-search-form"]')).toBeVisible();

        // Check that search filters are present
        await expect(page.locator('[data-testid="location-filter"]')).toBeVisible();
        await expect(page.locator('[data-testid="price-range-filter"]')).toBeVisible();
        await expect(page.locator('[data-testid="property-type-filter"]')).toBeVisible();
    });

    test('should search for properties with filters', async ({ page }) => {
        // Fill in search filters
        await page.fill('[data-testid="location-filter"]', 'Austin, TX');
        await page.selectOption('[data-testid="property-type-filter"]', 'residential');
        await page.fill('[data-testid="price-min"]', '200000');
        await page.fill('[data-testid="price-max"]', '500000');

        // Submit search
        await page.click('[data-testid="search-button"]');

        // Wait for results to load
        await page.waitForSelector('[data-testid="property-results"]');

        // Check that results are displayed
        await expect(page.locator('[data-testid="property-card"]')).toHaveCount.greaterThan(0);
    });

    test('should display property details when clicking on a property', async ({ page }) => {
        // Wait for properties to load
        await page.waitForSelector('[data-testid="property-card"]');

        // Click on the first property
        await page.click('[data-testid="property-card"]:first-child');

        // Check that property details page is loaded
        await expect(page.locator('[data-testid="property-details"]')).toBeVisible();
        await expect(page.locator('[data-testid="property-address"]')).toBeVisible();
        await expect(page.locator('[data-testid="property-price"]')).toBeVisible();
    });

    test('should handle empty search results', async ({ page }) => {
        // Search for a location with no properties
        await page.fill('[data-testid="location-filter"]', 'Nonexistent City, XX');
        await page.click('[data-testid="search-button"]');

        // Wait for results
        await page.waitForSelector('[data-testid="no-results"]');

        // Check that no results message is displayed
        await expect(page.locator('[data-testid="no-results"]')).toBeVisible();
    });
});
