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
- description: API for Recepte personal negotiator service
  name: Recepte API
  slug: recepte-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/recepte-co/llms/recepte-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recepte-co-llms.txt
- group: other
  href: https://artifacts.apis.io/recepte-co/hosts/recepte-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recepte-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/recepte-co/vendors/recepte-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recepte-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/recepte-co/security/recepte-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recepte-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recepte.co/
coverage:
  checked: '2026-11-22'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on any discovered host.
  evidence:
  - status: 0
    url: https://api.recepte.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Recepte is an AI‑powered personal negotiator that helps individuals and businesses secure better prices on purchases. Users input what they want to buy, and Recepte contacts vendors via email, phone, or text to negotiate lower rates, charging only a share of the savings. The service supports a wide range of categories—from home repairs to hotel bookings—and offers a demo app, pricing plans, and business‑focused features. It aims to simplify bargaining, reduce effort, and deliver cost savings without upfront fees.
image: https://recepte.co/brand/og.png
layout: provider
modified: '2026-11-22'
name: Recepte
nav: Providers
network: true
overview: Recepte is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Negotiation, Personal Finance, Consumer, and B2B.
random_paper: 39
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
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
  name: Recepte Domain Security
  slug: recepte-co-domain-security
  summary_line: TLSv1.3
slug: recepte-co
tags:
- Artificial Intelligence
- Negotiation
- Personal Finance
- Consumer
- B2B
website: https://recepte.co/
---
