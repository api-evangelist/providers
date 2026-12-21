---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Vora Compute Agentic Access
  operation_count: 6
  slug: voracompute-com-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.voracompute.com/v1
  baseurl_source: declared
  description: OpenAI-compatible Chat Completions, stateless Responses and Anthropic Messages endpoints serving open-weight Qwen models on EU-hosted GPUs, plus model listing and per-account usage/concurrency reporti
  name: Vora Compute Inference API
  slug: inference-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/voracompute-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/voracompute-com/agentic-access/voracompute-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voracompute-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/voracompute-com/rate-limits/voracompute-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voracompute-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voracompute-com/plans/voracompute-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voracompute-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voracompute-com/rules/voracompute-com-rules.yml
  title: ''
  type: Spectral
  url: rules/voracompute-com-rules.yml
- group: design
  href: https://artifacts.apis.io/voracompute-com/json-ld/voracompute-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voracompute-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/voracompute-com/vocabulary/voracompute-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voracompute-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voracompute-com/data-model/voracompute-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voracompute-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/voracompute-com/cli/voracompute-com-cli.yml
  title: ''
  type: CLI
  url: cli/voracompute-com-cli.yml
- group: design
  href: https://artifacts.apis.io/voracompute-com/conventions/voracompute-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voracompute-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/voracompute-com/lifecycle/voracompute-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voracompute-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voracompute-com/errors/voracompute-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voracompute-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voracompute-com/conformance/voracompute-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voracompute-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voracompute-com/llms/voracompute-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voracompute-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/voracompute-com/well-known/voracompute-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voracompute-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/voracompute-com/hosts/voracompute-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voracompute-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/voracompute-com/packages/voracompute-com-packages.yml
  title: ''
  type: SDKs
  url: packages/voracompute-com-packages.yml
- group: build
  href: https://artifacts.apis.io/voracompute-com/packages/voracompute-com-packages.yml
  title: ''
  type: Packages
  url: packages/voracompute-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/voracompute-com/authentication/voracompute-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voracompute-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voracompute-com/security/voracompute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voracompute-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voracompute.com
- group: docs
  title: ''
  type: Documentation
  url: https://inference.voracompute.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://inference.voracompute.com/docs
- group: other
  title: ''
  type: APICatalog
  url: https://voracompute.com/.well-known/api-catalog
- group: other
  title: ''
  type: APICatalog
  url: https://inference.voracompute.com/.well-known/api-catalog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://inference.voracompute.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://voracompute.com/inference
- group: company
  title: ''
  type: Blog
  url: https://voracompute.com/blog
- group: operate
  title: ''
  type: Support
  url: https://voracompute.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://inference.voracompute.com/signup
- group: start
  title: ''
  type: Console
  url: https://inference.voracompute.com/console
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inference.voracompute.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inference.voracompute.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://inference.voracompute.com/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voracompute
created: '2026-12-16'
description: Vora Compute is a European company that runs open-weight language models (currently Qwen4 35B-A3B) on GPUs in the European Union and sells access through Chat, a desktop app, the Vora CLI and an Inference API under one flat-rate per-person subscription. The Inference API offers OpenAI-compatible Chat Completions, a stateless OpenAI Responses endpoint and an Anthropic-compatible Messages endpoint at api.voracompute.com, with zero retention of prompts and completions and concurrency-based rather than token-based limits.
image: https://voracompute.com/favicon.ico
json_schemas:
- name: AnthropicMessagesRequest
  property_count: 12
  slug: voracompute-com-anthropic-messages-request
- name: ChatCompletionChunk
  property_count: 7
  slug: voracompute-com-chat-completion-chunk
- name: ChatCompletionRequest
  property_count: 20
  slug: voracompute-com-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: voracompute-com-chat-completion-response
- name: ResponsesRequest
  property_count: 12
  slug: voracompute-com-responses-request
- name: UsageResponse
  property_count: 7
  slug: voracompute-com-usage-response
jsonld:
- class_count: 22
  name: Voracompute Com Context
  property_count: 80
  slug: voracompute-com-context
layout: provider
modified: '2026-12-18'
name: Vora Compute
nav: Providers
network: true
overview: 'Vora Compute publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Inference API. Tagged areas include Artificial Intelligence, Inference, Open-Weight Models, OpenAI-Compatible, and Anthropic Compatible.


  The Vora Compute catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vora Compute''s developer surface includes CLI, authentication, documentation, getting-started guide, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: Vora Compute Plans Pricing
  plan_count: 5
  slug: voracompute-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Vora Compute Rate Limits
  slug: voracompute-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Vora Compute API Rules
  rule_count: 73
  severity_counts:
    error: 65
    hint: 0
    info: 5
    warn: 3
  slug: voracompute-com-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.0
    developer_ergonomics: 64.5
    discoverability: 83.9
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vora Compute Authentication
  slug: voracompute-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Vora Compute Domain Security
  slug: voracompute-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: voracompute-chat-completion
  slug: voracompute-com-chat-completion
slug: voracompute-com
tags:
- Artificial Intelligence
- Inference
- Open-Weight Models
- OpenAI-Compatible
- Anthropic Compatible
- European Union
- Data Residency
- Company
website: https://voracompute.com
---
