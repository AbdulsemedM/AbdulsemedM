<!--
  hey, you're reading the source 👋
  every card here is a hand-written SVG, generated from the same palette as abdulsemedm.vercel.app.
  say hi: abdumussema22@gmail.com
-->

<a href="https://abdulsemedm.vercel.app">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/AbdulsemedM/AbdulsemedM/main/assets/hero-narrow.svg" />
    <img src="./assets/hero.svg" width="100%" alt="Abdulsemed Mussema, Senior Software Engineer and Tech Manager in Addis Ababa. Open to senior roles, remote or relocation. I build products people actually use." />
  </picture>
</a>

<p align="center">
  <a href="https://abdulsemedm.vercel.app"><img src="./assets/btn-portfolio.svg" height="40" alt="Portfolio" /></a>
  <a href="https://abdulsemedm.vercel.app/resume.pdf"><img src="./assets/btn-resume.svg" height="40" alt="Résumé (PDF)" /></a>
  <a href="https://www.linkedin.com/in/abdulsemedm"><img src="./assets/btn-linkedin.svg" height="40" alt="LinkedIn" /></a>
  <a href="mailto:abdumussema22@gmail.com"><img src="./assets/btn-email.svg" height="40" alt="Email me" /></a>
</p>

<picture>
  <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/AbdulsemedM/AbdulsemedM/main/assets/stats-narrow.svg" />
  <img src="./assets/stats.svg" width="100%" alt="4+ years shipping to production, 17 products live, 70K+ app downloads, 6 open-source packages on pub.dev" />
</picture>

I turn ideas into production software across fintech, commerce, education and logistics: mobile and web, from the data model to the app-store listing.

- **Tech Manager at Meri Technologies**, leading 6 engineers across mobile, web and backend.
- **Senior Software Engineer I at Cooperative Bank of Oromia**, building banking and Islamic-finance platforms.
- **Author of [SyncLane](https://github.com/AbdulsemedM/synclane)**, an offline-first sync engine for Flutter, published on pub.dev.
- **Open to senior roles**, remote or with relocation. Based in Addis Ababa (UTC+3).

### Open source · SyncLane

<a href="https://github.com/AbdulsemedM/synclane">
  <picture>
    <source media="(max-width: 600px)" srcset="https://raw.githubusercontent.com/AbdulsemedM/AbdulsemedM/main/assets/synclane-narrow.svg" />
    <img src="./assets/synclane.svg" width="100%" alt="SyncLane: local writes go into a durable outbox and reach your REST API with leases, retries and idempotency keys. 160/160 pub points, 320 tests, 6 packages, MIT." />
  </picture>
</a>

The network drops mid-payment in the apps I ship, so I turned the fix into a library. SyncLane records each local write as a durable operation and delivers it to an existing REST backend with leases, retries, dependency ordering and conflict handling: at least once, and never applied twice. Teams keep their own database, HTTP client and state management.

<p align="center">
  <a href="https://pub.dev/packages/synclane"><img src="./assets/btn-pubdev.svg" height="40" alt="SyncLane on pub.dev" /></a>
  <a href="https://github.com/AbdulsemedM/synclane"><img src="./assets/btn-source.svg" height="40" alt="Source on GitHub" /></a>
  <a href="https://abdulsemedm.vercel.app/writing/at-least-once-never-twice"><img src="./assets/btn-article.svg" height="40" alt="Read the write-up, 8 minutes" /></a>
</p>

<details>
<summary><b>Six packages, and what made it hard</b></summary>
<br/>

[`synclane`](https://pub.dev/packages/synclane) core · [`synclane_drift`](https://pub.dev/packages/synclane_drift) SQLite outbox · [`synclane_dio`](https://pub.dev/packages/synclane_dio) REST transport · [`synclane_flutter`](https://pub.dev/packages/synclane_flutter) lifecycle triggers · [`synclane_inspector`](https://pub.dev/packages/synclane_inspector) diagnostics UI · [`synclane_test`](https://pub.dev/packages/synclane_test) contract suite

- **Transactional outbox.** The app row and its sync operation commit in one SQLite transaction.
- **Leases and revisions.** Claiming is a single atomic `UPDATE`; late results from an expired lease are dropped, not applied.
- **Retries that respect the server.** Exponential back-off with jitter, `Retry-After`, crash recovery.
- **Ordering and temporary IDs.** Operations wait for the creates they reference; offline IDs are rewritten to server IDs.
- **Release engineering.** 320 tests, a reusable storage contract suite, and tag-driven publishing with GitHub OIDC.

</details>

### Selected work

<p align="center">
  <a href="https://play.google.com/store/apps/details?id=com.commercepal.commercepal"><img src="./assets/work-commercepal.svg" width="410" alt="CommercePal, HudHud Corporation. B2B and B2C e-commerce app, 50K+ downloads on Google Play." /></a>
  <a href="https://play.google.com/store/apps/details?id=com.hudhud.campus"><img src="./assets/work-hudhud-campus.svg" width="410" alt="HudHud Campus, HudHud Corporation. School platform with QR attendance, marks and fee payments." /></a>
  <a href="https://ezaac.com/"><img src="./assets/work-zakat-awqaf.svg" width="410" alt="Zakat and Awqaf, Ethiopian Zakat and Awqaf Commission. Zakat calculation and waqf endowments in 5 languages." /></a>
  <a href="https://abbaymart.com"><img src="./assets/work-abaymart.svg" width="410" alt="AbayMart, Meri Technologies. Shopping app with Telebirr payments, order tracking and chat." /></a>
  <a href="https://merchant-nation-2omx.vercel.app"><img src="./assets/work-merchant-nation.svg" width="410" alt="Merchant Nation Command, Cooperative Bank of Oromia. Field operations platform, built solo." /></a>
  <a href="https://michumizan.com/en"><img src="./assets/work-michu-mizan.svg" width="410" alt="Michu-Mizan, Cooperative Bank of Oromia. Interest-free financing for small businesses." /></a>
</p>

<p align="center"><sub>Also shipped: <a href="https://anglertrading.com/">Angler Trading</a> · <a href="https://abbaystock.com/">AbayStock</a> · <a href="https://abbaycrm.com/">AbayCRM</a> · <a href="https://play.google.com/store/apps/details?id=com.hudhud.courier">HudHud Express</a> · <a href="https://dxvalley.com">DxValley</a> · Hudhud Delivery &amp; Driver · and more<br/><a href="https://abdulsemedm.vercel.app/#work"><b>All 17 products, with screenshots →</b></a></sub></p>

### Experience

**Meri Technologies** · Full-Stack Developer & Tech Manager · <sub>MAR 2026 – NOW</sub>
- Lead a team of 6 engineers across mobile, web and backend
- Shipped AbayStock, AbayCRM and AbayMart across web and mobile
- Introduced code review and CI/CD, taking releases from days to under an hour

**Cooperative Bank of Oromia** · Senior Software Engineer I · <sub>SEP 2023 – NOW</sub>
- Shipped 7 products across banking, Islamic finance and financial inclusion
- Built Merchant Nation Command solo, used by 200+ field staff across 50+ branches
- Brought Michu Lending Affiliate to Android and iOS with a real-time rewards engine

**HudHud Corporation PLC** · Software Engineer · <sub>JAN 2023 – NOW</sub>
- Built 5 apps across commerce, education and logistics; CommercePal alone passed 50K downloads on Google Play
- Integrated Telebirr, Chapa and Stripe, handling thousands of orders a month
- Real-time tracking for courier and delivery fleets over Socket.io and maps

**Jimma University** · B.Sc. Computer Engineering · <sub>2017 – 2022</sub>

### Stack

<p>
  <img src="https://skillicons.dev/icons?i=flutter,dart,react,nextjs,angular,vue,ts,tailwind,nodejs,nestjs,go,java,spring,py,postgres,mongodb,sqlite,firebase,aws,docker,githubactions,linux,figma,git&theme=dark&perline=12" alt="Flutter, Dart, React, Next.js, Angular, Vue, TypeScript, Tailwind, Node.js, NestJS, Go, Java, Spring, Python, PostgreSQL, MongoDB, SQLite, Firebase, AWS, Docker, GitHub Actions, Linux, Figma, Git" />
</p>

Payments: Stripe · PayPal · Chapa · Telebirr. State and data: BLoC · Riverpod · Drift · offline-first sync.

### Let's talk

Hiring for a senior mobile or full-stack role, or have a hard problem worth solving? Email is the fastest way to reach me.

<p>
  <a href="mailto:abdumussema22@gmail.com"><img src="./assets/btn-email-primary.svg" height="40" alt="abdumussema22@gmail.com" /></a>
  <a href="https://www.linkedin.com/in/abdulsemedm"><img src="./assets/btn-linkedin.svg" height="40" alt="LinkedIn" /></a>
  <a href="https://abdulsemedm.vercel.app/resume.pdf"><img src="./assets/btn-resume.svg" height="40" alt="Résumé (PDF)" /></a>
</p>
