---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: OpenScale Agentic Access
  operation_count: 33
  slug: openscale-agentic-access
  summary_line: 33 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.openscale.so/v1
  baseurl_source: declared
  description: The Anthropic Messages API, for Claude Code and Anthropic SDKs. Base URL `https://api.openscale.so/anthropic`.
  name: OpenScale Anthropic Messages API
  slug: openscale-anthropic-messages-api
- baseURL: https://api.openscale.so/v1
  baseurl_source: declared
  description: Run many chat completions from one JSONL file and collect the results within 24h.
  name: OpenScale Batch API
  slug: openscale-batch-api
- baseURL: https://api.openscale.so/v1
  baseurl_source: declared
  description: 'Stored conversations for the Responses API: create them, add and remove items, and use them with `conversation`.'
  name: OpenScale Conversations API
  slug: openscale-conversations-api
- baseURL: https://api.openscale.so/v1
  baseurl_source: declared
  description: The public model catalog.
  name: OpenScale Models API
  slug: openscale-models-api
- baseURL: https://api.openscale.so/v1
  baseurl_source: declared
  description: 'Reusable prompts for the Responses API: save versioned instructions, messages and settings, and use them with `prompt`.'
  name: OpenScale Prompts API
  slug: openscale-prompts-api
- baseURL: https://api.openscale.so/v1
  baseurl_source: declared
  description: 'The OpenAI Responses API, streamed or not: tools, reasoning and structured outputs.'
  name: OpenScale Responses API
  slug: openscale-responses-api
- baseURL: https://api.openscale.so/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions, streamed or not.
  name: OpenScale Chat Completions API
  slug: openscale-chat-completions-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/openscale/capabilities/openscale-capability-edges.yml
  title: OpenScale Business Capability Map
  type: CapabilityMap
  url: capabilities/openscale-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openscale/agentic-access/openscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openscale-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openscale/rate-limits/openscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openscale/plans/openscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openscale-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/openscale/rules/openscale-rules.yml
  title: ''
  type: Spectral
  url: rules/openscale-rules.yml
- group: design
  href: https://artifacts.apis.io/openscale/json-ld/openscale-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openscale-context.jsonld
- group: design
  href: https://artifacts.apis.io/openscale/vocabulary/openscale-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openscale-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openscale/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openscale/data-model/openscale-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openscale-data-model.yml
- group: build
  href: https://artifacts.apis.io/openscale/cli/openscale-cli.yml
  title: ''
  type: CLI
  url: cli/openscale-cli.yml
- group: operate
  href: https://artifacts.apis.io/openscale/changelog/openscale-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openscale-changelog.yml
- group: design
  href: https://artifacts.apis.io/openscale/conventions/openscale-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openscale-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://openscale.so/docs/models
- group: design
  href: https://artifacts.apis.io/openscale/lifecycle/openscale-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openscale-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openscale/errors/openscale-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openscale-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openscale/conformance/openscale-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openscale-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openscale/llms/openscale-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openscale-llms.txt
- group: other
  href: https://artifacts.apis.io/openscale/hosts/openscale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openscale-hosts.yml
- group: build
  href: https://artifacts.apis.io/openscale/integrations/openscale-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openscale-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openscale/vendors/openscale-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openscale-vendors.yml
- group: build
  href: https://artifacts.apis.io/openscale/packages/openscale-packages.yml
  title: ''
  type: SDKs
  url: packages/openscale-packages.yml
- group: build
  href: https://artifacts.apis.io/openscale/packages/openscale-packages.yml
  title: ''
  type: Packages
  url: packages/openscale-packages.yml
- group: auth
  href: https://artifacts.apis.io/openscale/authentication/openscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openscale-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openscale/security/openscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openscale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openscale.so/
- group: docs
  title: ''
  type: Documentation
  url: https://openscale.so/docs
- group: docs
  title: ''
  type: APIReference
  url: https://openscale.so/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://openscale.so/setup
- group: commercial
  title: ''
  type: Pricing
  url: https://openscale.so/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://openscale.so/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://openscale.so/status
- group: start
  title: ''
  type: SignUp
  url: https://app.openscale.so/signup
- group: start
  title: ''
  type: Login
  url: https://app.openscale.so/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openscale.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openscale.so/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://openscale.so/llms.txt
created: '2026-12-09'
description: 'OpenScale is a Y Combinator-backed inference provider that serves open-weight large language models (DeepSeek, GLM, Qwen, Kimi, MiniMax and others) through the API formats existing tools already speak: OpenAI Chat Completions, OpenAI Responses and Anthropic Messages. One API key works across every format, billed per token from a prepaid balance or covered by Forge and Unlimited plans, with stored responses, conversations, saved prompts, a Batch API, a CLI and tested setup guides for coding agents such as Claude Code and Codex.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: ChatCompletionChunk
  property_count: 7
  slug: openscale-chat-completion-chunk
- name: ChatCompletionRequest
  property_count: 20
  slug: openscale-chat-completion-request
- name: ChatCompletion
  property_count: 7
  slug: openscale-chat-completion
- name: Model
  property_count: 11
  slug: openscale-model
- name: Response
  property_count: 8
  slug: openscale-response
jsonld:
- class_count: 9
  name: Openscale Context
  property_count: 50
  slug: openscale-context
layout: provider
modified: '2026-12-09'
name: OpenScale
nav: Providers
network: true
overview: 'OpenScale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Anthropic Messages API, Batch API, Conversations API, and 4 more. Tagged areas include Artificial Intelligence, Inference, LLM, Open Models, and OpenAI-Compatible.


  The OpenScale catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenScale''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: OpenScale Plans Pricing
  plan_count: 3
  slug: openscale-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: OpenScale Rate Limits
  slug: openscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: OpenScale API Rules
  rule_count: 64
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 9
  slug: openscale-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.46
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenScale Authentication
  slug: openscale-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OpenScale Domain Security
  slug: openscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: openscale-batch-create-and-monitor
  slug: openscale-batch-create-and-monitor
  url: https://artifacts.apis.io/openscale/skills/openscale-batch-create-and-monitor.md
- name: openscale-create-and-retrieve-response
  slug: openscale-create-and-retrieve-response
  url: https://artifacts.apis.io/openscale/skills/openscale-create-and-retrieve-response.md
- name: openscale-create-conversation-with-items
  slug: openscale-create-conversation-with-items
  url: https://artifacts.apis.io/openscale/skills/openscale-create-conversation-with-items.md
slug: openscale
tags:
- Artificial Intelligence
- Inference
- LLM
- Open Models
- OpenAI-Compatible
- Anthropic Compatible
- Coding Agents
- Batch Processing
website: https://openscale.so/
---
