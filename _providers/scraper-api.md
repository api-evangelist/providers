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
  dimensions:
    agent_card: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ScraperAPI Agentic Access
  operation_count: 4
  slug: scraper-api-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: ScraperAPI is a web scraping API that manages proxies, browsers, and CAPTCHAs to extract HTML from any web page with a simple API call.
  name: ScraperAPI
  slug: scraper-api
- baseURL: https://api.scraperapi.com
  baseurl_source: spec
  description: The Structured API from ScraperAPI — 2 operation(s) for structured.
  name: ScraperAPI Structured API
  slug: scraper-api-structured-api
- baseURL: https://api.scraperapi.com
  baseurl_source: spec
  description: The Sync API from ScraperAPI — 1 operation(s) for sync.
  name: ScraperAPI Sync API
  slug: scraper-api-sync-api
artifact_total: 13
collections:
- collection_type: open
  name: Scraper Structured API
  slug: open-scraper-api-structured-api
- collection_type: open
  name: Scraper Structured Sync API
  slug: open-scraper-api-sync-api
- collection_type: open
  name: ScraperAPI
  slug: open-scraper-api
common:
- group: commercial
  href: https://artifacts.apis.io/scraper-api/plans/scraper-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scraper-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scraper-api/rate-limits/scraper-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scraper-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scraper-api/finops/scraper-api-finops.yml
  title: ''
  type: FinOps
  url: finops/scraper-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/scraper-api/agentic-access/scraper-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scraper-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scraper-api/security/scraper-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scraper-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scraper-api/authentication/scraper-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scraper-api-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scraperapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scraperapi
- group: company
  title: ''
  type: Website
  url: https://www.scraperapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scraperapi.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.scraperapi.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://scraperapi.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.scraperapi.com/feed/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scraperapi/scraperapi-skills
created: '2026-03-29'
description: ScraperAPI is a web scraping API that manages proxies, browsers, and CAPTCHAs to extract HTML from any web page with a simple API call.
finops:
- has_sources: false
  method: generated
  name: ScraperAPI Finops
  primary_unit: request
  service_category: API
  slug: scraper-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scraper-api.png
layout: provider
modified: '2026-08-08'
name: ScraperAPI
nav: Providers
network: true
overview: 'ScraperAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Structured API, Sync API, and 1 more. Tagged areas include Data Extraction, Proxies, and Web Scraping.


  The ScraperAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  ScraperAPI''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: ScraperAPI Plans Pricing
  plan_count: 3
  slug: scraper-api-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: ScraperAPI Rate Limits
  slug: scraper-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ScraperAPI API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: scraper-api-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.21
  coverage:
    artifact_dirs: 17
    catalog_earned: 32.5
    catalog_earned_first_party: 0.0
    catalog_gap: 82.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 41.2
    discoverability: 46.4
    operational_transparency: 11.9
  previous_composite: 27.2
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scraper-api/scraper-api-2026-06-20T193553.png
security:
- kind: authentication
  name: ScraperAPI Authentication
  slug: scraper-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ScraperAPI Domain Security
  slug: scraper-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scraper-api
tags:
- Data Extraction
- Proxies
- Web Scraping
website: https://www.scraperapi.com/
---
