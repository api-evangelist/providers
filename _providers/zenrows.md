---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ZenRows Agentic Access
  operation_count: 2
  slug: zenrows-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Cloud headless browser exposed over WebSocket at wss://browser.zenrows.com?apikey=KEY, compatible with Playwright, Puppeteer, and the underlying Chrome DevTools Protocol. Each session runs on the ZenR
  name: ZenRows Scraping Browser
  slug: scraping-browser
- description: 'HTTP and SOCKS5 residential proxy network with 55M+ IPs across 190+ countries, username/password authentication, country and world-region targeting (e.g. country-es for Spain), and sticky-session TTL '
  name: ZenRows Residential Proxies
  slug: residential-proxies
- description: Vertical, structured-data scraper endpoints for major commerce and real-estate sites, sharing the api.zenrows.com authentication and credit model. Covers Amazon (ASIN lookup, discovery), Google (searc
  name: ZenRows Scraper APIs
  slug: scraper-apis
- description: Official ZenRows Model Context Protocol server that exposes the scraping platform to AI assistants. Available as a remote hosted server at https://mcp.zenrows.com/mcp with OAuth bearer authentication,
  name: ZenRows MCP Server
  slug: mcp
- description: First-party SDKs that wrap the Universal Scraper API and Residential Proxies with automatic retries, exponential backoff, concurrency helpers, and ergonomic clients. Official SDKs ship for Python (pip
  name: ZenRows SDKs
  slug: sdks
- baseURL: https://api.zenrows.com/v1
  baseurl_source: spec
  description: Scrape any URL with anti-bot bypass and optional rendering.
  name: ZenRows Universal Scraper API
  slug: zenrows-universal-scraper-api
artifact_total: 22
collections:
- collection_type: postman
  name: ZenRows Universal Scraper API
  slug: postman-zenrows-universal-scraper-api
- collection_type: open
  name: ZenRows Universal Scraper API
  slug: open-zenrows-universal-scraper-api
- collection_type: open
  name: ZenRows Universal Scraper API
  slug: open-zenrows-universal-scraper
common:
- group: commercial
  href: https://artifacts.apis.io/zenrows/plans/zenrows-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenrows-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zenrows.com/blog/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ZenRows/zenrows-mcp/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/ZenRows/zenrows-mcp/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zenrows/overview
- group: agent
  href: https://artifacts.apis.io/zenrows/agentic-access/zenrows-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenrows-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zenrows/security/zenrows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenrows-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zenrows/authentication/zenrows-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenrows-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.zenrows.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zenrows.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ZenRows
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zenrows.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.zenrows.com/register
- group: start
  title: ''
  type: Login
  url: https://app.zenrows.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zenrows.com/blog
- group: other
  title: ''
  type: KnowledgeBase
  url: https://www.zenrows.com/knowledgehub
- group: operate
  title: ''
  type: Status
  url: https://status.zenrows.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://eu.intercom.news/zenrows
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.zenrows.com/api-error-codes
- group: commercial
  title: ''
  type: Legal
  url: https://www.zenrows.com/legal
- group: other
  title: ''
  type: ForbiddenSites
  url: https://docs.zenrows.com/forbidden-sites
- group: learn
  title: ''
  type: Academy
  url: https://docs.zenrows.com/zenrows-academy/introduction
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.zenrows.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenrows
- group: company
  title: ''
  type: XTwitter
  url: https://twitter.com/ZenRows
- group: commercial
  title: ''
  type: PlansAndPricing
  url: https://raw.githubusercontent.com/api-evangelist/zenrows/refs/heads/main/plans/zenrows-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/zenrows/refs/heads/main/rate-limits/zenrows-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/zenrows/refs/heads/main/finops/zenrows-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/zenrows/refs/heads/main/vocabulary/zenrows-vocabulary.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/cli
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/copilot-zenrows
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/cursor-zenrows
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/claude-zenrows
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/zenrows-integrations
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/openclaw-zenrows
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/grok-zenrows
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/zenrows/openai-zenrows
- group: agent
  title: ''
  type: AgentSkills
  url: https://www.zenrows.com/.well-known/agent-skills/index.json
- group: agent
  title: ''
  type: AgentSkills
  url: https://zenrows.com/.well-known/agent-skills/index.json
created: '2026-05-25'
description: 'ZenRows is a Spanish web scraping platform headquartered in Madrid that lets developers collect public web data at scale without managing proxies, browsers, or CAPTCHAs. A single API key unlocks four products against a shared 55M+ residential IP pool across 190+ countries: the Universal Scraper API (HTTP scrape with JS rendering, anti-bot bypass, screenshots, CSS/AI extraction, and PDF/markdown output), the Scraping Browser (cloud Playwright/Puppeteer/CDP browser over WebSocket), Residential Proxies (HTTP/SOCKS5 with sticky sessions and country targeting), and a set of vertical Scraper APIs for Amazon, Google, Walmart, Zillow, and Idealista. ZenRows also ships first-party Python, Node.js, and Go SDKs, a Scrapy middleware, deep integrations across Playwright, Puppeteer, Selenium, Scrapy, LangChain, LlamaIndex, OpenAI Agents SDK, Zapier, n8n, Make, Pipedream, Node-RED, MuleSoft, Clay, and an official MCP server (hosted at https://mcp.zenrows.com/mcp and as @zenrows/mcp on npm)
  exposing scrape and 30+ browser automation tools to AI agents.'
examples:
- key_count: 2
  name: ZenRows Scrape Url Example
  slug: zenrows-scrape-url-example
finops:
- has_sources: true
  method: generated
  name: ZenRows Finops
  primary_unit: ''
  service_category: Web Scraping / Data Extraction
  slug: zenrows-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenrows.png
json_schemas:
- name: ZenRows Universal Scraper API Response
  property_count: 12
  slug: zenrows-scrape-response
json_structures:
- name: ZenRows Scrape Request Structure
  property_count: 24
  slug: zenrows-scrape-request-structure
jsonld:
- class_count: 0
  name: Zenrows Context
  property_count: 19
  slug: zenrows-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.zenrows.com over HTTP.
  name: ZenRows MCP Server
  slug: zenrows
modified: '2026-10-06'
name: ZenRows
nav: Providers
network: true
overview: 'ZenRows publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Universal Scraper API, and 5 more. Tagged areas include Web Scraping, Data Extraction, Anti-Bot, Proxies, and Residential Proxies.


  The ZenRows catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ZenRows'' developer surface includes authentication, documentation, pricing, signup flow, engineering blog, status page, changelog, and 32 more developer resources.'
plans:
- name: ZenRows Plans Pricing
  plan_count: 8
  slug: zenrows-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 12
  name: ZenRows Rate Limits
  slug: zenrows-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ZenRows — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: zenrows-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: ZenRows API Rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 3
  slug: zenrows-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: base
      contribution: -3.74
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.16
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.1
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 62.6
    developer_ergonomics: 30.7
    discoverability: 66.7
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  open_source:
    applies: true
    score: 0.0
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zenrows/zenrows-2026-06-20T201820.png
security:
- kind: authentication
  name: ZenRows Authentication
  slug: zenrows-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ZenRows Domain Security
  slug: zenrows-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zenrows
tags:
- Web Scraping
- Data Extraction
- Anti-Bot
- Proxies
- Residential Proxies
- Browser Automation
- Screenshots
- CAPTCHA
- Artificial Intelligence
- MCP
- Spain
website: https://www.zenrows.com/
---
