---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ask AI search platforms prompts and get normalized answers, cited sources, and brand‑mention checks.
  name: PromptData REST API and MCP Server
  slug: promptdata-rest-api-and-mcp-server
- baseURL: https://api.promptdata.dev/v1
  baseurl_source: declared
  description: 'Ask prompts of AI platforms and get back the answer, its sources and the brands it mentioned. Authenticate with "Authorization: Bearer pd_live_...". Every error body has error.code, error.message and '
  name: PromptData API API
  slug: promptdata-api-api
artifact_total: 8
asyncapis:
- description: ''
  name: Promptdata Dev Webhooks
  slug: promptdata-dev-webhooks
common:
- group: design
  href: https://artifacts.apis.io/promptdata-dev/rules/promptdata-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/promptdata-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/promptdata-dev/json-ld/promptdata-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptdata-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptdata-dev/vocabulary/promptdata-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptdata-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/promptdata-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/promptdata-dev/asyncapi/promptdata-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/promptdata-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/promptdata-dev/data-model/promptdata-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptdata-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/promptdata-dev/cli/promptdata-dev-cli.yml
  title: ''
  type: CLI
  url: cli/promptdata-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/promptdata-dev/conventions/promptdata-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/promptdata-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/promptdata-dev/conventions/promptdata-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/promptdata-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/promptdata-dev/authentication/promptdata-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptdata-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/promptdata-dev/errors/promptdata-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptdata-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptdata-dev/conformance/promptdata-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptdata-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/promptdata-dev/llms/promptdata-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptdata-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptdata-dev/mcp/promptdata-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptdata-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/promptdata-dev/well-known/promptdata-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptdata-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptdata-dev/hosts/promptdata-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/promptdata-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://promptdata.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://promptdata.dev/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://promptdata.dev/blog
- group: start
  title: ''
  type: Login
  url: https://promptdata.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://promptdata.dev/setup
- group: docs
  title: ''
  type: APIReference
  url: https://promptdata.dev/docs/api
- group: auth
  href: https://artifacts.apis.io/promptdata-dev/security/promptdata-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptdata-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://promptdata.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://promptdata.dev/docs/mcp
created: '2026-12-21'
description: PromptData provides a pay‑per‑answer REST API and hosted Multi‑Channel Prompt (MCP) server that aggregates responses from twelve leading AI search platforms, including ChatGPT, Google AI Mode, Gemini, Claude, Grok, and Perplexity. The service normalizes answers, cites sources, and checks for brand mentions, offering developers a single endpoint to query diverse AI models. Documentation, pricing, and usage details are publicly available, and the platform supports integration via OpenAPI specifications.
image: https://promptdata.dev/og.png
jsonld:
- class_count: 1
  name: Promptdata Dev Context
  property_count: 1
  slug: promptdata-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.promptdata.dev.
  name: PromptData MCP Server
  slug: promptdata-dev-mcp-yml
modified: '2026-12-21'
name: PromptData
nav: Providers
network: true
overview: 'PromptData publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Artificial Intelligence, Agent Integration, and No‑subscription pricing.


  The PromptData catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PromptData''s developer surface includes CLI, authentication, engineering blog, getting-started guide, API reference, documentation, and 19 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: PromptData API Rules
  rule_count: 58
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 5
  slug: promptdata-dev-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.12
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 45.5
    developer_ergonomics: 57.4
    discoverability: 66.7
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PromptData Authentication
  slug: promptdata-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PromptData Domain Security
  slug: promptdata-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: promptdata-dev
tags:
- Artificial Intelligence
- Agent Integration
- No‑subscription pricing
website: https://promptdata.dev/
---
