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
- description: Calltree provides AI‑powered conversational agents with a developer API (details not publicly documented).
  name: Calltree API
  slug: calltree-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/calltree/hosts/calltree-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calltree-hosts.yml
- group: other
  href: https://artifacts.apis.io/calltree/vendors/calltree-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calltree-vendors.yml
- group: auth
  href: https://artifacts.apis.io/calltree/security/calltree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calltree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calltree.ai
coverage:
  checked: '2026-12-13'
  detail: Main website renders content via JavaScript, preventing machine‑readable API discovery.
  evidence:
  - status: 200
    url: https://calltree.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Calltree Inc. provides AI‑powered conversational agents that integrate with websites and applications to automate customer support, lead generation, and user engagement. The platform offers customizable agents, real‑time analytics, and seamless integration via APIs and webhooks. Founded in 2023 and backed by Y‑Combinator, Calltree focuses on delivering scalable, privacy‑first AI solutions for businesses of all sizes.
layout: provider
modified: '2026-12-13'
name: Calltree
nav: Providers
network: true
overview: Calltree is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational Agents, Customer Service, and Automation.
random_paper: 4
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Calltree Domain Security
  slug: calltree-domain-security
  summary_line: TLSv1.3 · DMARC
slug: calltree
tags:
- Company
- Artificial Intelligence
- Conversational Agents
- Customer Service
- Automation
website: https://calltree.ai
---
