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
- group: other
  href: https://artifacts.apis.io/powermat/hosts/powermat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/powermat-hosts.yml
- group: other
  href: https://artifacts.apis.io/powermat/vendors/powermat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/powermat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powermat.com/about/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powermat.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://powermat.com/news/
- group: company
  title: ''
  type: Blog
  url: https://powermat.com/blog/
- group: auth
  href: https://artifacts.apis.io/powermat/security/powermat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powermat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powermat.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on powermat.com or api.powermat.com despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://powermat.com/openapi.json
  - status: 404
    url: https://api.powermat.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Powermat provides wireless power and charging solutions that enable devices, vehicles, robots, drones, and IoT equipment to operate without cords. Founded in 2006, the company offers both magnetic induction and resonant technologies, delivering higher power, flexibility, and data connectivity. Their platform integrates with standard microcontrollers, supporting custom coil designs and enabling seamless power transfer across consumer electronics, automotive, medical, and industrial applications. Powermat collaborates with global partners such as General Motors and Samsung to advance a fully wireless future.
layout: provider
modified: '2026-12-17'
name: Powermat
nav: Providers
network: true
overview: 'Powermat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wireless Power, Charging, IoT, and Automotive.


  Powermat''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 8.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Powermat Domain Security
  slug: powermat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: powermat
tags:
- Company
- Wireless Power
- Charging
- IoT
- Automotive
website: https://powermat.com
---
