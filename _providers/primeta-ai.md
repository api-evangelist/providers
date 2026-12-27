---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
api_count: 1
apis:
- description: Primeta provides a persona layer for AI agents with sessions and tool integration. Documentation is at https://primeta.ai/docs. No machine‑readable contract was found.
  name: Primeta API
  slug: primeta-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/primeta-ai/plans/primeta-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/primeta-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/primeta-ai/authentication/primeta-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primeta-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/primeta-ai/llms/primeta-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primeta-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/primeta-ai/well-known/primeta-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/primeta-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/primeta-ai/hosts/primeta-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/primeta-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/primeta-ai/vendors/primeta-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/primeta-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://primeta.ai/login
- group: auth
  href: https://artifacts.apis.io/primeta-ai/security/primeta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primeta-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://primeta.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://primeta.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://primeta.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://primeta.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://primeta.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://primeta.ai/privacy
- group: operate
  title: ''
  type: Contact
  url: https://primeta.ai/contact
coverage:
  checked: '2026-11-21'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: 0
    url: https://api.primeta.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Primeta provides a persona layer for AI agents, enabling custom 3D coworkers and companions with voice, face, and personality. Users can paste an API key to start chatting, integrate with tools like Claude Code, OpenClaw, and more, or bring personas into VS Code. The platform offers a library of ready-made personas, a CLI for bridging, and supports both MCP sessions and direct LLM connections, aiming to make AI interactions more personal and collaborative.
image: https://primeta.ai/og-fresh.png?v=5
layout: provider
modified: '2026-11-21'
name: Primeta
nav: Providers
network: true
overview: 'Primeta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Personas, 3D, Collaboration, and Platform.


  Primeta''s developer surface includes authentication, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Primeta Plans Pricing
  plan_count: 2
  slug: primeta-ai-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Primeta Authentication
  slug: primeta-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Primeta Domain Security
  slug: primeta-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: primeta-ai
tags:
- Artificial Intelligence
- Personas
- 3D
- Collaboration
- Platform
website: https://primeta.ai/
---
