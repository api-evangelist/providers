---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    error_semantics: derived
    event_surface_described: verified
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
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Murf Agentic Access
  operation_count: 14
  slug: murf-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_auth API from Murf — 1 operation(s) for subpackage_auth.
  name: Murf Subpackage Auth API
  slug: murf-subpackage-auth-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_dubbing.subpackage_dubbing/jobs API from Murf — 3 operation(s) for subpackage_dubbing.subpackage_dubbing/jobs.
  name: Murf subpackage_dubbing.subpackage_dubbing/jobs API
  slug: murf-subpackage-dubbing-subpackage-dubbing-jobs-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_dubbing.subpackage_dubbing/languages API from Murf — 2 operation(s) for subpackage_dubbing.subpackage_dubbing/languages.
  name: Murf Subpackage Dubbing.subpackage Dubbing/languages API
  slug: murf-subpackage-dubbing-subpackage-dubbing-languages-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_dubbing.subpackage_dubbing/projects API from Murf — 3 operation(s) for subpackage_dubbing.subpackage_dubbing/projects.
  name: Murf Subpackage Dubbing.subpackage Dubbing/projects API
  slug: murf-subpackage-dubbing-subpackage-dubbing-projects-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_text API from Murf — 1 operation(s) for subpackage_text.
  name: Murf Subpackage Text API
  slug: murf-subpackage-text-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_textToSpeech API from Murf — 3 operation(s) for subpackage_texttospeech.
  name: Murf Subpackage Text To Speech API
  slug: murf-subpackage-texttospeech-api
- baseURL: https://api.murf.ai
  baseurl_source: declared
  description: The subpackage_voiceChanger API from Murf — 1 operation(s) for subpackage_voicechanger.
  name: Murf Subpackage Voice Changer API
  slug: murf-subpackage-voicechanger-api
artifact_total: 46
asyncapis:
- description: ''
  name: Murf Webhooks
  slug: murf-webhooks
collections:
- collection_type: open
  name: API Reference subpackage_auth API
  slug: open-murf-subpackage-auth-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_dubbing.subpackage_dubbing/jobs API
  slug: open-murf-subpackage-dubbing-subpackage-dubbing-jobs-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_dubbing.subpackage_dubbing/languages API
  slug: open-murf-subpackage-dubbing-subpackage-dubbing-languages-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_dubbing.subpackage_dubbing/projects API
  slug: open-murf-subpackage-dubbing-subpackage-dubbing-projects-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_text API
  slug: open-murf-subpackage-text-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_textToSpeech API
  slug: open-murf-subpackage-texttospeech-api
- collection_type: open
  name: API Reference subpackage_auth subpackage_voiceChanger API
  slug: open-murf-subpackage-voicechanger-api
- collection_type: open
  name: API Reference
  slug: open-murf
common:
- group: design
  href: https://artifacts.apis.io/murf/rules/murf-rules.yml
  title: ''
  type: Spectral
  url: rules/murf-rules.yml
- group: design
  href: https://artifacts.apis.io/murf/json-ld/murf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/murf-context.jsonld
- group: design
  href: https://artifacts.apis.io/murf/vocabulary/murf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/murf-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/murf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/murf/asyncapi/murf-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/murf-webhooks.yml
- group: design
  href: https://artifacts.apis.io/murf/data-model/murf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/murf-data-model.yml
- group: operate
  href: https://artifacts.apis.io/murf/changelog/murf-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/murf-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://murf.ai/security
- group: auth
  href: https://artifacts.apis.io/murf/authentication/murf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/murf-authentication.yml
- group: design
  href: https://artifacts.apis.io/murf/errors/murf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/murf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/murf/conformance/murf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/murf-conformance.yml
- group: other
  href: https://artifacts.apis.io/murf/overlays/murf-subpackage-dubbing-subpackage-dubbing-languages-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/murf-subpackage-dubbing-subpackage-dubbing-languages-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/murf/llms/murf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/murf-llms.txt
- group: other
  href: https://artifacts.apis.io/murf/hosts/murf-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/murf-hosts.yml
- group: build
  href: https://artifacts.apis.io/murf/integrations/murf-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/murf-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/murf/vendors/murf-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/murf-vendors.yml
- group: build
  href: https://artifacts.apis.io/murf/packages/murf-packages.yml
  title: ''
  type: SDKs
  url: packages/murf-packages.yml
- group: build
  href: https://artifacts.apis.io/murf/packages/murf-packages.yml
  title: ''
  type: Packages
  url: packages/murf-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://murf.ai/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.murf.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://murf.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://murf.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://murf.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://murf.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://murf.ai/api/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://murf.ai/api/docs/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://murf.ai/api/docs/api-reference/text-to-speech/stream
- group: start
  title: ''
  type: GettingStarted
  url: https://murf.ai/api/docs/introduction/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.murf.ai`
- group: other
  href: https://artifacts.apis.io/murf/capabilities/murf-capability-edges.yml
  title: Murf Business Capability Map
  type: X-CapabilityMap
  url: capabilities/murf-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/murf/agentic-access/murf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/murf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/murf/security/murf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/murf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/murf/security/murf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murf-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/murf-ai
- group: company
  title: ''
  type: Website
  url: https://murf.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://murf.ai/api/docs/introduction/overview
- group: docs
  href: https://artifacts.apis.io/murf/openapi/_original/murf-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/murf-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/murf/plans/murf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/murf-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/murf/rate-limits/murf-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/murf-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/murf/finops/murf-finops.yml
  title: ''
  type: FinOps
  url: finops/murf-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://murf.ai/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://murf.ai/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://murf.ai/blog
- group: other
  href: https://artifacts.apis.io/murf/compliance/murf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/murf-compliance.yml
created: '2026-05-08'
description: Murf is an AI voice generation platform offering studio-quality voiceovers in 20+ languages with 130+ voices. Public APIs include Falcon TTS (ultra-fast streaming), Text-to-Speech Gen 2 (studio quality), Dubbing, Voice Changer, Translation, and Voice Isolator. The Murf API is REST-based at https://api.murf.ai with regional alternatives (us-east, us-west, in, global). OpenAPI 3.1 published.
finops:
- has_sources: true
  method: generated
  name: Murf Finops
  primary_unit: ''
  service_category: AI
  slug: murf-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/murf.png
json_schemas:
- name: ApiCreateProjectRequest
  property_count: 5
  slug: murf-api-create-project-request
- name: ApiJobResponse
  property_count: 9
  slug: murf-api-job-response
- name: ApiProjectResponse
  property_count: 6
  slug: murf-api-project-response
- name: ApiUpdateProjectRequest
  property_count: 1
  slug: murf-api-update-project-request
- name: ApiVoice
  property_count: 9
  slug: murf-api-voice
- name: AuthTokenResponse
  property_count: 2
  slug: murf-auth-token-response
- name: DubJobStatusResponse
  property_count: 8
  slug: murf-dub-job-status-response
- name: GenerateSpeechRequest
  property_count: 16
  slug: murf-generate-speech-request
- name: GenerateSpeechResponse
  property_count: 7
  slug: murf-generate-speech-response
- name: GenerateSpeechStreamingRequest
  property_count: 13
  slug: murf-generate-speech-streaming-request
- name: GroupApiProjectResponse
  property_count: 2
  slug: murf-group-api-project-response
- name: LocaleResponse
  property_count: 3
  slug: murf-locale-response
- name: MurfApiTranslationRequest
  property_count: 2
  slug: murf-murf-api-translation-request
- name: MurfApiTranslationResponse
  property_count: 2
  slug: murf-murf-api-translation-response
- name: SourceLocaleResponse
  property_count: 2
  slug: murf-source-locale-response
- name: SpeechToSpeechResponse
  property_count: 6
  slug: murf-speech-to-speech-response
- name: text_to_speech_stream_Response_200
  property_count: 0
  slug: murf-text-to-speech-stream-response-200
- name: V1MurfdubJobsCreatePostRequestBodyContentMultipartFormDataSchemaPriority
  property_count: 0
  slug: murf-v1-murfdub-jobs-create-post-request-body-content-multipart-form-data-schema-priority
- name: V1MurfdubJobsCreateWithProjectIdPostRequestBodyContentMultipartFormDataSchemaPriority
  property_count: 0
  slug: murf-v1-murfdub-jobs-create-with-project-id-post-request-body-content-multipart-form-data-schema-priority
jsonld:
- class_count: 33
  name: Murf Context
  property_count: 80
  slug: murf-context
layout: provider
modified: '2026-05-19'
name: Murf
nav: Providers
network: true
overview: 'Murf publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Subpackage Auth API, subpackage_dubbing.subpackage_dubbing/jobs API, Subpackage Dubbing.subpackage Dubbing/languages API, and 4 more. Tagged areas include Artificial Intelligence, Voice, Text-to-Speech, Voiceover, and Dubbing.


  The Murf catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Murf''s developer surface includes changelog, authentication, support, pricing, API reference, getting-started guide, documentation, and 37 more developer resources.'
plans:
- name: Murf Plans Pricing
  plan_count: 3
  slug: murf-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Murf Rate Limits
  slug: murf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Murf API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: murf-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 17.9
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.2
  coverage:
    artifact_dirs: 35
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 31.2
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 66.3
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 30.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/murf/murf-2026-06-20T185902.png
security:
- kind: authentication
  name: Murf Authentication
  slug: murf-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Murf Domain Security
  slug: murf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Murf Trust Center
  slug: murf-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, FIPS 140
skill_count: 2
skills:
- name: murf-project-management
  slug: murf-project-management
  url: https://artifacts.apis.io/murf/skills/murf-project-management.md
- name: murf-subpackage-dubbing-subpackage-dubbing-jobs
  slug: murf-subpackage-dubbing-subpackage-dubbing-jobs
  url: https://artifacts.apis.io/murf/skills/murf-subpackage-dubbing-subpackage-dubbing-jobs.md
slug: murf
tags:
- Artificial Intelligence
- Voice
- Text-to-Speech
- Voiceover
- Dubbing
- Audio
- Real-Time
website: https://murf.ai/
---
