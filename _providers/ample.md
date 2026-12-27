---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ample/security/ample-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ample-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amplemeal.com
- group: company
  title: ''
  type: Blog
  url: https://amplemeal.com/blogs/home
- group: operate
  title: ''
  type: Support
  url: https://amplemeal.zendesk.com/
- group: start
  title: ''
  type: Login
  url: https://amplemeal.com/account/login
created: '2026-07-17'
description: Ample Foods is a nutrition company that makes single-serving meal-replacement shakes sold direct-to-consumer at amplemeal.com. Its lineup includes Ample Original, a low-carb meal shake with roughly 25g protein and 4g net carbs per 400-calorie serving, and Ample Recover, a higher-carb performance shake with about 31g protein and 33g carbs per 400-calorie serving, sold in ready-to-drink bottles and bulk canisters. Ample is a consumer packaged-goods brand running on a Shopify storefront; enrichment probing found no public developer API, OpenAPI specification, SDK, developer portal, or API reference. This profile is a portfolio lead backed by 500 Global and is retained as a company record with no API surface to enrich.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ample.png
layout: provider
modified: '2026-07-17'
name: Ample
nav: Providers
network: true
overview: 'Ample is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Food and Beverage, Health, and Meal Replacement.


  Ample''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ample/ample-2026-08-07T161342.png
security:
- kind: domain-security
  name: Ample Domain Security
  slug: ample-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ample
tags:
- Company
- Nutrition
- Food and Beverage
- Health
- Meal Replacement
- Consumer Packaged Goods
- E-Commerce
website: https://amplemeal.com
---
