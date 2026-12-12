const { chromium } = require("../part3/node_modules/playwright");

async function main() {
  const [url, name = "Ginger", expected = "Hello Ginger"] = process.argv.slice(2);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ ignoreHTTPSErrors: url.startsWith("https://") });
    page.on("pageerror", error => console.error(error.message));
    await page.goto(url);
    await page.locator("#name_in").fill(name);
    await page.locator("#get_msg").click();
    await page.waitForFunction(
      text => document.querySelector("#output").textContent.includes(text), expected
    );
    console.log(await page.locator("#output").innerText());
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
