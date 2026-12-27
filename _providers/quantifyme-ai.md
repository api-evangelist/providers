---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: QuantifyMe Agentic Access
  operation_count: 39
  slug: quantifyme-ai-agentic-access
  summary_line: 39 operations · 18 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: End-to-end automation for ChatGPT, Claude, scripts.
  name: QuantifyMe AI agents API
  slug: quantifyme-ai-ai-agents-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: Trial keys, personal keys, identity.
  name: QuantifyMe Auth API
  slug: quantifyme-ai-auth-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: Public catalogue, leaderboard, activity feed, forking, payouts.
  name: QuantifyMe Community API
  slug: quantifyme-ai-community-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: OHLC candles, indicators.
  name: QuantifyMe Data API
  slug: quantifyme-ai-data-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: Live signal delivery (webhook, Telegram).
  name: QuantifyMe Deploy API
  slug: quantifyme-ai-deploy-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: Public schemas — no auth required.
  name: QuantifyMe Discovery API
  slug: quantifyme-ai-discovery-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: List, fetch, delete trained models.
  name: QuantifyMe Models API
  slug: quantifyme-ai-models-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: Run inference, fetch cached signals.
  name: QuantifyMe Prediction API
  slug: quantifyme-ai-prediction-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: Generate Python strategy code from natural language.
  name: QuantifyMe Strategy API
  slug: quantifyme-ai-strategy-api
- baseURL: https://api.quantifyme.ai
  baseurl_source: declared
  description: Submit and poll training jobs.
  name: QuantifyMe Training API
  slug: quantifyme-ai-training-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/quantifyme-ai/capabilities/quantifyme-ai-capability-edges.yml
  title: QuantifyMe Business Capability Map
  type: CapabilityMap
  url: capabilities/quantifyme-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quantifyme-ai/agentic-access/quantifyme-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quantifyme-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quantifyme-ai/plans/quantifyme-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quantifyme-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quantifyme-ai/rules/quantifyme-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/quantifyme-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/quantifyme-ai/json-ld/quantifyme-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quantifyme-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/quantifyme-ai/vocabulary/quantifyme-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quantifyme-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/quantifyme-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/quantifyme-ai/data-model/quantifyme-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quantifyme-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/quantifyme-ai/errors/quantifyme-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quantifyme-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quantifyme-ai/conformance/quantifyme-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quantifyme-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quantifyme-ai/llms/quantifyme-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quantifyme-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/quantifyme-ai/well-known/quantifyme-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quantifyme-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/quantifyme-ai/hosts/quantifyme-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quantifyme-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/quantifyme-ai/vendors/quantifyme-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quantifyme-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://quantifyme.ai/login
- group: auth
  href: https://artifacts.apis.io/quantifyme-ai/authentication/quantifyme-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quantifyme-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quantifyme-ai/security/quantifyme-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quantifyme-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quantifyme.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://quantifyme.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://quantifyme.ai/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://quantifyme.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quantifyme.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quantifyme.ai/privacy
created: '2026-11-22'
description: QuantifyMe provides an AI-driven platform that lets users describe a forex or crypto trading strategy in plain English and receive a trained model that generates live trading signals. The service offers trial API keys without signup, community‑shared strategies, backtesting tools, and webhook integrations for automated trading. It aims to democratize algorithmic trading for developers and agents.
image: https://quantifyme.ai/assets/og-card-2.png
json_schemas:
- name: FromTemplateRequest
  property_count: 11
  slug: quantifyme-ai-from-template-request
- name: GenerateRequest
  property_count: 17
  slug: quantifyme-ai-generate-request
- name: OneShotRequest
  property_count: 9
  slug: quantifyme-ai-one-shot-request
- name: OneShotSseEvents
  property_count: 4
  slug: quantifyme-ai-one-shot-sse-events
- name: OneShotStatusResponse
  property_count: 20
  slug: quantifyme-ai-one-shot-status-response
- name: TrainRequest
  property_count: 20
  slug: quantifyme-ai-train-request
jsonld:
- class_count: 26
  name: Quantifyme Ai Context
  property_count: 119
  slug: quantifyme-ai-context
layout: provider
modified: '2026-11-22'
name: QuantifyMe
nav: Providers
network: true
overview: 'QuantifyMe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including AI agents API, Auth API, Community API, and 7 more. Tagged areas include Artificial Intelligence, Trading, Foreign Exchange, Cryptocurrency, and Platform.


  The QuantifyMe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuantifyMe''s developer surface includes authentication, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: QuantifyMe Plans Pricing
  plan_count: 2
  slug: quantifyme-ai-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: QuantifyMe API Rules
  rule_count: 63
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 7
  slug: quantifyme-ai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.28
      facet: regulatory
      mean: 20.6
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 82.4
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: QuantifyMe Authentication
  slug: quantifyme-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: QuantifyMe Domain Security
  slug: quantifyme-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: quantifyme-ai-check-usage
  slug: quantifyme-ai-check-usage
  url: https://artifacts.apis.io/quantifyme-ai/skills/quantifyme-ai-check-usage.md
- name: quantifyme-ai-compute-indicators
  slug: quantifyme-ai-compute-indicators
  url: https://artifacts.apis.io/quantifyme-ai/skills/quantifyme-ai-compute-indicators.md
- name: quantifyme-ai-deploy-model
  slug: quantifyme-ai-deploy-model
  url: https://artifacts.apis.io/quantifyme-ai/skills/quantifyme-ai-deploy-model.md
- name: quantifyme-ai-generate-strategy
  slug: quantifyme-ai-generate-strategy
  url: https://artifacts.apis.io/quantifyme-ai/skills/quantifyme-ai-generate-strategy.md
- name: quantifyme-ai-prediction-workflow
  slug: quantifyme-ai-prediction-workflow
  url: https://artifacts.apis.io/quantifyme-ai/skills/quantifyme-ai-prediction-workflow.md
slug: quantifyme-ai
tags:
- Artificial Intelligence
- Trading
- Foreign Exchange
- Cryptocurrency
- Platform
website: https://quantifyme.ai/
---
