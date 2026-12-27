---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/baserun/well-known/baserun-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baserun-well-known.yml
- group: other
  href: https://artifacts.apis.io/baserun/vendors/baserun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baserun-vendors.yml
- group: auth
  href: https://artifacts.apis.io/baserun/authentication/baserun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baserun-authentication.yml
- group: other
  href: https://artifacts.apis.io/baserun/a2a/baserun-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/baserun-a2a.yml
- group: other
  href: https://artifacts.apis.io/baserun/hosts/baserun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baserun-hosts.yml
- group: build
  href: https://artifacts.apis.io/baserun/packages/baserun-packages.yml
  title: ''
  type: SDKs
  url: packages/baserun-packages.yml
- group: build
  href: https://artifacts.apis.io/baserun/packages/baserun-packages.yml
  title: ''
  type: Packages
  url: packages/baserun-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.baserun.ai/
- group: auth
  href: https://artifacts.apis.io/baserun/security/baserun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baserun-domain-security.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://docs.baserun.ai/mcp
  - status: null
    url: https://baserun.ai
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: 'Baserun is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-10'
name: Baserun
nav: Providers
network: true
overview: 'Baserun is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Baserun''s developer surface includes authentication, documentation, and 7 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 13
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 26.8
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Baserun Authentication
  slug: baserun-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Baserun Domain Security
  slug: baserun-domain-security
  summary_line: DMARC
slug: baserun
tags:
- Company
---
