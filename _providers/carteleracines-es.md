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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/carteleracines-es/security/carteleracines-es-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/carteleracines-es-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/carteleracines-es/llms/carteleracines-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carteleracines-es-llms.txt
- group: other
  href: https://artifacts.apis.io/carteleracines-es/hosts/carteleracines-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carteleracines-es-hosts.yml
- group: auth
  href: https://artifacts.apis.io/carteleracines-es/security/carteleracines-es-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/carteleracines-es-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/carteleracines-es/security/carteleracines-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carteleracines-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carteleracines.es/
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.carteleracines.es/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Cartelera de cines de España provides a real‑time cinema listings platform for Spain, aggregating showtimes, versions, and new releases from dozens of ticket providers. Users can search by movie, cinema, city, or filter by original version, suitability for children, duration, and genre. The service offers a conversational assistant via Telegram and an embeddable widget for websites, enabling direct ticket links and up‑to‑date schedules.
layout: provider
modified: '2026-11-03'
name: Cartelera de cines de España
nav: Providers
network: true
overview: Cartelera de cines de España is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cinema, Spain, Real-Time, Listings, and Entertainment.
random_paper: 18
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 6.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cartelera de cines de España Domain Security
  slug: carteleracines-es-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Cartelera de cines de España Vulnerability Disclosure
  slug: carteleracines-es-vulnerability-disclosure
  summary_line: no policy recorded
slug: carteleracines-es
tags:
- Cinema
- Spain
- Real-Time
- Listings
- Entertainment
website: https://carteleracines.es/
---
