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
- description: API for accessing RoomExpert hotel data and scores. Documented at the MCP server page.
  name: RoomExpert API
  slug: roomexpert-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/roomexpert-com/llms/roomexpert-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roomexpert-com-llms.txt
- group: other
  href: https://artifacts.apis.io/roomexpert-com/hosts/roomexpert-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roomexpert-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roomexpert-com/vendors/roomexpert-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roomexpert-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://roomexpert.com/auth/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://roomexpert.com/changelog
- group: auth
  href: https://artifacts.apis.io/roomexpert-com/security/roomexpert-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomexpert-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roomexpert.com/
- group: docs
  title: ''
  type: Documentation
  url: https://roomexpert.com/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roomexpert.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roomexpert.com/terms
- group: company
  title: ''
  type: About
  url: https://roomexpert.com/about
coverage:
  checked: '2026-11-23'
  detail: MCP documentation page is a JavaScript-rendered HTML shell with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://roomexpert.com/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: RoomExpert provides a comprehensive hotel review platform that aggregates editorial coverage, user reviews, video walkthroughs, and podcast episodes into a single, consistent verdict for each property. The service offers detailed insights, points pricing, and loyalty program integration, while maintaining editorial independence and transparency about any commissions from booking links. It aims to help travelers make informed decisions by presenting verified information with clear citations.
layout: provider
modified: '2026-11-23'
name: RoomExpert
nav: Providers
network: true
overview: 'RoomExpert is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Hospitality, Reviews, Data Aggregation, and Loyalty.


  RoomExpert''s developer surface includes changelog, documentation, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RoomExpert Domain Security
  slug: roomexpert-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: roomexpert-com
tags:
- Travel
- Hospitality
- Reviews
- Data Aggregation
- Loyalty
website: https://roomexpert.com/
---
