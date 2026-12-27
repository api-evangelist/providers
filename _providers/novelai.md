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
    pagination_ratio: partial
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
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: NovelAI Agentic Access
  operation_count: 52
  slug: novelai-agentic-access
  summary_line: 52 operations · 35 acting
api_count: 1
apis:
- description: NovelAI API provides programmatic access to AI image generation and text generation capabilities.
  name: NovelAI API
  slug: novelai
- baseURL: https://api.novelai.net
  baseurl_source: declared
  description: The /ai/ API from NovelAI — 9 operation(s) for /ai/.
  name: NovelAI /ai/ API
  slug: novelai-ai-api
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The /ai/module/ API from NovelAI — 3 operation(s) for /ai/module/.
  name: NovelAI /ai/module/ API
  slug: novelai-ai-module-api
- baseURL: https://api.novelai.net
  baseurl_source: declared
  description: The / API from NovelAI — 1 operation(s) for /.
  name: NovelAI / API
  slug: novelai-default-api
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The /user/ API from NovelAI — 28 operation(s) for /user/.
  name: NovelAI /user/ API
  slug: novelai-user-api
- baseURL: https://api.novelai.net
  baseurl_source: spec
  description: The /user/subscription/ API from NovelAI — 2 operation(s) for /user/subscription/.
  name: NovelAI /user/subscription/ API
  slug: novelai-user-subscription-api
artifact_total: 39
collections:
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /ai/ API
  slug: open-novelai-ai-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /ai/module/ API
  slug: open-novelai-ai-module-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ / API
  slug: open-novelai-default-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /user/ API
  slug: open-novelai-user-api
- collection_type: open
  name: NovelAI Primary /ai/ /ai/ /user/subscription/ API
  slug: open-novelai-user-subscription-api
- collection_type: open
  name: NovelAI Primary API
  slug: open-novelai
common:
- group: design
  href: https://artifacts.apis.io/novelai/rules/novelai-rules.yml
  title: ''
  type: Spectral
  url: rules/novelai-rules.yml
- group: design
  href: https://artifacts.apis.io/novelai/json-ld/novelai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/novelai-context.jsonld
- group: design
  href: https://artifacts.apis.io/novelai/vocabulary/novelai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novelai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/novelai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/novelai/data-model/novelai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novelai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/novelai/security/novelai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/novelai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/novelai/errors/novelai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/novelai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/novelai/conformance/novelai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novelai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/novelai/well-known/novelai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/novelai-security.txt
- group: agent
  href: https://artifacts.apis.io/novelai/well-known/novelai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/novelai-well-known.yml
- group: other
  href: https://artifacts.apis.io/novelai/hosts/novelai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/novelai-hosts.yml
- group: build
  href: https://artifacts.apis.io/novelai/integrations/novelai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/novelai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/novelai/vendors/novelai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/novelai-vendors.yml
- group: build
  href: https://artifacts.apis.io/novelai/packages/novelai-packages.yml
  title: ''
  type: SDKs
  url: packages/novelai-packages.yml
- group: build
  href: https://artifacts.apis.io/novelai/packages/novelai-packages.yml
  title: ''
  type: Packages
  url: packages/novelai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://novelai.net/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.novelai.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://novelai.net/privacy
- group: start
  title: ''
  type: Login
  url: https://novelai.net/login
- group: docs
  title: ''
  type: Documentation
  url: https://docs.novelai.net/
- group: commercial
  href: https://artifacts.apis.io/novelai/plans/novelai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novelai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novelai/rate-limits/novelai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novelai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/novelai/finops/novelai-finops.yml
  title: ''
  type: FinOps
  url: finops/novelai-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://novelai.net/stories
- group: other
  href: https://artifacts.apis.io/novelai/capabilities/novelai-capability-edges.yml
  title: NovelAI Business Capability Map
  type: CapabilityMap
  url: capabilities/novelai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/novelai/agentic-access/novelai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/novelai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/novelai/security/novelai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/novelai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/novelai/security/novelai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novelai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/novelai/authentication/novelai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novelai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NovelAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novelaitechnologies
- group: company
  title: ''
  type: Website
  url: https://novelai.net/
coverage:
  checked: '2026-12-10'
  detail: Documentation site renders via JavaScript, preventing machine-readable contract extraction.
  evidence:
  - status: 200
    url: https://docs.novelai.net/en/
  reason: js-rendered-docs
  state: unreadable
created: '2024-07-02'
description: NovelAI is a leading AI‑powered creative platform that delivers both high‑quality anime‑style image generation and sophisticated text storytelling capabilities. Subscribers can harness advanced diffusion models to produce detailed artwork and large language models to craft narratives, dialogues, and world‑building content. The service focuses on intuitive prompt engineering, generous generation limits, and a vibrant community of shared resources, making it an essential tool for creators, writers, and artists who want powerful AI assistance without complex technical setup. The platform continuously updates its models to stay at the forefront of generative AI technology, offering a seamless experience for both hobbyists and professional creators.
finops:
- has_sources: false
  method: generated
  name: NovelAI Finops
  primary_unit: request
  service_category: API
  slug: novelai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novelai.png
json_schemas:
- name: AccountInformationResponse
  property_count: 11
  slug: novelai-account-information-response
- name: AiGenerateImageRequest
  property_count: 5
  slug: novelai-ai-generate-image-request
- name: AiGenerateImageResponse
  property_count: 4
  slug: novelai-ai-generate-image-response
- name: AiGeneratePromptRequest
  property_count: 4
  slug: novelai-ai-generate-prompt-request
- name: AiGenerateRequest
  property_count: 3
  slug: novelai-ai-generate-request
- name: AiGenerateStreamableResponse
  property_count: 4
  slug: novelai-ai-generate-streamable-response
- name: AiModuleDto
  property_count: 10
  slug: novelai-ai-module-dto
- name: AiSequenceClassificationResponse
  property_count: 2
  slug: novelai-ai-sequence-classification-response
- name: BindSubscriptionRequest
  property_count: 4
  slug: novelai-bind-subscription-request
- name: BuyTrainingStepsRequest
  property_count: 1
  slug: novelai-buy-training-steps-request
- name: ChangeSubscriptionPlanRequest
  property_count: 1
  slug: novelai-change-subscription-plan-request
- name: CreateUserRequest
  property_count: 8
  slug: novelai-create-user-request
- name: SubscriptionResponse
  property_count: 7
  slug: novelai-subscription-response
- name: UpsertConsentRequest
  property_count: 6
  slug: novelai-upsert-consent-request
- name: UserData
  property_count: 6
  slug: novelai-user-data
- name: UserSubmissionInput
  property_count: 7
  slug: novelai-user-submission-input
jsonld:
- class_count: 51
  name: Novelai Context
  property_count: 162
  slug: novelai-context
layout: provider
modified: '2026-10-06'
name: NovelAI
nav: Providers
network: true
overview: 'NovelAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including /ai/ API, /ai/module/ API, / API, and 3 more. Tagged areas include Artificial Intelligence, Image Generation, LLM, Storytelling, and AI Image Generation.


  The NovelAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NovelAI''s developer surface includes documentation, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: NovelAI Plans Pricing
  plan_count: 3
  slug: novelai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 5
  name: NovelAI Rate Limits
  slug: novelai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: NovelAI API Rules
  rule_count: 54
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 6
  slug: novelai-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 17.9
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 43.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.11
  coverage:
    artifact_dirs: 30
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 32.0
    discoverability: 67.9
    operational_transparency: 35.7
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/novelai/novelai-2026-06-20T190437.png
security:
- kind: authentication
  name: NovelAI Authentication
  slug: novelai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NovelAI Domain Security
  slug: novelai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NovelAI Vulnerability Disclosure
  slug: novelai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: novelai-list-and-retrieve-modules
  slug: novelai-list-and-retrieve-modules
  url: https://artifacts.apis.io/novelai/skills/novelai-list-and-retrieve-modules.md
- name: novelai-manage-user-subscription
  slug: novelai-manage-user-subscription
  url: https://artifacts.apis.io/novelai/skills/novelai-manage-user-subscription.md
slug: novelai
tags:
- Artificial Intelligence
- Image Generation
- LLM
- Storytelling
- AI Image Generation
- Story Generation
- Anime Art
- Creative Tools
website: https://novelai.net/
---
