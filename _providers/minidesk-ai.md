---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.minidesk.ai
  baseurl_source: declared
  description: 'miniDesk AI API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: miniDesk AI API
  slug: minidesk-ai-api
artifact_total: 14
asyncapis:
- description: ''
  name: Minidesk Ai Webhooks
  slug: minidesk-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/minidesk-ai/capabilities/minidesk-ai-capability-edges.yml
  title: miniDesk AI Business Capability Map
  type: CapabilityMap
  url: capabilities/minidesk-ai-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/minidesk-ai/rate-limits/minidesk-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/minidesk-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/minidesk-ai/plans/minidesk-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minidesk-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/minidesk-ai/rules/minidesk-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/minidesk-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/minidesk-ai/json-ld/minidesk-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/minidesk-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/minidesk-ai/vocabulary/minidesk-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/minidesk-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/minidesk-ai/asyncapi/minidesk-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/minidesk-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/minidesk-ai/data-model/minidesk-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/minidesk-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/minidesk-ai/conventions/minidesk-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/minidesk-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/minidesk-ai/authentication/minidesk-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/minidesk-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/minidesk-ai/conformance/minidesk-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minidesk-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/minidesk-ai/llms/minidesk-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minidesk-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/minidesk-ai/a2a/minidesk-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/minidesk-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/minidesk-ai/well-known/minidesk-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minidesk-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/minidesk-ai/hosts/minidesk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/minidesk-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/minidesk-ai/vendors/minidesk-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/minidesk-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.minidesk.ai/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/miniDesk
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.minidesk.ai/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.minidesk.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/minidesk-ai/security/minidesk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minidesk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minidesk.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.minidesk.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://minidesk.ai/en/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minidesk.ai/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minidesk.ai/en/privacy/
coverage:
  checked: '2026-11-18'
  detail: GraphQL endpoint and MCP server return 401 Unauthorized, requiring authentication.
  evidence:
  - status: 401
    url: https://api.minidesk.ai/v1/graphql
  - status: 401
    url: https://api.minidesk.ai/mcp
  reason: auth-required
  state: gated
created: '2026-11-18'
description: miniDesk AI provides free AI-powered customer support software for small teams, offering a shared email inbox, live chat, web forms, and an AI agent that answers from your own documents via a REST API and MCP server. It is made by MP Enterprise (SIREN 838786085) and sold at a flat price per workspace with free and paid plans. The platform integrates with email, chat, social messengers, and supports AI assistants like Claude.
image: https://minidesk.ai/opengraph-image.png?v=5
json_schemas:
- name: GetTicketsResponse
  property_count: 2
  slug: minidesk-ai-get-tickets-response
- name: GetV1TicketsResponse
  property_count: 2
  slug: minidesk-ai-get-v1-tickets-response
- name: GetV1WebhooksResponse
  property_count: 1
  slug: minidesk-ai-get-v1-webhooks-response
- name: PostMcpResponse
  property_count: 3
  slug: minidesk-ai-post-mcp-response
- name: PostV1TicketsRequest
  property_count: 2
  slug: minidesk-ai-post-v1-tickets-request
- name: PostV1WebhooksResponse
  property_count: 6
  slug: minidesk-ai-post-v1-webhooks-response
jsonld:
- class_count: 13
  name: Minidesk Ai Context
  property_count: 17
  slug: minidesk-ai-context
layout: provider
modified: '2026-11-18'
name: miniDesk AI
nav: Providers
network: true
overview: 'miniDesk AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Support, Help Desk, Customer Service, and Live Chat.


  The miniDesk AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  miniDesk AI''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, and 21 more developer resources.'
plans:
- name: miniDesk AI Plans Pricing
  plan_count: 5
  slug: minidesk-ai-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: miniDesk AI Rate Limits
  slug: minidesk-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: miniDesk AI API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: minidesk-ai-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 41.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.76
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 34.2
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: miniDesk AI Authentication
  slug: minidesk-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: miniDesk AI Domain Security
  slug: minidesk-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: minidesk-ai
tags:
- AI Support
- Help Desk
- Customer Service
- Live Chat
website: https://minidesk.ai/
---
