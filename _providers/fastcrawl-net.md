---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: near-conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: fastcrawl-net Agentic Access
  operation_count: 38
  slug: fastcrawl-net-agentic-access
  summary_line: 38 operations · 26 acting
api_count: 1
apis:
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Batch API from fastcrawl-net — 2 operation(s) for batch.
  name: fastcrawl-net Batch API
  phrasing_intents:
  - id: batchExtract
    intent: Extract structured data from up to 25 URLs
    question: How do I run one prompt and schema over a batch of URLs?
  - id: batchScrape
    intent: Scrape up to 50 URLs in parallel
    question: Can I scrape up to 50 URLs at once?
  phrasing_ops: 2
  slug: fastcrawl-net-batch-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Crawl API from fastcrawl-net — 1 operation(s) for crawl.
  name: fastcrawl-net Crawl API
  phrasing_intents:
  - id: crawl
    intent: Start a web crawl
    question: How do I crawl a website for its pages?
  phrasing_ops: 1
  slug: fastcrawl-net-crawl-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Email API from fastcrawl-net — 1 operation(s) for email.
  name: fastcrawl-net Email API
  phrasing_intents:
  - id: verifyEmail
    intent: Check whether an email address is deliverable
    question: Is this email address actually deliverable to a real mailbox?
  phrasing_ops: 1
  slug: fastcrawl-net-email-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Extract API from fastcrawl-net — 1 operation(s) for extract.
  name: fastcrawl-net Extract API
  phrasing_intents:
  - id: extract
    intent: Extract schema from a URL
    question: How do I get the schema of a web page from its URL?
  phrasing_ops: 1
  slug: fastcrawl-net-extract-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from fastcrawl-net — 1 operation(s) for health.
  name: fastcrawl-net Health API
  phrasing_intents:
  - id: health
    intent: Check liveness
    question: Is the Fastcrawl service up?
  phrasing_ops: 1
  slug: fastcrawl-net-health-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Image API from fastcrawl-net — 1 operation(s) for image.
  name: fastcrawl-net Image API
  phrasing_intents:
  - id: image
    intent: Render HTML and CSS to a PNG
    question: How do I turn an HTML page with CSS into a hosted PNG image?
  phrasing_ops: 1
  slug: fastcrawl-net-image-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Map API from fastcrawl-net — 1 operation(s) for map.
  name: fastcrawl-net Map API
  phrasing_intents:
  - id: map
    intent: Discover URLs from a seed
    question: How do I find URLs starting from a seed page?
  phrasing_ops: 1
  slug: fastcrawl-net-map-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Me API from fastcrawl-net — 1 operation(s) for me.
  name: fastcrawl-net Me API
  phrasing_intents:
  - id: me
    intent: Get my current account
    question: Which account am I authenticated as?
  phrasing_ops: 1
  slug: fastcrawl-net-me-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Monitors API from fastcrawl-net — 1 operation(s) for monitors.
  name: fastcrawl-net Monitors API
  phrasing_intents:
  - id: listMonitors
    intent: List monitors
    question: Which monitors are set up on my account?
  - id: createMonitor
    intent: Create a monitor
    question: How do I add a new monitor?
  phrasing_ops: 2
  slug: fastcrawl-net-monitors-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Parse API from fastcrawl-net — 1 operation(s) for parse.
  name: fastcrawl-net Parse API
  phrasing_intents:
  - id: parse
    intent: Convert a PDF to markdown
    question: How do I turn a PDF into clean markdown text?
  phrasing_ops: 1
  slug: fastcrawl-net-parse-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Pdf API from fastcrawl-net — 1 operation(s) for pdf.
  name: fastcrawl-net PDF API
  phrasing_intents:
  - id: pdf
    intent: Capture a web page as a PDF
    question: How do I turn a web page into a PDF?
  phrasing_ops: 1
  slug: fastcrawl-net-pdf-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Scrape API from fastcrawl-net — 1 operation(s) for scrape.
  name: fastcrawl-net Scrape API
  phrasing_intents:
  - id: scrape
    intent: Convert a URL to markdown
    question: How do I turn a web page into markdown?
  phrasing_ops: 1
  slug: fastcrawl-net-scrape-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Screenshot API from fastcrawl-net — 1 operation(s) for screenshot.
  name: fastcrawl-net Screenshot API
  phrasing_intents:
  - id: screenshot
    intent: Take a PNG screenshot of a web page
    question: Can I capture a full-page PNG screenshot of a URL?
  phrasing_ops: 1
  slug: fastcrawl-net-screenshot-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Search API from fastcrawl-net — 1 operation(s) for search.
  name: fastcrawl-net Search API
  phrasing_intents:
  - id: search
    intent: Search the web and get page content
    question: How do I get the first few pages of a web search back as markdown?
  phrasing_ops: 1
  slug: fastcrawl-net-search-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Usage API from fastcrawl-net — 1 operation(s) for usage.
  name: fastcrawl-net Usage API
  phrasing_intents:
  - id: usage
    intent: Get credit usage
    question: How much of my FastCrawl credit have I used?
  phrasing_ops: 1
  slug: fastcrawl-net-usage-api
- baseURL: https://fastcrawl.net/api/v1
  baseurl_source: declared
  description: The Webhooks API from fastcrawl-net — 2 operation(s) for webhooks.
  name: fastcrawl-net Webhooks API
  phrasing_intents:
  - id: webhookSecret
    intent: Get the webhook signing secret
    question: Where do I find the secret used to sign my Fastcrawl webhooks?
  - id: rotateWebhookSecret
    intent: Rotate the webhook signing secret
    question: How do I rotate the webhook signing secret so old deliveries stop verifying?
  phrasing_ops: 2
  slug: fastcrawl-net-webhooks-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/fastcrawl-net/capabilities/fastcrawl-net-capability-edges.yml
  title: fastcrawl-net Business Capability Map
  type: CapabilityMap
  url: capabilities/fastcrawl-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastcrawl-net/agentic-access/fastcrawl-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastcrawl-net-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fastcrawl-net/rate-limits/fastcrawl-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastcrawl-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastcrawl-net/plans/fastcrawl-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastcrawl-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fastcrawl-net/rules/fastcrawl-net-rules.yml
  title: ''
  type: Spectral
  url: rules/fastcrawl-net-rules.yml
- group: agent
  href: https://artifacts.apis.io/fastcrawl-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/fastcrawl-net/cli/fastcrawl-net-cli.yml
  title: ''
  type: CLI
  url: cli/fastcrawl-net-cli.yml
- group: auth
  href: https://artifacts.apis.io/fastcrawl-net/authentication/fastcrawl-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastcrawl-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/fastcrawl-net/lifecycle/fastcrawl-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fastcrawl-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fastcrawl-net/errors/fastcrawl-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastcrawl-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastcrawl-net/conformance/fastcrawl-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastcrawl-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastcrawl-net/llms/fastcrawl-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastcrawl-net-llms.txt
- group: other
  href: https://artifacts.apis.io/fastcrawl-net/a2a/fastcrawl-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fastcrawl-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fastcrawl-net/well-known/fastcrawl-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastcrawl-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastcrawl-net/hosts/fastcrawl-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastcrawl-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastcrawl-net/vendors/fastcrawl-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastcrawl-net-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://fastcrawl.net/status/
- group: auth
  href: https://artifacts.apis.io/fastcrawl-net/security/fastcrawl-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastcrawl-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastcrawl.net/
- group: docs
  title: ''
  type: Documentation
  url: https://fastcrawl.net/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fastcrawl.net/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fastcrawl.net/docs
- group: company
  title: ''
  type: Blog
  url: https://fastcrawl.net/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://fastcrawl.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastcrawl.net/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastcrawl.net/privacy/
- group: start
  title: ''
  type: SignUp
  url: https://fastcrawl.net/app
- group: commercial
  href: https://artifacts.apis.io/fastcrawl-net/terms/fastcrawl-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastcrawl-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fastcrawl-net/privacy/fastcrawl-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fastcrawl-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fastcrawl-net/eligibility/fastcrawl-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fastcrawl-net-eligibility.yml
created: '2026-10-30'
description: Fastcrawl provides a powerful web scraping API designed for AI agents and developers. It renders any page, including JavaScript-heavy sites, and returns clean, LLM‑ready markdown or structured JSON. The service offers both REST and MCP endpoints with a single API key, featuring endpoints for scraping, searching, screenshot capture, PDF extraction, and content transformation. Pricing starts at $5 per month, making it a cost‑effective alternative to Firecrawl. Fastcrawl emphasizes fast, reliable extraction with built‑in error handling, rate‑limit awareness, and no charge for failed calls. The platform aims to simplify data acquisition for AI training, automation, and content aggregation workflows.
finops:
- has_sources: true
  method: derived
  name: fastcrawl-net Finops
  primary_unit: ''
  service_category: ''
  slug: fastcrawl-net-finops
  template: true
image: https://fastcrawl.net/og.png
layout: provider
modified: '2026-10-30'
name: fastcrawl-net
nav: Providers
network: true
overview: 'fastcrawl-net publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Batch API, Crawl API, Email API, and 13 more. Tagged areas include Web Scraping, Artificial Intelligence, Content Extraction, REST API, and MCP.


  The fastcrawl-net catalog on APIs.io includes 1 Spectral governance ruleset.


  fastcrawl-net''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: fastcrawl-net Plans Pricing
  plan_count: 2
  slug: fastcrawl-net-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: fastcrawl-net Rate Limits
  slug: fastcrawl-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: fastcrawl-net API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: fastcrawl-net-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.86
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 48.6
    developer_ergonomics: 57.4
    discoverability: 73.2
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fastcrawl-net/fastcrawl-net-2026-11-03T131900.png
security:
- kind: authentication
  name: fastcrawl-net Authentication
  slug: fastcrawl-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fastcrawl-net Domain Security
  slug: fastcrawl-net-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: scrape
  slug: fastcrawl-net-scrape-skill
  url: https://artifacts.apis.io/fastcrawl-net/skills/fastcrawl-net-scrape-skill.md
slug: fastcrawl-net
tags:
- Web Scraping
- Artificial Intelligence
- Content Extraction
- REST API
- MCP
website: https://fastcrawl.net/
---
