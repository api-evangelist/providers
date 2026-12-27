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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/buro-de-ingresos/well-known/buro-de-ingresos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buro-de-ingresos-well-known.yml
- group: other
  href: https://artifacts.apis.io/buro-de-ingresos/vendors/buro-de-ingresos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buro-de-ingresos-vendors.yml
- group: agent
  href: https://artifacts.apis.io/buro-de-ingresos/llms/buro-de-ingresos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buro-de-ingresos-llms.txt
- group: other
  href: https://artifacts.apis.io/buro-de-ingresos/hosts/buro-de-ingresos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buro-de-ingresos-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.burodeingresos.com/privacidad
- group: docs
  title: ''
  type: Documentation
  url: https://developers.burodeingresos.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.burodeingresos.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.burodeingresos.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.burodeingresos.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.burodeingresos.com/reference
- group: auth
  href: https://artifacts.apis.io/buro-de-ingresos/security/buro-de-ingresos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buro-de-ingresos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.burodeingresos.com/
- group: other
  title: ''
  type: Image
  url: https://www.burodeingresos.com/logo.png
created: '2026-12-13'
description: Buró de Ingresos es una empresa mexicana que provee infraestructura de verificación de ingresos para el sistema financiero. Conecta instituciones financieras con datos verificados de ingresos, empleo y actividad económica de personas físicas y morales en México, facilitando la evaluación crediticia y el underwriting financiero mediante su API.
layout: provider
modified: '2026-12-13'
name: Buró de Ingresos
nav: Providers
network: true
overview: 'Buró de Ingresos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Credit, Mexico, and Income Verification.


  Buró de Ingresos'' developer surface includes documentation, changelog, engineering blog, API reference, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Buró de Ingresos Domain Security
  slug: buro-de-ingresos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buro-de-ingresos
tags:
- Fintech
- Credit
- Mexico
- Income Verification
website: https://www.burodeingresos.com/
---
