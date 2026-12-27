---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Ondemand Agentic Access
  operation_count: 22
  slug: ondemand-agentic-access
  summary_line: 22 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.on-demand.io
  baseurl_source: declared
  description: The Chat API from Ondemand — 7 operation(s) for chat.
  name: Ondemand Chat API
  slug: ondemand-chat-api
- baseURL: https://api.on-demand.io
  baseurl_source: declared
  description: The Config API from Ondemand — 2 operation(s) for config.
  name: Ondemand Config API
  slug: ondemand-config-api
- baseURL: https://api.on-demand.io
  baseurl_source: declared
  description: The Execute API from Ondemand — 3 operation(s) for execute.
  name: Ondemand Execute API
  slug: ondemand-execute-api
- baseURL: https://api.on-demand.io
  baseurl_source: declared
  description: The Media API from Ondemand — 2 operation(s) for media.
  name: Ondemand Media API
  slug: ondemand-media-api
- baseURL: https://api.on-demand.io
  baseurl_source: declared
  description: The User API from Ondemand — 2 operation(s) for user.
  name: Ondemand User API
  slug: ondemand-user-api
- baseURL: https://api.on-demand.io
  baseurl_source: declared
  description: The Workflow API from Ondemand — 2 operation(s) for workflow.
  name: Ondemand Workflow API
  slug: ondemand-workflow-api
artifact_total: 21
asyncapis:
- description: ''
  name: Ondemand Webhooks
  slug: ondemand-webhooks
collections:
- collection_type: open
  name: OnDemand AI Chat API
  slug: open-ondemand-chat-api
- collection_type: open
  name: OnDemand AI Chat Config API
  slug: open-ondemand-config-api
- collection_type: open
  name: OnDemand AI Chat Execute API
  slug: open-ondemand-execute-api
- collection_type: open
  name: OnDemand AI Chat Media API
  slug: open-ondemand-media-api
- collection_type: open
  name: OnDemand AI Chat User API
  slug: open-ondemand-user-api
- collection_type: open
  name: OnDemand AI Chat Workflow API
  slug: open-ondemand-workflow-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.on-demand.io/rss/
- group: company
  title: ''
  type: Website
  url: https://www.on-demand.io/
- group: agent
  href: https://artifacts.apis.io/ondemand/agentic-access/ondemand-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ondemand-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ondemand/security/ondemand-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ondemand-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.on-demand.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.on-demand.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.on-demand.io/reference/intro-to-ondemand-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.on-demand.io/docs/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://app.on-demand.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.on-demand.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/on-demand-io
- group: auth
  href: https://artifacts.apis.io/ondemand/authentication/ondemand-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ondemand-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ondemand/llms/ondemand-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ondemand-llms.txt
- group: build
  href: https://artifacts.apis.io/ondemand/packages/ondemand-packages.yml
  title: ''
  type: Packages
  url: packages/ondemand-packages.yml
- group: build
  href: https://artifacts.apis.io/ondemand/packages/ondemand-packages.yml
  title: ''
  type: SDKs
  url: packages/ondemand-packages.yml
- group: agent
  href: https://artifacts.apis.io/ondemand/mcp/ondemand-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ondemand-mcp.yml
- group: other
  href: https://artifacts.apis.io/ondemand/overlays/ondemand-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ondemand-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ondemand/conformance/ondemand-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ondemand-conformance.yml
- group: design
  href: https://artifacts.apis.io/ondemand/errors/ondemand-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ondemand-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ondemand/lifecycle/ondemand-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ondemand-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ondemand/asyncapi/ondemand-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ondemand-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ondemand/conventions/ondemand-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ondemand-conventions.yml
- group: design
  href: https://artifacts.apis.io/ondemand/data-model/ondemand-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ondemand-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ondemand/rate-limits/ondemand-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ondemand-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/ondemand/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: OnDemand AI (on-demand.io) is a RAG-powered AI Platform-as-a-Service that lets companies infuse AI into their products without managing model infrastructure. The platform exposes a REST API for chat sessions and queries against a library of predefined, BYOI (Bring Your Own Inference) and BYOM (Bring Your Own Model) fulfillment models, media ingestion and vector search, Knowledge / REST-API / IoT(MQTT) agents, an Agents Flow Builder for workflow automation, and cloud services for speech-to-text, text-to-speech and language translation. API access is authenticated with API keys, supports sync / stream / webhook response modes, offset- and cursor-based pagination, and per-object rate limits. Surfaced as a Canaan Partners portfolio lead and enriched from the provider's public developer documentation at docs.on-demand.io.
image: https://files.readme.io/52eb008-favicon.ico
layout: provider
modified: '2026-10-06'
name: Ondemand
nav: Providers
network: true
overview: 'Ondemand publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Chat API, Config API, Execute API, and 3 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, RAG, and Agents.


  The Ondemand catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ondemand''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, authentication, and 19 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 4
  name: Ondemand Rate Limits
  slug: ondemand-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Ondemand API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 4
  slug: ondemand-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.64
  coverage:
    artifact_dirs: 28
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ondemand/ondemand-2026-08-07T190238.png
security:
- kind: authentication
  name: Ondemand Authentication
  slug: ondemand-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ondemand Domain Security
  slug: ondemand-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Submit and retrieve a chat batch
  slug: ondemand-batch-chat
  url: https://artifacts.apis.io/ondemand/skills/ondemand-batch-chat.md
- name: Run a RAG chat query
  slug: ondemand-chat-query
  url: https://artifacts.apis.io/ondemand/skills/ondemand-chat-query.md
- name: Ingest media for retrieval
  slug: ondemand-media-ingest
  url: https://artifacts.apis.io/ondemand/skills/ondemand-media-ingest.md
slug: ondemand
tags:
- Company
- Artificial Intelligence
- Machine Learning
- RAG
- Agents
- LLM
- Platform-as-a-Service
- Chat
- Workflow Automation
- Vector Search
website: https://www.on-demand.io/
---
