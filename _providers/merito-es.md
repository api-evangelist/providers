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
- description: Official Spanish public data API documented at the provider's data portal.
  name: Mérito Datos Públicos API
  slug: m-rito-datos-p-blicos
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/merito-es/hosts/merito-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merito-es-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.merito.es/informacion/aviso-legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.merito.es/informacion/politica-de-privacidad
- group: auth
  href: https://artifacts.apis.io/merito-es/security/merito-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merito-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.merito.es
- group: docs
  title: ''
  type: Documentation
  url: https://www.merito.es/datos
coverage:
  checked: '2026-12-02'
  detail: The provider's documentation site renders content via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.merito.es/datos
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Mérito – Datos públicos provides official Spanish public data through its online platform. The site offers a wide range of datasets covering economics, demographics, health, and more, each identified with source, coverage, and provenance. Users can browse and access the data via the public web interface, with the organization based in Miami Beach, Florida, operating the Mérito news and data services across multiple editions.
layout: provider
modified: '2026-12-02'
name: Mérito – Datos públicos
nav: Providers
network: true
overview: 'Mérito – Datos públicos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Public, Spain, and Official.


  Mérito – Datos públicos'' developer surface includes documentation and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.63
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/merito-es/merito-es-2026-12-08T230819.png
security:
- kind: domain-security
  name: Mérito – Datos públicos Domain Security
  slug: merito-es-domain-security
  summary_line: TLSv1.3 · DMARC
slug: merito-es
tags:
- Company
- Data
- Public
- Spain
- Official
website: https://www.merito.es
---
