---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Live REST API serving grocery store and product data to Freshop-powered storefronts. Numeric path versioning (/1/, /2/); app_key query-parameter authentication; flat JSON error envelope.
  name: Freshop API
  slug: freshop-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://freshop.com
- group: operate
  title: ''
  type: Support
  url: https://freshop.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ncr.com/privacy
- group: agent
  href: https://artifacts.apis.io/freshop/well-known/freshop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freshop-well-known.yml
- group: auth
  href: https://artifacts.apis.io/freshop/security/freshop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshop-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/freshop/llms/freshop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freshop-llms.txt
created: '2026-07-17'
description: Freshop is an eCommerce platform purpose-built for grocery and specialty retail, now part of NCR Voyix. It powers branded online storefronts, mobile shopping, order fulfillment, pickup, and delivery for independent and regional grocers, and integrates third-party services for loyalty, coupons, email, SMS, and fulfillment. Freshop exposes a live REST API at api.freshop.com that serves store and product data to Freshop-powered storefronts and apps, authenticated with an application key (app_key) query-string parameter and versioned by a numeric path segment.
image: https://freshop.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Freshop
nav: Providers
network: true
overview: 'Freshop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, E-Commerce, Retail, and Online Shopping.


  Freshop''s developer surface includes support and 5 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freshop/freshop-2026-07-25T215203.png
security:
- kind: authentication
  name: Freshop Authentication
  slug: freshop-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Freshop Domain Security
  slug: freshop-domain-security
  summary_line: TLSv1.3 · HSTS
slug: freshop
tags:
- Company
- Grocery
- E-Commerce
- Retail
- Online Shopping
- Fulfillment
- Delivery
- NCR Voyix
website: https://freshop.com
---
