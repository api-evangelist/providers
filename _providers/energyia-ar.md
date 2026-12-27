---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: EnergyIA provides data APIs (no public machine-readable spec discovered).
  name: EnergyIA API
  slug: energyia-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/energyia-ar/authentication/energyia-ar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/energyia-ar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/energyia-ar/scopes/energyia-ar-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/energyia-ar-scopes.yml
- group: agent
  href: https://artifacts.apis.io/energyia-ar/llms/energyia-ar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energyia-ar-llms.txt
- group: agent
  href: https://artifacts.apis.io/energyia-ar/well-known/energyia-ar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/energyia-ar-well-known.yml
- group: other
  href: https://artifacts.apis.io/energyia-ar/hosts/energyia-ar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/energyia-ar-hosts.yml
- group: other
  href: https://artifacts.apis.io/energyia-ar/vendors/energyia-ar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/energyia-ar-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://energyia.ar/en/press
- group: docs
  title: ''
  type: Documentation
  url: https://energyia.ar/en/guides
- group: auth
  href: https://artifacts.apis.io/energyia-ar/security/energyia-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energyia-ar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://energyia.ar/
- group: company
  title: ''
  type: Blog
  url: https://energyia.ar/notas
- group: commercial
  title: ''
  type: TermsOfService
  url: https://energyia.ar/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://energyia.ar/privacidad
- group: commercial
  href: https://artifacts.apis.io/energyia-ar/terms/energyia-ar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/energyia-ar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/energyia-ar/privacy/energyia-ar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/energyia-ar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/energyia-ar/eligibility/energyia-ar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/energyia-ar-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/energyia-ar/ai-preferences/energyia-ar-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/energyia-ar-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/energyia-ar/data-license/energyia-ar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/energyia-ar-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: Public documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 404
    url: https://energyia.ar/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: 'Datos oficiales de petróleo, gas, minería y energía de Argentina, con su fuente y su período. Conectalos a ChatGPT, Claude o Grok. Con la producción de 09/2026 (Secretaría de Energía, Capítulo IV), estos son los cinco yacimientos con más petróleo de la formación Vaca Muerta: El mismo dato dice cosas distintas según de qué lado estés. Si le vendés al sector, tenés a mano: Si producís o explorás: Si analizás el mercado: Si comprás energía o fabricás: Si invertís o evaluás activos: Si investigás o escribís sobre el sector: Guías a fondo con datos reales: cómo se produce, quién produce y qué significa'
image: https://energyia.ar/brand/logo-420.png
layout: provider
modified: '2026-11-06'
name: EnergyIA
nav: Providers
network: true
overview: 'EnergyIA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Data, Argentina, Oil, and Mining.


  EnergyIA''s developer surface includes authentication, documentation, engineering blog, and 15 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 0
  name: EnergyIA Rate Limits
  slug: energyia-ar-rate-limits
scopes:
- name: EnergyIA Scopes
  scope_count: 13
  slug: energyia-ar-scopes
  summary_line: 13 scopes
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 13.2
      score: 20.3
      weight: 0.15
    base: 18.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.43
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EnergyIA Authentication
  slug: energyia-ar-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EnergyIA Domain Security
  slug: energyia-ar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: energyia-ar
tags:
- Energy
- Data
- Argentina
- Oil
- Mining
- Artificial Intelligence
website: https://energyia.ar/
---
