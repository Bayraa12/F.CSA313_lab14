import { test, expect } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';

// demo файлыг file:// URL болгоно (зам дахь зай, кирилл үсгийг зөв кодлоно)
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;

// Аль хуудсыг шалгахаа орчны хувьсагчаар сольно:
//   DEMO=demo-v2.html npx playwright test
const DEMO = process.env.DEMO ?? 'demo-v1.html';

test(`id локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});

// AI-ийн санал болгосон CSS локатороор v2-ийн Нэвтрэх товчийг шалгана.
test('self-healing локатор — demo-v2.html', async ({ page }) => {
  await page.goto(pageUrl('demo-v2.html'));
  const loginButton = page.locator('form.auth-form button[type="submit"]');
  await expect(loginButton).toHaveCount(1);
  await expect(loginButton).toHaveText('Нэвтрэх');
  await loginButton.click();
});

// Хоёр хувилбарыг DEMO орчны хувьсагчаар сольж шалгана.
test(`семантик локатор — ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  const loginButton = page.getByRole('button', { name: 'Нэвтрэх' });
  await expect(loginButton).toHaveCount(1);
  await loginButton.click();
});
