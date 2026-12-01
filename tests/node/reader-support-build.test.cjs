const assert = require('node:assert/strict');
const { test } = require('node:test');
const { execFileSync } = require('node:child_process');
const { accessSync, constants, cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } = require('node:fs');
const { tmpdir } = require('node:os');
const { join, resolve } = require('node:path');

const blogRoot = resolve(__dirname, '../..');

function stageIsolatedSource(workDir) {
  try {
    accessSync(blogRoot, constants.W_OK);
    accessSync(join(blogRoot, 'assets'), constants.W_OK);
    return blogRoot;
  } catch {
    // Read-only workspace fallback: copy build inputs into temp directory.
  }
  const sourceDir = join(workDir, 'src');
  for (const item of ['assets', 'config', 'content', 'content_en', 'data', 'i18n', 'layouts', 'static', 'themes', 'hugo.toml']) {
    cpSync(join(blogRoot, item), join(sourceDir, item), {
      recursive: true,
      filter: src => !src.includes('exampleSite'),
    });
  }
  return sourceDir;
}

test('production overlay disables Waline comments while keeping mailto and expandable support card', () => {
  const destination = mkdtempSync(join(tmpdir(), 'mantou-prod-support-'));
  try {
    const sourceDir = stageIsolatedSource(destination);
    execFileSync(
      process.env.HUGO_BIN || 'hugo',
      ['--noBuildLock', '--source', sourceDir, '--config', 'hugo.toml,config/comments-production.toml', '--destination', join(destination, 'site'), '--minify', '--panicOnWarning'],
      { cwd: sourceDir, stdio: 'pipe' }
    );
    for (const route of ['/p/20260803/', '/en/p/20260803/', '/works/mantou-checklist-pwa/', '/about/', '/en/about/']) {
      const html = readFileSync(join(destination, 'site', route, 'index.html'), 'utf8');
      assert.doesNotMatch(html, /data-feedback-server|\/lib\/waline\/|reader-feedback\.[a-f0-9]+\.js/, route);
      assert.match(html, /mailto:2114206091@qq\.com/, route);
      assert.match(html, /data-reader-support/, route);
      assert.match(html, /data-support-drawer/, route);
      assert.match(html, /data-support-crypto/, route);
      assert.match(html, /0x0ebE488017Cc8b46708b5546C379CBb4DAD895A5/, route);
      assert.match(html, /\/images\/support\/usdt-erc20-qr\.jpg/, route);
      assert.match(html, /\/js\/reader-support\.[a-f0-9]+\.js/, route);
      assert.doesNotMatch(html, /data-support-pending/, route);
    }
  } finally {
    rmSync(destination, { recursive: true, force: true });
  }
});

test('support card renders QR image, fingerprinted crypto copy helper, and HTTPS link when configured', () => {
  const destination = mkdtempSync(join(tmpdir(), 'mantou-configured-support-'));
  const overlayPath = join(destination, 'support-overlay.toml');
  try {
    const sourceDir = stageIsolatedSource(destination);
    writeFileSync(
      overlayPath,
      [
        '[params.support]',
        'enable = true',
        'qrImage = "/images/identity/mantou-avatar-400.png"',
        'qrLabel = "微信赞赏码"',
        'cryptoNetwork = "USDT (TRC20)"',
        'cryptoAddress = "T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb"',
        'externalURL = "https://buymeacoffee.com/mantou"',
        'externalLabel = "Buy Me a Coffee"',
      ].join('\n'),
      'utf8'
    );
    execFileSync(
      process.env.HUGO_BIN || 'hugo',
      ['--noBuildLock', '--source', sourceDir, '--config', `hugo.toml,${overlayPath}`, '--destination', join(destination, 'site'), '--minify', '--panicOnWarning'],
      { cwd: sourceDir, stdio: 'pipe' }
    );
    const html = readFileSync(join(destination, 'site', 'p/20260803/index.html'), 'utf8');
    assert.match(html, /USDT \(TRC20\)/);
    assert.match(html, /T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb/);
    assert.match(html, /\/js\/reader-support\.[a-f0-9]+\.js/);
    assert.match(html, /https:\/\/buymeacoffee\.com\/mantou/);
    assert.doesNotMatch(html, /data-support-pending/);
  } finally {
    rmSync(destination, { recursive: true, force: true });
  }
});
