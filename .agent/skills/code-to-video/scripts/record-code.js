const { chromium } = require('playwright');

/**
 * Record code walkthrough with syntax highlighting and auto-scrolling
 * Usage: node record-code.js <file-path> <duration> <output-file>
 */

async function recordCode(filePath, duration, outputFile) {
    const browser = await chromium.launch({ headless: false });
    const context = await browser.newContext({
        viewport: { width: 1920, height: 1080 },
        recordVideo: {
            dir: './temp/',
            size: { width: 1920, height: 1080 }
        }
    });

    const page = await context.newPage();

    // Determine language from file extension
    const ext = filePath.split('.').pop();
    const langMap = {
        'html': 'markup',
        'js': 'javascript',
        'css': 'css',
        'py': 'python',
        'json': 'json'
    };
    const language = langMap[ext] || 'javascript';

    // Navigate to code viewer
    await page.goto(`http://localhost:8080/.agent/skills/code-to-video/templates/code-viewer.html?file=${filePath}&lang=${language}`);

    // Wait for code to load
    await page.waitForTimeout(2000);

    // Auto-scroll through code
    await page.evaluate((dur) => {
        window.autoScroll(dur * 1000);
    }, duration - 2);

    // Wait for scroll to complete
    await page.waitForTimeout(duration * 1000);

    // Close and save
    await context.close();
    await browser.close();

    console.log('✅ Code recording complete');
}

// Get command line arguments
const args = process.argv.slice(2);
const filePath = args[0] || 'joe_daisy_animations.html';
const duration = parseInt(args[1]) || 10;
const outputFile = args[2] || 'temp/code-recording.webm';

recordCode(filePath, duration, outputFile);
