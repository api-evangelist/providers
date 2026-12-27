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
- description: API for El Pujante platform providing access to property auction data and AI insights.
  name: El Pujante API
  slug: el-pujante-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/elpujante-es/hosts/elpujante-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elpujante-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/elpujante-es/vendors/elpujante-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elpujante-es-vendors.yml
- group: auth
  href: https://artifacts.apis.io/elpujante-es/security/elpujante-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elpujante-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elpujante.es/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://elpujante.es/en/
- group: docs
  title: ''
  type: Documentation
  url: https://elpujante.es/en/como-funciona
- group: commercial
  title: ''
  type: Pricing
  url: https://elpujante.es/en/precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://elpujante.es/en/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elpujante.es/en/privacidad
- group: company
  title: ''
  type: Blog
  url: https://elpujante.es/en/blog
coverage:
  checked: '2026-11-07'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://elpujante.es/en/como-funciona
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: El Pujante is a Spanish platform that aggregates and analyses repossessed flats and houses from judicial and tax auctions. It provides an AI‑driven agent that evaluates encumbrances, computes risk, and compares opportunities in seconds. Users can browse properties, filter by auction ID, cadastral reference or BOE announcement, and receive pricing and advantage insights. The service aims to simplify the process of acquiring real‑estate assets from public auctions, offering a searchable directory, pricing plans, and a chat‑based assistant to guide users through the auction process.
layout: provider
modified: '2026-11-06'
name: El Pujante
nav: Providers
network: true
overview: 'El Pujante is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Auctions, Artificial Intelligence, Spain, and Platform.


  El Pujante''s developer surface includes documentation, pricing, engineering blog, and 7 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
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
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: El Pujante Domain Security
  slug: elpujante-es-domain-security
  summary_line: TLSv1.3 · DMARC
slug: elpujante-es
tags:
- Real Estate
- Auctions
- Artificial Intelligence
- Spain
- Platform
website: https://elpujante.es/
---
