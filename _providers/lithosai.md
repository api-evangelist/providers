---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: LithosAI Agentic Access
  operation_count: 3
  slug: lithosai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 2
apis:
- baseURL: https://api.lithosai.cloud/v1
  baseurl_source: declared
  description: 模型查询接口。
  name: LithosAI Models API
  slug: lithosai-models-api
- baseURL: https://api.lithosai.cloud/v1
  baseurl_source: declared
  description: 兼容 OpenAI 的 Chat Completions 接口。
  name: LithosAI Chat Completions API
  slug: lithosai-chat-completions-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/lithosai/agentic-access/lithosai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lithosai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lithosai/rate-limits/lithosai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lithosai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lithosai/plans/lithosai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lithosai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lithosai/rules/lithosai-rules.yml
  title: ''
  type: Spectral
  url: rules/lithosai-rules.yml
- group: design
  href: https://artifacts.apis.io/lithosai/json-ld/lithosai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lithosai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lithosai/vocabulary/lithosai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lithosai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lithosai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lithosai/data-model/lithosai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lithosai-data-model.yml
- group: build
  href: https://artifacts.apis.io/lithosai/cli/lithosai-cli.yml
  title: ''
  type: CLI
  url: cli/lithosai-cli.yml
- group: design
  href: https://artifacts.apis.io/lithosai/conventions/lithosai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lithosai-conventions.yml
- group: design
  href: https://artifacts.apis.io/lithosai/lifecycle/lithosai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lithosai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lithosai/errors/lithosai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lithosai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lithosai/conformance/lithosai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lithosai-conformance.yml
- group: other
  href: https://artifacts.apis.io/lithosai/overlays/lithosai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lithosai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lithosai/llms/lithosai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lithosai-llms.txt
- group: other
  href: https://artifacts.apis.io/lithosai/a2a/lithosai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lithosai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lithosai/well-known/lithosai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lithosai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lithosai/hosts/lithosai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lithosai-hosts.yml
- group: build
  href: https://artifacts.apis.io/lithosai/integrations/lithosai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lithosai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lithosai/vendors/lithosai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lithosai-vendors.yml
- group: build
  href: https://artifacts.apis.io/lithosai/packages/lithosai-packages.yml
  title: ''
  type: SDKs
  url: packages/lithosai-packages.yml
- group: build
  href: https://artifacts.apis.io/lithosai/packages/lithosai-packages.yml
  title: ''
  type: Packages
  url: packages/lithosai-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lithosai.com
- group: auth
  href: https://artifacts.apis.io/lithosai/authentication/lithosai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lithosai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lithosai/security/lithosai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lithosai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lithosai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lithosai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.lithosai.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lithos-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lithosai.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.lithosai.com/billing
- group: start
  title: ''
  type: Login
  url: https://console.lithosai.cloud/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lithosai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lithosai.com/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.lithosai.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.lithosai.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lithosai
- group: other
  title: ''
  type: X
  url: https://x.com/lithos_ai
created: '2026-12-23'
description: LithosAI (LithosAI Inc., Pittsburgh, PA) builds ultra-fast agentic infrastructure for enterprises, letting teams run AI agents, swarms and fleets on premises or in their own VPC, with fast inference and isolated CPU sandboxes for tools, checkpoints and branching agent workspaces. Its OpenAI-compatible inference API serves open models such as DeepSeek and GLM and plugs into coding agents including Claude Code, Codex, Cline and OpenHands. Founded by Carnegie Mellon computer science professors Dimitrios Skarlatos and Zhihao Jia, and backed by Unusual Ventures.
image: https://www.lithosai.com/og-card.png
json_schemas:
- name: ChatCompletionChunk
  property_count: 6
  slug: lithosai-chat-completion-chunk
- name: ChatCompletionResponse
  property_count: 6
  slug: lithosai-chat-completion-response
- name: CreateChatCompletionRequest
  property_count: 19
  slug: lithosai-create-chat-completion-request
- name: ModelListResponse
  property_count: 2
  slug: lithosai-model-list-response
- name: Model
  property_count: 4
  slug: lithosai-model
jsonld:
- class_count: 15
  name: Lithosai Context
  property_count: 47
  slug: lithosai-context
layout: provider
modified: '2026-12-23'
name: LithosAI
nav: Providers
network: true
overview: 'LithosAI publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Models API and Chat Completions API. Tagged areas include Company, Artificial Intelligence, AI Agents, Inference, and LLM.


  The LithosAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LithosAI''s developer surface includes CLI, API reference, authentication, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: LithosAI Plans Pricing
  plan_count: 1
  slug: lithosai-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: LithosAI Rate Limits
  slug: lithosai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: LithosAI API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: lithosai-rules
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.82
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 84.4
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LithosAI Authentication
  slug: lithosai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: LithosAI Domain Security
  slug: lithosai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lithosai-chat-completion
  slug: lithosai-chat-completion
  url: https://artifacts.apis.io/lithosai/skills/lithosai-chat-completion.md
slug: lithosai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Inference
- LLM
- OpenAI-Compatible
- Sandbox
- Infrastructure
website: https://www.lithosai.com/
---
