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
- description: Food, grocery, parcel and courier delivery API as described on the pricing page.
  name: beU Delivery API
  slug: beu-delivery-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/beu-delivery/hosts/beu-delivery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beu-delivery-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beudelivery.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beudelivery.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://beudelivery.com/pricing/
- group: auth
  href: https://artifacts.apis.io/beu-delivery/security/beu-delivery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beu-delivery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beudelivery.com/
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: timeout
    url: https://api.beudelivery.com/openapi.json
  - status: 404
    url: https://beudelivery.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: beU Delivery is a fast, reliable food, grocery, parcel and courier delivery service operating in Addis Ababa, Ethiopia. It offers same‑day delivery of meals, groceries, medicines and packages, promising delivery times as quick as 59 minutes and serving over 700,000 users.
layout: provider
modified: '2026-12-10'
name: beU Delivery
nav: Providers
network: true
overview: 'beU Delivery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Delivery, Food, Grocery, Couriers, and Ethiopia.


  beU Delivery''s developer surface includes pricing and 5 more developer resources.'
plans:
- name: beU Delivery Plans Pricing
  plan_count: 0
  slug: beu-delivery-plans-pricing
random_paper: 29
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ethiopia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: beU Delivery Domain Security
  slug: beu-delivery-domain-security
  summary_line: TLSv1.3
slug: beu-delivery
tags:
- Delivery
- Food
- Grocery
- Couriers
- Ethiopia
website: https://beudelivery.com/
---
