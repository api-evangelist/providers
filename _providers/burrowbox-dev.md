---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Burrowbox Dev Webhooks
  slug: burrowbox-dev-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/burrowbox-dev/security/burrowbox-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/burrowbox-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://burrowbox.dev/
created: '2026-11-03'
description: Burrowbox provides persistent little Linux machines for AI agents, offering a desktop, a browser that stays signed in, an encrypted credential vault, and an MCP endpoint. Users can run a machine for their own agent or provision one per customer, with billing by the minute and token‑scoped access.
layout: provider
modified: '2026-11-03'
name: Burrowbox
nav: Providers
network: true
overview: 'Burrowbox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Linux Desktop, Persistent Browser, Credential Vault, and Pay-per-minute.


  The Burrowbox catalog on APIs.io includes 1 event-driven AsyncAPI specification.'
plans:
- name: Burrowbox Plans Pricing
  plan_count: 5
  slug: burrowbox-dev-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 19.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 17.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Burrowbox Authentication
  slug: burrowbox-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Burrowbox Domain Security
  slug: burrowbox-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: burrowbox-dev
tags:
- AI Agents
- Linux Desktop
- Persistent Browser
- Credential Vault
- Pay-per-minute
- SaaS Platform
website: https://burrowbox.dev/
---
