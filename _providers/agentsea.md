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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP surface exposed by the AgentSea NestJS module (@lov3kaizen/agentsea-nestjs) when enableRestApi/enableWebSocket are set. Documented operations are GET /agents, GET /agents/:name, POST /agents/:nam
  name: AgentSea Agent REST API
  slug: agent-rest-api
- description: OpenAI-compatible HTTP gateway shipped as @lov3kaizen/agentsea-gateway (and as the Elixir agentsea_web Phoenix app). Run createHTTPServer/startServer and POST /v1/chat/completions with any OpenAI SDK;
  name: AgentSea LLM Gateway
  slug: llm-gateway
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/agentsea/security/agentsea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentsea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentsea.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.agentsea.dev/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://www.agentsea.dev/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.agentsea.dev/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agentsea.dev/docs/quick-start/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lovekaizen/agentsea
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/lovekaizen/agentsea
- group: operate
  title: ''
  type: Support
  url: https://github.com/lovekaizen/agentsea/issues
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/lovekaizen/agentsea/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/lovekaizen/agentsea/blob/main/LICENSE
- group: build
  href: https://artifacts.apis.io/agentsea/packages/agentsea-packages.yml
  title: ''
  type: Packages
  url: packages/agentsea-packages.yml
- group: build
  href: https://artifacts.apis.io/agentsea/packages/agentsea-packages.yml
  title: ''
  type: SDKs
  url: packages/agentsea-packages.yml
- group: build
  href: https://artifacts.apis.io/agentsea/cli/agentsea-cli.yml
  title: ''
  type: CLI
  url: cli/agentsea-cli.yml
- group: design
  href: https://artifacts.apis.io/agentsea/components/agentsea-components.yml
  title: ''
  type: Components
  url: components/agentsea-components.yml
- group: agent
  href: https://artifacts.apis.io/agentsea/llms/agentsea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentsea-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentsea/authentication/agentsea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentsea-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentsea/conventions/agentsea-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentsea-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentsea/conformance/agentsea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentsea-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentsea/lifecycle/agentsea-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentsea-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/agentsea/changelog/agentsea-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentsea-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/agentsea/plans/agentsea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentsea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentsea/rate-limits/agentsea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentsea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentsea/terms/agentsea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentsea-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/agentsea/data-license/agentsea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentsea-data-license.yml
created: '2026-08-24'
description: AgentSea is an open-source agent development kit (ADK) for building agentic AI applications, authored by Michael Fatoki-Bello and published under the lovekaizen GitHub account. It ships as twenty TypeScript/Node packages on npm under the @lov3kaizen/agentsea-* scope and, separately, as fourteen native Elixir/OTP libraries on Hex (agentsea_*). The framework covers multi-provider LLM access, agent and crew orchestration, sequential/parallel workflows, memory, embeddings, guardrails, evaluation, red-teaming, cost tracking, semantic caching, document ingest, prompt management, browser and computer use, and voice (TTS/STT), plus a Model Context Protocol client and Agentic Commerce Protocol tooling. AgentSea is self-hosted software rather than a vendor-operated API - its HTTP surface (an /agents REST + Server-Sent Events + WebSocket API via the NestJS module, and an OpenAI-compatible /v1/chat/completions LLM gateway) runs inside the consumer's own deployment. MIT licensed.
image: https://agentsea.dev/opengraph-image
layout: provider
modified: '2026-08-24'
name: AgentSea
nav: Providers
network: true
overview: 'AgentSea is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Agent Orchestration, and LLM.


  AgentSea''s developer surface includes documentation, API reference, getting-started guide, support, changelog, CLI, authentication, and 18 more developer resources.'
plans:
- name: AgentSea Plans Pricing
  plan_count: 0
  slug: agentsea-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: AgentSea Rate Limits
  slug: agentsea-rate-limits
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: base
      contribution: -0.15
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 26.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 66.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 25.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentsea/agentsea-2026-09-02T144115.png
security:
- kind: authentication
  name: AgentSea Authentication
  slug: agentsea-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AgentSea Domain Security
  slug: agentsea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentsea
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agent Orchestration
- LLM
- MCP
- Agentic Commerce
- Open Source
- Developer Tools
- SDK
- TypeScript
- Elixir
- Voice
website: https://agentsea.dev
---
