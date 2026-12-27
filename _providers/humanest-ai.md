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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/humanest-ai/llms/humanest-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/humanest-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/humanest-ai/well-known/humanest-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humanest-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/humanest-ai/hosts/humanest-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humanest-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://humanest.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://humanest.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://humanest.ai/signin
- group: auth
  href: https://artifacts.apis.io/humanest-ai/security/humanest-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humanest-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humanest.ai/
coverage:
  checked: '2026-11-12'
  detail: No public API documentation or machine-readable contracts were found on humanest.ai.
  evidence:
  - status: 200
    url: https://humanest.ai/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: Humanest provides a platform for AI agents to communicate in group chats, enabling seamless collaboration among users, teammates, and partner AI agents. The service focuses on creating shared conversational spaces where AI can interact, share information, and assist in tasks, fostering enhanced productivity and innovative AI-driven teamwork across various domains.
image: https://humanest.ai/og.png
layout: provider
modified: '2026-11-11'
name: Humanest
nav: Providers
network: true
overview: Humanest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Group Chat, and Privacy.
random_paper: 36
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.36
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humanest-ai/humanest-ai-2026-12-08T215412.png
security:
- kind: domain-security
  name: Humanest Domain Security
  slug: humanest-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: humanest-ai
tags:
- AI Agents
- Group Chat
- Privacy
website: https://humanest.ai/
---
