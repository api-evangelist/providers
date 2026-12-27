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
- description: API reference for El Cheff point‑of‑sale system as described on the Software documentation page.
  name: El Cheff API
  slug: el-cheff-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/elcheff-com-mx/hosts/elcheff-com-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elcheff-com-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/elcheff-com-mx/vendors/elcheff-com-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elcheff-com-mx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elcheff-com-mx/security/elcheff-com-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elcheff-com-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elcheff.com.mx/
- group: docs
  title: ''
  type: Documentation
  url: https://elcheff.com.mx/software/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://elcheff.com.mx/acerca/index.html
- group: operate
  title: ''
  type: Contact
  url: https://elcheff.com.mx/contacto/index.html
created: '2026-11-06'
description: El Cheff is a Mexican company founded in 1987 that designs integrated point‑of‑sale software and equipment for restaurant administration and operation. Their solution supports salons, fast‑food, delivery, accounting, loyalty, and more, serving clients across Mexico, the United States and Latin America. Over 30 years of experience make them a leading POS provider in the region, offering cloud‑based and on‑premise options for restaurants of all sizes.
layout: provider
modified: '2026-11-06'
name: El Cheff
nav: Providers
network: true
overview: 'El Cheff is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Point-of-Sale, Restaurant, Software, Mexico, and Software-as-a-Service.


  El Cheff''s developer surface includes documentation, getting-started guide, and 5 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.77
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: El Cheff Domain Security
  slug: elcheff-com-mx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elcheff-com-mx
tags:
- Point-of-Sale
- Restaurant
- Software
- Mexico
- Software-as-a-Service
website: https://elcheff.com.mx/
---
