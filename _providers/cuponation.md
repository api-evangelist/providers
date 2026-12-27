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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cuponation/well-known/cuponation-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cuponation-security.txt
- group: agent
  href: https://artifacts.apis.io/cuponation/well-known/cuponation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuponation-well-known.yml
- group: other
  href: https://artifacts.apis.io/cuponation/hosts/cuponation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cuponation-hosts.yml
- group: other
  href: https://artifacts.apis.io/cuponation/vendors/cuponation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cuponation-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atolls.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://atolls.com/insights/category/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.global-savings-group.com/about-us/management/
- group: auth
  href: https://artifacts.apis.io/cuponation/security/cuponation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuponation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atolls.com
created: '2026-10-22'
description: Cuponation, now operating under the Atolls brand, provides digital shopping destinations that help consumers make smart spending decisions across multiple markets. It runs e‑commerce platforms such as MyDealz, Hotukdeals, Coupons.com, iGraal and others, reaching billions of purchase journeys annually. The company, part of Global Savings Group, rebranded to Atolls in 2026, offering a suite of cashback and coupon services worldwide.
image: https://atolls.com/wp-content/uploads/2024/09/Atolls_Logo_LinkedIn_768x768@2x.png
layout: provider
modified: '2026-10-22'
name: Cuponation
nav: Providers
network: true
overview: Cuponation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Cashback, Coupons, and Digital Shopping.
random_paper: 8
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 9.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cuponation/cuponation-2026-11-03T125811.png
security:
- kind: domain-security
  name: Cuponation Domain Security
  slug: cuponation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cuponation
tags:
- Company
- E-Commerce
- Cashback
- Coupons
- Digital Shopping
website: https://atolls.com
---
