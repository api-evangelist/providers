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
  band: agent-aware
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
    error_semantics: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GNews Agentic Access
  operation_count: 2
  slug: gnews-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://gnews.io/api/v4
  baseurl_source: declared
  description: The Headlines API from GNews — 1 operation(s) for headlines.
  name: GNews Headlines API
  slug: gnews-headlines-api
- baseURL: https://gnews.io/api/v4
  baseurl_source: declared
  description: The Search API from GNews — 1 operation(s) for search.
  name: GNews Search API
  slug: gnews-search-api
artifact_total: 12
collections:
- collection_type: open
  name: GNews Headlines API
  slug: open-gnews-headlines-api
- collection_type: open
  name: GNews Headlines Search API
  slug: open-gnews-search-api
- collection_type: open
  name: GNews API
  slug: open-gnews
common:
- group: commercial
  href: https://artifacts.apis.io/gnews/plans/gnews-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gnews-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gnews/rate-limits/gnews-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gnews-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gnews/finops/gnews-finops.yml
  title: ''
  type: FinOps
  url: finops/gnews-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://gnews.io/blog
- group: agent
  href: https://artifacts.apis.io/gnews/agentic-access/gnews-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gnews-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gnews/security/gnews-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnews-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gnews/authentication/gnews-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gnews-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gnews
- group: company
  title: ''
  type: Website
  url: https://gnews.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gnews.io/
- group: start
  title: ''
  type: Signup
  url: https://gnews.io/#register
- group: commercial
  title: ''
  type: Pricing
  url: https://gnews.io/#pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://gnews.io/llms.txt
created: '2025-02-09'
description: A REST News API to search current and historical articles and retrieve trending news in over 22 languages across 30 countries from 60,000+ sources.
finops:
- has_sources: false
  method: generated
  name: GNews Finops
  primary_unit: request
  service_category: API
  slug: gnews-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gnews.png
layout: provider
modified: '2026-10-06'
name: GNews
nav: Providers
network: true
overview: 'GNews publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Headlines API and Search API. Tagged areas include Articles, Headlines, News, and Search.


  The GNews catalog on APIs.io includes 1 Spectral governance ruleset.


  GNews'' developer surface includes engineering blog, authentication, documentation, signup flow, pricing, and 8 more developer resources.'
plans:
- name: GNews Plans Pricing
  plan_count: 3
  slug: gnews-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: GNews Rate Limits
  slug: gnews-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: GNews API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: gnews-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 33.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 61.5
    developer_ergonomics: 29.1
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gnews/gnews-2026-06-20T181935.png
security:
- kind: authentication
  name: GNews Authentication
  slug: gnews-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GNews Domain Security
  slug: gnews-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gnews
tags:
- Articles
- Headlines
- News
- Search
website: https://gnews.io/
---
