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
- group: other
  href: https://artifacts.apis.io/enginzyme/hosts/enginzyme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enginzyme-hosts.yml
- group: other
  href: https://artifacts.apis.io/enginzyme/vendors/enginzyme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enginzyme-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://enginzyme.com/news
- group: auth
  href: https://artifacts.apis.io/enginzyme/security/enginzyme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enginzyme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enginzyme.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enginzyme.com/privacy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://enginzyme.com
  - status: 403
    url: https://equityzen.com/company/enginzyme
  reason: no-developer-program
  state: none
created: '2026-12-01'
description: Enginzyme is a Stockholm‑based biotech company that develops patented enzyme immobilisation technology to enable sustainable biomanufacturing without living organisms. Their platform creates stable biocatalysts for multi‑step chemical processes, helping industries reduce energy use and environmental impact. Enginzyme offers solutions, products, and services to accelerate the chemical sector’s transition to greener manufacturing.
image: https://cdn.sanity.io/images/qfpgjfku/production/f553e5fe1a0421947b34fb0afa213cf8e2c08bfb-1200x630.jpg?w=1200&h=630
layout: provider
modified: '2026-12-01'
name: Enginzyme
nav: Providers
network: true
overview: Enginzyme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Enzyme, Biomanufacturing, Sustainable, and Stockholm.
random_paper: 22
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.49
  coverage:
    artifact_dirs: 8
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enginzyme Domain Security
  slug: enginzyme-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: enginzyme
tags:
- Biotechnology
- Enzyme
- Biomanufacturing
- Sustainable
- Stockholm
website: https://enginzyme.com
---
