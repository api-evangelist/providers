---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MemCell API provides endpoints for managing memory, agents, and integrations as documented in the developer reference.
  name: MemCell API
  slug: memcell-api
artifact_total: 5
asyncapis:
- description: ''
  name: Memcell Ai Webhooks
  slug: memcell-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/memcell-ai/plans/memcell-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/memcell-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/memcell-ai/asyncapi/memcell-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/memcell-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/memcell-ai/llms/memcell-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memcell-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/memcell-ai/well-known/memcell-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/memcell-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/memcell-ai/well-known/memcell-ai-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/memcell-ai-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/memcell-ai/well-known/memcell-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memcell-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/memcell-ai/hosts/memcell-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memcell-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/memcell-ai/vendors/memcell-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memcell-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memcell.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://memcell.ai/security
- group: start
  title: ''
  type: Login
  url: https://memcell.ai/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.memcell.ai/v1/platform
- group: auth
  href: https://artifacts.apis.io/memcell-ai/security/memcell-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memcell-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memcell-ai/security/memcell-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memcell-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memcell.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.memcell.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.memcell.ai/v1/sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://memcell.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memcell.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://memcell.ai/mcp
  - status: 200
    url: https://memcell.ai/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: MemCell provides a persistent memory engine for AI agents, enabling shared memory across workflows, integrations with Vercel AI SDK, LangGraph, OpenAI, CrewAI, and more. It offers SDKs, CLI tools, and a platform for storing instructions, skills, and data as memories that agents can recall, verify, and act upon, improving consistency and reducing prompt duplication. The service includes enterprise features, pricing plans, and a developer portal for integration.
image: https://memcell.ai/og.png
layout: provider
modified: '2026-11-18'
name: MemCell
nav: Providers
network: true
overview: 'MemCell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Platform, SDK, and Developers.


  The MemCell catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MemCell''s developer surface includes getting-started guide, documentation, API reference, pricing, and 15 more developer resources.'
plans:
- name: MemCell Plans Pricing
  plan_count: 4
  slug: memcell-ai-plans-pricing
random_paper: 22
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 37.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memcell-ai/memcell-ai-2026-12-08T230706.png
security:
- kind: domain-security
  name: MemCell Domain Security
  slug: memcell-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MemCell Vulnerability Disclosure
  slug: memcell-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: memcell-ai
tags:
- Artificial Intelligence
- Memory
- Platform
- SDK
- Developers
website: https://memcell.ai/
---
