import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { chromium } from 'playwright';

const FRONTEND_URL = (process.env.E2E_FRONTEND_URL || 'http://127.0.0.1:4173').replace(/\/+$/, '');
const API_URL = (process.env.E2E_API_URL || 'http://127.0.0.1:8000').replace(/\/+$/, '');
const DEFAULT_TEAMWORK_SHOTS = 'C:\\Users\\nguye\\.gemini\\antigravity\\scratch\\teamwork\\08b381a8-1dfc-4b03-8293-bbd1c13b3784\\screenshots';
const SCREENSHOT_DIR = process.env.E2E_SCREENSHOT_DIR || (fs.existsSync(path.dirname(DEFAULT_TEAMWORK_SHOTS)) ? DEFAULT_TEAMWORK_SHOTS : path.join(os.tmpdir(), 'sagedawn-e2e-shots'));

function assert(condition, message) {
  if (!condition) {
    throw new Error(`ASSERTION FAILED: ${message}`);
  }
}

function assertCleanBrand(text, contextLabel) {
  assert(
    !/Sagedown|SciLab/i.test(text),
    `Found legacy brand ("Sagedown" or "SciLab") in visible UI on ${contextLabel}`
  );
}

async function launchBrowser() {
  const attempts = [
    { channel: 'msedge', headless: true },
    { channel: 'chrome', headless: true },
    { headless: true },
  ];
  let lastError;
  for (const opts of attempts) {
    try {
      const browser = await chromium.launch(opts);
      console.log(`[E2E] Launched Chromium (${opts.channel || 'bundled'})`);
      return browser;
    } catch (err) {
      lastError = err;
    }
  }
  throw new Error(`Could not launch Edge/Chrome browser: ${lastError?.message || lastError}`);
}

function attachErrorCollectors(page, label) {
  const errors = [];
  page.on('pageerror', (err) => {
    errors.push(`[${label}] Uncaught pageerror: ${err.message}`);
  });
  page.on('console', (msg) => {
    if (msg.type() === 'error') {
      const text = msg.text();
      if (!text.includes('401')) {
        errors.push(`[${label}] Console error: ${text}`);
      }
    }
  });
  return errors;
}

async function pickThptqgExamWithLab() {
  const listRes = await fetch(`${API_URL}/api/exams?exam_type=thptqg`);
  assert(listRes.ok, `GET /api/exams?exam_type=thptqg failed: ${listRes.status}`);
  const exams = await listRes.json();
  assert(Array.isArray(exams) && exams.length >= 1, 'No THPTQG exams found from API');

  for (const exam of exams) {
    const detRes = await fetch(`${API_URL}/api/exams/${exam.id}`);
    if (!detRes.ok) continue;
    const det = await detRes.json();
    const types = new Set((det.questions || []).map((q) => q.question_type));
    const hasLab = (det.questions || []).some((q) => Boolean(q.lab_sim_type));
    if (
      types.has('multiple_choice') &&
      types.has('true_false') &&
      types.has('short_answer') &&
      hasLab
    ) {
      return det;
    }
  }
  throw new Error('Could not find a THPTQG exam containing all 3 question formats + lab_sim_type');
}

async function checkNoHorizontalOverflow(page, routeLabel) {
  const metrics = await page.evaluate(() => ({
    scrollWidth: document.documentElement.scrollWidth,
    innerWidth: window.innerWidth,
  }));
  assert(
    metrics.scrollWidth <= metrics.innerWidth + 1,
    `Horizontal overflow on ${routeLabel}: scrollWidth=${metrics.scrollWidth} > innerWidth=${metrics.innerWidth}`
  );
}

async function assertMinCardWidths(page, contextLabel, selectors, minWidth = 120) {
  const violations = await page.evaluate(
    ({ sels, minW }) => {
      const bad = [];
      for (const sel of sels) {
        const els = Array.from(document.querySelectorAll(sel));
        for (const el of els) {
          const style = getComputedStyle(el);
          if (style.display === 'none' || style.visibility === 'hidden') continue;
          const rect = el.getBoundingClientRect();
          if (rect.width === 0 || rect.height === 0) continue;
          if (rect.width < minW) {
            bad.push({
              selector: sel,
              width: Math.round(rect.width),
              height: Math.round(rect.height),
              text: (el.innerText || '').trim().slice(0, 60),
            });
          }
        }
      }
      return bad;
    },
    { sels: selectors, minW: minWidth }
  );
  assert(
    violations.length === 0,
    `[${contextLabel}] Narrow-column squeezing (< ${minWidth}px) detected: ${JSON.stringify(violations)}`
  );
}

async function checkHeroAmbientCanvas(page, label) {
  const canvas = page.locator('[data-testid="hero-ambient-canvas"]').first();
  await canvas.waitFor({ state: 'visible', timeout: 8000 });
  const metrics = await canvas.evaluate((el) => {
    const rect = el.getBoundingClientRect();
    return {
      rectWidth: rect.width,
      rectHeight: rect.height,
      clientWidth: el.clientWidth,
      clientHeight: el.clientHeight,
      bufferWidth: el.width,
      bufferHeight: el.height,
      dpr: window.devicePixelRatio || 1,
    };
  });
  assert(
    metrics.rectWidth >= 300 && metrics.rectHeight >= 200,
    `[${label}] HeroAmbientCanvas dimensions too small: ${JSON.stringify(metrics)}`
  );
  const maxAllowedBufferWidth = Math.ceil(metrics.clientWidth * 1.5 + 2);
  assert(
    metrics.bufferWidth > 0 && metrics.bufferWidth <= maxAllowedBufferWidth,
    `[${label}] HeroAmbientCanvas backing buffer width ${metrics.bufferWidth} exceeds 1.5x clientWidth cap (${maxAllowedBufferWidth})`
  );
  console.log(
    `[E2E] HeroAmbientCanvas verified (${label}): css=${Math.round(metrics.rectWidth)}x${Math.round(metrics.rectHeight)}, buffer=${metrics.bufferWidth}x${metrics.bufferHeight}`
  );
}

async function assertBottomCtaAboveMobileNav(page, ctaLocator, label) {
  const nav = page.locator('[data-testid="mobile-bottom-nav"]').first();
  await nav.waitFor({ state: 'visible', timeout: 5000 });
  await ctaLocator.waitFor({ state: 'visible', timeout: 6000 });
  await ctaLocator.scrollIntoViewIfNeeded();
  // Settle any content-visibility: auto (.perf-list-item) height expansion while scrolling to bottom
  for (let i = 0; i < 4; i += 1) {
    const prevHeight = await page.evaluate(() => {
      const h = document.documentElement.scrollHeight;
      window.scrollTo(0, h);
      return h;
    });
    await page.waitForTimeout(120);
    const nextHeight = await page.evaluate(() => document.documentElement.scrollHeight);
    if (nextHeight === prevHeight) break;
  }
  await page.waitForTimeout(150);

  const [ctaBox, navBox] = await Promise.all([ctaLocator.boundingBox(), nav.boundingBox()]);
  assert(ctaBox && navBox, `[${label}] Missing boundingBox for CTA or MobileBottomNav`);
  assert(
    ctaBox.y + ctaBox.height <= navBox.y + 1,
    `[${label}] Bottom CTA is obscured by MobileBottomNav: ctaBottom=${(ctaBox.y + ctaBox.height).toFixed(1)} > navTop=${navBox.y.toFixed(1)}`
  );
}

async function checkSidebarLayout(page, viewportLabel, screenshotPath) {
  const viewport = page.viewportSize();
  const viewportHeight = viewport?.height || (await page.evaluate(() => window.innerHeight));

  const sidebarRoot = page
    .locator('div:has(> button[data-testid="sidebar-promo-card"]):visible')
    .first();
  await sidebarRoot.waitFor({ state: 'visible', timeout: 8000 });

  await sidebarRoot.evaluate(async (el) => {
    const imgs = Array.from(el.querySelectorAll('img'));
    await Promise.all(
      imgs.map((img) =>
        img.complete
          ? Promise.resolve()
          : new Promise((resolve) => {
              img.addEventListener('load', resolve, { once: true });
              img.addEventListener('error', resolve, { once: true });
            })
      )
    );
  });

  const sidebarBox = await sidebarRoot.boundingBox();
  assert(sidebarBox && sidebarBox.width > 0, `[${viewportLabel}] Visible sidebar boundingBox missing`);
  const sidebarWidth = sidebarBox.width;

  const navButtons = sidebarRoot.locator('nav button');
  const navCount = await navButtons.count();
  assert(navCount === 9, `[${viewportLabel}] Expected 9 sidebar <nav> buttons, got ${navCount}`);

  for (let i = 0; i < navCount; i += 1) {
    const btn = navButtons.nth(i);
    assert(await btn.isVisible(), `[${viewportLabel}] Sidebar nav button #${i + 1} is not visible`);
    const box = await btn.boundingBox();
    assert(box, `[${viewportLabel}] Sidebar nav button #${i + 1} has no boundingBox`);
    assert(
      box.y >= 0 && box.y + box.height <= viewportHeight,
      `[${viewportLabel}] Sidebar nav button #${i + 1} out of vertical viewport bounds: y=${box.y}, bottom=${box.y + box.height}, viewportHeight=${viewportHeight}`
    );
    assert(
      box.x >= -1 && box.x + box.width <= sidebarWidth + 1,
      `[${viewportLabel}] Sidebar nav button #${i + 1} out of horizontal sidebar bounds: x=${box.x}, right=${box.x + box.width}, sidebarWidth=${sidebarWidth}`
    );
  }

  const promoCard = sidebarRoot.locator('[data-testid="sidebar-promo-card"]');
  const promoFrame = sidebarRoot.locator('[data-testid="sidebar-promo-frame"]');
  const promoText = sidebarRoot.locator('[data-testid="sidebar-promo-text"]');

  await promoCard.waitFor({ state: 'visible', timeout: 5000 });
  await promoFrame.waitFor({ state: 'visible', timeout: 5000 });
  await promoText.waitFor({ state: 'visible', timeout: 5000 });

  const cardBox = await promoCard.boundingBox();
  const frameBox = await promoFrame.boundingBox();
  const textBox = await promoText.boundingBox();

  assert(cardBox, `[${viewportLabel}] sidebar-promo-card boundingBox missing`);
  assert(frameBox, `[${viewportLabel}] sidebar-promo-frame boundingBox missing`);
  assert(textBox, `[${viewportLabel}] sidebar-promo-text boundingBox missing`);

  assert(
    cardBox.height >= 220,
    `[${viewportLabel}] sidebar-promo-card height ${cardBox.height} < 220`
  );
  assert(
    cardBox.y >= -1 && cardBox.y + cardBox.height <= viewportHeight + 1,
    `[${viewportLabel}] sidebar-promo-card cropped vertically: y=${cardBox.y}, bottom=${cardBox.y + cardBox.height}, viewportHeight=${viewportHeight}`
  );
  assert(
    cardBox.x >= -1 && cardBox.x + cardBox.width <= sidebarWidth + 1,
    `[${viewportLabel}] sidebar-promo-card cropped horizontally: x=${cardBox.x}, right=${cardBox.x + cardBox.width}, sidebarWidth=${sidebarWidth}`
  );

  assert(
    frameBox.x >= cardBox.x - 1 &&
      frameBox.x + frameBox.width <= cardBox.x + cardBox.width + 1 &&
      frameBox.y >= cardBox.y - 1 &&
      frameBox.y + frameBox.height <= cardBox.y + cardBox.height + 1,
    `[${viewportLabel}] sidebar-promo-frame not strictly inside sidebar-promo-card: frame=${JSON.stringify(frameBox)}, card=${JSON.stringify(cardBox)}`
  );
  assert(
    frameBox.y >= -1 && frameBox.y + frameBox.height <= viewportHeight + 1,
    `[${viewportLabel}] sidebar-promo-frame cropped vertically: y=${frameBox.y}, bottom=${frameBox.y + frameBox.height}, viewportHeight=${viewportHeight}`
  );
  assert(
    frameBox.x >= -1 && frameBox.x + frameBox.width <= sidebarWidth + 1,
    `[${viewportLabel}] sidebar-promo-frame cropped horizontally: x=${frameBox.x}, right=${frameBox.x + frameBox.width}, sidebarWidth=${sidebarWidth}`
  );

  const minTextY = frameBox.y + frameBox.height * 0.34;
  const maxTextBottom = frameBox.y + frameBox.height * 0.66;
  assert(
    textBox.y >= minTextY && textBox.y + textBox.height <= maxTextBottom,
    `[${viewportLabel}] sidebar-promo-text outside proportional glass-box bounds: text=[${textBox.y.toFixed(1)}, ${(textBox.y + textBox.height).toFixed(1)}], expected=[${minTextY.toFixed(1)}, ${maxTextBottom.toFixed(1)}]`
  );
  assert(
    textBox.x >= frameBox.x - 1 && textBox.x + textBox.width <= frameBox.x + frameBox.width + 1,
    `[${viewportLabel}] sidebar-promo-text outside frame horizontally: text=${JSON.stringify(textBox)}, frame=${JSON.stringify(frameBox)}`
  );

  if (screenshotPath) {
    fs.mkdirSync(path.dirname(screenshotPath), { recursive: true });
    await page.screenshot({ path: screenshotPath, fullPage: false });
    console.log(`[E2E] Saved sidebar screenshot (${viewportLabel}): ${screenshotPath}`);
  }

  console.log(
    `[E2E] Sidebar layout verified (${viewportLabel}): 9 nav items, card=${cardBox.width.toFixed(0)}x${cardBox.height.toFixed(0)}, frame=${frameBox.width.toFixed(0)}x${frameBox.height.toFixed(0)}`
  );
}

async function runLaptopSidebarChecks(browser) {
  console.log('\n[E2E] === Laptop Sidebar Checks (1366x768 & 1366x680) ===');
  const context = await browser.newContext({ viewport: { width: 1366, height: 768 } });
  const page = await context.newPage();
  const errors = attachErrorCollectors(page, 'laptop-sidebar');

  try {
    await page.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    await checkSidebarLayout(
      page,
      'desktop-1366x768',
      path.join(SCREENSHOT_DIR, 'sidebar-1366x768.png')
    );

    await page.setViewportSize({ width: 1366, height: 680 });
    await page.waitForTimeout(150);
    await checkSidebarLayout(
      page,
      'desktop-1366x680',
      path.join(SCREENSHOT_DIR, 'sidebar-1366x680.png')
    );

    assert(errors.length === 0, `Laptop sidebar errors encountered:\n${errors.join('\n')}`);
  } catch (err) {
    if (errors.length > 0) {
      console.error('[E2E] Laptop sidebar collected errors:\n' + errors.join('\n'));
    }
    const bodySnap = await page.locator('body').innerText().catch(() => '');
    console.error('[E2E] Laptop sidebar body snippet at failure:', bodySnap.slice(0, 400));
    throw err;
  } finally {
    await context.close();
  }
}

async function runDesktopChecks(browser) {
  console.log('\n[E2E] === Desktop (1440x900) Verification ===');
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await context.newPage();
  const errors = attachErrorCollectors(page, 'desktop');

  try {
    // 1. Load Home & verify brand normalization + no ExamEmptyView placeholder + M3 real progress/streak
    await page.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    const homeText = await page.locator('body').innerText();
    assertCleanBrand(homeText, 'Desktop Home');
    assert(!homeText.includes('0 đề thi thử'), 'Found legacy placeholder "0 đề thi thử"');
    assert(!homeText.includes('Chưa có đề luyện tập'), 'Found legacy placeholder "Chưa có đề luyện tập"');
    assert(!homeText.includes('245 Bài tập vận dụng'), 'Found hardcoded placeholder "245 Bài tập vận dụng"');
    assert(!homeText.includes('260 Trắc nghiệm'), 'Found hardcoded placeholder "260 Trắc nghiệm"');
    assert(/Hoàn thành\s+\d+\/\d+\s+bài/i.test(homeText), 'Home missing real "Hoàn thành X/Y bài" metric');
    assert(/Chuỗi học:\s*\d+\s*ngày/i.test(homeText), 'Home missing real "Chuỗi học: N ngày" metric');
    await page.locator('[data-testid="flagship-pilot-card"]').first().waitFor({ state: 'visible', timeout: 5000 });
    await page.getByRole('button', { name: /Xem chi tiết/i }).first().waitFor({ state: 'visible', timeout: 5000 });
    await checkHeroAmbientCanvas(page, 'desktop-1440x900');

    const bottomNavCountDesktop = await page.locator('[data-testid="mobile-bottom-nav"]').count();
    if (bottomNavCountDesktop > 0) {
      const bottomNavVisibleDesktop = await page.locator('[data-testid="mobile-bottom-nav"]').first().isVisible();
      assert(!bottomNavVisibleDesktop, 'MobileBottomNav must be hidden on desktop (1440x900)');
    }
    await checkNoHorizontalOverflow(page, 'Desktop Home');

    await checkSidebarLayout(
      page,
      'desktop-1440x900',
      path.join(SCREENSHOT_DIR, 'sidebar-1440x900.png')
    );

    // 2. Dev Login & Profile Update + Reload Persistence
    const profileTrigger = page.locator('[data-testid="auth-profile-trigger"]').first();
    await profileTrigger.waitFor({ state: 'visible', timeout: 5000 });
    await profileTrigger.click();

    const devLoginBtn = page
      .getByRole('button', { name: /đăng nhập dev|đăng nhập thử|dev login|đăng nhập nhanh/i })
      .first();
    await devLoginBtn.waitFor({ state: 'visible', timeout: 8000 });

    const [loginResp] = await Promise.all([
      page.waitForResponse((r) => r.url().includes('/api/auth/dev-login') && r.request().method() === 'POST'),
      devLoginBtn.click(),
    ]);
    assert(loginResp.status() === 200, `Dev login expected 200, got ${loginResp.status()}`);
    console.log('[E2E] Desktop Dev Login succeeded');

    const schoolInputSelector = 'input[placeholder*="Chu Văn An" i], input[placeholder*="Trường" i], input[name="school"]';
    const schoolInput = page.locator(schoolInputSelector).first();
    const appearedInOpenModal = await schoolInput
      .waitFor({ state: 'visible', timeout: 4000 })
      .then(() => true)
      .catch(() => false);
    if (!appearedInOpenModal) {
      await page.locator('[data-testid="auth-profile-trigger"]').first().click();
      await schoolInput.waitFor({ state: 'visible', timeout: 5000 });
    }

    // M3: Verify AuthProfileModal 3 tabs ("Hồ sơ & Cài đặt" default active, "Hoạt động & Điểm số", "Lab & Học liệu đã lưu")
    const activityTabBtn = page.getByRole('button', { name: /Hoạt động & Điểm số/i }).first();
    const savedTabBtn = page.getByRole('button', { name: /Lab & Học liệu đã lưu/i }).first();
    const profileTabBtn = page.getByRole('button', { name: /Hồ sơ & Cài đặt/i }).first();
    await activityTabBtn.waitFor({ state: 'visible', timeout: 4000 });
    await savedTabBtn.waitFor({ state: 'visible', timeout: 4000 });
    await activityTabBtn.click();
    await page.getByText(/Chuỗi học|Điểm TB|Hoạt động/i).first().waitFor({ state: 'visible', timeout: 4000 });
    await savedTabBtn.click();
    await page.getByText(/Lab|Đánh dấu|Học liệu|Chưa có/i).first().waitFor({ state: 'visible', timeout: 4000 });
    await profileTabBtn.click();
    await schoolInput.waitFor({ state: 'visible', timeout: 4000 });
    console.log('[E2E] AuthProfileModal 3 tabs verified');

    await schoolInput.fill('THPT Chuyên Sagedawn E2E');
    const saveBtn = page.getByRole('button', { name: /lưu thay đổi hồ sơ/i }).first();
    const [patchResp] = await Promise.all([
      page.waitForResponse((r) => r.url().includes('/api/auth/me') && r.request().method() === 'PATCH'),
      saveBtn.click(),
    ]);
    assert(patchResp.status() === 200, `PATCH /api/auth/me expected 200, got ${patchResp.status()}`);
    console.log('[E2E] Profile update saved');

    await page.reload({ waitUntil: 'networkidle' });
    await page.locator('[data-testid="auth-profile-trigger"]').first().click();
    const persistedSchoolInput = page.locator(schoolInputSelector).first();
    await persistedSchoolInput.waitFor({ state: 'visible', timeout: 5000 });
    const persistedVal = await persistedSchoolInput.inputValue();
    assert(
      persistedVal === 'THPT Chuyên Sagedawn E2E',
      `Expected persisted school after reload, got "${persistedVal}"`
    );
    const closeModalBtn = page.getByRole('button', { name: /đóng cửa sổ tài khoản/i }).first();
    if (await closeModalBtn.isVisible({ timeout: 2000 }).catch(() => false)) {
      await closeModalBtn.click();
    }
    console.log('[E2E] Auth & profile persisted across reload');

    // 3. Exam Hub Filtering (/de-thi deep link)
    await page.goto(`${FRONTEND_URL}/de-thi`, { waitUntil: 'networkidle' });
    const hubText = await page.locator('body').innerText();
    assertCleanBrand(hubText, 'Desktop Exam Hub');
    assert(!hubText.includes('0 đề thi thử'), 'Exam Hub still shows placeholder');
    assert(!hubText.includes('Chưa có đề luyện tập'), 'Exam Hub still shows placeholder');

    for (const subjLabel of [/Toán học/i, /Vật lí/i, /Hóa học/i]) {
      const filterBtn = page.getByRole('button', { name: subjLabel }).first();
      if (await filterBtn.isVisible({ timeout: 2000 }).catch(() => false)) {
        await filterBtn.click();
        await page.waitForTimeout(200);
      }
    }
    const allFilter = page.getByRole('button', { name: /Tất cả môn/i }).first();
    if (await allFilter.isVisible({ timeout: 2000 }).catch(() => false)) {
      await allFilter.click();
      await page.waitForTimeout(200);
    }

    // 4. Start a THPTQG exam in timed_mock (/de-thi/:slug) + OMR 4-cell check + Submit + Lab roundtrip
    const targetExam = await pickThptqgExamWithLab();
    console.log(`[E2E] Testing timed_mock exam: ${targetExam.title} (${targetExam.slug})`);
    await page.goto(`${FRONTEND_URL}/de-thi/${targetExam.slug}`, { waitUntil: 'networkidle' });

    const startBtn = page
      .getByRole('button', { name: /bắt đầu|làm bài|tiếp tục|thi thử/i })
      .first();
    if (await startBtn.isVisible({ timeout: 2500 }).catch(() => false)) {
      await startBtn.click();
    }

    const timerLocator = page
      .locator('[data-testid="exam-countdown"]')
      .or(page.getByText(/\b\d{1,3}:\d{2}\b/))
      .first();
    await timerLocator.waitFor({ state: 'visible', timeout: 10000 });
    const t1 = await timerLocator.innerText();
    await page.waitForTimeout(1600);
    const t2 = await timerLocator.innerText();
    assert(t1 !== t2, `Countdown timer did not tick (${t1} -> ${t2})`);
    console.log(`[E2E] Countdown timer ticked: ${t1} -> ${t2}`);

    const flagBtn = page
      .locator('button[aria-label*="đánh dấu" i], button[aria-label*="flag" i], button')
      .filter({ hasText: /đánh dấu|xem lại/i })
      .first();
    await flagBtn.waitFor({ state: 'visible', timeout: 4000 });
    await flagBtn.click();

    const patchPromise = page.waitForResponse(
      (r) => r.url().includes('/api/exam-attempts/') && r.request().method() === 'PATCH',
      { timeout: 12000 }
    );

    const mcOpt = page
      .locator('[data-question-type="multiple_choice"] button')
      .filter({ hasNotText: /xem lại|đã đánh dấu/i })
      .first();
    await mcOpt.waitFor({ state: 'visible', timeout: 4000 });
    await mcOpt.click();

    const dungButtons = page.locator('[data-question-type="true_false"]').getByRole('button', { name: /^Đúng$/i });
    const dungCount = await dungButtons.count();
    assert(dungCount >= 4, `Expected >= 4 Đúng buttons in true_false section, got ${dungCount}`);
    await dungButtons.first().click();
    await dungButtons.nth(1).click();

    // OMR 4-cell warning probe: entering 5 digits clamps to 4 & shows inline alert
    const shortInput = page.locator('[data-question-type="short_answer"] input[type="text"]').first();
    await shortInput.waitFor({ state: 'visible', timeout: 4000 });
    await shortInput.fill('12345');
    const omrWarn = page
      .locator('[data-question-type="short_answer"] [role="alert"]')
      .filter({ hasText: /tối đa 4 ký tự/i })
      .first();
    await omrWarn.waitFor({ state: 'visible', timeout: 3000 });
    const clampedVal = await shortInput.inputValue();
    assert(clampedVal === '1234', `Expected OMR 4-cell clamp to '1234', got '${clampedVal}'`);
    await shortInput.fill('12,5');
    console.log('[E2E] OMR 4-cell clamp & warning verified');

    const autosaveResp = await patchPromise;
    assert(autosaveResp.status() === 200, `Autosave PATCH expected 200, got ${autosaveResp.status()}`);
    console.log('[E2E] Autosave PATCH /api/exam-attempts verified (200 OK)');

    const submitBtn = page.getByRole('button', { name: /^Nộp bài$/i }).first();
    await submitBtn.waitFor({ state: 'visible', timeout: 5000 });
    const submitReqPromise = page.waitForResponse(
      (r) => r.url().includes('/submit') && r.request().method() === 'POST',
      { timeout: 12000 }
    );
    await submitBtn.click();

    const confirmBtn = page.getByRole('button', { name: /xác nhận nộp bài/i }).first();
    await confirmBtn.waitFor({ state: 'visible', timeout: 3000 });
    await confirmBtn.click();

    const submitResp = await submitReqPromise;
    assert(submitResp.status() === 200, `Submit expected 200, got ${submitResp.status()}`);
    console.log('[E2E] Exam submitted (200 OK)');

    await page.locator('.katex').first().waitFor({ state: 'visible', timeout: 10000 });
    const katexCount = await page.locator('.katex').count();
    assert(katexCount > 0, 'Expected KaTeX formulas (.katex) rendered in exam result');

    const openLabBtn = page.getByRole('button', { name: /Mở Lab kiểm chứng/i }).first();
    await openLabBtn.waitFor({ state: 'visible', timeout: 8000 });
    await openLabBtn.click();

    const returnBar = page.getByRole('button', { name: /Quay lại kết quả đề thi/i }).first();
    await returnBar.waitFor({ state: 'visible', timeout: 10000 });
    const labCanvas = page.locator('canvas').first();
    await labCanvas.waitFor({ state: 'visible', timeout: 10000 });
    const canvasBox = await labCanvas.boundingBox();
    assert(
      canvasBox && canvasBox.width > 100 && canvasBox.height > 100,
      `Expected visible Lab canvas >100x100, got ${JSON.stringify(canvasBox)}`
    );
    await returnBar.click();
    await page.getByRole('button', { name: /Mở Lab kiểm chứng/i }).first().waitFor({
      state: 'visible',
      timeout: 8000,
    });
    assert((await page.locator('[data-testid="exam-countdown"]').count()) === 0, 'Expected ExamResultView after Lab return');
    console.log('[E2E] Timed mock -> Lab -> ExamResultView roundtrip verified');

    // 4b. M3: Return to Home and verify AchievementsModal real DB stats (streak, grade progress, 8 badges)
    await page.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    const homeAfterExamText = await page.locator('body').innerText();
    assert(/Chuỗi học:\s*[1-9]\d*\s*ngày/i.test(homeAfterExamText), 'Expected Home streak >= 1 ngày after exam submit');
    const viewDetailsBtn = page.getByRole('button', { name: /Xem chi tiết/i }).first();
    await viewDetailsBtn.waitFor({ state: 'visible', timeout: 5000 });
    const [dashResp] = await Promise.all([
      page.waitForResponse((r) => r.url().includes('/api/users/me/dashboard') && r.request().method() === 'GET'),
      viewDetailsBtn.click(),
    ]);
    assert(dashResp.status() === 200, `GET /api/users/me/dashboard expected 200, got ${dashResp.status()}`);
    await page.getByText(/Thử lửa THPTQG/i).first().waitFor({ state: 'visible', timeout: 5000 });
    await page.getByText(/Lớp 10/i).first().waitFor({ state: 'visible', timeout: 5000 });
    await page.getByText(/Lớp 11/i).first().waitFor({ state: 'visible', timeout: 5000 });
    await page.getByText(/Lớp 12/i).first().waitFor({ state: 'visible', timeout: 5000 });
    const closeAchBtn = page.locator('button[aria-label*="Đóng" i]').first();
    if (await closeAchBtn.isVisible({ timeout: 2000 }).catch(() => false)) {
      await closeAchBtn.click();
    } else {
      await page.keyboard.press('Escape');
    }
    console.log('[E2E] AchievementsModal real DB stats, streaks, grades & badges verified');

    // 5. Instant Practice mode (?mode=instant_practice) check-question + immediate explanation
    await page.goto(`${FRONTEND_URL}/de-thi/${targetExam.slug}?mode=instant_practice`, {
      waitUntil: 'networkidle',
    });
    await page.locator('[data-testid="exam-elapsed-timer"]').first().waitFor({ state: 'visible', timeout: 10000 });
    assert((await page.locator('[data-testid="exam-countdown"]').count()) === 0, 'Instant practice must not show countdown');

    const firstLabQ = targetExam.questions.find((q) => Boolean(q.lab_sim_type)) || targetExam.questions[0];
    const qCard = page.locator(`[data-question-id="${firstLabQ.id}"]`).first();
    await qCard.waitFor({ state: 'visible', timeout: 5000 });
    if (firstLabQ.question_type === 'multiple_choice') {
      await qCard.locator('button').filter({ hasNotText: /xem lại|kiểm tra ngay/i }).first().click();
    } else if (firstLabQ.question_type === 'true_false') {
      await qCard.getByRole('button', { name: /^Đúng$/i }).first().click();
    } else {
      await qCard.locator('input[type="text"]').first().fill('10');
    }

    const checkBtn = qCard.getByRole('button', { name: /Kiểm tra ngay/i }).first();
    const [checkResp] = await Promise.all([
      page.waitForResponse((r) => r.url().includes('/check-question') && r.request().method() === 'POST'),
      checkBtn.click(),
    ]);
    assert(checkResp.status() === 200, `check-question expected 200, got ${checkResp.status()}`);
    await qCard.getByText(/Giải thích chi tiết/i).first().waitFor({ state: 'visible', timeout: 5000 });
    if (firstLabQ.lab_sim_type) {
      await qCard.getByRole('button', { name: /Mở Lab kiểm chứng/i }).first().waitFor({ state: 'visible', timeout: 4000 });
    }
    console.log('[E2E] Instant Practice check-question + immediate explanation verified');

    // 6. Lesson 3-Format Quiz Verification (/bai-hoc/phys-10-kntt-1)
    await page.goto(`${FRONTEND_URL}/bai-hoc/phys-10-kntt-1`, { waitUntil: 'networkidle' });
    const practiceTabBtn = page.locator('main').getByRole('button', { name: /^Bài tập\s*\(/i }).first();
    await practiceTabBtn.waitFor({ state: 'visible', timeout: 6000 });
    await practiceTabBtn.click();
    const quizSubTab = page.locator('main').getByRole('button', { name: /^Trắc nghiệm\s*\(/i }).first();
    await quizSubTab.waitFor({ state: 'visible', timeout: 6000 });
    await quizSubTab.click();
    await page.locator('[data-question-type="multiple_choice"]').first().waitFor({ state: 'visible', timeout: 5000 });
    await page.locator('[data-question-type="true_false"]').first().waitFor({ state: 'visible', timeout: 5000 });
    await page.locator('[data-question-type="short_answer"]').first().waitFor({ state: 'visible', timeout: 5000 });
    const lessonCheckBtn = page.getByRole('button', { name: /Kiểm tra câu này/i }).first();
    await lessonCheckBtn.click();
    console.log('[E2E] Lesson 3-format quiz (MC + TF + SA + instant check) verified');

    // 7. Community Marketplace (/cong-dong) filter, detail modal, save toggle
    await page.goto(`${FRONTEND_URL}/cong-dong`, { waitUntil: 'networkidle' });
    const commText = await page.locator('body').innerText();
    assertCleanBrand(commText, 'Desktop Community Marketplace');
    await checkNoHorizontalOverflow(page, 'Desktop /cong-dong');

    const examKindFilter = page.getByRole('button', { name: /^Đề thi$/i }).first();
    await examKindFilter.waitFor({ state: 'visible', timeout: 6000 });
    await examKindFilter.click();
    await page.waitForTimeout(300);

    const viewDetailBtn = page.getByRole('button', { name: /Xem chi tiết/i }).first();
    await viewDetailBtn.waitFor({ state: 'visible', timeout: 8000 });
    await viewDetailBtn.click();
    await page.locator('.katex').first().waitFor({ state: 'visible', timeout: 6000 });

    const saveModalBtn = page.getByRole('button', { name: /^(Lưu|Đã lưu)\s*\(/i }).first();
    const [saveCommResp] = await Promise.all([
      page.waitForResponse((r) => r.url().includes('/api/community/resources/') && r.url().includes('/save')),
      saveModalBtn.click(),
    ]);
    assert(saveCommResp.status() === 200, `Community save expected 200, got ${saveCommResp.status()}`);
    // Toggle back to restore initial state
    await saveModalBtn.click();
    await page.getByRole('button', { name: /Đóng chi tiết học liệu/i }).first().click();
    console.log('[E2E] Community Marketplace filter, detail KaTeX & save toggle verified');

    // 7b. Community lab_preset simulation resolution -> /lab/wave_interference (Young mode)
    const labKindFilter = page.getByRole('button', { name: /^Kịch bản Lab$/i }).first();
    await labKindFilter.waitFor({ state: 'visible', timeout: 6000 });
    await Promise.all([
      page.waitForResponse((r) => r.url().includes('/api/community/resources') && r.url().includes('kind=lab_preset')),
      labKindFilter.click(),
    ]);

    const youngCardHeading = page.getByText(/Đo bước sóng ánh sáng đỏ qua khe Young/i).first();
    await youngCardHeading.waitFor({ state: 'visible', timeout: 8000 });
    const youngCard = youngCardHeading.locator('xpath=ancestor::div[contains(@class,"rounded-2xl")][1]');
    const [labDetailResp] = await Promise.all([
      page.waitForResponse((r) => r.url().includes('/api/community/resources/') && r.request().method() === 'GET'),
      youngCard.getByRole('button', { name: /Xem chi tiết/i }).first().click(),
    ]);
    assert(labDetailResp.status() === 200, `lab_preset detail expected 200, got ${labDetailResp.status()}`);
    const labDetailJson = await labDetailResp.json();
    assert(
      labDetailJson.linked_simulation_sim_type === 'wave_interference',
      `Expected lab_preset linked_simulation_sim_type='wave_interference', got '${labDetailJson.linked_simulation_sim_type}'`
    );
    assert(
      labDetailJson.linked_simulation_params?.mode === 'young',
      `Expected lab_preset linked_simulation_params.mode='young', got '${labDetailJson.linked_simulation_params?.mode}'`
    );

    const openLabPresetBtn = page.getByRole('button', { name: /Mở Xưởng Lab 2D\/3D/i }).first();
    await openLabPresetBtn.waitFor({ state: 'visible', timeout: 5000 });
    await openLabPresetBtn.click();

    await page.waitForURL((url) => url.pathname.includes('/lab/wave_interference'), { timeout: 10000 });
    const youngModeBtn = page.getByRole('button', { name: /^Giao thoa Y-âng$/i }).first();
    await youngModeBtn.waitFor({ state: 'visible', timeout: 8000 });
    const youngBtnClass = (await youngModeBtn.getAttribute('class')) || '';
    assert(
      youngBtnClass.includes('bg-orange-500'),
      `Expected 'Giao thoa Y-âng' mode button to be active (bg-orange-500), got class='${youngBtnClass}'`
    );
    await page.getByText(/i = λD \/ a/i).first().waitFor({ state: 'visible', timeout: 6000 });
    const youngCanvasBox = await page.locator('canvas').first().boundingBox();
    assert(
      youngCanvasBox && youngCanvasBox.width > 100 && youngCanvasBox.height > 100,
      `Expected visible Young interference Lab canvas >100x100, got ${JSON.stringify(youngCanvasBox)}`
    );
    console.log('[E2E] Community lab_preset -> /lab/wave_interference (Young interference preset) verified');

    // 8. Split-Screen Exam Builder (/cong-dong/tao-de)
    await page.goto(`${FRONTEND_URL}/cong-dong/tao-de`, { waitUntil: 'networkidle' });
    const builderText = await page.locator('body').innerText();
    assertCleanBrand(builderText, 'Desktop Split-Screen Builder');
    await checkNoHorizontalOverflow(page, 'Desktop /cong-dong/tao-de');

    await page.getByRole('button', { name: /Dán văn bản đề thi/i }).first().click();
    const rawArea = page.locator('textarea[placeholder*="PHẦN I"]').first();
    await rawArea.fill('PHẦN I\nCâu 1. Giá trị $\\sin(\\pi/2)$ bằng:\nA. 0\nB. 1\nC. -1\nD. 2\nĐáp án: B');
    const [extractResp] = await Promise.all([
      page.waitForResponse((r) => r.url().includes('/api/ai/extract-exam') && r.request().method() === 'POST'),
      page.locator('[data-testid="ai-extract-btn"]').first().click(),
    ]);
    assert(extractResp.status() === 200, `Extract exam expected 200, got ${extractResp.status()}`);
    console.log('[E2E] Split-Screen Builder AI/Local Parser extraction verified');

    // 9. PWA Manifest & Service Worker Check
    const pwaCheck = await page.evaluate(async () => {
      let manifest = null;
      let manifestStatus = 0;
      for (const path of ['/manifest.json', '/manifest.webmanifest']) {
        const res = await fetch(path);
        manifestStatus = res.status;
        if (res.ok) {
          manifest = await res.json();
          break;
        }
      }
      const swRes = await fetch('/sw.js');
      const swSupported = 'serviceWorker' in navigator;
      let swRegistered = false;
      if (swSupported) {
        const reg = await navigator.serviceWorker.getRegistration();
        swRegistered = Boolean(reg);
      }
      return { manifestStatus, manifest, swStatus: swRes.status, swRegistered };
    });

    assert(pwaCheck.manifestStatus === 200 && pwaCheck.manifest, 'manifest.json did not return 200 OK');
    assert(pwaCheck.manifest.display === 'standalone', `Expected standalone display, got ${pwaCheck.manifest.display}`);
    const iconSizes = (pwaCheck.manifest.icons || []).map((i) => i.sizes);
    assert(iconSizes.some((s) => String(s).includes('192x192')), 'Missing 192x192 PWA icon in manifest');
    assert(iconSizes.some((s) => String(s).includes('512x512')), 'Missing 512x512 PWA icon in manifest');
    assert(pwaCheck.swStatus === 200, `Expected /sw.js 200 OK, got ${pwaCheck.swStatus}`);
    console.log(`[E2E] PWA verified (manifest 200, sw.js 200, registered=${pwaCheck.swRegistered})`);

    assert(errors.length === 0, `Desktop errors encountered:\n${errors.join('\n')}`);
  } catch (err) {
    if (errors.length > 0) {
      console.error('[E2E] Desktop collected errors before failure:\n' + errors.join('\n'));
    }
    const bodySnap = await page.locator('body').innerText().catch(() => '');
    console.error('[E2E] Desktop body snippet at failure:', bodySnap.slice(0, 500));
    throw err;
  } finally {
    await context.close();
  }
}

async function assertNoNarrowCardsOnMobile(page, contextLabel, minCardWidth = 120, minPrimaryWidth = 240) {
  const violations = await page.evaluate(
    ({ minW, minPrimaryW }) => {
      const bad = [];
      const primarySelectors = [
        '[data-testid="flagship-pilot-card"]',
        'main .course-card-3d',
        'main .glass-card-3d',
        'main [data-question-type]',
        'main [data-question-id]',
      ];

      for (const sel of primarySelectors) {
        for (const el of document.querySelectorAll(sel)) {
          const style = getComputedStyle(el);
          if (style.display === 'none' || style.visibility === 'hidden' || style.pointerEvents === 'none') continue;
          const rect = el.getBoundingClientRect();
          if (rect.width === 0 || rect.height === 0) continue;
          if (rect.width < minPrimaryW) {
            bad.push({
              kind: 'primary',
              selector: sel,
              width: Math.round(rect.width),
              height: Math.round(rect.height),
              text: (el.innerText || '').trim().slice(0, 60),
            });
          }
        }
      }

      const cardEls = Array.from(document.querySelectorAll('main .rounded-2xl, main .rounded-xl, main article'));
      for (const el of cardEls) {
        const style = getComputedStyle(el);
        if (style.display === 'none' || style.visibility === 'hidden' || style.pointerEvents === 'none') continue;
        const rect = el.getBoundingClientRect();
        if (rect.width === 0 || rect.height < 72) continue;
        if (rect.width < minW) {
          bad.push({
            kind: 'card',
            tag: el.tagName.toLowerCase(),
            width: Math.round(rect.width),
            height: Math.round(rect.height),
            text: (el.innerText || '').trim().slice(0, 60),
          });
        }
      }
      return bad;
    },
    { minW: minCardWidth, minPrimaryW: minPrimaryWidth }
  );
  assert(
    violations.length === 0,
    `[${contextLabel}] Narrow-column squeezing detected: ${JSON.stringify(violations)}`
  );
}

async function runReducedMotionHeroCheck(browser) {
  console.log('\n[E2E] === HeroAmbientCanvas Reduced-Motion Check (375x812) ===');
  const context = await browser.newContext({
    viewport: { width: 375, height: 812 },
    hasTouch: true,
    isMobile: true,
    reducedMotion: 'reduce',
  });
  const page = await context.newPage();
  const errors = attachErrorCollectors(page, 'reduced-motion');

  try {
    await page.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    await checkHeroAmbientCanvas(page, 'reduced-motion-375x812');

    const canvas = page.locator('[data-testid="hero-ambient-canvas"]').first();
    const snap1 = await canvas.evaluate((el) => {
      const ctx = el.getContext('2d');
      let hasInk = false;
      if (ctx && el.width > 0 && el.height > 0) {
        const data = ctx.getImageData(0, 0, el.width, el.height).data;
        for (let i = 3; i < data.length; i += 16) {
          if (data[i] > 0) {
            hasInk = true;
            break;
          }
        }
      }
      return {
        hasInk,
        dataAttr: el.getAttribute('data-reduced-motion'),
        dataUrl: el.toDataURL(),
      };
    });
    assert(snap1.hasInk, 'Reduced-motion HeroAmbientCanvas rendered blank buffer');

    await page.waitForTimeout(350);
    const snap2Url = await canvas.evaluate((el) => el.toDataURL());
    assert(
      snap1.dataUrl === snap2Url,
      `HeroAmbientCanvas continued animating under prefers-reduced-motion: reduce (attr=${snap1.dataAttr})`
    );
    assert(errors.length === 0, `Reduced-motion errors:\n${errors.join('\n')}`);
    console.log('[E2E] HeroAmbientCanvas static reduced-motion frame verified (no RAF churn)');
  } finally {
    await context.close();
  }
}

async function runMobileViewportSuite(browser, { width, height, label, captureIphoneShots }) {
  console.log(`\n[E2E] === Mobile (${label}: ${width}x${height}, hasTouch) Verification ===`);
  const context = await browser.newContext({
    viewport: { width, height },
    hasTouch: true,
    isMobile: true,
  });
  const page = await context.newPage();
  const errors = attachErrorCollectors(page, label);

  try {
    // 1. Home: 3-block decluttered WelcomeView, HeroAmbientCanvas, card widths, Spotlight search, BottomNav CTA clearance
    await page.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    const homeText = await page.locator('body').innerText();
    assertCleanBrand(homeText, `${label} Home`);
    assert(!homeText.includes('0 đề thi thử'), `[${label}] Found legacy placeholder "0 đề thi thử"`);
    assert(!homeText.includes('Chưa có đề luyện tập'), `[${label}] Found legacy placeholder "Chưa có đề luyện tập"`);
    assert(/Hoàn thành\s+\d+\/\d+\s+bài/i.test(homeText), `[${label}] Home missing "Hoàn thành X/Y bài"`);
    assert(/Chuỗi học:\s*\d+\s*ngày/i.test(homeText), `[${label}] Home missing "Chuỗi học: N ngày"`);

    await page.locator('[data-testid="flagship-pilot-card"]').first().waitFor({ state: 'visible', timeout: 6000 });
    const featuredLabCount = await page.locator('main .course-card-3d').count();
    assert(featuredLabCount >= 3, `[${label}] Expected >= 3 featured lab cards on Home, got ${featuredLabCount}`);

    await checkHeroAmbientCanvas(page, label);
    await checkNoHorizontalOverflow(page, `${label} Home`);
    await assertNoNarrowCardsOnMobile(page, `${label} Home`, 120, 240);

    if (captureIphoneShots) {
      const shotHome = path.join(SCREENSHOT_DIR, 'iphone-375-home.png');
      fs.mkdirSync(path.dirname(shotHome), { recursive: true });
      await page.screenshot({ path: shotHome, fullPage: false });
      console.log(`[E2E] Saved iPhone Home screenshot: ${shotHome}`);
    }

    // Spotlight Search dropdown check on mobile
    const searchInput = page.locator('header input[role="combobox"]').first();
    await searchInput.waitFor({ state: 'visible', timeout: 5000 });
    await searchInput.click();
    const spotlightBox = page.locator('[role="listbox"]').first();
    await spotlightBox.waitFor({ state: 'visible', timeout: 4000 });
    const sbRect = await spotlightBox.boundingBox();
    assert(sbRect && sbRect.width >= 280, `[${label}] Spotlight dropdown too narrow on mobile: ${JSON.stringify(sbRect)}`);
    await checkNoHorizontalOverflow(page, `${label} Spotlight open`);
    await page.keyboard.press('Escape');
    await page.locator('main').click({ position: { x: 10, y: 10 } }).catch(() => {});

    // Topbar notification popover bounds check (no left-edge clip on 375x812)
    const notifBtn = page.locator('button[aria-label="Thông báo cập nhật"]').first();
    await notifBtn.waitFor({ state: 'visible', timeout: 5000 });
    await notifBtn.click();
    const notifTitle = page.getByText(/Cập nhật mới trên Sagedawn/i).first();
    await notifTitle.waitFor({ state: 'visible', timeout: 4000 });
    const notifPopover = notifTitle.locator('xpath=ancestor::div[contains(@class,"z-50")][1]');
    const notifBox = await notifPopover.boundingBox();
    assert(
      notifBox && notifBox.x >= 8 && notifBox.x + notifBox.width <= width - 8,
      `[${label}] Notification popover clipped/out-of-bounds: ${JSON.stringify(notifBox)} (viewportWidth=${width})`
    );
    await notifBtn.click();

    // Bottom CTA clearance on WelcomeView
    await assertBottomCtaAboveMobileNav(
      page,
      page.getByRole('button', { name: /Xem chi tiết/i }).first(),
      `${label} Home Xem chi tiết`
    );

    // Mobile drawer sidebar check
    const navToggleBtn = page.locator('button[aria-label="Mở thanh điều hướng"]').first();
    await navToggleBtn.waitFor({ state: 'visible', timeout: 5000 });
    await navToggleBtn.click();
    await checkSidebarLayout(
      page,
      label,
      width === 390 ? path.join(SCREENSHOT_DIR, 'sidebar-mobile-390x844.png') : null
    );
    const drawerBackdrop = page.locator('.fixed.inset-0.z-50 > div.flex-1').first();
    if (await drawerBackdrop.isVisible({ timeout: 2000 }).catch(() => false)) {
      await drawerBackdrop.click();
    }

    // 2. MobileBottomNav 5-tab navigation + overflow/card-width check across core routes
    const bottomNav = page.locator('[data-testid="mobile-bottom-nav"]').first();
    await bottomNav.waitFor({ state: 'visible', timeout: 5000 });
    const bottomTabLabels = ['Trang chủ', 'Lý thuyết', 'Mô phỏng', 'Thi thử', 'Thành tích'];
    for (const tabLabel of bottomTabLabels) {
      const tabBtn = bottomNav.getByRole('button', { name: new RegExp(tabLabel, 'i') }).first();
      await tabBtn.waitFor({ state: 'visible', timeout: 4000 });
      const tb = await tabBtn.boundingBox();
      assert(tb && tb.width >= 48 && tb.height >= 44, `[${label}] Bottom tab "${tabLabel}" too small: ${JSON.stringify(tb)}`);
    }

    // Tab: Lý thuyết -> SubjectView -> LessonListView
    await bottomNav.getByRole('button', { name: /Lý thuyết/i }).first().click();
    await page.waitForTimeout(300);
    await checkNoHorizontalOverflow(page, `${label} Lý thuyết (Subjects)`);
    await assertNoNarrowCardsOnMobile(page, `${label} Lý thuyết (Subjects)`, 120, 240);
    const physicsSubjectCard = page.locator('main').getByText(/Vật lí/i).first();
    if (await physicsSubjectCard.isVisible({ timeout: 2500 }).catch(() => false)) {
      await physicsSubjectCard.click();
      await page.waitForTimeout(300);
      await checkNoHorizontalOverflow(page, `${label} Lý thuyết (Lessons)`);
      await assertNoNarrowCardsOnMobile(page, `${label} Lý thuyết (Lessons)`, 120, 240);
    }

    // Tab: Mô phỏng -> SimulationGalleryView (/mo-phong)
    await bottomNav.getByRole('button', { name: /Mô phỏng/i }).first().click();
    await page.waitForURL((u) => u.pathname.includes('/mo-phong'), { timeout: 6000 });
    await page.waitForTimeout(300);
    await checkNoHorizontalOverflow(page, `${label} /mo-phong`);
    await assertNoNarrowCardsOnMobile(page, `${label} /mo-phong`, 120, 240);

    // Tab: Thi thử -> ExamHubView (/de-thi)
    await bottomNav.getByRole('button', { name: /Thi thử/i }).first().click();
    await page.waitForURL((u) => u.pathname.includes('/de-thi'), { timeout: 6000 });
    await page.waitForTimeout(300);
    await checkNoHorizontalOverflow(page, `${label} /de-thi`);
    await assertNoNarrowCardsOnMobile(page, `${label} /de-thi`, 120, 240);

    // Tab: Thành tích -> AchievementsView (/thanh-tich)
    await bottomNav.getByRole('button', { name: /Thành tích/i }).first().click();
    await page.waitForURL((u) => u.pathname.includes('/thanh-tich'), { timeout: 6000 });
    await page.waitForTimeout(300);
    await checkNoHorizontalOverflow(page, `${label} /thanh-tich`);
    await assertNoNarrowCardsOnMobile(page, `${label} /thanh-tich`, 120, 240);

    // Tab: Trang chủ -> /
    await bottomNav.getByRole('button', { name: /Trang chủ/i }).first().click();
    await page.locator('[data-testid="flagship-pilot-card"]').first().waitFor({ state: 'visible', timeout: 6000 });
    console.log(`[E2E] (${label}) MobileBottomNav 5-tab navigation verified`);

    // 3. Remaining Secondary Routes Zero-Overflow & Card-Width Checks
    // /bai-tap (PracticeHubView)
    await page.goto(`${FRONTEND_URL}/bai-tap`, { waitUntil: 'networkidle' });
    await checkNoHorizontalOverflow(page, `${label} /bai-tap`);
    await assertNoNarrowCardsOnMobile(page, `${label} /bai-tap`, 120, 240);

    // /thu-vien (MyLibraryView)
    await page.goto(`${FRONTEND_URL}/thu-vien`, { waitUntil: 'networkidle' });
    await checkNoHorizontalOverflow(page, `${label} /thu-vien`);
    await assertNoNarrowCardsOnMobile(page, `${label} /thu-vien`, 120, 240);

    // /ho-so (ProfileView)
    await page.goto(`${FRONTEND_URL}/ho-so`, { waitUntil: 'networkidle' });
    await checkNoHorizontalOverflow(page, `${label} /ho-so`);
    await assertNoNarrowCardsOnMobile(page, `${label} /ho-so`, 120, 240);

    // Active Exam Room (/de-thi/:slug)
    const exam = await pickThptqgExamWithLab();
    await page.goto(`${FRONTEND_URL}/de-thi/${exam.slug}`, { waitUntil: 'networkidle' });
    await page.locator('[data-testid="exam-countdown"]').first().waitFor({ state: 'visible', timeout: 10000 });
    await checkNoHorizontalOverflow(page, `${label} Exam Room`);
    await assertNoNarrowCardsOnMobile(page, `${label} Exam Room`, 120, 240);

    // /cong-dong & /cong-dong/tao-de
    await page.goto(`${FRONTEND_URL}/cong-dong`, { waitUntil: 'networkidle' });
    await checkNoHorizontalOverflow(page, `${label} /cong-dong`);
    await assertNoNarrowCardsOnMobile(page, `${label} /cong-dong`, 120, 240);

    await page.goto(`${FRONTEND_URL}/cong-dong/tao-de`, { waitUntil: 'networkidle' });
    await checkNoHorizontalOverflow(page, `${label} /cong-dong/tao-de (editor)`);
    const sourceTabBtn = page.getByRole('button', { name: /^File gốc$/i }).first();
    await sourceTabBtn.waitFor({ state: 'visible', timeout: 5000 });
    await sourceTabBtn.click();
    await checkNoHorizontalOverflow(page, `${label} /cong-dong/tao-de (source)`);
    console.log(`[E2E] (${label}) All secondary routes zero-overflow & card widths verified`);

    // 4. 3D Lab mobile layout, bottom-sheet/tab toggle, and touch-action: none
    await page.goto(`${FRONTEND_URL}/lab/geometry_3d`, { waitUntil: 'networkidle' });
    await page.locator('canvas').first().waitFor({ state: 'visible', timeout: 10000 });
    await checkNoHorizontalOverflow(page, `${label} /lab/geometry_3d`);

    const hasTouchActionNone = await page.evaluate(() => {
      const canvases = Array.from(document.querySelectorAll('canvas'));
      return canvases.some((canvas) => {
        let el = canvas;
        while (el && el !== document.body) {
          if (getComputedStyle(el).touchAction === 'none') return true;
          el = el.parentElement;
        }
        return false;
      });
    });
    assert(hasTouchActionNone, `[${label}] 3D Lab canvas or its wrapper must have touch-action: none on mobile`);

    const controlsToggle = page
      .getByRole('button', { name: /Thông số & Điều khiển|Thông số|Điều khiển/i })
      .first();
    await controlsToggle.waitFor({ state: 'visible', timeout: 6000 });
    await controlsToggle.click();
    await page.waitForTimeout(300);
    await checkNoHorizontalOverflow(page, `${label} /lab/geometry_3d (controls open)`);

    // Physics standalone lab route
    await page.goto(`${FRONTEND_URL}/lab/spring_pendulum`, { waitUntil: 'networkidle' });
    await page.locator('canvas').first().waitFor({ state: 'visible', timeout: 10000 });
    await checkNoHorizontalOverflow(page, `${label} /lab/spring_pendulum`);

    // 5. Flagship Pilot Full End-to-End Flow: Home -> /bai-hoc/phys-11-kntt-bai-01 -> Theory -> Lab -> 3-Format Quiz
    await page.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    const flagshipCard = page.locator('[data-testid="flagship-pilot-card"]').first();
    await flagshipCard.waitFor({ state: 'visible', timeout: 6000 });
    const flagshipOpenBtn = flagshipCard.getByRole('button', { name: /Vào học ngay/i }).first();
    if (await flagshipOpenBtn.isVisible({ timeout: 2000 }).catch(() => false)) {
      await flagshipOpenBtn.click();
    } else {
      await flagshipCard.click();
    }

    await page.waitForURL((u) => u.pathname.includes('/bai-hoc/phys-11-kntt-bai-01'), { timeout: 10000 });
    await page.locator('.katex').first().waitFor({ state: 'visible', timeout: 10000 });
    await checkNoHorizontalOverflow(page, `${label} Flagship Theory`);
    await assertNoNarrowCardsOnMobile(page, `${label} Flagship Theory`, 120, 240);

    // Verify theory reading fontSize >= 15px
    const theoryFontPx = await page.evaluate(() => {
      const katex = document.querySelector('.katex');
      const container = katex?.closest('.rounded-2xl') || document.querySelector('main .rounded-2xl');
      if (!container) return 0;
      const p = container.querySelector('p') || container;
      return parseFloat(getComputedStyle(p).fontSize || '0');
    });
    assert(theoryFontPx >= 15, `[${label}] Theory reading font-size ${theoryFontPx}px < 15px`);

    // Mobile TOC toggle + anchor jump clearance check (item #2 -> #sec-1-... not scrolled under sticky header)
    const tocToggleBtn = page.locator('main button').filter({ hasText: /Mục lục bài học/i }).first();
    if (await tocToggleBtn.isVisible({ timeout: 3000 }).catch(() => false)) {
      await tocToggleBtn.click();
      await page.waitForTimeout(200);
      await checkNoHorizontalOverflow(page, `${label} Flagship Theory (TOC open)`);
      const tocSectionBtns = page.locator('main aside .flex.flex-col.gap-1 button');
      const tocCount = await tocSectionBtns.count();
      const targetTocBtn = tocCount >= 2 ? tocSectionBtns.nth(1) : tocSectionBtns.first();
      if (await targetTocBtn.isVisible({ timeout: 2000 }).catch(() => false)) {
        await targetTocBtn.click();
        await page.waitForTimeout(450);
        const secHeading = page.locator('main h3[id^="sec-"]').first();
        if (await secHeading.isVisible({ timeout: 2000 }).catch(() => false)) {
          const secRect = await secHeading.evaluate((el) => el.getBoundingClientRect());
          assert(
            secRect.top >= 56,
            `[${label}] Mobile TOC anchor jump scrolled heading under sticky header: rect.top=${secRect.top.toFixed(1)} < 56`
          );
        }
      }
    }

    if (captureIphoneShots) {
      const shotTheory = path.join(SCREENSHOT_DIR, 'iphone-375-dao-dong-theory.png');
      await page.screenshot({ path: shotTheory, fullPage: false });
      console.log(`[E2E] Saved iPhone Flagship Theory screenshot: ${shotTheory}`);
    }

    // Switch to Mô phỏng 2D / 3D (SpringPendulumLab)
    const labTabBtn = page.locator('main').getByRole('button', { name: /Mô phỏng 2D \/ 3D/i }).first();
    await labTabBtn.waitFor({ state: 'visible', timeout: 6000 });
    await labTabBtn.click();
    const labCanvas = page.locator('canvas').first();
    await labCanvas.waitFor({ state: 'visible', timeout: 10000 });
    await checkNoHorizontalOverflow(page, `${label} Flagship Lab (2D)`);

    // SpringPendulumLab narration strip must wrap full-width (not squeezed beside [x][v][a])
    const narrationEl = page.locator('main').getByText(/Chế độ chạy liên tục|Vectơ Xanh lá/i).first();
    await narrationEl.waitFor({ state: 'visible', timeout: 4000 });
    const narrationBox = await narrationEl.boundingBox();
    assert(
      narrationBox && narrationBox.width >= 240,
      `[${label}] SpringPendulumLab narration strip squeezed: ${JSON.stringify(narrationBox)}`
    );

    // 2D canvas must use touch-pan-y so vertical iPhone scrolling is not trapped
    const touchAction2D = await labCanvas.evaluate((el) => getComputedStyle(el).touchAction);
    assert(
      touchAction2D === 'pan-y' || touchAction2D.includes('pan-y'),
      `[${label}] SpringPendulumLab 2D canvas expected touch-action: pan-y, got '${touchAction2D}'`
    );

    if (captureIphoneShots) {
      const shotLab = path.join(SCREENSHOT_DIR, 'iphone-375-dao-dong-lab.png');
      await page.screenshot({ path: shotLab, fullPage: false });
      console.log(`[E2E] Saved iPhone Flagship Lab screenshot: ${shotLab}`);
    }

    // Adjust slider (switch to Controls tab if hidden on mobile shell)
    const labControlsTab = page.locator('main').getByRole('button', { name: /Thông số & Điều khiển/i }).first();
    if (await labControlsTab.isVisible({ timeout: 2500 }).catch(() => false)) {
      await labControlsTab.click();
      await page.waitForTimeout(200);
    }
    const rangeSlider = page.locator('main input[type="range"]').first();
    await rangeSlider.waitFor({ state: 'visible', timeout: 5000 });
    await rangeSlider.evaluate((el) => {
      const min = Number(el.min || 0);
      const max = Number(el.max || 100);
      const next = Math.min(max, Math.max(min, Number(el.value) + Number(el.step || 1) * 2));
      const setter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
      setter.call(el, String(next));
      el.dispatchEvent(new Event('input', { bubbles: true }));
      el.dispatchEvent(new Event('change', { bubbles: true }));
    });

    // Switch back to Canvas tab on MobileLabShell if applicable, then switch to Đường tròn pha & Mô hình 3D
    const labCanvasTab = page.locator('main').getByRole('button', { name: /^Mô phỏng$/i }).first();
    if (await labCanvasTab.isVisible({ timeout: 2000 }).catch(() => false)) {
      await labCanvasTab.click();
      await page.waitForTimeout(200);
    }
    await page.locator('main').getByRole('button', { name: /Đường tròn pha/i }).first().click();
    await page.locator('canvas').first().waitFor({ state: 'visible', timeout: 5000 });
    await checkNoHorizontalOverflow(page, `${label} Flagship Lab (Phase)`);

    await page.locator('main').getByRole('button', { name: /Mô hình 3D/i }).first().click();
    await page.locator('canvas').first().waitFor({ state: 'visible', timeout: 8000 });
    await checkNoHorizontalOverflow(page, `${label} Flagship Lab (3D)`);

    // Switch to Bài tập -> Trắc nghiệm (all 3 GDPT 2018 formats + Kiểm tra câu này + BottomNav CTA clearance)
    const practiceTabBtn = page.locator('main').getByRole('button', { name: /^Bài tập\s*\(/i }).first();
    await practiceTabBtn.waitFor({ state: 'visible', timeout: 6000 });
    await practiceTabBtn.click();
    const quizSubTab = page.locator('main').getByRole('button', { name: /^Trắc nghiệm\s*\(/i }).first();
    await quizSubTab.waitFor({ state: 'visible', timeout: 6000 });
    await quizSubTab.click();

    await page.locator('[data-question-type="multiple_choice"]').first().waitFor({ state: 'visible', timeout: 6000 });
    await page.locator('[data-question-type="true_false"]').first().waitFor({ state: 'visible', timeout: 6000 });
    await page.locator('[data-question-type="short_answer"]').first().waitFor({ state: 'visible', timeout: 6000 });
    await checkNoHorizontalOverflow(page, `${label} Flagship Quiz`);
    await assertNoNarrowCardsOnMobile(page, `${label} Flagship Quiz`, 120, 240);

    const firstMcCard = page.locator('[data-question-type="multiple_choice"]').first();
    await firstMcCard.locator('button').filter({ hasNotText: /Kiểm tra câu này/i }).first().click();
    await firstMcCard.getByRole('button', { name: /Kiểm tra câu này/i }).first().click();
    await firstMcCard.getByText(/Chính xác|Chưa đúng|Giải thích/i).first().waitFor({ state: 'visible', timeout: 4000 });

    await assertBottomCtaAboveMobileNav(
      page,
      page.getByRole('button', { name: /Nộp bài & Lưu kết quả/i }).first(),
      `${label} Flagship Quiz Submit`
    );

    if (captureIphoneShots) {
      const shotQuiz = path.join(SCREENSHOT_DIR, 'iphone-375-dao-dong-quiz.png');
      await page.screenshot({ path: shotQuiz, fullPage: false });
      console.log(`[E2E] Saved iPhone Flagship Quiz screenshot: ${shotQuiz}`);
    }

    console.log(`[E2E] (${label}) Flagship Pilot flow (Theory -> Lab 2D/Phase/3D -> 3-Format Quiz) verified`);
    assert(errors.length === 0, `[${label}] Mobile errors encountered:\n${errors.join('\n')}`);
  } finally {
    await context.close();
  }
}

async function runMobileChecks(browser) {
  await runReducedMotionHeroCheck(browser);
  await runMobileViewportSuite(browser, {
    width: 375,
    height: 812,
    label: 'iphone-375x812',
    captureIphoneShots: true,
  });
  await runMobileViewportSuite(browser, {
    width: 390,
    height: 844,
    label: 'iphone-390x844',
    captureIphoneShots: false,
  });
}

async function runMilestone3OnboardingAndClaimChecks(browser) {
  console.log('\n[E2E] === Milestone 3: Guest-to-Login Claim & Onboarding Modal ===');

  // 1. Guest records lesson progress -> Dev Login claims guest data -> Home updates WITHOUT manual reload
  const claimCtx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const claimPage = await claimCtx.newPage();
  const claimErrors = attachErrorCollectors(claimPage, 'm3-claim');

  try {
    await claimPage.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    const initText = await claimPage.locator('body').innerText();
    assert(/Hoàn thành\s+0\/80\s+bài/i.test(initText), 'Expected fresh guest to start at 0/80 completed lessons');

    const progressPromise = claimPage.waitForResponse(
      (r) => r.url().includes('/api/lessons/phys-10-kntt-1/progress') && r.request().method() === 'POST',
      { timeout: 10000 }
    );
    await claimPage.goto(`${FRONTEND_URL}/bai-hoc/phys-10-kntt-1`, { waitUntil: 'networkidle' });
    const progressResp = await progressPromise;
    assert(progressResp.status() === 200, `POST /progress expected 200, got ${progressResp.status()}`);

    // Navigate back to Home via sidebar button (no page.reload)
    const homeNavBtn = claimPage.locator('aside nav button').first();
    await homeNavBtn.click();
    await claimPage.getByText(/Chuỗi học:\s*1\s*ngày/i).first().waitFor({ state: 'visible', timeout: 6000 });

    // Open AuthProfileModal & Dev Login with unique email -> verify claim-guest-data fires & UI stays reactive
    await claimPage.locator('[data-testid="auth-profile-trigger"]').first().click();
    const emailInput = claimPage.locator('input[type="email"]').first();
    await emailInput.waitFor({ state: 'visible', timeout: 5000 });
    await emailInput.fill(`e2e-claim-${Date.now()}@sagedawn.local`);

    const claimReqPromise = claimPage.waitForResponse(
      (r) => r.url().includes('/api/auth/claim-guest-data') && r.request().method() === 'POST',
      { timeout: 10000 }
    );
    const devBtn = claimPage
      .getByRole('button', { name: /đăng nhập dev|đăng nhập thử|dev login|đăng nhập nhanh/i })
      .first();
    await devBtn.click();
    const claimResp = await claimReqPromise;
    assert(claimResp.status() === 200, `POST /api/auth/claim-guest-data expected 200, got ${claimResp.status()}`);
    const claimJson = await claimResp.json();
    assert(
      typeof claimJson.claimed_lesson_progress === 'number',
      `Expected numeric claimed_lesson_progress, got ${claimJson.claimed_lesson_progress}`
    );

    // Note: dev-login already sends X-Client-Session-Id and auto-claims guest data server-side,
    // so the follow-up /claim-guest-data call is an idempotent safety-net (may return 0).
    // Verify the authenticated user's dashboard actually holds the claimed guest progress.
    const accessToken = await claimPage.evaluate(() => localStorage.getItem('sagedawn_access_token'));
    assert(Boolean(accessToken), 'Expected access token after dev login');
    const dashRes = await fetch(`${API_URL}/api/users/me/dashboard`, {
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    assert(dashRes.ok, `GET /api/users/me/dashboard failed: ${dashRes.status}`);
    const dashJson = await dashRes.json();
    const claimedStreak = dashJson.streak?.current_streak ?? 0;
    assert(
      claimedStreak >= 1,
      `Expected claimed guest streak >= 1 on user dashboard, got ${claimedStreak}`
    );

    const closeBtn = claimPage.getByRole('button', { name: /đóng cửa sổ tài khoản/i }).first();
    if (await closeBtn.isVisible({ timeout: 2000 }).catch(() => false)) {
      await closeBtn.click();
    }
    // Without page.reload(), Home must still reflect claimed streak = 1 ngày
    await claimPage.getByText(/Chuỗi học:\s*1\s*ngày/i).first().waitFor({ state: 'visible', timeout: 5000 });
    assert(claimErrors.length === 0, `M3 claim errors:\n${claimErrors.join('\n')}`);
    console.log('[E2E] Guest-to-login claim without manual reload verified');
  } finally {
    await claimCtx.close();
  }

  // 2. Onboarding Skip Flow (user with onboarding_completed=false)
  const skipLoginRes = await fetch(`${API_URL}/api/auth/dev-login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      email: `e2e-onboard-skip-${Date.now()}@sagedawn.local`,
      full_name: 'Onboarding Skipper',
    }),
  });
  assert(skipLoginRes.ok, `API dev-login for onboarding skip failed: ${skipLoginRes.status}`);
  const skipTokens = await skipLoginRes.json();
  assert(skipTokens.user.onboarding_completed === false, 'Expected new user without grade to have onboarding_completed=false');

  const skipCtx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const skipPage = await skipCtx.newPage();
  const skipErrors = attachErrorCollectors(skipPage, 'm3-onboard-skip');
  try {
    await skipPage.addInitScript(({ access, refresh }) => {
      localStorage.setItem('sagedawn_access_token', access);
      localStorage.setItem('sagedawn_refresh_token', refresh);
    }, { access: skipTokens.access_token, refresh: skipTokens.refresh_token });

    await skipPage.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    const skipBtn = skipPage.getByRole('button', { name: /^Bỏ qua$/i }).first();
    await skipBtn.waitFor({ state: 'visible', timeout: 8000 });

    const [skipResp] = await Promise.all([
      skipPage.waitForResponse((r) => r.url().includes('/api/auth/onboarding/skip') && r.request().method() === 'POST'),
      skipBtn.click(),
    ]);
    assert(skipResp.status() === 200, `POST /api/auth/onboarding/skip expected 200, got ${skipResp.status()}`);
    await skipBtn.waitFor({ state: 'hidden', timeout: 5000 });
    await skipPage.reload({ waitUntil: 'networkidle' });
    assert((await skipPage.getByRole('button', { name: /^Bỏ qua$/i }).count()) === 0, 'OnboardingModal reopened after skip');
    assert(skipErrors.length === 0, `M3 onboarding skip errors:\n${skipErrors.join('\n')}`);
    console.log('[E2E] Onboarding skip flow verified');
  } finally {
    await skipCtx.close();
  }

  // 3. Onboarding Complete Flow (select grade + school + province + submit)
  const doneLoginRes = await fetch(`${API_URL}/api/auth/dev-login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      email: `e2e-onboard-done-${Date.now()}@sagedawn.local`,
      full_name: 'Onboarding Completer',
    }),
  });
  assert(doneLoginRes.ok, `API dev-login for onboarding complete failed: ${doneLoginRes.status}`);
  const doneTokens = await doneLoginRes.json();

  const doneCtx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const donePage = await doneCtx.newPage();
  const doneErrors = attachErrorCollectors(donePage, 'm3-onboard-done');
  try {
    await donePage.addInitScript(({ access, refresh }) => {
      localStorage.setItem('sagedawn_access_token', access);
      localStorage.setItem('sagedawn_refresh_token', refresh);
    }, { access: doneTokens.access_token, refresh: doneTokens.refresh_token });

    await donePage.goto(FRONTEND_URL, { waitUntil: 'networkidle' });
    const completeBtn = donePage.getByRole('button', { name: /Hoàn tất & Bắt đầu học/i }).first();
    await completeBtn.waitFor({ state: 'visible', timeout: 8000 });

    await donePage.getByRole('button', { name: /^Lớp 11$/i }).first().click();
    const schoolBox = donePage.locator('input[placeholder*="Chu Văn An" i]').first();
    if (await schoolBox.isVisible({ timeout: 2000 }).catch(() => false)) {
      await schoolBox.fill('THPT Lê Quý Đôn');
    }

    const [patchResp] = await Promise.all([
      donePage.waitForResponse((r) => r.url().includes('/api/auth/me') && r.request().method() === 'PATCH'),
      completeBtn.click(),
    ]);
    assert(patchResp.status() === 200, `Onboarding PATCH /api/auth/me expected 200, got ${patchResp.status()}`);
    const patchData = await patchResp.json();
    assert(patchData.onboarding_completed === true, 'Expected onboarding_completed=true after completing onboarding');
    await completeBtn.waitFor({ state: 'hidden', timeout: 5000 });
    assert(doneErrors.length === 0, `M3 onboarding complete errors:\n${doneErrors.join('\n')}`);
    console.log('[E2E] Onboarding complete flow verified');
  } finally {
    await doneCtx.close();
  }
}

async function main() {
  const browser = await launchBrowser();
  try {
    await runLaptopSidebarChecks(browser);
    await runDesktopChecks(browser);
    await runMilestone3OnboardingAndClaimChecks(browser);
    await runMobileChecks(browser);
    console.log('\n[E2E] ALL DESKTOP & MOBILE CHECKS PASSED!');
  } finally {
    await browser.close();
  }
}

main().catch((err) => {
  console.error('\n[E2E] FAILED:', err);
  process.exit(1);
});
