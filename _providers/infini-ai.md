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
    agent_skills: false
    agentic_access: false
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: OpenAI-compatible model-inference API over Infini-AI's catalog of open- and closed-source models. Bearer (API Key) authentication; chat/completions, models, embeddings and image/video generation endpo
  name: Infini-AI GenStudio Large-Model Service (MaaS)
  slug: infini-ai-genstudio-large-model-service-maas
- baseURL: https://cloud.infini-ai.com
  baseurl_source: declared
  description: Infini-AI (无问芯穹) API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Infini-AI (无问芯穹) API
  slug: infini-ai-api
artifact_total: 12
common:
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infini-ai.com/
- group: design
  href: https://artifacts.apis.io/infini-ai/rules/infini-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/infini-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/infini-ai/json-ld/infini-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/infini-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/infini-ai/vocabulary/infini-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infini-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infini-ai/data-model/infini-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/infini-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/infini-ai/changelog/infini-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/infini-ai-changelog.yml
- group: operate
  href: https://artifacts.apis.io/infini-ai/lifecycle/infini-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/infini-ai-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/infini-ai/hosts/infini-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infini-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/infini-ai/vendors/infini-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infini-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.infini-ai.com/legal/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.infini-ai.com/legal/privacy.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.infini-ai.com
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.infini-ai.com/gen-studio/api/reference/maas.html
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.infini-ai.com/gen-studio/api/get-started/overview.html
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.infini-ai.com/gen-studio/api/usage-and-billing/billing.html
- group: start
  title: ''
  type: SignUp
  url: https://cloud.infini-ai.com
- group: auth
  href: https://artifacts.apis.io/infini-ai/authentication/infini-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infini-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/infini-ai/errors/infini-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infini-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infini-ai/conventions/infini-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/infini-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/infini-ai/lifecycle/infini-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/infini-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/infini-ai/conformance/infini-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infini-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infini-ai/llms/infini-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infini-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/infini-ai/security/infini-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infini-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.infini-ai.com
coverage:
  checked: '2026-12-10'
  detail: OpenAPI endpoint https://cloud.infini-ai.com/openapi.json returned HTML UI instead of a spec, making the contract unreadable.
  evidence:
  - status: 200
    url: https://cloud.infini-ai.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Infini-AI (无问芯穹 / Infinigence AI) is a Chinese AGI compute and model-service platform, backed by Qiming, that helps teams optimize model development, fine-tuning, and inference across heterogeneous compute. Its GenStudio large-model service (MaaS) exposes an OpenAI-compatible REST API over a broad catalog of open- and closed-source models (LLM chat/completions plus image and video generation), with LoRA/SFT fine-tuning and multi-LoRA deployment. The platform also offers a fully managed ComfyUI workflow-hosting service (with a WebSocket API) and an Agent Service Platform for building and deploying agent applications and skills. Developers authenticate with a tenant-managed API Key sent as a Bearer token; tenant/IAM, usage analytics, rate limits, billing, and error-code references are documented at docs.infini-ai.com and the cloud console.
image: https://content.cloud.infini-ai.com/platform-web-prod/logo_small.png
json_schemas:
- name: PostApiBridgeV1ListmessagesRequest
  property_count: 6
  slug: infini-ai-post-api-bridge-v1-listmessages-request
- name: PostApiBridgeV1RespondinterruptRequest
  property_count: 10
  slug: infini-ai-post-api-bridge-v1-respondinterrupt-request
- name: PostApiBridgeV1SendmessageRequest
  property_count: 6
  slug: infini-ai-post-api-bridge-v1-sendmessage-request
- name: PostChatCompletionsRequest
  property_count: 5
  slug: infini-ai-post-chat-completions-request
- name: PostChatCompletionsResponse
  property_count: 2
  slug: infini-ai-post-chat-completions-response
- name: PostV1ChatCompletionsRequest
  property_count: 9
  slug: infini-ai-post-v1-chat-completions-request
jsonld:
- class_count: 15
  name: Infini Ai Context
  property_count: 33
  slug: infini-ai-context
layout: provider
modified: '2026-07-18'
name: Infini-AI (无问芯穹)
nav: Providers
network: true
overview: 'Infini-AI (无问芯穹) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Model as a Service.


  The Infini-AI (无问芯穹) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Infini-AI (无问芯穹)''s developer surface includes documentation, changelog, API reference, getting-started guide, pricing, signup flow, authentication, and 17 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Infini-AI (无问芯穹) API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: infini-ai-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 15.1
      score: 17.3
      weight: 0.15
    base: 29.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.5
  facets:
    access_clarity: 22.3
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 25.6
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infini-ai/infini-ai-2026-07-25T212217.png
security:
- kind: authentication
  name: Infini-AI (无问芯穹) Authentication
  slug: infini-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Infini-AI (无问芯穹) Domain Security
  slug: infini-ai-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: infini-ai
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Model as a Service
- Inference
- ComfyUI
- Agents
- AGI Compute
- OpenAI-Compatible
website: https://docs.infini-ai.com
---
