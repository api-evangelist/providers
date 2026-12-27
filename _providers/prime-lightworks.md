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
  href: https://artifacts.apis.io/prime-lightworks/hosts/prime-lightworks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prime-lightworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/prime-lightworks/vendors/prime-lightworks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prime-lightworks-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prime-lightworks/security/prime-lightworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prime-lightworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.primelightworks.com
coverage:
  checked: '2026-12-23'
  detail: Prime Lightworks builds electric propulsion hardware for satellites per its YC profile and publishes no developer surface; its own domain www.primelightworks.com redirects to an unrelated online shop and primelightworks.com to a gambling site, and api.primelightworks.com exposed no contract.
  evidence:
  - status: 301
    url: http://www.primelightworks.com
  - status: 308
    url: https://primelightworks.com
  - status: 404
    url: https://www.primelightworks.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Prime Lightworks Inc. is a Y Combinator company (Summer 2016 batch, Culver City, California) that its YC profile describes as manufacturing electric propulsion systems for space satellites, with the goal of engineering new possibilities in space while drastically reducing cost and waste. It is a hardware company and publishes no developer program or API; its registered website domain currently redirects to unrelated third-party sites.
layout: provider
modified: '2026-12-23'
name: Prime Lightworks
nav: Providers
network: true
overview: Prime Lightworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Satellite, and Electric Propulsion.
random_paper: 8
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.2
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prime Lightworks Domain Security
  slug: prime-lightworks-domain-security
  summary_line: TLSv1.3
slug: prime-lightworks
tags:
- Company
- Aerospace
- Space
- Satellite
- Electric Propulsion
- Hardware
- Climate
website: http://www.primelightworks.com
---
