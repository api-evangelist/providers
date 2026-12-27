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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://foreveroceans.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/foreveroceans
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/forever-oceans_stock/
- group: auth
  href: https://artifacts.apis.io/forever-oceans/security/forever-oceans-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forever-oceans-domain-security.yml
coverage:
  checked: '2026-08-16'
  detail: Forever Oceans was an offshore fish-farming company whose investors handed it to liquidation specialists in November 2024; its own domain foreveroceans.com now refuses HTTPS entirely (connection refused on 443) and serves only a Gandi registrar parking page reading "foreveroceans.com is unavailable" over plain HTTP, with no api/docs/developer subdomains resolving and an empty corporate GitHub org.
  evidence:
  - status: 0
    url: https://foreveroceans.com/
  - status: 200
    url: http://foreveroceans.com/
  - status: 200
    url: http://foreveroceans.com/openapi.json
  - status: 0
    url: http://foreveroceans.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/foreveroceans
  reason: defunct
  state: none
created: '2026-08-16'
description: 'Forever Oceans Corporation was a US offshore aquaculture company, founded in 2014 and headquartered in Virginia, that raised sushi-grade kanpachi (Seriola rivoliana) in deep water off the Pacific coast of Panama using a patented single-point mooring system that let its submerged pens orient with ocean currents. It raised roughly $170M and held a large Brazilian marine-aquaculture concession, with planned farms in Brazil and Indonesia. Its investors brought in restructuring and liquidation specialists in November 2024, and its corporate domain foreveroceans.com is now a registrar parking page that refuses HTTPS. Seafood production, not software, was the product: the company never published an API, developer portal, SDK or any machine-readable contract, and no such surface survives.'
layout: provider
modified: '2026-09-15'
name: Forever Oceans
nav: Providers
network: true
overview: Forever Oceans is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aquaculture, Seafood, Food Production, and Sustainability.
random_paper: 39
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Forever Oceans Domain Security
  slug: forever-oceans-domain-security
  summary_line: DMARC
slug: forever-oceans
tags:
- Company
- Aquaculture
- Seafood
- Food Production
- Sustainability
- Offshore Farming
- Ocean Technology
- Defunct
website: https://foreveroceans.com/
---
