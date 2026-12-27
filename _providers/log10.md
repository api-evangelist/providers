---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Log10 Agentic Access
  operation_count: 10
  slug: log10-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://log10.io
  baseurl_source: spec
  description: API for submitting human and automated feedback on LLM completions, defining feedback tasks with structured scales, and accessing AutoFeedback predictions via GraphQL using completion identifiers.
  name: Log10 Feedback API
  slug: log10-feedback-api
- description: API for running automated evaluations and benchmarking logged completions across multiple LLM providers, generating performance reports and accuracy insights to support model selection and prompt opti
  name: Log10 Evaluation API
  slug: log10-evaluation-api
- baseURL: https://log10.io
  baseurl_source: spec
  description: Completions
  name: Log10 Completions API
  slug: log10-completions-api
- baseURL: https://log10.io
  baseurl_source: spec
  description: Feedback
  name: Log10 Feedback API
  slug: log10-feedback-api
- baseURL: https://log10.io
  baseurl_source: spec
  description: FeedbackTasks
  name: Log10 FeedbackTasks API
  slug: log10-feedbacktasks-api
- baseURL: https://log10.io
  baseurl_source: spec
  description: Sessions
  name: Log10 Sessions API
  slug: log10-sessions-api
artifact_total: 27
collections:
- collection_type: open
  name: Log10 Feedback API Spec Completions API
  slug: open-log10-completions-api
- collection_type: open
  name: Log10 API Spec Completions Feedback API
  slug: open-log10-feedback-api
- collection_type: open
  name: Log10 Feedback API Spec Completions FeedbackTasks API
  slug: open-log10-feedbacktasks-api
- collection_type: open
  name: Log10 Feedback API Spec Completions Sessions API
  slug: open-log10-sessions-api
common:
- group: other
  href: https://artifacts.apis.io/log10/capabilities/log10-capability-edges.yml
  title: Log10 Business Capability Map
  type: CapabilityMap
  url: capabilities/log10-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/log10/agentic-access/log10-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/log10-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/log10/security/log10-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/log10-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/log10/security/log10-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/log10-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/log10/authentication/log10-authentication.yml
  title: ''
  type: Authentication
  url: authentication/log10-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://log10.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.log10.io
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/log10-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/log10-io
- group: company
  title: ''
  type: Blog
  url: https://log10.io/news
- group: commercial
  title: ''
  type: Pricing
  url: https://log10.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://trust.log10.io
- group: other
  title: ''
  type: X
  url: https://x.com/log10io
- group: commercial
  href: https://artifacts.apis.io/log10/plans/log10-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/log10-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/log10/rate-limits/log10-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/log10-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/log10/finops/log10-finops.yml
  title: ''
  type: FinOps
  url: finops/log10-finops.yml
- group: design
  href: https://artifacts.apis.io/log10/vocabulary/log10-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/log10-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/log10/json-ld/log10-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/log10-context.jsonld
- group: docs
  href: https://artifacts.apis.io/log10/json-schema/completion.json
  title: ''
  type: JSONSchema
  url: json-schema/completion.json
- group: docs
  href: https://artifacts.apis.io/log10/json-schema/feedback.json
  title: ''
  type: JSONSchema
  url: json-schema/feedback.json
- group: docs
  href: https://artifacts.apis.io/log10/json-schema/feedback-task.json
  title: ''
  type: JSONSchema
  url: json-schema/feedback-task.json
- group: docs
  href: https://artifacts.apis.io/log10/json-schema/session.json
  title: ''
  type: JSONSchema
  url: json-schema/session.json
created: 2026-06-13
description: Log10 is an LLMOps platform that provides REST API and SDK capabilities for capturing, logging, and managing LLM completions across major providers such as OpenAI, Anthropic, Google Gemini, Mistral, and Meta Llama. The platform enables engineering teams to debug prompt chains, run automated evaluations, collect human and AI-generated feedback, and benchmark model outputs at scale. Log10 supports session-based tracing, tag-based filtering, and cost tracking to help organizations optimize accuracy and operational efficiency of their generative AI applications. Developers can integrate via a Python SDK, TypeScript SDK, or directly via the REST and GraphQL API using an API token and organization ID.
examples:
- key_count: 4
  name: Create Completion
  slug: create-completion
- key_count: 4
  name: Create Session
  slug: create-session
- key_count: 4
  name: Upload Feedback
  slug: upload-feedback
finops:
- has_sources: false
  method: generated
  name: Log10 Finops
  primary_unit: ''
  service_category: ''
  slug: log10-finops
  template: true
graphqls:
- description: 'Log10 exposes a GraphQL API for querying LLM completion data, retrieving feedback, and accessing auto-generated feedback (AutoFeedback) predictions. The API is used by the Log10 Python and TypeScript '
  name: Log10 GraphQL API
  slug: log10-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/log10.png
json_schemas:
- name: Completion
  property_count: 12
  slug: completion
- name: FeedbackTask
  property_count: 6
  slug: feedback-task
- name: Feedback
  property_count: 7
  slug: feedback
- name: Session
  property_count: 1
  slug: session
jsonld:
- class_count: 5
  name: Log10 Context
  property_count: 24
  slug: log10-context
layout: provider
modified: '2026-06-13'
name: Log10
nav: Providers
network: true
overview: 'Log10 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Feedback API, Completions API, and 4 more. Tagged areas include LLM, Logging, Observability, Evaluation, and Feedback.


  The Log10 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Log10''s developer surface includes authentication, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Log10 Plans Pricing
  plan_count: 0
  slug: log10-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Log10 Rate Limits
  slug: log10-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Log10 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: log10-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.98
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 53.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/log10/log10-2026-06-20T184646.png
security:
- kind: authentication
  name: Log10 Authentication
  slug: log10-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Log10 Domain Security
  slug: log10-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Log10 Trust Center
  slug: log10-trust-center
  summary_line: SOC 2, HIPAA
slug: log10
tags:
- LLM
- Logging
- Observability
- Evaluation
- Feedback
- Debugging
- LLMOps
- Artificial Intelligence
- Machine Learning
website: https://log10.io
---
