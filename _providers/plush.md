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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/plush/security/plush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plush-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plush.shop
- group: company
  title: ''
  type: About
  url: https://www.plush.shop/about
- group: operate
  title: ''
  type: Support
  url: https://www.plush.shop/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plush.shop/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plush.shop/policy
- group: start
  title: ''
  type: Login
  url: https://www.plush.shop/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plushshopping/
- group: commercial
  href: https://artifacts.apis.io/plush/terms/plush-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plush-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plush/privacy/plush-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plush-privacy-policy.yml
created: '2026-07-17'
description: Plush is an AI-powered fashion discovery and shopping platform at plush.shop that lets shoppers describe what they want in natural language and returns curated results from trusted and emerging brands. Rather than rigid keyword search, Plush matches on mood, aesthetic, and intent, layering image search, smart real-time filters, influencer edit collections, and wishlists on top of its proprietary AI curation. Founded by Chang Liu (CEO) and Ying Zhu (CTO) — who met through Y Combinator's co-founder matching — Plush is backed by the Anthemis Female Innovators Lab Fund and the Oxford Seed Fund. It is a consumer-facing web application; no public developer API is published at this time.
image: https://www.plush.shop/favicon.ico
layout: provider
modified: '2026-07-20'
name: Plush
nav: Providers
network: true
overview: 'Plush is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Retail, E-Commerce, and Artificial Intelligence.


  Plush''s developer surface includes support and 9 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 13.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plush/plush-2026-09-02T151551.png
security:
- kind: domain-security
  name: Plush Domain Security
  slug: plush-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plush
tags:
- Company
- Fashion
- Retail
- E-Commerce
- Artificial Intelligence
- Search
- Shopping
- Consumer
website: https://www.plush.shop
---
