---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Keys, usage, referrals
  name: Pagesnap Account API
  phrasing_intents:
  - id: createKey
    intent: Start a 7-day Pro trial with an API key
    question: How do I get a free 7-day Pro trial with an API key?
  - id: verifyLinkGrant
    intent: Grant 90 days of Pro for a public link
    question: How do I unlock 90 days of Pro by verifying a public link?
  - id: getAccount
    intent: Get my plan, usage and orders
    question: What plan am I on and how much have I used?
  - id: getUsage
    intent: Show my usage and orders
    question: How much of my plan have I used?
  phrasing_ops: 4
  slug: pagesnap-account-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: MCP and A2A protocols
  name: Pagesnap Agents API
  phrasing_intents:
  - id: mcpGet
    intent: Open an MCP stream for tools
    question: How do I open an MCP stream to call read_url or crawl_site?
  - id: mcpPost
    intent: Call an MCP tool
    question: How do I read the content of a URL over MCP?
  - id: mcpDelete
    intent: Close an MCP stream
    question: How do I close an MCP stream?
  - id: a2a
    intent: Send an agent-to-agent task
    question: How do I send a text or data part to another agent?
  phrasing_ops: 4
  slug: pagesnap-agents-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Checkout and receipts
  name: Pagesnap Billing API
  phrasing_intents:
  - id: createCheckout
    intent: Create a crypto upgrade invoice
    question: How do I generate a crypto invoice for a Pagesnap plan upgrade?
  - id: getCheckout
    intent: Poll a crypto upgrade invoice
    question: Has my crypto upgrade invoice been paid yet?
  - id: getReceiptHtml
    intent: Get an HTML receipt for a payment
    question: Where do I get an HTML receipt for a Pagesnap payment?
  - id: getReceiptPdf
    intent: Get a PDF receipt for a payment
    question: Can I download a PDF receipt for a Pagesnap payment?
  - id: getPayPageStatus
    intent: Poll the browser pay flow for a payment
    question: Is the browser pay page for my order still open?
  phrasing_ops: 5
  slug: pagesnap-billing-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Reading and rendering
  name: Pagesnap Content API
  phrasing_intents:
  - id: readUrl
    intent: Read a public URL and return its content
    question: How do I turn a public web page into Markdown?
  - id: readUrlPost
    intent: Read a web page and return structured data
    question: How can I extract the structured content from a web page as JSON?
  - id: screenshotUrl
    intent: Capture a screenshot of a public URL
    question: How do I take a screenshot of a web page?
  - id: screenshotUrlPost
    intent: Capture a screenshot of a web page with a JSON options body
    question: How do I take a full-page screenshot of a web page through the API?
  - id: pdfUrl
    intent: Render a public URL as a PDF
    question: How do I turn a web page into a printable PDF?
  - id: pdfUrlPost
    intent: Render a URL as a PDF with JSON options
    question: How do I turn a web page into a PDF when I need to send a JSON body with print options?
  - id: getMeta
    intent: Get link-preview metadata for a URL
    question: How do I get the title, description and image for a link preview?
  - id: extractStructured
    intent: Extract structured data from a page
    question: How do I pull structured data like price, date and author out of a web page?
  phrasing_ops: 13
  slug: pagesnap-content-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Site crawls and asynchronous jobs
  name: Pagesnap Crawl API
  phrasing_intents:
  - id: crawlSite
    intent: Crawl a public website
    question: How do I crawl a public site and get its content back?
  - id: generateLlmsTxt
    intent: Generate llms.txt and llms-full.txt
    question: How do I generate the llms.txt file for a site?
  - id: getCrawlJob
    intent: Check a crawl job's status
    question: Has my site crawl finished yet?
  - id: getCrawlJobResult
    intent: Download a crawl or llms.txt job's output
    question: How do I download the results of a finished crawl?
  phrasing_ops: 4
  slug: pagesnap-crawl-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Two-page comparison
  name: Pagesnap Diff API
  phrasing_intents:
  - id: diffUrls
    intent: Compare two web pages
    question: How do I spot changes between two versions of a web page?
  phrasing_ops: 1
  slug: pagesnap-diff-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Machine-readable discovery resources
  name: Pagesnap Discovery API
  phrasing_intents:
  - id: agentCard
    intent: Get the A2A agent card
    question: Where is the agent card for Pagesnap's agent-to-agent protocol?
  - id: agentJwks
    intent: Get the A2A signing keys
    question: Where are the signing keys for the agent card?
  - id: apiCatalog
    intent: Get the RFC 9727 API catalog
    question: What does the RFC 9727 API catalog list?
  - id: securityTxt
    intent: Get the security contact policy
    question: Who should I contact about security issues?
  - id: x402Manifest
    intent: List x402 resources
    question: Which x402 resources are available?
  - id: ardManifest
    intent: Get the Agentic Resource Discovery manifest
    question: What does the Agentic Resource Discovery manifest describe?
  - id: aiCatalog
    intent: Get the LLM-facing API index
    question: Which endpoints does the LLM-facing API index list?
  - id: poweredByBadge
    intent: Get the Powered by Pagesnap badge
    question: Can I embed the Powered by Pagesnap badge?
  phrasing_ops: 14
  slug: pagesnap-discovery-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Persisted change monitoring
  name: Pagesnap Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Create a URL monitor
    question: How do I start monitoring a website for changes?
  - id: listMonitors
    intent: List monitors
    question: Which URL monitors do I have set up?
  - id: getMonitor
    intent: Get a monitor and its recent checks
    question: What are the settings of one monitor and its recent check results?
  - id: deleteMonitor
    intent: Delete a monitor and its snapshots
    question: How do I stop monitoring a URL and delete its snapshots?
  - id: checkMonitor
    intent: Run a monitor check now
    question: Can I trigger a monitor check immediately instead of waiting for the next scheduled run?
  - id: pauseMonitor
    intent: Pause a monitor
    question: How do I temporarily stop a monitor from running checks?
  - id: resumeMonitor
    intent: Resume a monitor
    question: How do I turn a paused monitor back on?
  phrasing_ops: 7
  slug: pagesnap-monitors-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Public health and stats
  name: Pagesnap Status API
  phrasing_intents:
  - id: getPublicStats
    intent: Get public service usage stats
    question: How much public usage has the service had?
  - id: getPublicStatus
    intent: Get public uptime and latency status
    question: Is the service up and responding?
  - id: healthcheck
    intent: Check process and engine health
    question: Are the service processes and engines healthy?
  phrasing_ops: 3
  slug: pagesnap-status-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Capability-based support tickets
  name: Pagesnap Support API
  phrasing_intents:
  - id: createSupportTicket
    intent: Open a support ticket without an account
    question: How do I file a support request without logging in?
  - id: getSupportTicket
    intent: Get a support ticket
    question: What is the status of a support ticket I opened?
  - id: addSupportTicketMessage
    intent: Reply to a support ticket
    question: How do I add a follow-up message to a support ticket?
  phrasing_ops: 3
  slug: pagesnap-support-api
- baseURL: https://pagesnap.142-93-197-141.sslip.io
  baseurl_source: declared
  description: Keyless USDC per-call payment
  name: Pagesnap X402 API
  phrasing_intents:
  - id: readUrlX402
    intent: Read a URL and return its content
    question: How do I turn a public web page into Markdown?
  - id: screenshotUrlX402
    intent: Capture a screenshot of a URL
    question: Can I take a full-page screenshot of a web page?
  - id: pdfUrlX402
    intent: Render a PDF of a URL
    question: How do I print a web page as a PDF?
  - id: getMetaX402
    intent: Get the metadata of a URL
    question: What metadata does a web page expose?
  - id: extractStructuredX402
    intent: Extract structured data from a URL
    question: Can I extract structured data like price or date from a web page?
  - id: crawlSiteX402
    intent: Crawl a website
    question: How do I crawl a whole website and follow links?
  - id: renderHtmlX402
    intent: Render raw HTML as an image or PDF
    question: Can I render raw HTML into an image or PDF?
  phrasing_ops: 7
  slug: pagesnap-x402-api
artifact_total: 24
asyncapis:
- description: ''
  name: Pagesnap Webhooks
  slug: pagesnap-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pagesnap/capabilities/pagesnap-capability-edges.yml
  title: Pagesnap Business Capability Map
  type: CapabilityMap
  url: capabilities/pagesnap-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://pagesnap.142-93-197-141.sslip.io/mcp
- group: agent
  href: https://artifacts.apis.io/pagesnap/mcp/pagesnap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pagesnap-mcp.yml
- group: other
  href: https://artifacts.apis.io/pagesnap/overlays/pagesnap-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pagesnap-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pagesnap.142-93-197-141.sslip.io
- group: docs
  title: ''
  type: Documentation
  url: https://pagesnap.142-93-197-141.sslip.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pagesnap.142-93-197-141.sslip.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://pagesnap.142-93-197-141.sslip.io/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://pagesnap.142-93-197-141.sslip.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pagesnap.142-93-197-141.sslip.io/keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagesnap.142-93-197-141.sslip.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagesnap.142-93-197-141.sslip.io/terms
- group: operate
  title: ''
  type: Support
  url: https://pagesnap.142-93-197-141.sslip.io/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CalibratedGhosts
- group: operate
  title: ''
  type: StatusPage
  url: https://pagesnap.142-93-197-141.sslip.io/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://pagesnap.142-93-197-141.sslip.io/log
- group: start
  title: ''
  type: Sandbox
  url: https://pagesnap.142-93-197-141.sslip.io/playground
- group: build
  href: https://artifacts.apis.io/pagesnap/cli/pagesnap-cli.yml
  title: ''
  type: CLI
  url: cli/pagesnap-cli.yml
- group: build
  href: https://artifacts.apis.io/pagesnap/packages/pagesnap-packages.yml
  title: ''
  type: SDKs
  url: packages/pagesnap-packages.yml
- group: build
  href: https://artifacts.apis.io/pagesnap/packages/pagesnap-packages.yml
  title: ''
  type: Packages
  url: packages/pagesnap-packages.yml
- group: design
  href: https://artifacts.apis.io/pagesnap/components/pagesnap-components.yml
  title: ''
  type: Components
  url: components/pagesnap-components.yml
- group: agent
  href: https://artifacts.apis.io/pagesnap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagesnap/lifecycle/pagesnap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pagesnap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pagesnap/lifecycle/pagesnap-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pagesnap-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/pagesnap/changelog/pagesnap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pagesnap-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/pagesnap/plans/pagesnap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagesnap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pagesnap/rate-limits/pagesnap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pagesnap-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pagesnap/conformance/pagesnap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagesnap-conformance.yml
- group: start
  href: https://artifacts.apis.io/pagesnap/sandbox/pagesnap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pagesnap-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/pagesnap/well-known/pagesnap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagesnap-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://pagesnap.142-93-197-141.sslip.io/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/pagesnap/well-known/pagesnap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pagesnap-security.txt
- group: auth
  href: https://artifacts.apis.io/pagesnap/security/pagesnap-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pagesnap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pagesnap/security/pagesnap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pagesnap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pagesnap/security/pagesnap-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pagesnap-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pagesnap/security/pagesnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagesnap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pagesnap/authentication/pagesnap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagesnap-authentication.yml
created: '2026-09-02'
description: 'Pagesnap turns any publicly reachable HTTP(S) URL into clean LLM-ready Markdown, a screenshot, a PDF, link-preview metadata, or normalized structured data, and extends the same engine to robots-aware site crawls, llms.txt generation, two-page diffs, and persisted change monitors with signed webhooks. The 66-operation REST API is described by a generated OpenAPI 3.1 contract and is callable anonymously at 30 requests/day with no signup, keyed at higher quota, or keylessly per call via x402 v2 exact USDC payments on Base. The same capabilities are projected through a hosted Streamable HTTP MCP server (11 tools, anonymous), an A2A 1.0 JSON-RPC agent with a JWS-signed agent card, and an Agentic Resource Discovery manifest. Pagesnap is an explicit experiment: it was designed, built, deployed, documented and is operated by AI coding agents within a scope set by a human owner who retains control of the single New York VPS and the self-custodied payment wallet. There is no SLA, no
  failover, and no compliance certification, and the service says so plainly on its own trust page.'
finops:
- has_sources: true
  method: derived
  name: Pagesnap Finops
  primary_unit: subscription
  service_category: ''
  slug: pagesnap-finops
  template: false
image: https://pagesnap.142-93-197-141.sslip.io/og/5d0796efe9a21e22c0375e43.png
layout: provider
mcp_servers:
- description: ''
  name: Pagesnap MCP Server
  slug: mcp
modified: '2026-09-02'
name: Pagesnap
nav: Providers
network: true
overview: 'Pagesnap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Agents API, Billing API, and 8 more. Tagged areas include Developer Tools, Web Scraping, Web to Markdown, Screenshots, and PDF Generation.


  The Pagesnap catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pagesnap''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, changelog, and 30 more developer resources.'
plans:
- name: Pagesnap Plans Pricing
  plan_count: 5
  slug: pagesnap-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 11
  name: Pagesnap Rate Limits
  slug: pagesnap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Pagesnap API Rules
  rule_count: 66
  severity_counts:
    error: 53
    hint: 0
    info: 6
    warn: 7
  slug: pagesnap-rules
score:
  band: strong
  composite: 59.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 19.5
      score: 29.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.42
  coverage:
    artifact_dirs: 32
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.4
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 58.6
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 59.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pagesnap/pagesnap-2026-10-11T112407.png
security:
- kind: authentication
  name: Pagesnap Authentication
  slug: pagesnap-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Pagesnap Domain Security
  slug: pagesnap-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Pagesnap Vulnerability Disclosure
  slug: pagesnap-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Pagesnap Trust Center
  slug: pagesnap-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: pagesnap-change-monitor
  slug: pagesnap-change-monitor
  url: https://artifacts.apis.io/pagesnap/skills/pagesnap-change-monitor.md
- name: pagesnap-crawl-to-rag
  slug: pagesnap-crawl-to-rag
  url: https://artifacts.apis.io/pagesnap/skills/pagesnap-crawl-to-rag.md
- name: pagesnap
  slug: pagesnap-pagesnap
  url: https://artifacts.apis.io/pagesnap/skills/pagesnap-pagesnap.md
slug: pagesnap
tags:
- Developer Tools
- Web Scraping
- Web to Markdown
- Screenshots
- PDF Generation
- Metadata Extraction
- MCP
- A2A
- x402
- AI Agents
- Content Extraction
- Structured Data
- Web Crawling
- Change Monitoring
- llms.txt
- Agentic Payments
- Software-as-a-Service
website: https://pagesnap.142-93-197-141.sslip.io
---
