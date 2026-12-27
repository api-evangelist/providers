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
- group: other
  href: https://artifacts.apis.io/apotea/hosts/apotea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apotea-hosts.yml
- group: other
  href: https://artifacts.apis.io/apotea/vendors/apotea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apotea-vendors.yml
- group: auth
  href: https://artifacts.apis.io/apotea/security/apotea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apotea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.apotea.se
created: '2026-09-25'
description: Apotea is a Swedish online pharmacy offering a wide range of medicines, health and beauty products. The site provides fast, free shipping and a user-friendly shopping experience, with categories covering dermatology, allergy, eye care, and more. It operates under Swedish regulations and is listed on the Swedish Medicines Agency site. The company’s digital presence includes extensive product listings, a premium service, and a dedicated customer support portal.
layout: provider
modified: '2026-09-25'
name: Apotea
nav: Providers
network: true
overview: Apotea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmacy, E-Commerce, Health, and Sweden.
random_paper: 34
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.91
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 3.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apotea/apotea-2026-10-11T154122.png
security:
- kind: domain-security
  name: Apotea Domain Security
  slug: apotea-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: apotea
tags:
- Company
- Pharmacy
- E-Commerce
- Health
- Sweden
website: https://www.apotea.se
---
