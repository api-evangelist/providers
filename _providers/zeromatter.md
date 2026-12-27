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
- group: auth
  href: https://artifacts.apis.io/zeromatter/security/zeromatter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeromatter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeromatter.com
- group: operate
  title: ''
  type: Support
  url: https://zeromatter.com/company#contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeromatter.com/doc/privacy_policy.pdf
created: '2026-07-17'
description: Zeromatter is a deep-tech simulation platform that lets teams build, test, and train autonomous systems in one environment. It provides high-performance sensor simulation, automatic environment generation, and multi-agent co-simulation frameworks used to accelerate development across autonomy, aerospace, automotive, agriculture, drones, and green energy. Backed by Spark Capital, Zeromatter currently exposes a marketing and company site only; no public developer API, documentation, or SDKs were found during enrichment. This profile is maintained in the API Evangelist network as a lead pending any future public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeromatter.png
layout: provider
modified: '2026-07-21'
name: Zeromatter
nav: Providers
network: true
overview: 'Zeromatter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, Simulation, Autonomy, and Robotics.


  Zeromatter''s developer surface includes support and 3 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zeromatter/zeromatter-2026-09-02T171646.png
security:
- kind: domain-security
  name: Zeromatter Domain Security
  slug: zeromatter-domain-security
  summary_line: TLSv1.3 · HSTS
slug: zeromatter
tags:
- Company
- Deep Tech
- Simulation
- Autonomy
- Robotics
- Aerospace
- Automotive
- Drones
website: https://zeromatter.com
---
