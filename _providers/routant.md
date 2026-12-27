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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/routant/well-known/routant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/routant-well-known.yml
- group: other
  href: https://artifacts.apis.io/routant/hosts/routant-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/routant-hosts.yml
- group: build
  href: https://artifacts.apis.io/routant/integrations/routant-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/routant-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/routant/vendors/routant-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/routant-vendors.yml
- group: auth
  href: https://artifacts.apis.io/routant/security/routant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/routant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://routant.ai/
- group: start
  title: ''
  type: Login
  url: https://routant.ai/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://routant.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://routant.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://routant.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: 'Routant''s site offers only Book a demo and Sign in: no docs, API reference, pricing or MCP endpoint is published, and /docs and /pricing return the homepage shell from app.routant.ai.'
  evidence:
  - status: 200
    url: https://routant.ai/demo
  - status: 200
    url: https://routant.ai/docs
  - status: 200
    url: https://routant.ai/
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Routant (AlphaDI Labs Inc., doing business as Routant) is a Y Combinator-backed, San Francisco company building secure access infrastructure for AI agents. It gives an agent builder a single MCP endpoint through which their agents reach the apps, databases and private APIs that each of their customers has connected, using outbound-only gateways so customer networks open no inbound ports. Each customer chooses which systems and tools are visible, sets policies that allow, block or require approval for individual actions, and inspects an activity record from a shared dashboard. Access is sold through demos; no public developer documentation is published.
layout: provider
modified: '2026-12-23'
name: Routant
nav: Providers
network: true
overview: Routant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Access Control, and Security.
plans:
- name: Routant Plans Pricing
  plan_count: 0
  slug: routant-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Routant Rate Limits
  slug: routant-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 10.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Routant Domain Security
  slug: routant-domain-security
  summary_line: TLSv1.3 · HSTS
slug: routant
tags:
- Company
- AI Agents
- MCP
- Access Control
- Security
- Approvals
- Y Combinator
website: https://routant.ai/
---
