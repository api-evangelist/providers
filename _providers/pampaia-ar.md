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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'La API REST de PampaIA.ar: los datos del campo argentino en tu sistema'
  name: PampaIA REST API
  slug: pampaia-rest-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pampaia-ar/llms/pampaia-ar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pampaia-ar-llms.txt
- group: agent
  href: https://artifacts.apis.io/pampaia-ar/well-known/pampaia-ar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pampaia-ar-well-known.yml
- group: other
  href: https://artifacts.apis.io/pampaia-ar/hosts/pampaia-ar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pampaia-ar-hosts.yml
- group: other
  href: https://artifacts.apis.io/pampaia-ar/vendors/pampaia-ar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pampaia-ar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pampaia.ar/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pampaia.ar/privacidad
- group: company
  title: ''
  type: Newsroom
  url: https://pampaia.ar/en/press
- group: auth
  href: https://artifacts.apis.io/pampaia-ar/security/pampaia-ar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pampaia-ar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pampaia.ar/
- group: docs
  title: ''
  type: Documentation
  url: https://pampaia.ar/agrodata
- group: docs
  title: ''
  type: APIReference
  url: https://pampaia.ar/agrodata
- group: start
  title: ''
  type: GettingStarted
  url: https://pampaia.ar/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://pampaia.ar/
coverage:
  checked: '2026-11-20'
  detail: The provider's documentation page https://pampaia.ar/devs lists the REST API but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://pampaia.ar/devs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PampaIA is an Argentine agritech platform that aggregates, normalizes, and provides open data about agriculture, weather, and market indicators. It sources information from public Argentine agencies such as the Secretaría de Agricultura, INDEC, SENASA, INTA, SMN, and others, and also includes private price data with clear attribution. Users can explore AgroMap, AgroData, and connect AI assistants via the AgroBrain MCP to retrieve data for decision‑making. The service offers free browsing of maps and recent data, with registration required for full historical series and paid plans for extended access.
image: https://pampaia.ar/brand/og-default-2.jpg
layout: provider
modified: '2026-11-20'
name: PampaIA
nav: Providers
network: true
overview: 'PampaIA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AgTech, Data, Agriculture, Argentina, and Open Data.


  PampaIA''s developer surface includes documentation, API reference, getting-started guide, pricing, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 13.3
      score: 15.2
      weight: 0.15
    base: 19.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 83.9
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
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PampaIA Domain Security
  slug: pampaia-ar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pampaia-ar
tags:
- AgTech
- Data
- Agriculture
- Argentina
- Open Data
- Artificial Intelligence
website: https://pampaia.ar/
---
