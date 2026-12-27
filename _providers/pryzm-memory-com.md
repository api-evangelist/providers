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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Pryzm Memory services (hosted and self‑hosted)
  name: Pryzm Memory API
  slug: pryzm-memory-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pryzm-memory-com/plans/pryzm-memory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pryzm-memory-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/pryzm-memory-com/security/pryzm-memory-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pryzm-memory-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pryzm-memory-com/llms/pryzm-memory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pryzm-memory-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pryzm-memory-com/well-known/pryzm-memory-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pryzm-memory-com-security.txt
- group: agent
  href: https://artifacts.apis.io/pryzm-memory-com/well-known/pryzm-memory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pryzm-memory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pryzm-memory-com/hosts/pryzm-memory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pryzm-memory-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pryzm-memory.com/status/
- group: start
  title: ''
  type: Login
  url: https://pryzm-memory.com/signin/
- group: company
  title: ''
  type: Blog
  url: https://pryzm-memory.com/en/blog/
- group: auth
  href: https://artifacts.apis.io/pryzm-memory-com/security/pryzm-memory-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pryzm-memory-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pryzm-memory-com/security/pryzm-memory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pryzm-memory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pryzm-memory.com/
coverage:
  checked: '2026-11-22'
  detail: GraphQL endpoint and MCP endpoint return 401, indicating authentication is required.
  evidence:
  - status: 401
    url: https://pryzm-memory.com/api/graphql
  - status: 401
    url: https://pryzm-memory.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-22'
description: Pryzm Memory provides persistent memory solutions for AI assistants like Claude and ChatGPT. It stores user prompts and context across sessions, offering hosted or self‑hosted options in Germany or on personal servers. The service includes free starter plans, paid tiers for higher usage, and integrates with multiple AI platforms, aiming to enhance continuity and personalization for AI interactions.
image: https://pryzm-memory.com/og-v2.png
layout: provider
modified: '2026-11-22'
name: Pryzm Memory
nav: Providers
network: true
overview: 'Pryzm Memory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Persistent, and Integration.


  Pryzm Memory''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Pryzm Memory Plans Pricing
  plan_count: 4
  slug: pryzm-memory-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 18.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.82
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pryzm Memory Domain Security
  slug: pryzm-memory-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pryzm Memory Vulnerability Disclosure
  slug: pryzm-memory-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pryzm-memory-com
tags:
- Company
- Artificial Intelligence
- Memory
- Persistent
- Integration
website: https://pryzm-memory.com/
---
