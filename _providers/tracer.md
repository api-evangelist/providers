---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Tracer Agentic Access
  operation_count: 6
  slug: tracer-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://app.tracerml.ai/v1
  baseurl_source: declared
  description: The Decisions API from Tracer, for decisions.
  name: Tracer Decisions API
  slug: tracer-decisions-api
- baseURL: https://app.tracerml.ai/v1
  baseurl_source: declared
  description: The Models API from Tracer, for models.
  name: Tracer Models API
  slug: tracer-models-api
- baseURL: https://app.tracerml.ai/v1
  baseurl_source: declared
  description: The Privacy API from Tracer, for privacy.
  name: Tracer Privacy API
  slug: tracer-privacy-api
- baseURL: https://app.tracerml.ai/v1
  baseurl_source: declared
  description: The Sbrain API from Tracer, for sbrain.
  name: Tracer Sbrain API
  slug: tracer-sbrain-api
- baseURL: https://app.tracerml.ai/v1
  baseurl_source: declared
  description: The Chat Completions API from Tracer, for chat completions.
  name: Tracer Chat Completions API
  slug: tracer-chat-completions-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/tracer/agentic-access/tracer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tracer-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tracer/plans/tracer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tracer-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tracer/rules/tracer-rules.yml
  title: ''
  type: Spectral
  url: rules/tracer-rules.yml
- group: design
  href: https://artifacts.apis.io/tracer/json-ld/tracer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tracer-context.jsonld
- group: design
  href: https://artifacts.apis.io/tracer/vocabulary/tracer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tracer-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tracer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tracer/data-model/tracer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tracer-data-model.yml
- group: operate
  href: https://artifacts.apis.io/tracer/changelog/tracer-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tracer-changelog.yml
- group: design
  href: https://artifacts.apis.io/tracer/conventions/tracer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tracer-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tracer/lifecycle/tracer-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tracer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tracer/lifecycle/tracer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tracer-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tracer/errors/tracer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tracer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tracer/conformance/tracer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tracer-conformance.yml
- group: other
  href: https://artifacts.apis.io/tracer/overlays/tracer-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tracer-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tracer/llms/tracer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracer-llms.txt
- group: agent
  href: https://artifacts.apis.io/tracer/llms/tracer-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracer-app-llms.txt
- group: other
  href: https://artifacts.apis.io/tracer/hosts/tracer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tracer-hosts.yml
- group: build
  href: https://artifacts.apis.io/tracer/integrations/tracer-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tracer-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tracer/vendors/tracer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tracer-vendors.yml
- group: build
  href: https://artifacts.apis.io/tracer/packages/tracer-packages.yml
  title: ''
  type: SDKs
  url: packages/tracer-packages.yml
- group: build
  href: https://artifacts.apis.io/tracer/packages/tracer-packages.yml
  title: ''
  type: Packages
  url: packages/tracer-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://tracerml.ai/research/pricing-capability/
- group: auth
  href: https://artifacts.apis.io/tracer/authentication/tracer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tracer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tracer/security/tracer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tracerml.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://app.tracerml.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.tracerml.ai/docs/api.md
- group: company
  title: ''
  type: Blog
  url: https://tracerml.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tracerml.ai/changelog/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/adrida/tracer
- group: start
  title: ''
  type: Login
  url: https://app.tracerml.ai/
- group: other
  title: ''
  type: Playground
  url: https://app.tracerml.ai/playground
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.tracerml.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.tracerml.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://tracerml.ai/llms.txt
created: '2026-12-24'
description: 'Tracer is an independent, Y Combinator-backed AI research lab focused on post-training technology: capability transfer, knowledge distillation, intelligence allocation and coordinated inference. It publishes open research and open-weight models such as PIIX-560m for masking personal data and secrets, the TRACER open-source library for learning when to defer, and offers a model platform at app.tracerml.ai with stateless OpenAI-compatible Chat Completions and a dedicated Decisions API, plus the Echo product exposed as a single OpenAI-compatible model endpoint.'
image: https://tracerml.ai/assets/og.png
json_schemas:
- name: BillingReceipt
  property_count: 4
  slug: tracer-billing-receipt
- name: ChatRequest
  property_count: 8
  slug: tracer-chat-request
- name: DecisionRequest
  property_count: 3
  slug: tracer-decision-request
- name: DecisionResponse
  property_count: 5
  slug: tracer-decision-response
jsonld:
- class_count: 4
  name: Tracer Context
  property_count: 18
  slug: tracer-context
layout: provider
modified: '2026-12-24'
name: Tracer
nav: Providers
network: true
overview: 'Tracer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Decisions API, Models API, Privacy API, and 2 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Knowledge Distillation.


  The Tracer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tracer''s developer surface includes changelog, pricing, authentication, documentation, API reference, engineering blog, and 29 more developer resources.'
plans:
- name: Tracer Plans Pricing
  plan_count: 4
  slug: tracer-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Tracer Rate Limits
  slug: tracer-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Tracer API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: tracer-rules
score:
  band: strong
  composite: 54.6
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
    base: 54.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.62
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 72.6
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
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
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tracer Authentication
  slug: tracer-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tracer Domain Security
  slug: tracer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: tracer-chat-completion
  slug: tracer-chat-completion
  url: https://artifacts.apis.io/tracer/skills/tracer-chat-completion.md
- name: tracer-decision
  slug: tracer-decision
  url: https://artifacts.apis.io/tracer/skills/tracer-decision.md
- name: tracer-redact-pii
  slug: tracer-redact-pii
  url: https://artifacts.apis.io/tracer/skills/tracer-redact-pii.md
slug: tracer
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Knowledge Distillation
- Privacy
- OpenAI-Compatible
- Research
website: https://tracerml.ai/
---
