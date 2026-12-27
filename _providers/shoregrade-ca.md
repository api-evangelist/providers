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
- group: agent
  href: https://artifacts.apis.io/shoregrade-ca/llms/shoregrade-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shoregrade-ca-llms.txt
- group: other
  href: https://artifacts.apis.io/shoregrade-ca/hosts/shoregrade-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shoregrade-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/shoregrade-ca/vendors/shoregrade-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shoregrade-ca-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://shoregrade.ca/c/clinic/registered-dietitian/
- group: auth
  href: https://artifacts.apis.io/shoregrade-ca/security/shoregrade-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoregrade-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shoregrade.ca/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shoregrade.ca/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shoregrade.ca/privacy/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found; only an MCP endpoint responded with a JSON-RPC error.
  evidence:
  - status: 405
    url: https://shoregrade.ca/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: ShoreGrade is a Canadian platform that aggregates recent Google reviews for local businesses across Simcoe and Grey counties. It helps customers discover and compare businesses such as plumbers, salons, and restaurants by presenting aggregated ratings and reviews, enabling informed decisions before contacting a business. The service is free to use and aims to support local commerce by making customer feedback easily accessible.
image: https://shoregrade.ca/og/default.png
layout: provider
modified: '2026-11-24'
name: ShoreGrade
nav: Providers
network: true
overview: 'ShoreGrade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Local Business Directory, Customer Reviews, Quote Requests, AI Connector, and Ontario.


  ShoreGrade''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShoreGrade Domain Security
  slug: shoregrade-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shoregrade-ca
tags:
- Local Business Directory
- Customer Reviews
- Quote Requests
- AI Connector
- Ontario
website: https://shoregrade.ca/
---
