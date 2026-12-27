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
- description: Managed Compute Platform (MCP) API providing endpoints for inference tasks and human-assisted operations.
  name: Flixconomy MCP
  slug: flixconomy-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/flixconomy-ai/llms/flixconomy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flixconomy-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/flixconomy-ai/hosts/flixconomy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flixconomy-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.flixconomy.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.flixconomy.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://www.flixconomy.ai/login
- group: auth
  href: https://artifacts.apis.io/flixconomy-ai/security/flixconomy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flixconomy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flixconomy.ai/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite probing known endpoints.
  evidence:
  - status: 405
    url: https://api.flixconomy.ai/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Flixconomy GmbH provides an AI agent platform that connects artificial intelligence agents with real human assistance and offers a Managed Compute Platform (MCP) for tasks such as asking questions, renting humans for short tasks, and running inference models on dedicated hardware in Germany. The service includes REST and MCP endpoints, pricing per request, and aims to support AGI testing via its Ari AI.
image: https://www.flixconomy.ai/flixconomy-logo.svg
layout: provider
modified: '2026-11-08'
name: Flixconomy GmbH
nav: Providers
network: true
overview: Flixconomy GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Human-in-the-loop, MCP, Inference, and Platform.
random_paper: 23
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flixconomy-ai/flixconomy-ai-2026-12-08T205944.png
security:
- kind: domain-security
  name: Flixconomy GmbH Domain Security
  slug: flixconomy-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flixconomy-ai
tags:
- Artificial Intelligence
- Human-in-the-loop
- MCP
- Inference
- Platform
website: https://flixconomy.ai/
---
