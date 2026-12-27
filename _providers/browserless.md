---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 98
  human_in_the_loop: 0
  name: Browserless Agentic Access
  operation_count: 177
  slug: browserless-agentic-access
  summary_line: 177 operations · 98 acting
api_count: 2
apis:
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: The Browser REST APIs API from Browserless — 41 operation(s) for browser rest apis.
  name: Browserless Browser REST APIs API
  phrasing_intents:
  - id: deleteBrowser*Live*
    intent: Close an active live URL
    question: How do I close a live URL my browser opened?
  - id: browser-live-get-1
    intent: Check a live URL's status
    question: Has the live URL my browser opened finished loading?
  - id: getChromiumAgentCapabilities
    intent: List Chromium agent capabilities
    question: Which Chromium capabilities does the agent support?
  - id: getScrapers
    intent: List available scrapers and APIs
    question: Which scrapers and APIs are available in my bundle?
  - id: scrapers-post-1
    intent: Run a predefined scraper API
    question: How do I pull structured data from a listing page using one of the predefined scrapers?
  phrasing_ops: 5
  slug: browserless-browser-rest-apis-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: The Management REST APIs API from Browserless — 13 operation(s) for management rest apis.
  name: Browserless Management REST APIs API
  phrasing_intents:
  - id: deleteBrowser*Live*
    intent: Close a live URL session
    question: How do I close a live URL session?
  - id: browser-live-get-1
    intent: Check a live URL session
    question: Is my live URL session still open?
  - id: getChromiumAgentCapabilities
    intent: Check Chromium agent capabilities
    question: What Chromium capabilities does the agent support?
  - id: getProfile*Download
    intent: Download a browser profile
    question: How do I download the saved login state from a browser profile?
  phrasing_ops: 4
  slug: browserless-management-rest-apis-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Run autonomous browser agents. `POST /agent/run` starts an asynchronous run and returns an id to poll via `GET /agent/run/:id`; `POST /agent/run/:id/continue` sends it a follow-up task (not enabled in
  name: Browserless Agent API
  phrasing_intents:
  - id: agent-run-get-2
    intent: List my AI agent runs
    question: Which AI agent runs have I started recently?
  - id: agent-run-post-3
    intent: Start an AI agent run
    question: How do I get an AI agent to fill in a form for me?
  - id: agent-run
    intent: Cancel or delete an agent run
    question: How do I cancel an agent run that's still running?
  - id: agent-run-get-1
    intent: Poll an agent run's status and transcript
    question: Is my agent run still busy or has it finished?
  - id: postAgentRun*Continue
    intent: Continue a multi-turn agent run
    question: Can I send a follow-up task to an agent run that has multiple turns?
  - id: getChromiumAgent
    intent: Connect to an agentic browser over WebSocket
    question: Can I send commands to a browser controlled by an agent over a WebSocket?
  phrasing_ops: 6
  slug: browserless-agent-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Run BrowserQL (BQL) queries over REST, or connect over WebSocket for a persistent BQL session. `/chromium/bql` runs standard BQL; `/stealth/bql` adds fingerprint randomization for bot-detection-sensit
  name: Browserless BQL Execution API
  phrasing_intents:
  - id: chromium-bql-execute
    intent: Execute a BrowserQL query over Chromium
    question: How do I run a BrowserQL query against the Chromium browser session?
  - id: chromium-bql-connect
    intent: Open a WebSocket browser session for BrowserQL
    question: How do I open a WebSocket connection to the Chromium browser session for BrowserQL?
  - id: stealth-bql-execute
    intent: Execute a BrowserQL query over stealth browsing
    question: How do I run a BrowserQL query against the stealth browser session?
  - id: stealth-bql-connect
    intent: Connect to an authenticated stealth session
    question: How do I get an authenticated stealth session for browser automation?
  phrasing_ops: 4
  slug: browserless-bql-execution-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Inspect running sessions, terminate browsers, and retrieve server metadata. `/active` lists current sessions, `/kill/:id` terminates one, and `/meta` returns server configuration.
  name: Browserless Browser Management API
  phrasing_intents:
  - id: getActive
    intent: Check the service is up
    question: Is the Browserless service up and running?
  - id: kill-0-9-a-z-a-z
    intent: Kill a running session
    question: How do I end a running browser session by its tracking ID?
  - id: getMeta
    intent: Get the system version
    question: Which version of the core API is running?
  - id: deleteBrowser*
    intent: End a running browser instance
    question: How do I shut down a browser I started so I can start a fresh one?
  - id: browser-live-post-2
    intent: Create a live view of a running browser
    question: Can I share a live view of a running browser with a teammate?
  phrasing_ops: 5
  slug: browserless-browser-management-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: 'Low-level WebSocket connections for CDP tooling: the hosted-agent CLI chat (`/chromium/cli`), reconnecting to an existing stealth session, attaching to an already-running Chromium process, and the und'
  name: Browserless CDP & DevTools Connections API
  phrasing_intents:
  - id: getChromiumCli
    intent: Chat with the hosted agent over CDP
    question: How do I send a natural language prompt to the hosted agent and get it to drive a browser?
  - id: getChromiumStealthReconnect*
    intent: Reconnect to an existing stealth browser session
    question: How do I reconnect to a stealth browser session I already launched?
  - id: getDevtoolsBrowser*
    intent: Connect to a running Chromium process over CDP
    question: Can I use puppeteer against a Chromium process that's already running?
  - id: getDevtoolsPage*
    intent: Attach to an existing Chromium page
    question: Can I attach chrome-remote-interface to one specific open page?
  - id: getFunctionConnect*
    intent: Reach the internal function connection socket
    question: What is the function connect endpoint that POST /function uses behind the scenes?
  phrasing_ops: 5
  slug: browserless-cdp-devtools-connections-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: The `/chrome/*` endpoints use the licensed Google Chrome binary, which includes proprietary codec and DRM support. Use these when a site requires Chrome-specific features, video codecs (Twitch, YouTub
  name: Browserless Chrome (licensed build) API
  phrasing_intents:
  - id: postChromeScreenshot
    intent: Take a screenshot of a rendered page
    question: How do I capture a screenshot of a web page rendered in Chrome?
  - id: postChromePdf
    intent: Generate a PDF of a rendered page
    question: How do I generate a PDF of a web page from its URL?
  - id: postChromeContent
    intent: Render a page and return its full HTML
    question: How do I get the fully rendered HTML of a page after JavaScript runs?
  - id: postChromeScrape
    intent: Extract text and HTML from page elements
    question: How do I scrape text and HTML from specific CSS selectors on a page?
  - id: postChromePerformance
    intent: Run a Lighthouse performance audit
    question: How do I run a Lighthouse performance audit on a page?
  - id: postChromeFunction
    intent: Run Puppeteer or Playwright code in the browser
    question: How do I execute Puppeteer or Playwright code in the browser context?
  - id: postChromeDownload
    intent: Run code and return downloaded files
    question: How do I run Puppeteer code and get the files the browser downloaded?
  - id: postChromeExport
    intent: Export a page to PDF or image
    question: How do I export a page to PDF or image format?
  phrasing_ops: 13
  slug: browserless-chrome-licensed-build-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Launch, monitor, and cancel multi-page crawl jobs. `POST /crawl` starts a crawl, `GET /crawl/:id` polls for progress, and `DELETE /crawl/:id` cancels it.
  name: Browserless Crawling API
  phrasing_intents:
  - id: crawl-list
    intent: List my crawl jobs
    question: Which website crawls have I started?
  - id: crawl-start
    intent: Start a website crawl
    question: How do I spider a whole website and scrape every page?
  - id: crawl-cancel
    intent: Cancel a running web crawl
    question: Can I stop a web crawl that is still in progress?
  - id: crawl-status
    intent: Get a running web crawl's status
    question: How far along is my running web crawl?
  phrasing_ops: 4
  slug: browserless-crawling-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Run custom JavaScript in a browser context and retrieve the resulting files. Use `/function` to execute a Puppeteer or Playwright script server-side, and `/download` to capture binary assets triggered
  name: Browserless Functions & Downloads API
  phrasing_intents:
  - id: postChromiumFunction
    intent: Run a Puppeteer or Playwright script in Chromium
    question: How do I run a Puppeteer script in the Chromium browser context?
  - id: postChromiumDownload
    intent: Run a Puppeteer script and return downloaded files
    question: How do I run a Puppeteer script and get the files it downloads?
  - id: postEdgeFunction
    intent: Run a Puppeteer or Playwright script in Edge
    question: How do I run a Puppeteer script in the Edge browser context?
  - id: postEdgeDownload
    intent: Run a Puppeteer script and return downloaded files in Edge
    question: How do I run a Puppeteer script in Edge and get its downloaded files?
  - id: postChromiumExport
    intent: Export a page to PDF or image
    question: How do I export a webpage to PDF or image?
  phrasing_ops: 5
  slug: browserless-functions-downloads-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Connect external services to browser sessions. Currently supports 1Password for injecting stored credentials into a session without exposing secrets in your code.
  name: Browserless Integrations API
  phrasing_intents:
  - id: onepassword-register
    intent: Register a 1Password integration
    question: How do I register a 1Password service account token?
  - id: onepassword-list
    intent: List my 1Password integrations
    question: Which 1Password integrations have I registered?
  - id: onepassword-delete
    intent: Delete a 1Password integration
    question: How do I remove a 1Password integration I no longer use?
  - id: onepassword-get
    intent: Get one 1Password integration
    question: Can I look up a single 1Password integration by its id or label?
  - id: getIntegrationsOnepassword*Audit
    intent: Review a 1Password integration's audit trail
    question: What credentials were loaded or saved through a particular 1Password integration recently?
  - id: onepassword-autologin-start
    intent: Start an autologin profile
    question: How do I have a managed agent create a browser profile by logging in to my 1Password domains?
  - id: onepassword-autologin-status
    intent: Check an autologin task's status
    question: How do I check whether an autologin task has finished?
  - id: getIntegrationsOnepasswordAutologinForm
    intent: List login fields for an autologin profile
    question: Which login fields does my 1Password integration fill?
  phrasing_ops: 9
  slug: browserless-integrations-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: 'Site-specific browser-automation skills: tuned recipes an agent should follow for a given domain instead of planning its own steps.'
  name: Browserless Platform / Skills API
  phrasing_intents:
  - id: getSkills
    intent: List browser automation skills for a site
    question: What browser automation skills are known for a domain?
  phrasing_ops: 1
  slug: browserless-platform-skills-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Create and manage persistent browser profiles that preserve cookies, localStorage, and IndexedDB across sessions. Capture a logged-in state once with `Browserless.saveProfile`, then rehydrate it on an
  name: Browserless Profiles API
  phrasing_intents:
  - id: profile-create
    intent: Create an authenticated browser profile
    question: How do I capture a logged-in browser session so I can replay it later?
  - id: deleteProfile
    intent: Remove sites from an existing profile
    question: How do I clear cookies for certain sites from a saved profile?
  - id: getProfiles
    intent: List my authentication profiles
    question: Which browser profiles have I saved?
  - id: profile-delete
    intent: Delete an authentication profile
    question: How do I permanently delete a saved profile?
  - id: profile-get
    intent: Look up an authentication profile
    question: Is there a signed-in browser profile with this name?
  - id: profile-rename
    intent: Rename an authentication profile
    question: How do I rename a profile I already saved?
  - id: postProfileRefresh
    intent: Replace a profile's state in place
    question: How do I update an existing profile's state without creating a new one?
  - id: postProfileUpload
    intent: Create a profile from captured state
    question: How do I upload a saved browser session as a new profile?
  phrasing_ops: 8
  slug: browserless-profiles-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Discover available proxy locations and configure residential or datacenter routing for your sessions. > Residential proxies are only available on Enterprise and Cloud plans. Add these parameters to yo
  name: Browserless Proxy API
  phrasing_intents:
  - id: getProxyCities
    intent: List proxy cities
    question: Which cities can I connect to through the proxy?
  phrasing_ops: 1
  slug: browserless-proxy-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Load pages and extract HTML, text, or structured data. `/chromium/content` returns raw HTML. `/chromium/scrape` runs `querySelectorAll` against the rendered DOM and returns matched elements. `/smart-s
  name: Browserless Scraping & Content API
  phrasing_intents:
  - id: postChromiumContent
    intent: Render a page's fully rendered HTML
    question: How do I get the full rendered HTML of a page, including JavaScript?
  - id: postChromiumScrape
    intent: Scrape text and HTML from a page by selector
    question: Can I extract text and HTML from a page using CSS selectors?
  - id: postSmartScrape
    intent: Intelligently scrape a URL with fallback strategies
    question: Can Browserless try HTTP, proxy and a headless browser before scraping a URL?
  - id: postSearch
    intent: Search the web and scrape result pages
    question: Can I search the web and get structured data back for each result?
  - id: postMap
    intent: Discover all links on a website
    question: Can I get every link on a site, including from its sitemap?
  - id: postEdgeContent
    intent: Render a page's fully rendered HTML in Edge
    question: How do I get the full rendered HTML of a page using Microsoft Edge?
  - id: postEdgeScrape
    intent: Scrape text and HTML with the Edge browser
    question: How do I extract text and HTML from a rendered page with Browserless Edge?
  - id: postChromiumPerformance
    intent: Run Lighthouse performance audits in Chromium
    question: Can I run Lighthouse performance audits on a page?
  phrasing_ops: 10
  slug: browserless-scraping-content-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: 'Capture full-page or element screenshots and generate PDFs from web pages. The root `/screenshot` and `/pdf` routes work for most cases. Use browser-specific variants like `/edge/screenshot` when you '
  name: Browserless Screenshots & PDFs API
  phrasing_intents:
  - id: postScreenshot
    intent: Take a screenshot of a web page
    question: How do I capture a screenshot of a URL with Browserless?
  - id: postPdf
    intent: Generate a PDF from a web page
    question: How do I generate a PDF of a web page instead of a screenshot?
  - id: postEdgeScreenshot
    intent: Take an Edge browser screenshot
    question: Can I take a screenshot using the Edge browser instead of Chromium?
  - id: postEdgePdf
    intent: Generate an Edge browser PDF
    question: How do I generate a PDF using the Edge browser?
  phrasing_ops: 4
  slug: browserless-screenshots-pdfs-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: 'Create persistent browser sessions, reconnect to running browsers, and query CDP metadata. `/session` spins up a session that outlives a single WebSocket connection. `/reconnect/:id` reattaches to it '
  name: Browserless Sessions & Connections API
  phrasing_intents:
  - id: session-create
    intent: Create a browser automation session
    question: How do I start a browser session that runs for a set time and reconnects automatically?
  - id: putJsonNew
    intent: Connect to a blank page via DevTools /json/new
    question: How do I connect a remote client to a blank page through the DevTools /json/new endpoint?
  - id: getJsonVersion
    intent: Get the DevTools /json/version payload
    question: What version of Chrome or Chromium is the DevTools /json/version endpoint returning?
  - id: getJsonProtocol
    intent: Get the DevTools /json/protocol metadata
    question: Where can I read the full DevTools protocol metadata for a session?
  - id: postSessionBql*
    intent: Query an existing session with BrowserQL
    question: How do I run a GraphQL-style BrowserQL query against a session I already opened?
  - id: getReconnect*
    intent: Reconnect to an existing Chromium/Chrome session
    question: Can I reconnect a Puppeteer script to a session that's already running?
  - id: getSessionConnect*
    intent: Connect to an existing session over CDP
    question: How do I connect a Puppeteer or Playwright script to an existing session?
  - id: session-delete
    intent: Delete an existing session
    question: How do I clean up a session and its stored data?
  phrasing_ops: 8
  slug: browserless-sessions-connections-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Bypass bot detection and anti-scraping measures. `/unblock` handles aggressive anti-bot challenges end-to-end. The stealth toggle (`/stealth`, `/chromium/stealth`, `/chrome/stealth`) randomizes browse
  name: Browserless Unblock & Stealth API
  phrasing_intents:
  - id: postUnblock
    intent: Unblock a URL blocked by bot detection
    question: How do I get a blocked site past its bot detection?
  - id: getChromeStealth
    intent: Connect to Stealthy Chrome over CDP
    question: Can I scrape a site with Stealthy Chrome using Puppeteer?
  - id: getChromiumStealth
    intent: Connect to Stealthy Chromium over CDP
    question: Can I scrape a site with Stealthy Chromium using Puppeteer?
  - id: getStealth
    intent: Launch a stealthy Chromium browser
    question: How do I launch a stealth browser that bypasses bot detection?
  phrasing_ops: 4
  slug: browserless-unblock-stealth-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: Connect Puppeteer, Playwright, or raw DevTools Protocol clients over WebSocket. Launch a browser with `wss://` and get back a CDP session for full programmatic control.
  name: Browserless WebSocket APIs API
  phrasing_intents:
  - id: chromium-root
    intent: Connect to Chromium over CDP
    question: How do I open a Chromium browser session over the Chrome DevTools Protocol?
  - id: getChromium
    intent: Connect via Chromium over DevTools Protocol
    question: How do I launch Puppeteer against Browserless Chromium on my own stack?
  - id: getChromiumPlaywright
    intent: Connect to Chromium over Playwright
    question: How do I connect to Chromium using a Playwright-style library?
  - id: getEdge
    intent: Connect to Edge over CDP
    question: How do I open an Edge browser session over the Chrome DevTools Protocol?
  - id: getEdgePlaywright
    intent: Connect to Edge via Playwright
    question: How do I hook Playwright up to the Microsoft Edge browser?
  - id: getFirefoxPlaywright
    intent: Connect to Firefox via Playwright
    question: Can a Playwright client attach to Firefox through Browserless?
  - id: getWebkitPlaywright
    intent: Connect to WebKit via Playwright
    question: How do I access WebKit through a Playwright-compliant client?
  - id: getLive*
    intent: Open the live session WebSocket back-end
    question: Can I get the WebSocket connection that powers the live session experience?
  phrasing_ops: 9
  slug: browserless-websocket-apis-api
- baseURL: https://production-sfo.browserless.io
  baseurl_source: declared
  description: The Browser WebSocket APIs API from Browserless, for browser websocket apis.
  name: Browserless Browser WebSocket APIs API
  phrasing_intents:
  - id: getRoot
    intent: Connect to a new Chromium browser session
    question: How do I start a new browserless session with a fresh Chromium instance?
  - id: getDevtoolsBrowser*
    intent: Connect to a running Chromium process
    question: How do I attach to a Chromium process that is already running?
  - id: getChrome
    intent: Connect to Chromium over DevTools Protocol
    question: How do I connect to Chromium with a Puppeteer-style library?
  - id: getFunctionConnect*
    intent: Connect to a running function client
    question: How do I connect the client-side code of a function to its server?
  - id: getDevtoolsPage*
    intent: Connect to a running Chromium page
    question: How do I connect to a specific page inside a running Chromium instance?
  - id: getChromePlaywright
    intent: Launch Chromium for Playwright over WebSocket
    question: Can I connect a Playwright client to Chromium via WebSocket?
  - id: getChromium
    intent: Launch Chromium over CDP WebSocket
    question: Can I launch Chromium with a Puppeteer-style library over a WebSocket?
  - id: getChromiumPlaywright
    intent: Connect to Chromium with a Playwright-style library
    question: How do I connect a Playwright-style client to Chromium?
  phrasing_ops: 23
  slug: browserless-browser-websocket-apis-api
arazzos:
- description: Render a URL's HTML, then feed that exact HTML into the PDF engine to produce a self-contained PDF.
  name: Browserless Content To PDF
  slug: browserless-content-to-pdf-workflow
- description: Unblock a protected URL, then branch into structured scraping or a content+PDF archive depending on whether unblocked HTML was returned.
  name: Browserless Full Page Archive
  slug: browserless-full-page-archive-workflow
- description: Use the function API to drive a page that triggers a file download, then retrieve the downloaded artifacts via the download API.
  name: Browserless Function Then Download
  slug: browserless-function-download-workflow
- description: Run custom JavaScript against a page via the function API, then capture a screenshot to confirm the resulting state.
  name: Browserless Function Then Screenshot
  slug: browserless-function-then-screenshot-workflow
- description: Run a Lighthouse-style performance audit on a URL, then capture a screenshot of the audited page.
  name: Browserless Performance Audit
  slug: browserless-performance-audit-workflow
- description: Extract structured elements from a page, then capture a screenshot of the same page as visual evidence.
  name: Browserless Scrape Then Screenshot
  slug: browserless-scrape-then-screenshot-workflow
- description: Render a single URL three ways — HTML content, PNG screenshot, and PDF — in one pass.
  name: Browserless Site Capture Bundle
  slug: browserless-site-capture-bundle-workflow
- description: Bypass bot detection on a protected URL, then re-render its HTML content and a PDF using the unblocked content.
  name: Browserless Unblock Then Render
  slug: browserless-unblock-then-render-workflow
artifact_total: 53
collections:
- collection_type: postman
  name: Browserless
  slug: postman-browserless
- collection_type: open
  name: Browserless Browser REST APIs API
  slug: open-browserless-browser-rest-apis-api
- collection_type: open
  name: Browserless Browser REST APIs Browser WebSocket APIs API
  slug: open-browserless-browser-websocket-apis-api
- collection_type: open
  name: Browserless Browser REST APIs Management REST APIs API
  slug: open-browserless-management-rest-apis-api
- collection_type: open
  name: Browserless
  slug: open-browserless
common:
- group: other
  href: https://artifacts.apis.io/browserless/capabilities/browserless-capability-edges.yml
  title: Browserless Business Capability Map
  type: CapabilityMap
  url: capabilities/browserless-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/browserless/plans/browserless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/browserless-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/browserless/rate-limits/browserless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/browserless-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/browserless/finops/browserless-finops.yml
  title: ''
  type: FinOps
  url: finops/browserless-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/browserless/browserless/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/browserless/browserless/releases
- group: agent
  href: https://artifacts.apis.io/browserless/agentic-access/browserless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/browserless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/browserless/security/browserless-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/browserless-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/browserless/security/browserless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/browserless-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/browserless/overview
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-content-to-pdf-workflow.yml
  title: Browserless Content To PDF
  type: Arazzo
  url: arazzo/browserless-content-to-pdf-workflow.yml
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-full-page-archive-workflow.yml
  title: Browserless Full Page Archive
  type: Arazzo
  url: arazzo/browserless-full-page-archive-workflow.yml
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-function-download-workflow.yml
  title: Browserless Function Then Download
  type: Arazzo
  url: arazzo/browserless-function-download-workflow.yml
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-function-then-screenshot-workflow.yml
  title: Browserless Function Then Screenshot
  type: Arazzo
  url: arazzo/browserless-function-then-screenshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-performance-audit-workflow.yml
  title: Browserless Performance Audit
  type: Arazzo
  url: arazzo/browserless-performance-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-scrape-then-screenshot-workflow.yml
  title: Browserless Scrape Then Screenshot
  type: Arazzo
  url: arazzo/browserless-scrape-then-screenshot-workflow.yml
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-site-capture-bundle-workflow.yml
  title: Browserless Site Capture Bundle
  type: Arazzo
  url: arazzo/browserless-site-capture-bundle-workflow.yml
- group: design
  href: https://artifacts.apis.io/browserless/arazzo/browserless-unblock-then-render-workflow.yml
  title: Browserless Unblock Then Render
  type: Arazzo
  url: arazzo/browserless-unblock-then-render-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.browserless.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.browserless.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.browserless.io/open-api
- group: company
  title: ''
  type: Blog
  url: https://www.browserless.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/browserless
- group: commercial
  title: ''
  type: Pricing
  url: https://www.browserless.io/pricing
- group: other
  title: ''
  type: Enterprise
  url: https://www.browserless.io/enterprise
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.browserless.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.browserless.io
- group: start
  title: ''
  type: Signup
  url: https://account.browserless.io/signup
- group: start
  title: ''
  type: Login
  url: https://account.browserless.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.browserless.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.browserless.io/privacy
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.browserless.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/browserless/terms/browserless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/browserless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/browserless/privacy/browserless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/browserless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/browserless/compliance/browserless-compliance.yml
  title: ''
  type: Attestations
  url: compliance/browserless-compliance.yml
- group: other
  href: https://artifacts.apis.io/browserless/eligibility/browserless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/browserless-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.browserless.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://browserless.io/.well-known/agent-skills/index.json
created: '2026-05-25'
description: Browserless is a cloud browser-automation platform that runs managed Chromium, Chrome, Edge, Firefox, and WebKit browsers for Puppeteer, Playwright, and Selenium clients, plus a GraphQL-based stealth automation layer (BrowserQL) and a family of REST APIs for screenshots, PDFs, content scraping, function execution, performance audits, smart scraping, search, mapping, and full-site crawling. A built-in MCP server exposes browser tooling to Claude, Cursor, VS Code, and other agentic clients. The company also maintains a popular open-source Docker image of the same name (13k+ GitHub stars), residential proxies, CAPTCHA solving, session profiles, recordings, and hybrid live-URL workflows. Target customers are AI startups, agent developers, web scrapers, RPA teams, QA / monitoring teams, and enterprises running production browser automation at scale, with free, prototyping, starter, scale, and enterprise plans (including self-hosted licensing).
examples:
- key_count: 2
  name: Browserless Browserql Example
  slug: browserless-browserql-example
- key_count: 2
  name: Browserless Pdf Example
  slug: browserless-pdf-example
- key_count: 2
  name: Browserless Scrape Example
  slug: browserless-scrape-example
- key_count: 2
  name: Browserless Screenshot Example
  slug: browserless-screenshot-example
- key_count: 2
  name: Browserless Session Example
  slug: browserless-session-example
finops:
- has_sources: true
  method: derived
  name: Browserless Finops
  primary_unit: units
  service_category: ''
  slug: browserless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/browserless.png
json_schemas:
- name: Browserless Profile
  property_count: 0
  slug: browserless-profile
- name: Browserless Screenshot Request
  property_count: 10
  slug: browserless-screenshot
- name: Browserless Session
  property_count: 0
  slug: browserless-session
json_structures:
- name: Browserless Profile Structure
  property_count: 8
  slug: browserless-profile-structure
- name: Browserless Session Structure
  property_count: 11
  slug: browserless-session-structure
jsonld:
- class_count: 0
  name: Browserless Context
  property_count: 4
  slug: browserless-context
layout: provider
mcp_servers:
- description: ''
  name: Browserless MCP Server
  slug: mcp
modified: '2026-05-25'
name: Browserless
nav: Providers
network: true
overview: 'Browserless publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Browser REST APIs API, Management REST APIs API, Agent API, and 16 more. Tagged areas include Browser Automation, Browser Infrastructure, AI Agents, Web Scraping, and BrowserQL.


  The Browserless catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Browserless'' developer surface includes documentation, API reference, engineering blog, pricing, changelog, signup flow, and 32 more developer resources.'
plans:
- name: Browserless Plans Pricing
  plan_count: 5
  slug: browserless-plans-pricing
- name: Browserless Price Estimates
  plan_count: 0
  slug: browserless-price-estimates
random_paper: 11
rate_limits:
- limit_count: 10
  name: Browserless Rate Limits
  slug: browserless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Browserless — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: browserless-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Browserless API Rules
  rule_count: 10
  severity_counts:
    error: 0
    hint: 0
    info: 4
    warn: 6
  slug: browserless-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.19
  coverage:
    artifact_dirs: 35
    catalog_earned: 74.4
    catalog_earned_first_party: 12.0
    catalog_gap: 40.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 27.3
    contract_quality: 66.4
    developer_ergonomics: 42.3
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 94.7
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/browserless/browserless-2026-06-20T173726.png
security:
- kind: domain-security
  name: Browserless Domain Security
  slug: browserless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Browserless Trust Center
  slug: browserless-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: browserless
tags:
- Browser Automation
- Browser Infrastructure
- AI Agents
- Web Scraping
- BrowserQL
- Puppeteer
- Playwright
- Selenium
- Stealth
- CAPTCHA Solving
- Residential Proxy
- PDF Generation
- Screenshots
- Smart Scrape
- Crawl
- Search
- MCP
- Session Recording
- Hybrid Automation
- Chrome DevTools Protocol
website: https://www.browserless.io
---
