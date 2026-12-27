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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Scrapfly Agentic Access
  operation_count: 3
  slug: scrapfly-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: 'Capture screenshots of web pages with full-page or element-specific capture using CSS selectors. Supports JavaScript rendering, viewport configuration, and screenshot of dynamic content. The base URL '
  name: Scrapfly Screenshot API
  slug: screenshot-api
- description: AI-powered structured data extraction from HTML content. Supports template-based extraction, LLM prompt-driven extraction, and auto-extraction using predefined models for common content types.
  name: Scrapfly Extraction API
  slug: extraction-api
- description: Web crawling API (currently in early access) that enables crawling entire websites with advanced configuration for depth control and content filtering. Outputs in WARC format for comprehensive web arc
  name: Scrapfly Crawler API
  slug: crawler-api
- description: Headless browser automation API (currently in beta) compatible with Playwright, Puppeteer, and Selenium frameworks. Enables complex browser interactions, JavaScript execution, and file download captur
  name: Scrapfly Cloud Browser API
  slug: cloud-browser-api
- description: Official SDKs for Python, TypeScript, Go, Rust, and Scrapy with full feature coverage across every language including scrape, screenshot, extract, and crawl capabilities.
  name: Scrapfly SDKs
  slug: sdks
- baseURL: https://api.scrapfly.io
  baseurl_source: spec
  description: The Scraping API from Scrapfly — 1 operation(s) for scraping.
  name: Scrapfly Scraping API
  slug: scrapfly-scraping-api
- baseURL: https://api.scrapfly.io
  baseurl_source: spec
  description: The Screenshots API from Scrapfly — 1 operation(s) for screenshots.
  name: Scrapfly Screenshots API
  slug: scrapfly-screenshots-api
artifact_total: 26
collections:
- collection_type: open
  name: Scrapfly Scrape API
  slug: open-scrapfly-scrape
- collection_type: open
  name: Scrapfly Scrape Scraping API
  slug: open-scrapfly-scraping-api
- collection_type: open
  name: Scrapfly Scrape Scraping Screenshots API
  slug: open-scrapfly-screenshots-api
common:
- group: commercial
  href: https://artifacts.apis.io/scrapfly/plans/scrapfly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scrapfly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scrapfly/rate-limits/scrapfly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scrapfly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scrapfly/finops/scrapfly-finops.yml
  title: ''
  type: FinOps
  url: finops/scrapfly-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.scrapfly.io/
- group: other
  href: https://artifacts.apis.io/scrapfly/a2a/scrapfly-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/scrapfly-a2a.yml
- group: agent
  href: https://artifacts.apis.io/scrapfly/agentic-access/scrapfly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrapfly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scrapfly/security/scrapfly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scrapfly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scrapfly/security/scrapfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrapfly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scrapfly/authentication/scrapfly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scrapfly-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scrapfly
- group: build
  title: ''
  type: Integrations
  url: https://scrapfly.io/integration
- group: agent
  title: ''
  type: LlmsText
  url: https://scrapfly.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://scrapfly.io/blog/rss/
- group: operate
  title: ''
  type: Support
  url: mailto:sales@scrapfly.io
- group: other
  href: https://artifacts.apis.io/scrapfly/compliance/scrapfly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/scrapfly-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scrapfly/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scrapfly/scrapfly-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scrapfly/scrapfly-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scrapfly/scrapfly-openai-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.scrapfly.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://scrapfly.io/.well-known/agent-skills/index.json
created: '2025-02-08'
description: 'Scrapfly is a web scraping API platform that enables effortless collection of web data with battle-tested APIs that scale. It provides capabilities for scraping web pages, capturing screenshots, and extracting structured data with AI assistance to handle anti-bot measures and JavaScript rendering. One API key unlocks five APIs: Web Scraping (anti-bot unblocker), Cloud Browser (CDP), Screenshot, Extraction, and Crawler. Scrapfly operates globally with proxies across 190+ countries.'
examples:
- key_count: 2
  name: Scrapfly Scrape Url Example
  slug: scrapfly-scrape-url-example
finops:
- has_sources: true
  method: generated
  name: Scrapfly Finops
  primary_unit: ''
  service_category: Web Scraping / Data Extraction
  slug: scrapfly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Scrapfly Scrape Response
  property_count: 2
  slug: scrapfly-scrape-response
- name: ScrapeRequest
  property_count: 19
  slug: scrapfly-scraperequest
- name: ScrapeResponse
  property_count: 2
  slug: scrapfly-scraperesponse
json_structures:
- name: Scrapfly Scrape Request Structure
  property_count: 0
  slug: scrapfly-scrape-request-structure
- name: Scrapfly Structure
  property_count: 0
  slug: scrapfly-structure
jsonld:
- class_count: 0
  name: Scrapfly Context
  property_count: 15
  slug: scrapfly-context
layout: provider
modified: '2026-05-19'
name: Scrapfly
nav: Providers
network: true
overview: 'Scrapfly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Scraping API, Screenshots API, and 5 more. Tagged areas include Artificial Intelligence, Data Extraction, Screenshots, Web Scraping, and Proxies.


  The Scrapfly catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Scrapfly''s developer surface includes authentication, engineering blog, support, and 18 more developer resources.'
plans:
- name: Scrapfly Plans Pricing
  plan_count: 6
  slug: scrapfly-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 7
  name: Scrapfly Rate Limits
  slug: scrapfly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Scrapfly — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: scrapfly-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Scrapfly API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 5
  slug: scrapfly-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.21
  coverage:
    artifact_dirs: 23
    catalog_earned: 55.9
    catalog_earned_first_party: 0.0
    catalog_gap: 59.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 62.6
    developer_ergonomics: 34.2
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scrapfly/scrapfly-2026-06-20T193556.png
security:
- kind: authentication
  name: Scrapfly Authentication
  slug: scrapfly-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Scrapfly Domain Security
  slug: scrapfly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Scrapfly Trust Center
  slug: scrapfly-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: scrapfly
tags:
- Artificial Intelligence
- Data Extraction
- Screenshots
- Web Scraping
- Proxies
- Browser Automation
- A2A
website: https://www.scrapfly.io/
---
