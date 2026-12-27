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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/callejear-com/mcp/callejear-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/callejear-com-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/callejear-com/llms/callejear-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callejear-com-llms.txt
- group: other
  href: https://artifacts.apis.io/callejear-com/hosts/callejear-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/callejear-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/callejear-com/vendors/callejear-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/callejear-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/callejear-com/security/callejear-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callejear-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://callejear.com/
coverage:
  checked: '2026-10-30'
  detail: The site provides no public API documentation or machine‑readable contract; all spec URL probes returned 404.
  evidence:
  - status: 200
    url: https://callejear.com/
  - status: 404
    url: https://callejear.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Callejear.com is an independent Spanish project created by Yoel Castaño that provides a comprehensive municipal directory for all 8,132 municipalities of Spain. It offers open data on population, housing, employment, income, and a complete street directory, along with tools such as flood visualization and fiber coverage maps. The platform aggregates official municipal statistics and presents them through an easy‑to‑use web interface, supporting researchers, planners, and citizens seeking detailed local information.
image: https://callejear.com/img/og-default.png
layout: provider
modified: '2026-10-30'
name: callejear-com
nav: Providers
network: true
overview: callejear-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Geography, Spain, and Open Data.
random_paper: 15
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 8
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
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callejear-com/callejear-com-2026-11-03T123028.png
security:
- kind: domain-security
  name: callejear-com Domain Security
  slug: callejear-com-domain-security
  summary_line: TLSv1.3
slug: callejear-com
tags:
- Company
- Data
- Geography
- Spain
- Open Data
- Municipal
website: https://callejear.com/
---
