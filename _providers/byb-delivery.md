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
api_count: 1
apis:
- description: Public API for BYB Delivery logistics services
  name: BYB Delivery API
  slug: byb-delivery-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/byb-delivery/llms/byb-delivery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/byb-delivery-llms.txt
- group: other
  href: https://artifacts.apis.io/byb-delivery/hosts/byb-delivery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/byb-delivery-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://byb.delivery/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://byb.delivery/privacy/
- group: start
  title: ''
  type: Login
  url: https://customer.byb.delivery/login
- group: auth
  href: https://artifacts.apis.io/byb-delivery/security/byb-delivery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byb-delivery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://byb.delivery/
- group: commercial
  href: https://artifacts.apis.io/byb-delivery/terms/byb-delivery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/byb-delivery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/byb-delivery/privacy/byb-delivery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/byb-delivery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/byb-delivery/eligibility/byb-delivery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/byb-delivery-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/byb-delivery/ai-preferences/byb-delivery-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/byb-delivery-ai-preferences.yml
created: '2026-11-03'
description: Big Yellow Box (BYB) Delivery offers real-time tracking, secure deliveries, and customized logistics solutions across Accra, Ghana. It provides reliable courier services for businesses, featuring fast shipping, secure handling, and a user-friendly platform for managing shipments and logistics needs.
image: https://byb.delivery/images/photos/hero.jpg
layout: provider
modified: '2026-11-03'
name: Big Yellow Box Delivery
nav: Providers
network: true
overview: Big Yellow Box Delivery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Delivery, Ghana, Couriers, and Business.
random_paper: 30
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ghana
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Big Yellow Box Delivery Domain Security
  slug: byb-delivery-domain-security
  summary_line: TLSv1.3 · HSTS
slug: byb-delivery
tags:
- Logistics
- Delivery
- Ghana
- Couriers
- Business
website: https://byb.delivery/
---
