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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Zenscrape Agentic Access
  operation_count: 2
  slug: zenscrape-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://app.zenscrape.com/api/v1
  baseurl_source: declared
  description: The Account API from Zenscrape — 1 operation(s) for account.
  name: Zenscrape Account API
  slug: zenscrape-account-api
- baseURL: https://app.zenscrape.com/api/v1
  baseurl_source: declared
  description: The Scrape API from Zenscrape — 1 operation(s) for scrape.
  name: Zenscrape Scrape API
  slug: zenscrape-scrape-api
artifact_total: 12
collections:
- collection_type: open
  name: Zenscrape Account API
  slug: open-zenscrape-account-api
- collection_type: open
  name: Zenscrape Account Scrape API
  slug: open-zenscrape-scrape-api
- collection_type: open
  name: Zenscrape API
  slug: open-zenscrape
common:
- group: agent
  href: https://artifacts.apis.io/zenscrape/agentic-access/zenscrape-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenscrape-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zenscrape/security/zenscrape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenscrape-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zenscrape/authentication/zenscrape-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenscrape-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenscrape
- group: company
  title: ''
  type: Website
  url: https://zenscrape.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.zenscrape.com/documentation
- group: commercial
  href: https://artifacts.apis.io/zenscrape/plans/zenscrape-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenscrape-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zenscrape/rate-limits/zenscrape-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zenscrape-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zenscrape/finops/zenscrape-finops.yml
  title: ''
  type: FinOps
  url: finops/zenscrape-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://zenscrape.com/feed/
created: '2026-06-20'
description: Zenscrape is a web scraping API that returns the rendered HTML of any target URL while handling proxy rotation, headless-browser JavaScript rendering, geotargeting, and Cloudflare protection. A single GET /get request fetches a page through a rotating pool of standard or premium residential proxies, with a /status endpoint for remaining credits and an HTTP proxy-mode interface for existing proxy-based clients.
finops:
- has_sources: true
  method: generated
  name: Zenscrape Finops
  primary_unit: ''
  service_category: Web Scraping and Data Extraction
  slug: zenscrape-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenscrape.png
layout: provider
modified: '2026-06-20'
name: Zenscrape
nav: Providers
network: true
overview: 'Zenscrape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Scrape API. Tagged areas include Web Scraping, Proxy, HTML, Data Extraction, and JavaScript Rendering.


  The Zenscrape catalog on APIs.io includes 1 Spectral governance ruleset.


  Zenscrape''s developer surface includes authentication, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Zenscrape Plans Pricing
  plan_count: 5
  slug: zenscrape-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Zenscrape Rate Limits
  slug: zenscrape-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Zenscrape API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: zenscrape-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 30.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 29.1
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
    score: 6.7
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/zenscrape/zenscrape-2026-06-20T201818.png
security:
- kind: authentication
  name: Zenscrape Authentication
  slug: zenscrape-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zenscrape Domain Security
  slug: zenscrape-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zenscrape
tags:
- Web Scraping
- Proxy
- HTML
- Data Extraction
- JavaScript Rendering
website: https://zenscrape.com/
---
