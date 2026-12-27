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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: The Concentrate AI Responses API provides a unified interface for interacting with multiple AI model providers.
  name: Concentrate API
  slug: concentrate-api-2
- baseURL: https://api.concentrate.ai
  baseurl_source: declared
  description: The Decisions API from Concentrate — 1 operation(s) for decisions.
  name: Concentrate Decisions API
  slug: concentrate-decisions-api
- baseURL: https://api.concentrate.ai
  baseurl_source: declared
  description: The Messages API from Concentrate — 2 operation(s) for messages.
  name: Concentrate Messages API
  slug: concentrate-messages-api
- baseURL: https://api.concentrate.ai
  baseurl_source: declared
  conformant_ops: 0
  description: The Models API from Concentrate — 4 operation(s) for models.
  name: Concentrate Models API
  slug: concentrate-models-api
- baseURL: https://api.concentrate.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Responses API from Concentrate — 3 operation(s) for responses.
  name: Concentrate Responses API
  slug: concentrate-responses-api
- baseURL: https://api.concentrate.ai
  baseurl_source: declared
  description: The Systemone API from Concentrate — 2 operation(s) for systemone.
  name: Concentrate Systemone API
  slug: concentrate-systemone-api
- baseURL: https://api.concentrate.ai
  baseurl_source: declared
  description: The Chat Completions API from Concentrate — 2 operation(s) for chat completions.
  name: Concentrate Chat Completions API
  slug: concentrate-chat-completions-api
artifact_total: 23
common:
- group: design
  href: https://artifacts.apis.io/concentrate/rules/concentrate-rules.yml
  title: ''
  type: Spectral
  url: rules/concentrate-rules.yml
- group: design
  href: https://artifacts.apis.io/concentrate/json-ld/concentrate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/concentrate-context.jsonld
- group: design
  href: https://artifacts.apis.io/concentrate/vocabulary/concentrate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/concentrate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/concentrate/data-model/concentrate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/concentrate-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.concentrate.ai/
- group: auth
  href: https://artifacts.apis.io/concentrate/authentication/concentrate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/concentrate-authentication.yml
- group: design
  href: https://artifacts.apis.io/concentrate/errors/concentrate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/concentrate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/concentrate/conformance/concentrate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/concentrate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/concentrate/llms/concentrate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/concentrate-llms.txt
- group: agent
  href: https://artifacts.apis.io/concentrate/well-known/concentrate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/concentrate-well-known.yml
- group: other
  href: https://artifacts.apis.io/concentrate/hosts/concentrate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/concentrate-hosts.yml
- group: other
  href: https://artifacts.apis.io/concentrate/vendors/concentrate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/concentrate-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.concentrate.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://concentrate.ai/docs/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://concentrate.ai/docs/llms.txt
- group: auth
  href: https://artifacts.apis.io/concentrate/security/concentrate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/concentrate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/concentrate/security/concentrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/concentrate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://concentrate.ai
- group: docs
  title: ''
  type: Documentation
  url: https://concentrate.ai/docs/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://concentrate.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://concentrate.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://concentrate.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://concentrate.ai/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://concentrate.ai/auth/login
- group: commercial
  href: https://artifacts.apis.io/concentrate/terms/concentrate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/concentrate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/concentrate/privacy/concentrate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/concentrate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/concentrate/eligibility/concentrate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/concentrate-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/concentrate/ai-preferences/concentrate-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/concentrate-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/concentrate/data-license/concentrate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/concentrate-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.concentrate.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.concentrate.ai/.well-known/skills/index.json
coverage:
  checked: '2026-10-29'
  detail: OpenAPI spec at https://concentrate.ai/docs/api-reference/openapi.json is unrelated to Concentrate and cannot be used.
  evidence:
  - status: 200
    url: https://concentrate.ai/docs/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Concentrate.ai is a managed LLM gateway that unifies access to dozens of large language models through a single API. It provides spend tracking, fallbacks, team controls, audit logs, security features like SOC 2 Type II compliance, data redaction, and zero‑data‑retention options, enabling teams to integrate AI safely and cost‑effectively.
image: https://concentrate.ai/og-image.png
json_schemas:
- name: GetV1DecisionsResponse
  property_count: 5
  slug: concentrate-get-v1-decisions-response
- name: GetV1ModelsAuthorsAuthorResponse
  property_count: 1
  slug: concentrate-get-v1-models-authors-author-response
- name: GetV1ModelsModelProvidersProviderResponse
  property_count: 1
  slug: concentrate-get-v1-models-model-providers-provider-response
- name: GetV1ModelsProvidersProviderModelsResponse
  property_count: 1
  slug: concentrate-get-v1-models-providers-provider-models-response
- name: PostV1ChatCompletionsRequest2
  property_count: 36
  slug: concentrate-post-v1-chat-completions-request2
- name: PostV1ChatCompletionsResponse
  property_count: 10
  slug: concentrate-post-v1-chat-completions-response
- name: PostV1MessagesRequest
  property_count: 28
  slug: concentrate-post-v1-messages-request
- name: PostV1ResponsesRequest
  property_count: 31
  slug: concentrate-post-v1-responses-request
- name: PostV1SystemoneRequest2
  property_count: 4
  slug: concentrate-post-v1-systemone-request2
jsonld:
- class_count: 22
  name: Concentrate Context
  property_count: 90
  slug: concentrate-context
layout: provider
modified: '2026-10-29'
name: Concentrate
nav: Providers
network: true
overview: 'Concentrate is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Decisions API, Messages API, Models API, and 4 more. Tagged areas include Company, Artificial Intelligence, LLM, Gateways, and Platform.


  The Concentrate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Concentrate''s developer surface includes authentication, getting-started guide, API reference, documentation, engineering blog, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Concentrate Plans Pricing
  plan_count: 0
  slug: concentrate-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Concentrate Rate Limits
  slug: concentrate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Concentrate API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: concentrate-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.0
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 29.3
    developer_ergonomics: 48.1
    discoverability: 78.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    conformance: derived
    contracts:
      callable: 87.5
      derived: 7
      marker_coverage: 87.5
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/concentrate/concentrate-2026-11-03T125043.png
security:
- kind: authentication
  name: Concentrate Authentication
  slug: concentrate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Concentrate Domain Security
  slug: concentrate-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Concentrate Trust Center
  slug: concentrate-trust-center
  summary_line: SOC 2, HIPAA
slug: concentrate
tags:
- Company
- Artificial Intelligence
- LLM
- Gateways
- Platform
website: https://concentrate.ai
---
