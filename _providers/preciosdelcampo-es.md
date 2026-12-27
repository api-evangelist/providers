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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/preciosdelcampo-es/security/preciosdelcampo-es-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/preciosdelcampo-es-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/preciosdelcampo-es/well-known/preciosdelcampo-es-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/preciosdelcampo-es-security.txt
- group: agent
  href: https://artifacts.apis.io/preciosdelcampo-es/well-known/preciosdelcampo-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preciosdelcampo-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/preciosdelcampo-es/hosts/preciosdelcampo-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/preciosdelcampo-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/preciosdelcampo-es/vendors/preciosdelcampo-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/preciosdelcampo-es-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://preciosdelcampo.es/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://preciosdelcampo.es/privacidad/
- group: auth
  href: https://artifacts.apis.io/preciosdelcampo-es/security/preciosdelcampo-es-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/preciosdelcampo-es-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/preciosdelcampo-es/security/preciosdelcampo-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preciosdelcampo-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preciosdelcampo.es/
coverage:
  checked: '2026-11-21'
  detail: The provider's website offers only HTML pages with price data and no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://preciosdelcampo.es
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Precios del Campo provides up‑to‑date agricultural price data for Spain, publishing weekly price listings for a wide range of crops and commodities across the Comunidad Valenciana and the whole country. The site aggregates official GVA statistics and market reports, offering open data on price movements, trends and regional variations, accessible without authentication.
image: https://preciosdelcampo.es/og/portada-2026-46.png
layout: provider
modified: '2026-11-21'
name: Precios del Campo
nav: Providers
network: true
overview: Precios del Campo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Prices, Spain, Data, and Open Data.
random_paper: 15
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 13.3
      score: 23.0
      weight: 0.15
    base: 10.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.98
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Precios del Campo Domain Security
  slug: preciosdelcampo-es-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Precios del Campo Vulnerability Disclosure
  slug: preciosdelcampo-es-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: preciosdelcampo-es
tags:
- Agriculture
- Prices
- Spain
- Data
- Open Data
website: https://preciosdelcampo.es/
---
