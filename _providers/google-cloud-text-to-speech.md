---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Google Cloud Text-To-Speech Agentic Access
  operation_count: 7
  slug: google-cloud-text-to-speech-agentic-access
  summary_line: 7 operations · 4 acting
api_count: 4
apis:
- baseURL: https://texttospeech.googleapis.com
  baseurl_source: declared
  description: The Voices API from Google Cloud Text-To-Speech — 1 operation(s) for voices.
  name: Google Cloud Text-To-Speech Voices API
  phrasing_intents:
  - id: texttospeech.voices.list
    intent: List voices available for text-to-speech
    question: Which voices can I use to synthesize speech?
  phrasing_ops: 1
  slug: google-cloud-text-to-speech-voices-api
- baseURL: https://texttospeech.googleapis.com
  baseurl_source: declared
  description: The Cloud Text To Speech Operations API from Google Cloud Text-To-Speech — 2 operation(s) for cloud text to speech operations.
  name: Google Cloud Text-To-Speech Cloud Text To Speech Operations API
  phrasing_intents:
  - id: texttospeech.operations.cancel
    intent: Cancel a long-running Text-to-Speech operation
    question: How do I cancel a long-running Text-to-Speech operation?
  - id: texttospeech.operations.delete
    intent: Delete a long-running Text-to-Speech operation
    question: How do I delete a long-running Text-to-Speech operation?
  phrasing_ops: 2
  slug: google-cloud-text-to-speech-operations-api
- baseURL: https://texttospeech.googleapis.com
  baseurl_source: declared
  description: The Cloud Text To Speech Projects API from Google Cloud Text-To-Speech — 3 operation(s) for cloud text to speech projects.
  name: Google Cloud Text-To-Speech Cloud Text To Speech Projects API
  phrasing_intents:
  - id: texttospeech.projects.locations.synthesizeLongAudio
    intent: Synthesize long audio asynchronously
    question: How do I turn a long script into speech without waiting for it to finish?
  - id: texttospeech.projects.locations.operations.list
    intent: List long-running operations
    question: Which long-running speech operations are still in progress?
  - id: texttospeech.projects.locations.operations.get
    intent: Get a long-running operation
    question: Has my long audio synthesis finished yet?
  phrasing_ops: 3
  slug: google-cloud-text-to-speech-projects-api
- baseURL: https://texttospeech.googleapis.com
  baseurl_source: declared
  description: The Cloud Text To Speech Text API from Google Cloud Text-To-Speech — 1 operation(s) for cloud text to speech text.
  name: Google Cloud Text-To-Speech Cloud Text To Speech Text API
  phrasing_intents:
  - id: texttospeech.text.synthesize
    intent: Synthesize speech from text
    question: How do I turn a sentence into spoken audio?
  phrasing_ops: 1
  slug: google-cloud-text-to-speech-text-api
artifact_total: 31
collections:
- collection_type: postman
  name: Google Cloud Text-to-Speech Text:synthesize API
  slug: postman-google-cloud-text-to-speech-text-synthesize-api
- collection_type: postman
  name: Google Cloud Text-to-Speech Text:synthesize Voices API
  slug: postman-google-cloud-text-to-speech-voices-api
- collection_type: open
  name: Google Cloud Text-to-Speech Text:synthesize API
  slug: open-google-cloud-text-to-speech-text-synthesize-api
- collection_type: open
  name: Google Cloud Text-to-Speech Text:synthesize Voices API
  slug: open-google-cloud-text-to-speech-voices-api
- collection_type: open
  name: Google Cloud Text-to-Speech API
  slug: open-openapi
common:
- group: other
  href: https://artifacts.apis.io/google-cloud-text-to-speech/capabilities/google-cloud-text-to-speech-capability-edges.yml
  title: Google Cloud Text-To-Speech Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-text-to-speech-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/rules/google-cloud-text-to-speech-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-text-to-speech-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/rules/google-cloud-text-to-speech-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-text-to-speech-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/json-ld/google-cloud-text-to-speech-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-text-to-speech-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/vocabulary/google-cloud-text-to-speech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-text-to-speech-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-text-to-speech/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/data-model/google-cloud-text-to-speech-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-text-to-speech-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-text-to-speech/changelog/google-cloud-text-to-speech-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-text-to-speech-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/conventions/google-cloud-text-to-speech-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-text-to-speech-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/text-to-speech/docs/release-notes
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/lifecycle/google-cloud-text-to-speech-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-text-to-speech-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/errors/google-cloud-text-to-speech-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-text-to-speech-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/conformance/google-cloud-text-to-speech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-text-to-speech-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-text-to-speech/overlays/google-cloud-text-to-speech-voices-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-text-to-speech-voices-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-cloud-text-to-speech/llms/google-cloud-text-to-speech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-text-to-speech-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-text-to-speech/well-known/google-cloud-text-to-speech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-text-to-speech-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-text-to-speech/well-known/google-cloud-text-to-speech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-text-to-speech-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-text-to-speech/hosts/google-cloud-text-to-speech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-text-to-speech-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-text-to-speech/integrations/google-cloud-text-to-speech-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-text-to-speech-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-text-to-speech/packages/google-cloud-text-to-speech-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-text-to-speech-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-text-to-speech/packages/google-cloud-text-to-speech-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-text-to-speech-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S639346758:1794451872078546
- group: auth
  href: https://artifacts.apis.io/google-cloud-text-to-speech/scopes/google-cloud-text-to-speech-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-text-to-speech-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-text-to-speech/authentication/google-cloud-text-to-speech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-text-to-speech-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-text-to-speech/plans/google-cloud-text-to-speech-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-text-to-speech-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-text-to-speech/rate-limits/google-cloud-text-to-speech-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-text-to-speech-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-text-to-speech/finops/google-cloud-text-to-speech-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-text-to-speech-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-text-to-speech/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-text-to-speech/agentic-access/google-cloud-text-to-speech-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-text-to-speech-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-text-to-speech/security/google-cloud-text-to-speech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-text-to-speech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-text-to-speech/security/google-cloud-text-to-speech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-text-to-speech-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/text-to-speech
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/text-to-speech/docs/quickstart-client-libraries
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/text-to-speech/docs
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/text-to-speech/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/text-to-speech/docs/support
- group: design
  href: https://artifacts.apis.io/google-cloud-text-to-speech/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/feeds/tts-release-notes.xml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-text-to-speech/terms/google-cloud-text-to-speech-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-text-to-speech-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-text-to-speech/eligibility/google-cloud-text-to-speech-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-text-to-speech-eligibility.yml
created: '2026-03-13'
description: Google Cloud Text-to-Speech converts text or Speech Synthesis Markup Language (SSML) input into audio data of natural human speech. It provides access to hundreds of voices across multiple languages and variants, powered by DeepMind's WaveNet technology and Google's neural network models.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Text-To-Speech Finops
  primary_unit: 1 million tokens
  service_category: ''
  slug: google-cloud-text-to-speech-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-text-to-speech.png
json_schemas:
- name: CancelOperationRequest
  property_count: 0
  slug: google-cloud-text-to-speech-cancel-operation-request
- name: Empty
  property_count: 0
  slug: google-cloud-text-to-speech-empty
- name: ListOperationsResponse
  property_count: 3
  slug: google-cloud-text-to-speech-list-operations-response
- name: Operation
  property_count: 5
  slug: google-cloud-text-to-speech-operation
- name: SynthesizeLongAudioRequest
  property_count: 4
  slug: google-cloud-text-to-speech-synthesize-long-audio-request
- name: SynthesizeSpeechRequest
  property_count: 4
  slug: google-cloud-text-to-speech-synthesize-speech-request
- name: SynthesizeSpeechResponse
  property_count: 1
  slug: google-cloud-text-to-speech-synthesize-speech-response
- name: Speech Synthesis Request
  property_count: 3
  slug: speech-synthesis
jsonld:
- class_count: 13
  name: context Context
  property_count: 0
  slug: context
- class_count: 23
  name: Google Cloud Text To Speech Context
  property_count: 57
  slug: google-cloud-text-to-speech-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Text-To-Speech
nav: Providers
network: true
overview: 'Google Cloud Text-To-Speech is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Voices API, Cloud Text To Speech Operations API, Cloud Text To Speech Projects API, and 1 more. Tagged areas include Audio, Google Cloud, Machine Learning, Speech Synthesis, and Text-to-Speech.


  The Google Cloud Text-To-Speech catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Cloud Text-To-Speech''s developer surface includes changelog, sandbox, authentication, developer portal, getting-started guide, documentation, pricing, and 42 more developer resources.'
plans:
- name: Google Cloud Text-To-Speech Plans Pricing
  plan_count: 14
  slug: google-cloud-text-to-speech-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 13
  name: Google Cloud Text-To-Speech Rate Limits
  slug: google-cloud-text-to-speech-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Text-To-Speech — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-text-to-speech-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google Cloud Text-To-Speech API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-text-to-speech-rules
scopes:
- name: Google Cloud Text-To-Speech Scopes
  scope_count: 1
  slug: google-cloud-text-to-speech-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 72.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 17.9
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.67
  coverage:
    artifact_dirs: 43
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 81.9
    developer_ergonomics: 65.7
    discoverability: 89.3
    operational_transparency: 78.6
  previous_composite: 72.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-text-to-speech/google-cloud-text-to-speech-2026-06-20T182149.png
security:
- kind: authentication
  name: Google Cloud Text-To-Speech Authentication
  slug: google-cloud-text-to-speech-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Text-To-Speech Domain Security
  slug: google-cloud-text-to-speech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Text-To-Speech Vulnerability Disclosure
  slug: google-cloud-text-to-speech-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: long-audio-synthesis
  slug: google-cloud-text-to-speech-long-audio
  url: https://artifacts.apis.io/google-cloud-text-to-speech/skills/google-cloud-text-to-speech-long-audio.md
- name: synthesize-speech
  slug: google-cloud-text-to-speech-synthesize-speech
  url: https://artifacts.apis.io/google-cloud-text-to-speech/skills/google-cloud-text-to-speech-synthesize-speech.md
slug: google-cloud-text-to-speech
tags:
- Audio
- Google Cloud
- Machine Learning
- Speech Synthesis
- Text-to-Speech
website: https://www.google.com/
---
