---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Customer support and service status API documented on the help site.
  name: Race Communications API
  slug: race-communications-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/race-communications/plans/race-communications-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/race-communications-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/race-communications/llms/race-communications-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/race-communications-llms.txt
- group: auth
  href: https://artifacts.apis.io/race-communications/well-known/race-communications-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/race-communications-help-security.txt
- group: agent
  href: https://artifacts.apis.io/race-communications/well-known/race-communications-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/race-communications-well-known.yml
- group: other
  href: https://artifacts.apis.io/race-communications/hosts/race-communications-hosts.yml
  title: ''
  type: Hosts
  url: hosts/race-communications-hosts.yml
- group: other
  href: https://artifacts.apis.io/race-communications/vendors/race-communications-vendors.yml
  title: ''
  type: Vendors
  url: vendors/race-communications-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.race.com/en/
- group: company
  title: ''
  type: Newsroom
  url: https://race.com/resources/news
- group: docs
  title: ''
  type: Documentation
  url: https://help.race.com/
- group: auth
  href: https://artifacts.apis.io/race-communications/security/race-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/race-communications-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://race.com
coverage:
  checked: '2026-12-14'
  detail: Main site returns a JavaScript shell with no machine‑readable API spec, and no OpenAPI files were found on api.race.com or race.com.
  evidence:
  - status: 200
    url: https://race.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Race Communications provides high‑speed fiber internet service across the United States, offering plans up to 10 Gbps with reliable connectivity for residential and business customers. The company emphasizes fast speeds, low latency, and flexible pricing options, positioning itself as a modern telecommunications provider focused on delivering robust broadband solutions.
layout: provider
modified: '2026-12-14'
name: Race Communications
nav: Providers
network: true
overview: 'Race Communications is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Fiber Internet, Broadband, and High Speed.


  Race Communications'' developer surface includes support, documentation, and 9 more developer resources.'
plans:
- name: Race Communications Plans Pricing
  plan_count: 2
  slug: race-communications-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Race Communications Domain Security
  slug: race-communications-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: race-communications
tags:
- Company
- Telecommunications
- Fiber Internet
- Broadband
- High Speed
website: https://race.com
---
