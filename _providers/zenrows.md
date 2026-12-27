---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 76.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ZenRows Agentic Access
  operation_count: 2
  slug: zenrows-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 2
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
- baseURL: https://api.zenrows.com/v1
  baseurl_source: declared
  description: Plan, credits and concurrency for the calling key.
  name: ZenRows Account API
  slug: zenrows-account-api
- baseURL: https://api.zenrows.com/v1
  baseurl_source: declared
  description: Submit many URLs as one job and collect the results.
  name: ZenRows Batch API
  slug: zenrows-batch-api
- baseURL: https://api.zenrows.com/v1
  baseurl_source: declared
  description: Collect the URLs behind one start page, and each page's HTML when asked.
  name: ZenRows Crawl API
  slug: zenrows-crawl-api
- baseURL: https://api.zenrows.com/v1
  baseurl_source: declared
  description: Which domains Extract serves, and getting a new one prepared.
  name: ZenRows Extract API
  slug: zenrows-extract-api
- baseURL: https://api.zenrows.com/v1
  baseurl_source: declared
  description: Retrieve one page, optionally rendered, proxied, converted or extracted.
  name: ZenRows Fetch API
  slug: zenrows-fetch-api
- baseURL: https://api.zenrows.com/v1
  baseurl_source: declared
  description: Get a working key with no human in the loop.
  name: ZenRows Onboarding API
  slug: zenrows-onboarding-api
artifact_total: 31
asyncapis:
- description: ''
  name: Zenrows Webhooks
  slug: zenrows-webhooks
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
- group: design
  href: https://artifacts.apis.io/zenrows/conventions/zenrows-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zenrows-conventions.yml
- group: design
  href: https://artifacts.apis.io/zenrows/conventions/zenrows-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenrows-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/zenrows/finops/zenrows-finops.yml
  title: ''
  type: FinOps
  url: finops/zenrows-finops.yml
- group: operate
  href: https://artifacts.apis.io/zenrows/rate-limits/zenrows-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zenrows-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zenrows/rules/zenrows-rules.yml
  title: ''
  type: Spectral
  url: rules/zenrows-rules.yml
- group: design
  href: https://artifacts.apis.io/zenrows/rules/zenrows-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/zenrows-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/zenrows/json-ld/zenrows-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zenrows-context.jsonld
- group: design
  href: https://artifacts.apis.io/zenrows/vocabulary/zenrows-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zenrows-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zenrows/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zenrows/asyncapi/zenrows-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zenrows-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zenrows/data-model/zenrows-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zenrows-data-model.yml
- group: build
  href: https://artifacts.apis.io/zenrows/cli/zenrows-cli.yml
  title: ''
  type: CLI
  url: cli/zenrows-cli.yml
- group: operate
  href: https://artifacts.apis.io/zenrows/changelog/zenrows-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zenrows-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zenrows.com/legal/information-security-policy
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.zenrows.com/api-versioning.md
- group: design
  href: https://artifacts.apis.io/zenrows/lifecycle/zenrows-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zenrows-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zenrows/errors/zenrows-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zenrows-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zenrows/conformance/zenrows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zenrows-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zenrows/llms/zenrows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenrows-llms.txt
- group: other
  href: https://artifacts.apis.io/zenrows/a2a/zenrows-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zenrows-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zenrows/mcp/zenrows-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zenrows-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zenrows/well-known/zenrows-zenrows-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenrows-zenrows-security.txt
- group: auth
  href: https://artifacts.apis.io/zenrows/well-known/zenrows-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenrows-security.txt
- group: auth
  href: https://artifacts.apis.io/zenrows/well-known/zenrows-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenrows-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/zenrows/well-known/zenrows-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenrows-app-security.txt
- group: agent
  href: https://artifacts.apis.io/zenrows/well-known/zenrows-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenrows-well-known.yml
- group: other
  href: https://artifacts.apis.io/zenrows/hosts/zenrows-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zenrows-hosts.yml
- group: build
  href: https://artifacts.apis.io/zenrows/integrations/zenrows-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zenrows-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zenrows/vendors/zenrows-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zenrows-vendors.yml
- group: build
  href: https://artifacts.apis.io/zenrows/packages/zenrows-packages.yml
  title: ''
  type: Packages
  url: packages/zenrows-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zenrows.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zenrows.com/legal/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.zenrows.com/products/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zenrows.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.zenrows.com/media
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zenrows.com/first-steps/getting-started-guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zenrows.com/api-reference
- group: auth
  href: https://artifacts.apis.io/zenrows/security/zenrows-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zenrows-vulnerability-disclosure.yml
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
  title: MIT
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
- group: build
  title: ''
  type: Integrations
  url: https://docs.zenrows.com/integrations/overview
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/copilot-zenrows
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/cursor-zenrows
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/claude-zenrows
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/zenrows-integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/openclaw-zenrows
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/grok-zenrows
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zenrows/openai-zenrows
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.zenrows.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://zenrows.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-12-12'
  detail: OpenAPI spec URL returned JSON but could not be saved, and other spec endpoints were missing.
  evidence:
  - status: 200
    url: https://www.zenrows.com/openapi.json
  - status: 404
    url: https://api.zenrows.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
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
overview: 'ZenRows publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Universal Scraper API, Account API, Batch API, and 9 more. Tagged areas include Web Scraping, Data Extraction, Anti-Bot, Proxies, and Residential Proxies.


  The ZenRows catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  ZenRows'' developer surface includes CLI, changelog, getting-started guide, API reference, authentication, documentation, pricing, and 66 more developer resources.'
plans:
- name: ZenRows Plans Pricing
  plan_count: 6
  slug: zenrows-plans-pricing
random_paper: 32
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
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: base
      contribution: -5.94
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.58
  coverage:
    artifact_dirs: 41
    catalog_earned: 64.9
    catalog_earned_first_party: 12.0
    catalog_gap: 50.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 69.4
    developer_ergonomics: 65.6
    discoverability: 78.3
    operational_transparency: 40.5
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
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
- kind: vulnerability-disclosure
  name: ZenRows Vulnerability Disclosure
  slug: zenrows-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: zenrows-zenrows
  slug: zenrows-zenrows
  url: https://artifacts.apis.io/zenrows/skills/zenrows-zenrows.md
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
