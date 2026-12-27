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
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://vdp.engie.com/
- group: auth
  href: https://artifacts.apis.io/engie/well-known/engie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/engie-security.txt
- group: agent
  href: https://artifacts.apis.io/engie/well-known/engie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/engie-well-known.yml
- group: other
  href: https://artifacts.apis.io/engie/hosts/engie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engie-hosts.yml
- group: other
  href: https://artifacts.apis.io/engie/vendors/engie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engie-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.engie.com/en/explore/news/
- group: auth
  href: https://artifacts.apis.io/engie/security/engie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/engie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/engie/security/engie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.engie.com
coverage:
  checked: '2026-10-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found at the API host (api.engie.com) – all probe URLs returned 404 SOAP fault pages.
  evidence:
  - status: 404
    url: https://api.engie.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: ENGIE is a global energy player headquartered in France, providing electricity, natural gas, and energy services to millions of customers worldwide. The company focuses on sustainable development, renewable energy projects, and digital transformation of its operations. ENGIE’s portfolio includes power generation, distribution, and innovative solutions for energy efficiency, electric mobility, and smart grids, positioning it as a leader in the transition to low‑carbon economies.
image: https://www.engie.com/app/uploads/2026/05/Opengraph.jpg
layout: provider
modified: '2026-10-13'
name: ENGIE
nav: Providers
network: true
overview: ENGIE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Renewables, Sustainability, and France.
random_paper: 0
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 13.2
      score: 16.9
      weight: 0.15
    base: 7.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/engie/engie-2026-11-03T131527.png
security:
- kind: domain-security
  name: ENGIE Domain Security
  slug: engie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ENGIE Vulnerability Disclosure
  slug: engie-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: engie
tags:
- Energy
- Utilities
- Renewables
- Sustainability
- France
- Company
website: https://www.engie.com
---
