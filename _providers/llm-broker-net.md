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
  dimensions:
    agent_card: conformant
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
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: LLM Broker Agentic Access
  operation_count: 22
  slug: llm-broker-net-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The Account API from LLM Broker — 2 operation(s) for account.
  name: LLM Broker Account API
  slug: llm-broker-net-account-api
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The Account & payment API from LLM Broker — 7 operation(s) for account & payment.
  name: LLM Broker Account & payment API
  slug: llm-broker-net-account-payment-api
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The Chat API from LLM Broker — 2 operation(s) for chat.
  name: LLM Broker Chat API
  slug: llm-broker-net-chat-api
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The Models API from LLM Broker — 1 operation(s) for models.
  name: LLM Broker Models API
  slug: llm-broker-net-models-api
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The OpenAI-compatible API from LLM Broker — 4 operation(s) for openai-compatible.
  name: LLM Broker Open AI Compatible API
  slug: llm-broker-net-openai-compatible-api
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The Routing API from LLM Broker — 2 operation(s) for routing.
  name: LLM Broker Routing API
  slug: llm-broker-net-routing-api
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The Status API from LLM Broker — 1 operation(s) for status.
  name: LLM Broker Status API
  slug: llm-broker-net-status-api
- baseURL: https://api.llm-broker.net
  baseurl_source: declared
  description: The Video API from LLM Broker — 3 operation(s) for video.
  name: LLM Broker Video API
  slug: llm-broker-net-video-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/llm-broker-net/capabilities/llm-broker-net-capability-edges.yml
  title: LLM Broker Business Capability Map
  type: CapabilityMap
  url: capabilities/llm-broker-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/llm-broker-net/agentic-access/llm-broker-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/llm-broker-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/llm-broker-net/rules/llm-broker-net-rules.yml
  title: ''
  type: Spectral
  url: rules/llm-broker-net-rules.yml
- group: design
  href: https://artifacts.apis.io/llm-broker-net/json-ld/llm-broker-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/llm-broker-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/llm-broker-net/vocabulary/llm-broker-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/llm-broker-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/llm-broker-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/llm-broker-net/data-model/llm-broker-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/llm-broker-net-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://llm-broker.net/security-policy
- group: auth
  href: https://artifacts.apis.io/llm-broker-net/authentication/llm-broker-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/llm-broker-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/llm-broker-net/errors/llm-broker-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/llm-broker-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/llm-broker-net/conformance/llm-broker-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/llm-broker-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/llm-broker-net/llms/llm-broker-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/llm-broker-net-llms.txt
- group: other
  href: https://artifacts.apis.io/llm-broker-net/a2a/llm-broker-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/llm-broker-net-a2a.yml
- group: auth
  href: https://artifacts.apis.io/llm-broker-net/well-known/llm-broker-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/llm-broker-net-security.txt
- group: auth
  href: https://artifacts.apis.io/llm-broker-net/well-known/llm-broker-net-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/llm-broker-net-api-security.txt
- group: agent
  href: https://artifacts.apis.io/llm-broker-net/well-known/llm-broker-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/llm-broker-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/llm-broker-net/hosts/llm-broker-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/llm-broker-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/llm-broker-net/vendors/llm-broker-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/llm-broker-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://llm-broker.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://llm-broker.net/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://llm-broker.net/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://llm-broker.net/api/docs
- group: auth
  href: https://artifacts.apis.io/llm-broker-net/security/llm-broker-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/llm-broker-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/llm-broker-net/security/llm-broker-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/llm-broker-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://llm-broker.net/
created: '2026-11-17'
description: LLM Broker provides a unified API gateway that aggregates multiple large language model providers, offering live token pricing, performance metrics, and routing based on user-defined criteria such as cost, speed, and capabilities. Users can access text, image, and speech models via a single OpenAI‑compatible endpoint, with free trial access and detailed documentation for quick integration.
image: https://llm-broker.net/images/og/llm-broker.jpg
json_schemas:
- name: BrokerAccountKey
  property_count: 7
  slug: llm-broker-net-broker-account-key
- name: BrokerBillingStatus
  property_count: 9
  slug: llm-broker-net-broker-billing-status
- name: BrokerCreateAccountRequest
  property_count: 9
  slug: llm-broker-net-broker-create-account-request
- name: BrokerRecommendation
  property_count: 8
  slug: llm-broker-net-broker-recommendation
- name: ChatCompletionRequest
  property_count: 15
  slug: llm-broker-net-chat-completion-request
- name: ChatCompletionResponse
  property_count: 8
  slug: llm-broker-net-chat-completion-response
jsonld:
- class_count: 16
  name: Llm Broker Net Context
  property_count: 74
  slug: llm-broker-net-context
layout: provider
modified: '2026-11-17'
name: LLM Broker
nav: Providers
network: true
overview: 'LLM Broker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Account & payment API, Chat API, and 5 more. Tagged areas include Company.


  The LLM Broker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LLM Broker''s developer surface includes authentication, getting-started guide, API reference, and 22 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: LLM Broker API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 5
  slug: llm-broker-net-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.17
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/llm-broker-net/llm-broker-net-2026-12-08T225035.png
security:
- kind: authentication
  name: LLM Broker Authentication
  slug: llm-broker-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LLM Broker Domain Security
  slug: llm-broker-net-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: LLM Broker Vulnerability Disclosure
  slug: llm-broker-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: llm-broker-net-buy-account
  slug: llm-broker-net-buy-account
  url: https://artifacts.apis.io/llm-broker-net/skills/llm-broker-net-buy-account.md
- name: llm-broker-net-create-video
  slug: llm-broker-net-create-video
  url: https://artifacts.apis.io/llm-broker-net/skills/llm-broker-net-create-video.md
slug: llm-broker-net
tags:
- Company
website: https://llm-broker.net/
---
