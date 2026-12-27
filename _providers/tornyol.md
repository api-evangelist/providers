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
  href: https://artifacts.apis.io/tornyol/hosts/tornyol-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tornyol-hosts.yml
- group: other
  href: https://artifacts.apis.io/tornyol/vendors/tornyol-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tornyol-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tornyol/security/tornyol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tornyol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tornyol.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tornyol.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tornyol.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Tornyol sells a physical mosquito-killing micro-drone by pre-order deposit; its single-page site tornyol.com links only Technology, Company, Careers, Pre-order and legal pages, and no docs host, OpenAPI, MCP, llms.txt or agent card exists on tornyol.com or api.tornyol.com (which does not resolve).
  evidence:
  - status: 200
    url: https://tornyol.com/
  - status: 200
    url: https://tornyol.com/privacy-policy
  - status: 0
    url: https://api.tornyol.com/
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: 'Tornyol (Tornyol Systems SAS) is a Y Combinator-backed hardware startup building an autonomous mosquito-killing micro-drone for the home: a 40-gram drone that uses ultrasonic sonar and control algorithms to detect mosquitoes by wingbeat signature and intercept them mid-air, patrolling a zone drawn on a base-station map and returning to the base station to recharge. It sells by refundable pre-order deposit and publishes no public API, SDK or developer program.'
image: https://tornyol.com/assets/og/og-cover.jpg
layout: provider
modified: '2026-12-24'
name: Tornyol
nav: Providers
network: true
overview: Tornyol is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Hardware, Drones, Pest Control, and Robotics.
random_paper: 31
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.7
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tornyol Domain Security
  slug: tornyol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tornyol
tags:
- Company
- Consumer Hardware
- Drones
- Pest Control
- Robotics
- Y Combinator
website: https://tornyol.com/
---
