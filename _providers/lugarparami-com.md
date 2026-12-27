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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lugarparami-com/llms/lugarparami-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lugarparami-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lugarparami-com/a2a/lugarparami-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lugarparami-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lugarparami-com/well-known/lugarparami-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lugarparami-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lugarparami-com/hosts/lugarparami-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lugarparami-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lugarparami-com/vendors/lugarparami-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lugarparami-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lugarparami-com/security/lugarparami-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lugarparami-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lugarparami.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lugarparami.com/terminos
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lugarparami.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-17'
  detail: No public developer documentation or API contract was found; the listed API reference URL returns 404.
  evidence:
  - status: 404
    url: https://lugarparami.com/api
  reason: no-developer-program
  state: none
created: '2026-11-17'
description: Lugar para Mí is a Colombian real‑estate portal that connects property owners directly with buyers and renters. The platform lists thousands of listings across major cities such as Bogotá, Medellín, and Barranquilla, offering tools like price calculators, land‑value estimates, and AI‑assisted assistance. It provides a searchable marketplace for buying, renting, and publishing property listings, aiming to simplify transactions and increase transparency in the Colombian housing market.
image: https://lugarparami.com/opengraph-image
layout: provider
modified: '2026-11-17'
name: Lugar para Mí
nav: Providers
network: true
overview: Lugar para Mí is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Marketplace, Colombia, Property Listings, and AI Assistance.
random_paper: 17
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 6.3
    discoverability: 66.1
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
  previous_composite: 8.4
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
screenshot: https://apis.io/screenshots/lugarparami-com/lugarparami-com-2026-12-08T225517.png
security:
- kind: domain-security
  name: Lugar para Mí Domain Security
  slug: lugarparami-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lugarparami-com
tags:
- Real Estate
- Marketplace
- Colombia
- Property Listings
- AI Assistance
website: https://lugarparami.com/
---
