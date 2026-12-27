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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/newdesk-ai/llms/newdesk-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newdesk-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/newdesk-ai/well-known/newdesk-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newdesk-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/newdesk-ai/hosts/newdesk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newdesk-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newdesk.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newdesk.ai/privacy
- group: auth
  href: https://artifacts.apis.io/newdesk-ai/security/newdesk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newdesk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newdesk.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://newdesk.ai/api/mcp
  - status: 200
    url: https://newdesk.ai/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: NewDesk provides a modern help desk platform that simplifies customer support with AI‑enhanced ticketing, live chat, voice and video calling. It was built to address the complexity and cost of existing solutions like Intercom, offering a more affordable and user‑friendly alternative. The platform aims to help businesses deliver faster, more personalized support while integrating seamlessly with existing workflows.
image: https://newdesk.ai/assets/awards/og.jpg
layout: provider
modified: '2026-11-19'
name: NewDesk
nav: Providers
network: true
overview: NewDesk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Service, Artificial Intelligence, Help Desk, Software-as-a-Service, and Communications.
random_paper: 0
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NewDesk Domain Security
  slug: newdesk-ai-domain-security
  summary_line: no transport/DNS hardening detected
slug: newdesk-ai
tags:
- Customer Service
- Artificial Intelligence
- Help Desk
- Software-as-a-Service
- Communications
website: https://newdesk.ai/
---
