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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Pipeshift Agentic Access
  operation_count: 9
  slug: pipeshift-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.pipeshift.com
  baseurl_source: declared
  description: The Audio API from Pipeshift, for audio.
  name: Pipeshift Audio API
  slug: pipeshift-audio-api
- baseURL: https://api.pipeshift.com
  baseurl_source: declared
  description: The Chat API from Pipeshift, for chat.
  name: Pipeshift Chat API
  slug: pipeshift-chat-api
- baseURL: https://api.pipeshift.com
  baseurl_source: declared
  description: The Embedding Generation API from Pipeshift, for embedding generation.
  name: Pipeshift Embedding Generation API
  slug: pipeshift-embedding-generation-api
- baseURL: https://api.pipeshift.com
  baseurl_source: declared
  description: The FastAPI API from Pipeshift, for fastapi.
  name: Pipeshift Fast API
  slug: pipeshift-fastapi-api
- baseURL: https://api.pipeshift.com
  baseurl_source: declared
  description: The Pipeshift Inference API API from Pipeshift, for pipeshift inference api.
  name: Pipeshift Pipeshift Inference API
  slug: pipeshift-pipeshift-inference-api-api
artifact_total: 21
common:
- group: build
  href: https://artifacts.apis.io/pipeshift/integrations/pipeshift-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pipeshift-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/pipeshift/agentic-access/pipeshift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pipeshift-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pipeshift/rules/pipeshift-rules.yml
  title: ''
  type: Spectral
  url: rules/pipeshift-rules.yml
- group: design
  href: https://artifacts.apis.io/pipeshift/json-ld/pipeshift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pipeshift-context.jsonld
- group: design
  href: https://artifacts.apis.io/pipeshift/vocabulary/pipeshift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pipeshift-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pipeshift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pipeshift/data-model/pipeshift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pipeshift-data-model.yml
- group: design
  href: https://artifacts.apis.io/pipeshift/conventions/pipeshift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pipeshift-conventions.yml
- group: design
  href: https://artifacts.apis.io/pipeshift/lifecycle/pipeshift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pipeshift-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pipeshift/errors/pipeshift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pipeshift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pipeshift/conformance/pipeshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipeshift-conformance.yml
- group: other
  href: https://artifacts.apis.io/pipeshift/hosts/pipeshift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pipeshift-hosts.yml
- group: other
  href: https://artifacts.apis.io/pipeshift/vendors/pipeshift-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pipeshift-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pipeshift/authentication/pipeshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipeshift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pipeshift/security/pipeshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipeshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipeshift.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.pipeshift.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.pipeshift.com/redoc
- group: company
  title: ''
  type: Blog
  url: https://pipeshift.com/blog
- group: start
  title: ''
  type: Login
  url: https://dashboard.pipeshift.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipeshift.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipeshift.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pipeshift
- group: company
  title: ''
  type: Twitter
  url: https://x.com/PipeshiftAI
- group: other
  title: ''
  type: Subprocessors
  url: https://pipeshift.com/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://pipeshift.com/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://pipeshift.com/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pipeshift.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://pipeshift.com/privacy-policy
created: '2026-12-23'
description: Pipeshift is a Y Combinator-backed AI inference platform that provides production infrastructure, tooling and inference orchestration for deploying open-source and custom AI models (LLMs, speech-to-text, text-to-speech, embeddings) as dedicated deployments across clouds and regions in the US, EU and India. Its inference API exposes OpenAI-style chat completions, audio transcription, embeddings and reranking over bearer-token authentication.
json_schemas:
- name: Body_audio_transcription
  property_count: 13
  slug: pipeshift-body-audio-transcription
- name: ChatCompletionRequest
  property_count: 18
  slug: pipeshift-chat-completion-request
- name: EmbeddingRequest
  property_count: 5
  slug: pipeshift-embedding-request
- name: EmbeddingsResponse
  property_count: 4
  slug: pipeshift-embeddings-response
- name: RerankRequest
  property_count: 7
  slug: pipeshift-rerank-request
- name: TranscriptionVerboseResponse
  property_count: 6
  slug: pipeshift-transcription-verbose-response
jsonld:
- class_count: 48
  name: Pipeshift Context
  property_count: 95
  slug: pipeshift-context
layout: provider
modified: '2026-12-23'
name: Pipeshift
nav: Providers
network: true
overview: 'Pipeshift publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Audio API, Chat API, Embedding Generation API, and 2 more. Tagged areas include Inference, Artificial Intelligence, LLM, Machine Learning, and Model Deployment.


  The Pipeshift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pipeshift''s developer surface includes authentication, documentation, API reference, engineering blog, and 25 more developer resources.'
plans:
- name: Pipeshift Plans Pricing
  plan_count: 0
  slug: pipeshift-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Pipeshift Rate Limits
  slug: pipeshift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Pipeshift API Rules
  rule_count: 48
  severity_counts:
    error: 39
    hint: 0
    info: 6
    warn: 3
  slug: pipeshift-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 32.0
    discoverability: 62.5
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 80.0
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
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pipeshift Authentication
  slug: pipeshift-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pipeshift Domain Security
  slug: pipeshift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: pipeshift-chat-completion
  slug: pipeshift-chat-completion
  url: https://artifacts.apis.io/pipeshift/skills/pipeshift-chat-completion.md
- name: pipeshift-embed-and-rerank
  slug: pipeshift-embed-and-rerank
  url: https://artifacts.apis.io/pipeshift/skills/pipeshift-embed-and-rerank.md
- name: pipeshift-transcribe-audio
  slug: pipeshift-transcribe-audio
  url: https://artifacts.apis.io/pipeshift/skills/pipeshift-transcribe-audio.md
slug: pipeshift
tags:
- Inference
- Artificial Intelligence
- LLM
- Machine Learning
- Model Deployment
- Speech-to-Text
- Embeddings
- Company
website: https://pipeshift.com
---
