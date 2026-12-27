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
    agent_skills: false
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Parea AI Agentic Access
  operation_count: 20
  slug: parea-agentic-access
  summary_line: 20 operations · 12 acting
api_count: 1
apis:
- baseURL: https://parea-ai-backend-us-9ac16cdbc7a7b006.onporter.run
  baseurl_source: declared
  description: The Parea API from Parea AI — 19 operation(s) for parea.
  name: Parea AI Parea API
  slug: parea-parea-api
artifact_total: 21
collections:
- collection_type: open
  name: AI REST Parea API
  slug: open-parea-parea-api
common:
- group: other
  href: https://artifacts.apis.io/parea/capabilities/parea-capability-edges.yml
  title: Parea AI Business Capability Map
  type: CapabilityMap
  url: capabilities/parea-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/parea/agentic-access/parea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/parea/security/parea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parea-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/parea/authentication/parea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parea-authentication.yml
- group: auth
  href: https://artifacts.apis.io/parea/scopes/parea-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/parea-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.parea.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parea.ai
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/parea-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/parea-ai/
- group: company
  title: ''
  type: Blog
  url: https://docs.parea.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.parea.ai/#pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/PareaAI
- group: commercial
  href: https://artifacts.apis.io/parea/plans/parea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parea-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/parea/rate-limits/parea-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parea-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/parea/finops/parea-finops.yml
  title: ''
  type: FinOps
  url: finops/parea-finops.yml
- group: design
  href: https://artifacts.apis.io/parea/vocabulary/parea-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/parea-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/parea/json-ld/parea-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/parea-context.jsonld
created: 2026-06-13
description: Parea AI is an LLM evaluation, testing, and observability platform designed for AI engineering teams building production-ready LLM applications. The platform provides a REST API for managing prompt versions, running automated test suites, collecting human feedback, and tracking quality metrics across model versions. Parea supports experiment tracking with aggregate statistics, trace logging for end-to-end observability, and an LLM proxy gateway that enables unified access to multiple model providers with built-in caching and retries. Native SDKs for Python and TypeScript integrate with popular frameworks including OpenAI, Anthropic, LangChain, Instructor, DSPy, and LiteLLM, making it easy to instrument existing applications.
finops:
- has_sources: false
  method: generated
  name: Parea AI Finops
  primary_unit: ''
  service_category: ''
  slug: parea-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parea.png
json_schemas:
- name: AddColumnsSchema
  property_count: 2
  slug: AddColumnsSchema
- name: AddExperimentTraceLogsToAnnotationQueuesSchema
  property_count: 2
  slug: AddExperimentTraceLogsToAnnotationQueuesSchema
- name: AddTraceLogsToAnnotationQueuesSchema
  property_count: 2
  slug: AddTraceLogsToAnnotationQueuesSchema
- name: AnalyticsRequestSchema
  property_count: 2
  slug: AnalyticsRequestSchema
- name: AnnotationCriterionSchema
  property_count: 10
  slug: AnnotationCriterionSchema
- name: AnnotationQueueItemSchema
  property_count: 2
  slug: AnnotationQueueItemSchema
- name: AnnotationQueueSchema
  property_count: 5
  slug: AnnotationQueueSchema
- name: BootstrapEvalFullResultSchema
  property_count: 5
  slug: BootstrapEvalFullResultSchema
- name: TestCaseSchema
  property_count: 3
  slug: TestCaseSchema
- name: TraceLogSchema
  property_count: 43
  slug: TraceLogSchema
jsonld:
- class_count: 8
  name: Parea Context
  property_count: 25
  slug: parea-context
layout: provider
modified: '2026-06-13'
name: Parea AI
nav: Providers
network: true
overview: 'Parea AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Parea API. Tagged areas include LLM, Evaluation, Observability, Testing, and Prompt Management.


  The Parea AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Parea AI''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Parea AI Plans Pricing
  plan_count: 4
  slug: parea-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Parea AI Rate Limits
  slug: parea-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Parea AI — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: parea-jsonschema-spectral-rules
scopes:
- name: Parea AI Scopes
  scope_count: 0
  slug: parea-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 33.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.73
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 0.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 23.5
    contract_quality: 64.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/parea/parea-2026-06-20T191406.png
security:
- kind: authentication
  name: Parea AI Authentication
  slug: parea-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Parea AI Domain Security
  slug: parea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: parea
tags:
- LLM
- Evaluation
- Observability
- Testing
- Prompt Management
- AI Engineering
- Machine Learning
- Tracing
- Experimentation
- Human Feedback
website: https://www.parea.ai/
---
