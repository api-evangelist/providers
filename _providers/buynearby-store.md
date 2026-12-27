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
api_count: 1
apis:
- description: Public API reference for BuyNearby platform
  name: BuyNearby API
  slug: buynearby-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/buynearby-store/llms/buynearby-store-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buynearby-store-llms.txt
- group: agent
  href: https://artifacts.apis.io/buynearby-store/well-known/buynearby-store-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buynearby-store-well-known.yml
- group: other
  href: https://artifacts.apis.io/buynearby-store/hosts/buynearby-store-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buynearby-store-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buynearby.store/terms-of-service.php
- group: start
  title: ''
  type: SignUp
  url: https://buynearby.store/auth/register.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buynearby.store/privacy-policy.php
- group: company
  title: ''
  type: Blog
  url: https://buynearby.store/blog
- group: auth
  href: https://artifacts.apis.io/buynearby-store/security/buynearby-store-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buynearby-store-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buynearby.store/
- group: commercial
  href: https://artifacts.apis.io/buynearby-store/terms/buynearby-store-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buynearby-store-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buynearby-store/privacy/buynearby-store-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buynearby-store-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buynearby-store/eligibility/buynearby-store-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buynearby-store-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buynearby-store/ai-preferences/buynearby-store-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buynearby-store-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buynearby-store/data-license/buynearby-store-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buynearby-store-data-license.yml
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC spec discovered despite public API reference page.
  evidence:
  - status: 404
    url: https://api.buynearby.store/openapi.json
  - status: 404
    url: https://api.buynearby.store/openapi.yaml
  - status: 404
    url: https://api.buynearby.store/swagger.json
  - status: 404
    url: https://api.buynearby.store/v1/openapi.json
  - status: 404
    url: https://api.buynearby.store/api-docs
  - status: 404
    url: https://api.buynearby.store/docs
  - status: 404
    url: https://api.buynearby.store/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: BuyNearby is a same‑day local delivery service based in Calgary, connecting customers with neighbourhood grocery and essential stores. It enables shoppers to order groceries, household items and more online, supporting local businesses while providing fast, convenient delivery. The platform offers a marketplace for local retailers and a seamless ordering experience for consumers, emphasizing community support and rapid fulfillment.
image: https://buynearby.store/logo_192.png
layout: provider
modified: '2026-11-03'
name: BuyNearby
nav: Providers
network: true
overview: 'BuyNearby is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, Grocery, Calgary, and Marketplace.


  BuyNearby''s developer surface includes signup flow, engineering blog, and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BuyNearby Domain Security
  slug: buynearby-store-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buynearby-store
tags:
- Company
- Delivery
- Grocery
- Calgary
- Marketplace
- Local Business
website: https://buynearby.store/
---
