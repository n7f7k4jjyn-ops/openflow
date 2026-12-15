// Manual, loopback-only synthetic test. No production URL or secrets accepted.
const chromium = require("@sparticuz/chromium");
const { chromium: playwright } = require("playwright-core");
const { randomBytes } = require("node:crypto");
const assert = require("node:assert/strict");
const origin = "http://127.0.0.1:18031";

(async () => {
  const browser = await playwright.launch({
    args: chromium.args.filter(s => !s.startsWith("--disable-web-security") && !s.includes("ignore-certificate")),
    executablePath: await chromium.executablePath(),
    headless: true
  });
  try {
    const page = await browser.newPage({ viewport: {width:1600,height:940} });
    page.setDefaultTimeout(12000);
    await page.route("**/*", route => route.request().url().startsWith(origin + "/") ? route.continue() : route.abort());
    await page.goto(origin);
    const landingText = await page.locator("body").innerText();
    assert.match(landingText, /OpenFlow/);
    assert.doesNotMatch(landingText, /OpenClaw/);
    await page.getByText("Get started",{exact:true}).first().click();
    await page.getByText("Skip",{exact:true}).click();
    await page.getByText("Product Photo",{exact:true}).first().click();
    const email = randomBytes(12).toString("hex")+"@example.invalid";
    const password = randomBytes(24).toString("hex");
    const signup = await page.request.post(origin+"/api/auth/signup",{data:{email,password}});
    assert.equal(signup.status(),200);
    await page.getByTitle("Projects",{exact:true}).click();
    await page.getByPlaceholder("Email",{exact:true}).fill(email);
    await page.getByPlaceholder("Password",{exact:true}).fill(password);
    await page.getByText("Login",{exact:true}).click();
    await page.getByPlaceholder("Project name",{exact:true}).waitFor();
    await page.getByTitle("Projects",{exact:true}).click();
    await page.getByLabel("Comprovante no Drive").check();
    const submitting = page.waitForResponse("**/api/studio/jobs");
    await page.getByText("Executar tarefa",{exact:true}).click();
    const response = await submitting;
    assert.equal(response.status(),202);
    const job = await response.json();
    assert.match(job.id,/^[0-9a-f]{32}$/);
    console.log("QUEUED",job.id);
    await page.getByText("Conexões válidas",{exact:false}).first().waitFor({timeout:130000});
    const link = await page.getByText("Ver comprovante no Drive",{exact:true}).getAttribute("href");
    assert.match(link,/^https:\/\/drive\.google\.com\/file\/d\/[a-zA-Z0-9_-]{10,128}\/view$/);
    assert.ok((await page.locator("body").innerText()).includes(job.id.slice(0,8)));
    const state = await page.evaluate(async () => (await fetch("/api/studio/jobs/latest",{
      headers:{ Authorization:"Bearer "+localStorage.getItem("openflow_token") }
    })).json());
    assert.equal(state.id,job.id);
    assert.equal(state.state,"valid");
    assert.equal(link,"https://drive.google.com/file/d/"+state.receipt+"/view");
    console.log("PASS",job.id,state.receipt);
  } finally {
    await browser.close();
  }
})().catch(e => { console.error("FAIL",e.name,e.message.split("\n")[0].slice(0,110)); process.exitCode=1; });
