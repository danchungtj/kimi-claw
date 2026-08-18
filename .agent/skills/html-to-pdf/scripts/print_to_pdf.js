#!/usr/bin/env node
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

function printUsage() {
  console.log('Usage: node print_to_pdf.js <input.html> [output.pdf] [options]');
  console.log('');
  console.log('Options:');
  console.log('  --format <format>     Page format: A4, Letter, A3 (default: A4)');
  console.log('  --theme dark|light    Preferred color scheme (default: dark)');
  console.log('  --margin <size>       Margin in CSS units: 10mm, 0.4in (default: 10mm)');
  console.log('  --landscape           Print in landscape orientation');
  process.exit(1);
}

async function main() {
  const args = process.argv.slice(2);
  if (args.length < 1) printUsage();

  const inputHtml = path.resolve(args[0]);
  if (!fs.existsSync(inputHtml)) {
    console.error(`File not found: ${inputHtml}`);
    process.exit(1);
  }

  let outputPdf = inputHtml.replace(/\.html?$/i, '.pdf');
  let format = 'A4';
  let theme = 'dark';
  let margin = '10mm';
  let landscape = false;

  for (let i = 1; i < args.length; i++) {
    const arg = args[i];
    if (arg === '--format' && args[i + 1]) { format = args[i + 1]; i++; }
    else if (arg === '--theme' && args[i + 1]) { theme = args[i + 1]; i++; }
    else if (arg === '--margin' && args[i + 1]) { margin = args[i + 1]; i++; }
    else if (arg === '--landscape') { landscape = true; }
    else if (!arg.startsWith('--') && i === 1) { outputPdf = path.resolve(arg); }
  }

  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage();

  const fileUrl = 'file:///' + inputHtml.replace(/\\/g, '/');
  await page.emulateMedia({ media: 'screen', colorScheme: theme });
  await page.goto(fileUrl, { waitUntil: 'networkidle' });

  // Wait for fonts and webfonts to settle.
  await page.waitForTimeout(1000);

  await page.pdf({
    path: outputPdf,
    format: format,
    landscape: landscape,
    printBackground: true,
    margin: { top: margin, right: margin, bottom: margin, left: margin },
    preferCSSPageSize: false,
  });

  await browser.close();

  const stats = fs.statSync(outputPdf);
  console.log(`PDF created: ${outputPdf}`);
  console.log(`Size: ${(stats.size / 1024 / 1024).toFixed(2)} MB`);
}

main().catch(err => {
  console.error('Error:', err.message);
  process.exit(1);
});
