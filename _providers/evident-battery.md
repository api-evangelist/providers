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
    agentic_commerce: platform
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/evident-battery/llms/evident-battery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evident-battery-llms.txt
- group: agent
  href: https://artifacts.apis.io/evident-battery/well-known/evident-battery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evident-battery-well-known.yml
- group: other
  href: https://artifacts.apis.io/evident-battery/hosts/evident-battery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evident-battery-hosts.yml
- group: other
  href: https://artifacts.apis.io/evident-battery/vendors/evident-battery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evident-battery-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evidentbattery.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evidentbattery.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.evidentbattery.com/newsroom
- group: auth
  href: https://artifacts.apis.io/evident-battery/security/evident-battery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evident-battery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evidentbattery.com
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found after probing known API hosts.
  evidence:
  - status: 0
    url: https://api.evidentbattery.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: EVident Battery provides intelligent vibration monitoring and inspection solutions for electric vehicle battery packs and other equipment. By analyzing mechanical vibration signatures with AI, the platform detects early signs of mechanical failure, structural fatigue, and impact damage, helping OEMs, insurers, and fleet operators prevent costly downtime and ensure safety. The company was founded by former Tesla and Apple engineers to deliver non‑destructive, data‑driven battery health diagnostics.
image: https://static.wixstatic.com/media/939163_5b95101f17b74af18a9269d0878924ca%7Emv2.png/v1/fit/w_2500,h_1330,al_c/939163_5b95101f17b74af18a9269d0878924ca%7Emv2.png
layout: provider
modified: '2026-12-01'
name: EVident Battery
nav: Providers
network: true
overview: EVident Battery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery, Vibration Monitoring, Artificial Intelligence, and Electric Vehicles.
random_paper: 39
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EVident Battery Domain Security
  slug: evident-battery-domain-security
  summary_line: TLSv1.3 · HSTS
slug: evident-battery
tags:
- Company
- Battery
- Vibration Monitoring
- Artificial Intelligence
- Electric Vehicles
website: https://www.evidentbattery.com
---
