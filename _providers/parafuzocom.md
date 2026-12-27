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
  href: https://artifacts.apis.io/parafuzocom/hosts/parafuzocom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parafuzocom-hosts.yml
- group: other
  href: https://artifacts.apis.io/parafuzocom/vendors/parafuzocom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parafuzocom-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parafuzo.com/termos-de-uso/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parafuzo.com/protecao-de-dados-e-privacidade/
- group: company
  title: ''
  type: Blog
  url: https://blog.parafuzo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parafuzo
- group: auth
  href: https://artifacts.apis.io/parafuzocom/security/parafuzocom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parafuzocom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parafuzo.com
coverage:
  checked: '2026-12-18'
  detail: No public API surface discovered; only a consumer-facing app and website.
  evidence:
  - status: 404
    url: https://api.parafuzo.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-18'
description: Parafuzo provides residential cleaning, laundry, furniture assembly, and related home services across Brazil. The company operates through a mobile app and website, offering standard, heavy, pre‑move, post‑move, and commercial cleaning packages, as well as laundry and furniture assembly. It emphasizes data protection and privacy, with clear terms of use and privacy policies available online.
image: https://s3-sa-east-1.amazonaws.com/parafuzo-landings-prod/og-parafuzo-limpeza.jpg
layout: provider
modified: '2026-12-18'
name: Parafuzo
nav: Providers
network: true
overview: 'Parafuzo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Services, Cleaning, Laundry, Furniture Assembly, and Brazil.


  Parafuzo''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parafuzo Domain Security
  slug: parafuzocom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: parafuzocom
tags:
- Home Services
- Cleaning
- Laundry
- Furniture Assembly
- Brazil
website: https://www.parafuzo.com
---
