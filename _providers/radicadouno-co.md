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
- description: Radicado Uno provides a public, verifiable data platform aggregating Colombian commercial and public procurement information.
  name: Radicado Uno API
  slug: radicado-uno-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/radicadouno-co/llms/radicadouno-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radicadouno-co-llms.txt
- group: other
  href: https://artifacts.apis.io/radicadouno-co/hosts/radicadouno-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radicadouno-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/radicadouno-co/vendors/radicadouno-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radicadouno-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radicadouno.co/legal/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radicadouno.co/legal/privacidad
- group: auth
  href: https://artifacts.apis.io/radicadouno-co/security/radicadouno-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radicadouno-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radicadouno.co/
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found; only a 401 response from https://api.radicadouno.co/openapi.json.
  evidence:
  - status: 401
    url: https://api.radicadouno.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Radicado Uno provides a public, verifiable data platform aggregating Colombian commercial and public procurement information. It consolidates official sources such as the Mercantile Registry (RUES), public contracts (SECOP I & II), financial statements (Supersociedades), sanctions, and international watchlists. Users can query company data for free via the web UI or obtain detailed reports and API access for a fee. All data is sourced from open government datasets in compliance with Ley 1712 de 2014.
image: https://radicadouno.co/opengraph-image
layout: provider
modified: '2026-11-22'
name: Radicado Uno
nav: Providers
network: true
overview: Radicado Uno is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data, Colombia, Public Procurement, and Open Data.
random_paper: 16
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.55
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
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - colombia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Radicado Uno Domain Security
  slug: radicadouno-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: radicadouno-co
tags:
- Data
- Colombia
- Public Procurement
- Open Data
website: https://radicadouno.co/
---
