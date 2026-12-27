---
access_model:
  confidence: high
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
  - sandbox
  trial: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Krisp Agentic Access
  operation_count: 3
  slug: krisp-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://api.developers.krisp.ai
  baseurl_source: declared
  description: Programmatic retrieval of licensed SDK packages and model files.
  name: Krisp SDK Distribution API
  phrasing_intents:
  - id: getSdkVersionDownloadUrls
    intent: Get download URLs for an SDK version
    question: Where do I get temporary links to download an SDK version and its models?
  phrasing_ops: 1
  slug: krisp-sdk-distribution-api
- baseURL: https://api.developers.krisp.ai
  baseurl_source: declared
  description: Session minting and language discovery for the real-time voice translation service.
  name: Krisp Voice Translation API
  phrasing_intents:
  - id: createVoiceTranslationSessionToken
    intent: Mint a short-lived session key for voice translation
    question: How do I get a short-lived key for the voice translation WebSocket?
  - id: listVoiceTranslationLanguages
    intent: List languages available for voice translation
    question: Which languages can I translate between for voice translation?
  phrasing_ops: 2
  slug: krisp-voice-translation-api
artifact_total: 16
asyncapis:
- description: NOT PUBLISHED BY KRISP. Krisp publishes no AsyncAPI document. This is a faithful transcription by the API Evangelist enrichment pipeline of the WebSocket protocol Krisp documents in prose at https://s
  name: Krisp Voice Translation WebSocket API
  slug: krisp-voice-translation-asyncapi
collections:
- collection_type: open
  name: Krisp Developers SDK Distribution API
  slug: open-krisp-sdk-distribution-api
- collection_type: open
  name: Krisp Developers SDK Distribution Voice Translation API
  slug: open-krisp-voice-translation-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/krisp/overview
- group: commercial
  href: https://artifacts.apis.io/krisp/plans/krisp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/krisp-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://krisp.ai/blog/feed/
- group: agent
  href: https://artifacts.apis.io/krisp/mcp/krisp-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/krisp-mcp.yml
- group: other
  href: https://artifacts.apis.io/krisp/overlays/krisp-developers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/krisp-developers-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://krisp.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://krisp.ai/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://sdk-docs.krisp.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://sdk-docs.krisp.ai/docs/voice-translation-api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://sdk-docs.krisp.ai/docs/getting-started.md
- group: operate
  title: ''
  type: Support
  url: https://help.krisp.ai
- group: company
  title: ''
  type: Blog
  url: https://krisp.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/krispai
- group: commercial
  title: ''
  type: Pricing
  url: https://krisp.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://account.krisp.ai/trial/signup
- group: start
  title: ''
  type: Login
  url: https://developers.krisp.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://krisp.ai/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://krisp.ai/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://krisp.ai/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.krisp.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://krisp.ai/security-for-ai-meeting-assistant/
- group: operate
  title: ''
  type: ChangeLog
  url: https://sdk-docs.krisp.ai/changelog
- group: operate
  href: https://artifacts.apis.io/krisp/changelog/krisp-changelog.yml
  title: Krisp SDK changelog artifact
  type: ChangeLog
  url: changelog/krisp-changelog.yml
- group: start
  title: ''
  type: Sandbox
  url: https://lab.krisp.ai/
- group: agent
  href: https://artifacts.apis.io/krisp/llms/krisp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/krisp-llms.txt
- group: agent
  href: https://artifacts.apis.io/krisp/well-known/krisp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/krisp-well-known.yml
- group: auth
  href: https://artifacts.apis.io/krisp/well-known/krisp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/krisp-security.txt
- group: auth
  href: https://artifacts.apis.io/krisp/security/krisp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/krisp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/krisp/security/krisp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/krisp-domain-security.yml
- group: build
  href: https://artifacts.apis.io/krisp/packages/krisp-packages.yml
  title: ''
  type: Packages
  url: packages/krisp-packages.yml
- group: build
  href: https://artifacts.apis.io/krisp/packages/krisp-packages.yml
  title: ''
  type: SDKs
  url: packages/krisp-packages.yml
- group: auth
  href: https://artifacts.apis.io/krisp/authentication/krisp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/krisp-authentication.yml
- group: design
  href: https://artifacts.apis.io/krisp/conventions/krisp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/krisp-conventions.yml
- group: design
  href: https://artifacts.apis.io/krisp/errors/krisp-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/krisp-error-codes.yml
- group: design
  href: https://artifacts.apis.io/krisp/lifecycle/krisp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/krisp-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/krisp/conformance/krisp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/krisp-conformance.yml
- group: design
  href: https://artifacts.apis.io/krisp/data-model/krisp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/krisp-data-model.yml
- group: agent
  href: https://artifacts.apis.io/krisp/agentic-access/krisp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/krisp-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/krisp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/krisp/terms/krisp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/krisp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/krisp/privacy/krisp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/krisp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/krisp/compliance/krisp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/krisp-compliance.yml
- group: other
  href: https://artifacts.apis.io/krisp/eligibility/krisp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/krisp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/krisp/ai-preferences/krisp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/krisp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/krisp/data-license/krisp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/krisp-data-license.yml
created: '2026-07-17'
description: 'Krisp is a Voice AI platform whose real-time speech-enhancement models run on over 200 million devices, licensed by Discord, Twilio, and VMware among others. Beyond its consumer AI Note Taker, Krisp ships a developer surface: the AI Voice SDK family (VIVA for voice AI agents — voice isolation, turn prediction, interruption prediction, VAD; and RTC for human-to-human calls — accent conversion, bidirectional noise cancellation, background voice cancellation) across Windows, macOS, Linux, Web (JS/WASM), iOS, and Android with C++, Python, Node.js, Go, Rust, and JavaScript bindings, plus framework integrations for LiveKit, WebRTC, and Pipecat. Krisp also runs a self-serve Voice Translation API — a streaming WebSocket speech-to-speech translation service covering 61 languages behind a REST session-token mint — and a programmatic SDK and model download REST API for CI/CD pipelines.'
finops:
- has_sources: true
  method: derived
  name: Krisp Finops
  primary_unit: user
  service_category: ''
  slug: krisp-finops
  template: false
image: https://krisp.ai/wp-content/uploads/2025/08/thumb1.jpg
layout: provider
modified: '2026-10-06'
name: Krisp
nav: Providers
network: true
overview: 'Krisp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: SDK Distribution API and Voice Translation API. Tagged areas include Company, Artificial Intelligence, Voice AI, Speech, and Audio.


  The Krisp catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Krisp''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Krisp Plans Pricing
  plan_count: 10
  slug: krisp-plans-pricing
- name: Krisp Price Estimates
  plan_count: 0
  slug: krisp-price-estimates
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Krisp API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: krisp-rules
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    base: 51.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.88
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 22.9
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/krisp/krisp-2026-07-25T224259.png
security:
- kind: authentication
  name: Krisp Authentication
  slug: krisp-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Krisp Domain Security
  slug: krisp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Krisp Vulnerability Disclosure
  slug: krisp-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Krisp Trust Center
  slug: krisp-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
skill_count: 2
skills:
- name: Run a Krisp real-time voice translation session
  slug: krisp-real-time-voice-translation
  url: https://artifacts.apis.io/krisp/skills/krisp-real-time-voice-translation.md
- name: Pull Krisp SDK and model artifacts into a CI/CD pipeline
  slug: krisp-sdk-download-pipeline
  url: https://artifacts.apis.io/krisp/skills/krisp-sdk-download-pipeline.md
slug: krisp
tags:
- Company
- Artificial Intelligence
- Voice AI
- Speech
- Audio
- Noise Cancellation
- Speech Translation
- Real-Time Communication
- WebRTC
- Conversational AI
- SDK
- Machine Learning
- Real-Time
website: https://krisp.ai/
---
