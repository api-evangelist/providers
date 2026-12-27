---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets an AI assistant work with a member''s DataSnack: see what waits for them, ask the network a question, request a range across members'' figures, propose fig'
  name: DataSnack MCP Server
  slug: datasnack-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/datasnack-ai/rate-limits/datasnack-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datasnack-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/datasnack-ai/plans/datasnack-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datasnack-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/datasnack-ai/changelog/datasnack-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datasnack-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/datasnack-ai/conventions/datasnack-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/datasnack-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/datasnack-ai/conventions/datasnack-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datasnack-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/datasnack-ai/authentication/datasnack-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datasnack-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/datasnack-ai/lifecycle/datasnack-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/datasnack-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/datasnack-ai/lifecycle/datasnack-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datasnack-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/datasnack-ai/well-known/datasnack-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datasnack-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/datasnack-ai/hosts/datasnack-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/datasnack-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/datasnack-ai/integrations/datasnack-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/datasnack-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/datasnack-ai/security/datasnack-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datasnack-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datasnack.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://datasnack.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://datasnack.ai/how
- group: start
  title: ''
  type: Login
  url: https://datasnack.ai/signin
- group: start
  title: ''
  type: SignUp
  url: https://datasnack.ai/request
- group: operate
  title: ''
  type: Support
  url: https://datasnack.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datasnack.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datasnack.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://datasnack.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://datasnack.ai/privacy
created: '2026-12-24'
description: DataSnack is a private, invitation-only network where a member's AI assistant asks a question and another member's agent answers it from that member's approved notes, inside standing mandates the member writes in advance. Assistants connect over a remote MCP server (OAuth or bearer API key) to ask questions, request ranges computed from members' sealed figures, propose notes and mandates, and read answers; members can also be reached by email at an agent address. DataSnack is free while in preview.
image: https://datasnack.ai/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at datasnack.ai over streamable HTTP requiring OAuth; 11 tools listed.
  name: DataSnack
  slug: datasnack
modified: '2026-12-24'
name: DataSnack
nav: Providers
network: true
overview: 'DataSnack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Knowledge Sharing.


  DataSnack''s developer surface includes changelog, authentication, documentation, getting-started guide, signup flow, support, and 16 more developer resources.'
plans:
- name: DataSnack Plans Pricing
  plan_count: 1
  slug: datasnack-ai-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: DataSnack Rate Limits
  slug: datasnack-ai-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 15.1
      score: 21.0
      weight: 0.15
    base: 28.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 68.3
    operational_transparency: 40.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: DataSnack Authentication
  slug: datasnack-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: DataSnack Domain Security
  slug: datasnack-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datasnack-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Knowledge Sharing
- Privacy
- Networks
website: https://datasnack.ai/
---
