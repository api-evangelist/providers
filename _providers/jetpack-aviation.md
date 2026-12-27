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
  href: https://artifacts.apis.io/jetpack-aviation/vendors/jetpack-aviation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jetpack-aviation-vendors.yml
- group: other
  href: https://artifacts.apis.io/jetpack-aviation/hosts/jetpack-aviation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jetpack-aviation-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jetpackaviation.com/
- group: auth
  href: https://artifacts.apis.io/jetpack-aviation/security/jetpack-aviation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetpack-aviation-domain-security.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://docs.jetpackaviation.com/mcp
  - status: 301
    url: http://www.jetpackaviation.com
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: JetPack Aviation designs and manufactures advanced personal flight systems, including jet-powered winged suits and propulsion units for human flight. The company focuses on high-performance aerospace engineering, safety testing, and regulatory compliance to enable practical, safe, and exhilarating personal aviation experiences for enthusiasts and professionals alike. Their products aim to push the boundaries of personal mobility while adhering to rigorous aerospace standards.
layout: provider
modified: '2026-12-17'
name: JetPack Aviation
nav: Providers
network: true
overview: 'JetPack Aviation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Aerospace, Personal Flight, and Jet Powered.


  JetPack Aviation''s developer surface includes documentation and 3 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.06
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
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: JetPack Aviation Domain Security
  slug: jetpack-aviation-domain-security
  summary_line: no transport/DNS hardening detected
slug: jetpack-aviation
tags:
- Company
- Aviation
- Aerospace
- Personal Flight
- Jet Powered
---
