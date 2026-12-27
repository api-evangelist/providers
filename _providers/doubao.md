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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: ByteDance Doubao Agentic Access
  operation_count: 7
  slug: doubao-agentic-access
  summary_line: 7 operations · 6 acting
api_count: 1
apis:
- description: OpenAI-compatible chat, responses, embedding, batch, image (Seedream), video (Seedance), 3D, and TTS APIs serving the Doubao model family. Base URL https://ark.cn-beijing.volces.com/api/v3. Includes t
  name: Volcano Engine Ark API
  slug: ark
- baseURL: https://ark.cn-beijing.volces.com/api/v3
  baseurl_source: declared
  description: The Batch API from ByteDance Doubao — 1 operation(s) for batch.
  name: ByteDance Doubao Batch API
  slug: doubao-batch-api
- baseURL: https://ark.cn-beijing.volces.com/api/v3
  baseurl_source: declared
  description: The Embeddings API from ByteDance Doubao — 1 operation(s) for embeddings.
  name: ByteDance Doubao Embeddings API
  slug: doubao-embeddings-api
- baseURL: https://ark.cn-beijing.volces.com/api/v3
  baseurl_source: declared
  description: The Images API from ByteDance Doubao — 1 operation(s) for images.
  name: ByteDance Doubao Images API
  slug: doubao-images-api
- baseURL: https://ark.cn-beijing.volces.com/api/v3
  baseurl_source: declared
  description: The Videos API from ByteDance Doubao — 2 operation(s) for videos.
  name: ByteDance Doubao Videos API
  slug: doubao-videos-api
- baseURL: https://ark.cn-beijing.volces.com/api/v3
  baseurl_source: declared
  description: The Chat Completions API from ByteDance Doubao — 1 operation(s) for chat completions.
  name: ByteDance Doubao Chat Completions API
  slug: doubao-chat-completions-api
artifact_total: 25
asyncapis:
- description: ''
  name: Doubao Webhooks
  slug: doubao-webhooks
collections:
- collection_type: open
  name: Volcano Engine Ark API (Doubao) Batch API
  slug: open-doubao-batch-api
- collection_type: open
  name: Volcano Engine Ark API (Doubao) Batch Chat API
  slug: open-doubao-chat-api
- collection_type: open
  name: Volcano Engine Ark API (Doubao) Batch Embeddings API
  slug: open-doubao-embeddings-api
- collection_type: open
  name: Volcano Engine Ark API (Doubao) Batch Images API
  slug: open-doubao-images-api
- collection_type: open
  name: Volcano Engine Ark API (Doubao) Batch Videos API
  slug: open-doubao-videos-api
- collection_type: open
  name: Volcano Engine Ark API (Doubao)
  slug: open-doubao
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.volcengine.com/
- group: design
  href: https://artifacts.apis.io/doubao/rules/doubao-rules.yml
  title: ''
  type: Spectral
  url: rules/doubao-rules.yml
- group: design
  href: https://artifacts.apis.io/doubao/json-ld/doubao-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/doubao-context.jsonld
- group: design
  href: https://artifacts.apis.io/doubao/vocabulary/doubao-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/doubao-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/doubao/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/doubao/asyncapi/doubao-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/doubao-webhooks.yml
- group: design
  href: https://artifacts.apis.io/doubao/data-model/doubao-data-model.yml
  title: ''
  type: DataModel
  url: data-model/doubao-data-model.yml
- group: auth
  href: https://artifacts.apis.io/doubao/security/doubao-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/doubao-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/doubao/conformance/doubao-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doubao-conformance.yml
- group: agent
  href: https://artifacts.apis.io/doubao/llms/doubao-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doubao-llms.txt
- group: agent
  href: https://artifacts.apis.io/doubao/well-known/doubao-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doubao-well-known.yml
- group: other
  href: https://artifacts.apis.io/doubao/hosts/doubao-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doubao-hosts.yml
- group: build
  href: https://artifacts.apis.io/doubao/integrations/doubao-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/doubao-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.volcengine.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.volcengine.com/docs/privacy-computing-platform?lang=zh
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.volcengine.com/docs/ark/quick-start?lang=zh
- group: company
  title: ''
  type: Blog
  url: https://www.volcengine.com/blog/
- group: other
  href: https://artifacts.apis.io/doubao/capabilities/doubao-capability-edges.yml
  title: ByteDance Doubao Business Capability Map
  type: CapabilityMap
  url: capabilities/doubao-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doubao/agentic-access/doubao-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doubao-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/doubao/security/doubao-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doubao-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/doubao/security/doubao-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doubao-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/doubao/authentication/doubao-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doubao-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bytedance
- group: company
  title: ''
  type: Website
  url: https://www.volcengine.com/product/doubao
- group: docs
  title: ''
  type: Documentation
  url: https://www.volcengine.com/docs/82379
- group: commercial
  href: https://artifacts.apis.io/doubao/plans/doubao-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doubao-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doubao/rate-limits/doubao-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doubao-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doubao/finops/doubao-finops.yml
  title: ''
  type: FinOps
  url: finops/doubao-finops.yml
created: '2026-05-08'
description: Doubao is ByteDance's foundation model family, served via the Volcano Engine Ark platform. Offers chat completions, deep reasoning, multimodal vision, embeddings, image generation (Seedream), video generation (Seedance), 3D generation, and TTS through OpenAI-compatible and native endpoints.
finops:
- has_sources: true
  method: generated
  name: ByteDance Doubao Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: doubao-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doubao.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 7
  slug: doubao-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: doubao-chat-completion-response
jsonld:
- class_count: 3
  name: Doubao Context
  property_count: 16
  slug: doubao-context
layout: provider
modified: '2026-10-06'
name: ByteDance Doubao
nav: Providers
network: true
overview: 'ByteDance Doubao publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Batch API, Embeddings API, Images API, and 3 more. Tagged areas include Artificial Intelligence, LLM, Inference, ByteDance, and Multi-Modal.


  The ByteDance Doubao catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  ByteDance Doubao''s developer surface includes getting-started guide, engineering blog, authentication, documentation, and 24 more developer resources.'
plans:
- name: ByteDance Doubao Plans Pricing
  plan_count: 2
  slug: doubao-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: ByteDance Doubao Rate Limits
  slug: doubao-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: ByteDance Doubao API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: doubao-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 17.9
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.21
  coverage:
    artifact_dirs: 29
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 66.9
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 38.1
  previous_composite: 41.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/doubao/doubao-2026-06-20T180218.png
security:
- kind: authentication
  name: ByteDance Doubao Authentication
  slug: doubao-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ByteDance Doubao Domain Security
  slug: doubao-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ByteDance Doubao Vulnerability Disclosure
  slug: doubao-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: doubao-video-task-management
  slug: doubao-video-task-management
  url: https://artifacts.apis.io/doubao/skills/doubao-video-task-management.md
slug: doubao
tags:
- Artificial Intelligence
- LLM
- Inference
- ByteDance
- Multi-Modal
- Volcano Engine
website: https://www.volcengine.com/product/doubao
---
