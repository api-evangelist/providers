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
- description: Open data on European night train stations and lines, including facilities details.
  name: Your Travel Radar API
  slug: your-travel-radar-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yourtravelradar-com/llms/yourtravelradar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yourtravelradar-com-llms.txt
- group: other
  href: https://artifacts.apis.io/yourtravelradar-com/hosts/yourtravelradar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yourtravelradar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yourtravelradar-com/vendors/yourtravelradar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yourtravelradar-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yourtravelradar-com/security/yourtravelradar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourtravelradar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yourtravelradar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yourtravelradar.com/data
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yourtravelradar.com/privacy
coverage:
  checked: '2026-11-29'
  detail: Documentation page returns HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://yourtravelradar.com/data
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Your Travel Radar provides dated, sourced facts on European night train stations and lines, including details on lockers, showers, waiting rooms, sockets, and bike facilities. It offers open data for travelers and AI agents to plan night train journeys across Europe, delivering practical information for night train travellers.
layout: provider
modified: '2026-11-28'
name: Your Travel Radar
nav: Providers
network: true
overview: 'Your Travel Radar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Night Trains, Open Data, Europe, and Transportation.


  Your Travel Radar''s developer surface includes documentation and 6 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 9.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Your Travel Radar Domain Security
  slug: yourtravelradar-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yourtravelradar-com
tags:
- Travel
- Night Trains
- Open Data
- Europe
- Transportation
website: https://yourtravelradar.com/
---
