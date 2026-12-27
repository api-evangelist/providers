---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/enel/plans/enel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enel-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/enel/hosts/enel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enel-hosts.yml
- group: other
  href: https://artifacts.apis.io/enel/vendors/enel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enel-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enel.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enel.com/media/explore/search-press-releases/press/2016/09/price-set-for-public-tender-offer-that-enel-subsidiary-enersis-americas-will-launch-for-endesa-americas-free-float
- group: company
  title: ''
  type: Newsroom
  url: https://www.enel.com/media/explore/search-news
- group: auth
  href: https://artifacts.apis.io/enel/security/enel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enel.com
- group: other
  href: https://artifacts.apis.io/enel/privacy/enel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enel-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.enel.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Enel is a multinational energy company and one of the world’s leading integrated electricity and gas operators. It focuses on renewable energy, digital innovation, and sustainability, providing electricity and gas to millions of customers worldwide. Enel operates in over 30 countries, invests heavily in clean energy projects, and drives digital transformation across its services.
layout: provider
modified: '2026-10-13'
name: Enel
nav: Providers
network: true
overview: 'Enel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Utilities, Renewables, and Technology.


  Enel''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: Enel Plans Pricing
  plan_count: 1
  slug: enel-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.09
      facet: regulatory
      mean: 13.2
      score: 5.9
      weight: 0.15
    base: 12.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enel/enel-2026-11-03T131520.png
security:
- kind: domain-security
  name: Enel Domain Security
  slug: enel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enel
tags:
- Company
- Energy
- Utilities
- Renewables
- Technology
- Italy
website: https://www.enel.com
---
