// Rebuilds ../images/*.png. Usage: node render.js (needs Playwright + Chromium)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
const font = (n, f) => `@font-face{font-family:${n};font-weight:100 900;src:url(data:font/woff2;base64,${fs.readFileSync(path.join(__dirname, f + '-latin-wght-normal.woff2')).toString('base64')})}`;
const css = font('SG', 'space-grotesk') + font('IN', 'inter') + font('JB', 'jetbrains-mono') + `
:root{--bg:oklch(20.8% .042 265.755);--card:oklch(25.5% .043 264);--line:oklch(100% 0 0/.16);--g:oklch(69.6% .17 162.48);--ink:oklch(17% .035 173);--mut:oklch(78% .035 256.8);--red:oklch(72% .17 22)}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;background:var(--bg);color:#fff;font-family:IN;padding:84px 80px 68px;display:flex;flex-direction:column}
h1{font:700 118px/.98 SG;letter-spacing:-.045em}h1 b{color:var(--g)}
main{flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px}
footer{display:flex;justify-content:space-between;font:500 26px IN;color:var(--mut)}
.code{background:var(--card);border:2px solid var(--line);border-radius:28px;padding:40px 44px;font:500 33px/1.55 JB;white-space:pre;color:var(--mut)}
.code b{color:var(--g);font-weight:700}.code i{color:var(--red);font-style:normal;font-weight:700}
.cap{font:600 38px/1.35 IN}.g{color:var(--g)}.r{color:var(--red)}.m{color:var(--mut)}
.box{background:var(--card);border:2px solid var(--line);border-radius:28px;padding:42px 46px}
svg{flex-shrink:0}.row{display:flex;align-items:center}`;
const day = (n, s) => `<div style="flex:1;height:150px;border-radius:24px;display:grid;place-items:center;font:700 54px SG;${s}">${n}</div>`;
const on = 'background:var(--g);color:var(--ink)', off = 'border:3px dashed var(--line);color:oklch(55% .03 257)';
const L = 'LawTegic Solutions Media', A = 'Affiliate link in post';
const cards = {
'api-demo': ['One request.<br><b>One scheduled post.</b>', `<div class="code">POST /v2/posts

{
  "post": {
    "accountId": <b>"…"</b>,
    "content": { "text": <b>"…"</b> },
    "target": { … }
  },
  "scheduledTime": <b>"…"</b>
}</div><p class="cap">A script sends it. Blotato publishes it.</p>`, L, A],
'trial-gotcha': ['Five posts<br><b>to find out.</b>', `<div class="cap">What Blotato’s 7-day trial lets you publish</div>
<div class="row" style="gap:18px">${[1,2,3,4,5].map(n => day(n, on + ';height:210px;font-size:80px')).join('')}</div>
<div class="box" style="margin-top:40px"><p class="cap"><span class="g">Included:</span> API access</p><p class="cap" style="margin-top:18px"><span class="r">Required:</span> a card at signup</p></div>
<p class="cap">Decide before day 7. After that, billing starts.</p>`, L, A],
'who-not': ['You might<br><b>not need it.</b>', `<div class="box row" style="gap:44px"><svg width="300" height="190"><circle cx="50" cy="95" r="34" fill="#fff"/><path d="M96 95H206" stroke="#fff" stroke-width="6"/><circle cx="250" cy="95" r="34" fill="none" stroke="#fff" stroke-width="6"/></svg><div><p style="font:700 50px SG">One platform</p><p class="cap m" style="margin-top:10px">Use its own scheduler. It’s free.</p></div></div>
<div class="box row" style="gap:44px;border-color:var(--g)"><svg width="300" height="330" style="color:oklch(69.6% .17 162.48)"><g stroke="currentColor" stroke-width="6" fill="none"><path d="M96 165H206M88 140C140 110 150 50 206 50M88 190C140 220 150 280 206 280"/><circle cx="250" cy="50" r="34"/><circle cx="250" cy="165" r="34"/><circle cx="250" cy="280" r="34"/></g><circle cx="50" cy="165" r="34" fill="currentColor"/></svg><div><p style="font:700 50px SG">Three or more</p><p class="cap m" style="margin-top:10px">Now a cross-posting tool can earn its price.</p></div></div>`, L, A],
'build-public': ['Call the<br><b>verdict.</b>', `<div class="box" style="padding:56px 54px"><p class="cap m">Example question</p><p style="font:700 58px/1.15 SG;margin-top:16px;letter-spacing:-.02em">Will the jury find for the plaintiff?</p>
<div style="position:relative;height:28px;border-radius:14px;background:oklch(36% .04 264);margin:190px 0 30px"><div style="width:64%;height:100%;border-radius:14px;background:var(--g)"></div><div style="position:absolute;left:64%;top:50%;width:68px;height:68px;margin:-34px;border-radius:50%;background:#fff"></div><div style="position:absolute;left:64%;bottom:66px;transform:translateX(-50%);font:700 96px/1 SG">64%</div></div>
<div class="row cap m" style="justify-content:space-between"><span>No</span><span>Yes</span></div></div><p class="cap">Forecast legal outcomes with play money.</p>`, 'Tortmarket', 'In development'],
'nested-bug': ['Scheduled,<br>or <b>live right now?</b>', `<p style="margin-top:30px" class="cap r">Ignored: publishes immediately</p><div class="code" style="border-color:var(--red);padding:28px 44px">{
  "post": {
    <i>"scheduledTime": "…"</i>
  }
}</div><p class="cap g" style="margin-top:12px">Top level: publishes on time</p><div class="code" style="border-color:var(--g);padding:28px 44px">{
  "post": { … },
  <b>"scheduledTime": "…"</b>
}</div>`, L, A],
'approval': ['The machine schedules.<br><b>A person approves.</b>', `<div class="box"><p style="font:600 46px/1.35 IN">“New checklist is up.”</p><div class="row cap g" style="margin-top:26px;gap:18px"><svg width="46" height="46" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 24l11 11L39 12"/></svg>Approved, so it’s scheduled</div></div>
<div class="box" style="border-color:var(--red)"><p style="font:600 46px/1.35 IN">“New checklist is up<span style="background:oklch(72% .17 22/.28);color:var(--red);padding:2px 8px;border-radius:8px"> today only</span>.”</p><div class="row cap r" style="margin-top:26px;gap:18px"><svg width="46" height="46" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round"><path d="M10 10l26 26M36 10L10 36"/></svg>Edited after approval, so it’s held</div></div>`, L, A],
'math': ['Does a $29 tool<br><b>pay for itself?</b>', `<div style="font:700 150px/1.1 SG;letter-spacing:-.045em"><div class="row" style="justify-content:space-between;align-items:baseline"><span>$58</span><span class="cap m" style="letter-spacing:0">your hour</span></div><div class="row" style="justify-content:space-between;align-items:baseline"><span>× 30 min</span><span class="cap m" style="letter-spacing:0">saved a month</span></div><div class="row g" style="justify-content:space-between;align-items:baseline;border-top:6px solid #fff;margin-top:26px;padding-top:26px"><span>$29</span><span class="cap" style="letter-spacing:0">break-even</span></div></div><p class="cap" style="margin-top:20px">If it can’t save you that, skip it.</p>`, L, A],
'offer-help': ['Send the error.<br><b>Never the key.</b>', `<div style="align-self:flex-end;background:var(--g);color:var(--ink);border-radius:36px 36px 8px 36px;padding:38px 44px;max-width:800px"><p style="font:600 40px/1.35 IN">My post won’t publish. It says:</p><p style="font:700 40px/1.4 JB;margin-top:14px">401 Unauthorized</p></div>
<div class="box" style="border-radius:36px 36px 36px 8px;max-width:840px"><p style="font:600 40px/1.4 IN">That usually means the key is missing or wrong. Check this header:</p><p style="font:500 34px/1.4 JB;margin-top:22px;color:var(--mut)">blotato-api-key:</p><div class="row" style="gap:22px;margin-top:12px"><span style="display:block;width:330px;height:48px;background:#fff;border-radius:6px"></span><span class="cap g">keep this private</span></div></div>`, L, A],
'paypal-1-offer': ['Your content system,<br><b>set up for you.</b>', `<div class="row" style="justify-content:space-between;align-items:flex-end"><div style="font:700 230px/.9 SG;letter-spacing:-.05em">$500</div><p class="cap m" style="text-align:right">One-time setup<br>for Blotato</p></div><p class="cap">Onboarding with a dedicated AI agent. You approve everything before it goes live.</p>`, L, 'Independent Blotato partner'],
'paypal-2-included': ['What’s<br><b>included</b>', `<div style="display:grid;gap:30px">${['Social accounts connected to Blotato','Claude connected through MCP','First 7-day content plan drafted','Instagram and Facebook DM replies'].map(t => `<div class="row" style="gap:28px"><svg width="58" height="58" fill="none" stroke="oklch(69.6% .17 162.48)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 31l15 15L50 14"/></svg><span style="font:600 42px/1.25 IN">${t}</span></div>`).join('')}</div><p class="cap m">Drafts and replies wait for your approval.</p>`, L, 'One-time setup'],
'paypal-3-how': ['How it<br><b>works</b>', `<div style="display:grid;gap:22px">${[['1','Pay the $500 setup fee'],['2','Start your Blotato Team or Agency plan'],['3','Your AI agent guides you through setup'],['4','You approve, then it goes live']].map(([n,t]) => `<div class="box row" style="gap:34px;padding:22px 34px"><span class="g" style="font:700 64px/1 SG;width:44px">${n}</span><span style="font:600 40px/1.25 IN">${t}</span></div>`).join('')}</div>`, L, 'One-time setup'],
'paypal-4-cost': ['Two costs,<br><b>billed separately</b>', `<div class="row" style="gap:28px;align-items:stretch"><div class="box" style="flex:1;border-color:var(--g)"><p style="font:700 120px/1 SG;letter-spacing:-.045em" class="g">$500</p><p class="cap" style="margin-top:26px">Setup, paid once to LawTegic</p></div><div class="box" style="flex:1"><p style="font:700 120px/1 SG;letter-spacing:-.045em">$97<span style="font-size:48px">+/mo</span></p><p class="cap" style="margin-top:26px">Team or Agency plan, paid to Blotato</p></div></div><p class="cap m">Setup starts once both are in place.</p>`, L, 'Blotato prices as of Dec 2026'],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  for (const [id, [h, body, l, r]] of Object.entries(cards)) {
    const H = id.startsWith('paypal') ? 1080 : 1350; // PayPal listing images are square
    await p.setViewportSize({ width: 1080, height: H });
    await p.setContent(`<meta charset="utf-8"><style>${css}body{height:${H}px}</style><h1>${h}</h1><main>${body}</main><footer><span>${l}</span><span>${r}</span></footer>`);
    await p.evaluate(() => document.fonts.ready);
    // Shrink headlines that would wrap past their intended two lines.
    const o = await p.evaluate(() => { const h = document.querySelector('h1'); let s = 118; h.style.whiteSpace = 'nowrap'; while (h.scrollWidth > h.clientWidth && s > 60) h.style.fontSize = --s + 'px';
      return [s, document.documentElement.scrollHeight, ...[...document.querySelectorAll('*')].filter(e => e.getBoundingClientRect().right > 1081 || (e.matches('.code') && e.scrollWidth > e.clientWidth)).map(e => e.tagName)]; });
    console.log(id, o.join(' '));
    await p.screenshot({ path: path.join(__dirname, '../images', id + '.png') });
  }
  await b.close();
})();
