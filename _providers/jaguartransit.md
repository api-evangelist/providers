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
- description: Jaguar Transit provides insurance solutions; the website offers product information but no public machine‑readable API specification was found.
  name: Jaguar Transit API
  slug: jaguar-transit-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/jaguartransit/hosts/jaguartransit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jaguartransit-hosts.yml
- group: other
  href: https://artifacts.apis.io/jaguartransit/vendors/jaguartransit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jaguartransit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/jaguartransit/security/jaguartransit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaguartransit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.jaguartransit.com
coverage:
  checked: '2026-12-04'
  detail: The provider's website contains product information but no public OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications were found.
  evidence:
  - status: 404
    url: https://www.jaguartransit.com/openapi.json
  - status: 404
    url: https://www.jaguartransit.com/openapi.yaml
  - status: 404
    url: https://www.jaguartransit.com/swagger.json
  - status: 404
    url: https://www.jaguartransit.com/v1/openapi.json
  - status: 404
    url: https://www.jaguartransit.com/api-docs
  - status: 404
    url: https://www.jaguartransit.com/docs
  - status: 404
    url: https://www.jaguartransit.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: 'Jaguartransit is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-04'
name: Jaguar Transit
nav: Providers
network: true
overview: Jaguar Transit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 7
score:
  band: minimal
  composite: 1.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.47
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jaguartransit/jaguartransit-2026-12-08T221536.png
security:
- kind: domain-security
  name: Jaguar Transit Domain Security
  slug: jaguartransit-domain-security
  summary_line: TLSv1.3
slug: jaguartransit
tags:
- Company
website: https://www.jaguartransit.com
---
