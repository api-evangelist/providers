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
- description: API for Insite RE commercial real estate services
  name: Insite RE API
  slug: insite-re-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/insite-re/hosts/insite-re-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insite-re-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://insitere.com/team/
- group: auth
  href: https://artifacts.apis.io/insite-re/security/insite-re-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insite-re-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://insitere.com/
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://insitere.com/openapi.json
  - status: 0
    url: https://api.insitere.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InSite Real Estate Group (Insite RE) is a full‑service commercial real estate company based in Wichita, Kansas. It offers brokerage, property management, development, consulting, and investment services for office, retail, industrial, multi‑family, and land properties. The firm emphasizes client collaboration, tailored solutions, and expertise across the commercial real estate lifecycle, serving landlords, tenants, and investors.
layout: provider
modified: '2026-12-04'
name: Insite RE
nav: Providers
network: true
overview: Insite RE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Commercial, Brokerage, and Property Management.
random_paper: 32
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.93
      facet: regulatory
      mean: 20.6
      score: 1.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insite-re/insite-re-2026-12-08T220740.png
security:
- kind: domain-security
  name: Insite RE Domain Security
  slug: insite-re-domain-security
  summary_line: TLSv1.2
slug: insite-re
tags:
- Company
- Real Estate
- Commercial
- Brokerage
- Property Management
website: https://insitere.com/
---
