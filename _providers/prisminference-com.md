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
    cli: na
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Prism Agentic Access
  operation_count: 10
  slug: prisminference-com-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.prisminference.com
  baseurl_source: declared
  description: Anthropic-compatible inference.
  name: Prism Anthropic API
  slug: prisminference-com-anthropic-api
- baseURL: https://api.prisminference.com
  baseurl_source: declared
  description: The Health API from Prism, for health.
  name: Prism Health API
  slug: prisminference-com-health-api
- baseURL: https://api.prisminference.com
  baseurl_source: declared
  description: OpenAI-compatible model discovery.
  name: Prism Models API
  slug: prisminference-com-models-api
- baseURL: https://api.prisminference.com
  baseurl_source: declared
  description: OpenAI-compatible inference.
  name: Prism Open AI API
  slug: prisminference-com-openai-api
- baseURL: https://api.prisminference.com
  baseurl_source: declared
  description: The Prism Inference API API from Prism, for prism inference api.
  name: Prism Prism Inference API
  slug: prisminference-com-prism-inference-api-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/prisminference-com/agentic-access/prisminference-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prisminference-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/prisminference-com/rate-limits/prisminference-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prisminference-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prisminference-com/plans/prisminference-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prisminference-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prisminference-com/rules/prisminference-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prisminference-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prisminference-com/json-ld/prisminference-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prisminference-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/prisminference-com/vocabulary/prisminference-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prisminference-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prisminference-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prisminference-com/data-model/prisminference-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prisminference-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/prisminference-com/changelog/prisminference-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prisminference-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/prisminference-com/conventions/prisminference-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prisminference-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/prisminference-com/lifecycle/prisminference-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prisminference-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prisminference-com/errors/prisminference-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prisminference-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prisminference-com/conformance/prisminference-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prisminference-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prisminference-com/llms/prisminference-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prisminference-com-llms.txt
- group: other
  href: https://artifacts.apis.io/prisminference-com/a2a/prisminference-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prisminference-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/prisminference-com/well-known/prisminference-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prisminference-com-security.txt
- group: agent
  href: https://artifacts.apis.io/prisminference-com/well-known/prisminference-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prisminference-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prisminference-com/hosts/prisminference-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prisminference-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/prisminference-com/integrations/prisminference-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/prisminference-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/prisminference-com/vendors/prisminference-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prisminference-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.prisminference.com</code
- group: auth
  href: https://artifacts.apis.io/prisminference-com/authentication/prisminference-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prisminference-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prisminference-com/security/prisminference-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prisminference-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prisminference-com/security/prisminference-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prisminference-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prisminference.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prisminference.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.prisminference.com/api-reference/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prisminference.com/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.prisminference.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://prisminference.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prisminference.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prisminference.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prisminference.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prisminference.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://prisminference.com/security
- group: operate
  title: ''
  type: Support
  url: https://cal.com/team/prismai/help
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/GRknuaygCC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamprismai/
- group: other
  title: ''
  type: X
  url: https://x.com/prism_videos
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/prism
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://prisminference.com/privacy
created: '2026-12-23'
description: Prism (Prism Technologies Inc, backed by Y Combinator) runs a low-latency inference platform for open-weight models such as DeepSeek-V4.1-Flash, Kimi, GLM, Gemma and Qwen, exposed through OpenAI Chat Completions, OpenAI Responses and Anthropic Messages compatible APIs at api.prisminference.com. It targets coding agents, offers serverless pay-per-token endpoints, elastic private endpoints, reserved dedicated deployments and batch, and commits to zero data retention and no training on API inputs or outputs.
image: https://prisminference.com/favicon.ico
json_schemas:
- name: ChatCompletionRequest
  property_count: 13
  slug: prisminference-com-chat-completion-request
- name: MessageRequest
  property_count: 11
  slug: prisminference-com-message-request
- name: Message
  property_count: 8
  slug: prisminference-com-message
- name: Model
  property_count: 8
  slug: prisminference-com-model
- name: ResponseRequest
  property_count: 18
  slug: prisminference-com-response-request
- name: Response
  property_count: 9
  slug: prisminference-com-response
jsonld:
- class_count: 25
  name: Prisminference Com Context
  property_count: 66
  slug: prisminference-com-context
layout: provider
modified: '2026-12-23'
name: Prism
nav: Providers
network: true
overview: 'Prism publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Anthropic API, Health API, Models API, and 2 more. Tagged areas include Company, Artificial Intelligence, Inference, LLM, and Open-Weight Models.


  The Prism catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prism''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Prism Plans Pricing
  plan_count: 4
  slug: prisminference-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Prism Rate Limits
  slug: prisminference-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Prism API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: prisminference-com-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 62.8
    discoverability: 83.9
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prism Authentication
  slug: prisminference-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Prism Domain Security
  slug: prisminference-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prism Vulnerability Disclosure
  slug: prisminference-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: prisminference-com-run-anthropic-message
  slug: prisminference-com-run-anthropic-message
  url: https://artifacts.apis.io/prisminference-com/skills/prisminference-com-run-anthropic-message.md
- name: prisminference-com-run-chat-completion
  slug: prisminference-com-run-chat-completion
  url: https://artifacts.apis.io/prisminference-com/skills/prisminference-com-run-chat-completion.md
slug: prisminference-com
tags:
- Company
- Artificial Intelligence
- Inference
- LLM
- Open-Weight Models
- OpenAI-Compatible
- Anthropic Compatible
- Coding Agents
- Zero Data Retention
website: https://prisminference.com
---
