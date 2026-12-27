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
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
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
    openapi_examples: partial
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Inworld AI Agentic Access
  operation_count: 19
  slug: inworld-agentic-access
  summary_line: 19 operations · 13 acting
api_count: 1
apis:
- description: TTS-2 and TTS-1.5 (Max/Mini) models for character voice synthesis. Priced per 1M characters with plan-tier discounts.
  name: Inworld Text-to-Speech API
  slug: tts
- description: Multi-provider transcription API priced at $0.35/hour standard rate.
  name: Inworld Speech-to-Text API
  slug: stt
- description: Low-latency speech-to-speech voice API for natural conversation experiences. Included with all plans.
  name: Inworld Realtime API
  slug: realtime
- description: Routing layer over 220+ LLM models, billed at provider cost via Inworld's unified API.
  name: Inworld LLM Router API
  slug: llm-router
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Available models
  name: Inworld AI Models API
  slug: inworld-models-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Realtime speech-to-speech
  name: Inworld AI Realtime API
  slug: inworld-realtime-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: LLM Router configurations
  name: Inworld AI Router API
  slug: inworld-router-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Speech-to-Text transcription
  name: Inworld AI STT API
  slug: inworld-stt-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Text-to-Speech synthesis
  name: Inworld AI TTS API
  slug: inworld-tts-api
- baseURL: https://api.inworld.ai
  baseurl_source: declared
  description: Voice catalog and custom voice management
  name: Inworld AI Voices API
  slug: inworld-voices-api
- description: Primary public API surface covering Text-to-Speech, Speech-to-Text, Realtime speech-to-speech, and LLM routing.
  name: Inworld Public API
  slug: public-openapi
artifact_total: 35
collections:
- collection_type: open
  name: Inworld AI Models API
  slug: open-inworld-models-api
- collection_type: open
  name: Inworld AI Models Realtime API
  slug: open-inworld-realtime-api
- collection_type: open
  name: Inworld AI Models Router API
  slug: open-inworld-router-api
- collection_type: open
  name: Inworld AI Models STT API
  slug: open-inworld-stt-api
- collection_type: open
  name: Inworld AI Models TTS API
  slug: open-inworld-tts-api
- collection_type: open
  name: Inworld AI Models Voices API
  slug: open-inworld-voices-api
- collection_type: open
  name: Inworld AI API
  slug: open-inworld
common:
- group: start
  title: ''
  type: SignUp
  url: https://platform.inworld.ai/signup
- group: other
  href: https://artifacts.apis.io/inworld/vendors/inworld-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inworld-vendors.yml
- group: design
  href: https://artifacts.apis.io/inworld/rules/inworld-rules.yml
  title: ''
  type: Spectral
  url: rules/inworld-rules.yml
- group: design
  href: https://artifacts.apis.io/inworld/json-ld/inworld-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inworld-context.jsonld
- group: design
  href: https://artifacts.apis.io/inworld/vocabulary/inworld-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inworld-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inworld/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inworld/data-model/inworld-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inworld-data-model.yml
- group: build
  href: https://artifacts.apis.io/inworld/cli/inworld-cli.yml
  title: ''
  type: CLI
  url: cli/inworld-cli.yml
- group: operate
  href: https://artifacts.apis.io/inworld/changelog/inworld-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inworld-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://inworld.ai/security
- group: design
  href: https://artifacts.apis.io/inworld/errors/inworld-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/inworld-problem-types.yml
- group: design
  href: https://artifacts.apis.io/inworld/conformance/inworld-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inworld-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inworld/llms/inworld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inworld-llms.txt
- group: agent
  href: https://artifacts.apis.io/inworld/well-known/inworld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inworld-well-known.yml
- group: other
  href: https://artifacts.apis.io/inworld/hosts/inworld-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inworld-hosts.yml
- group: build
  href: https://artifacts.apis.io/inworld/integrations/inworld-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/inworld-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inworld.ai/
- group: auth
  title: ''
  type: Security
  url: https://inworld.ai/security
- group: docs
  title: ''
  type: APIReference
  url: https://docs.inworld.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.inworld.ai/quickstart-tts
- group: auth
  href: https://artifacts.apis.io/inworld/security/inworld-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inworld-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://inworld.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://inworld.ai/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/inworld/a2a/inworld-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/inworld-a2a.yml
- group: agent
  href: https://artifacts.apis.io/inworld/agentic-access/inworld-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/inworld-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/inworld/security/inworld-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inworld-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inworld/security/inworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inworld-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/inworld/authentication/inworld-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inworld-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inworld-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/inworld-ai
- group: company
  title: ''
  type: Website
  url: https://inworld.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.inworld.ai/
- group: commercial
  href: https://artifacts.apis.io/inworld/plans/inworld-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inworld-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/inworld/rate-limits/inworld-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inworld-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inworld/finops/inworld-finops.yml
  title: ''
  type: FinOps
  url: finops/inworld-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.inworld.ai/llms.txt
- group: other
  href: https://artifacts.apis.io/inworld/compliance/inworld-compliance.yml
  title: ''
  type: Attestations
  url: compliance/inworld-compliance.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://inworld.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inworld.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inworld.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.inworld.ai/portal/support
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://inworld.ai/.well-known/agent-skills/index.json
created: '2026-05-08'
description: Inworld AI delivers advanced voice and conversational AI building blocks designed for games, interactive media, and consumer applications. Their platform offers a suite of public APIs including Text-to-Speech, Speech-to-Text, a low‑latency Realtime speech‑to‑speech API, and an LLM Router that provides unified access to over 220 third‑party large language models. Inworld focuses on expressive, real‑time voice generation and transcription, enabling developers to create immersive, AI‑driven characters and experiences across a variety of domains.
finops:
- has_sources: true
  method: generated
  name: Inworld AI Finops
  primary_unit: ''
  service_category: AI
  slug: inworld-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Router
  property_count: 3
  slug: inworld-router
- name: SynthesizeRequest
  property_count: 8
  slug: inworld-synthesize-request
- name: SynthesizeResponse
  property_count: 3
  slug: inworld-synthesize-response
- name: Voice
  property_count: 6
  slug: inworld-voice
jsonld:
- class_count: 6
  name: Inworld Context
  property_count: 24
  slug: inworld-context
layout: provider
modified: '2026-10-06'
name: Inworld AI
nav: Providers
network: true
overview: 'Inworld AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Models API, Realtime API, Router API, and 8 more. Tagged areas include Artificial Intelligence, Voice, Characters, Games, and Conversational AI.


  The Inworld AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inworld AI''s developer surface includes signup flow, CLI, changelog, API reference, getting-started guide, engineering blog, authentication, and 35 more developer resources.'
plans:
- name: Inworld AI Plans Pricing
  plan_count: 5
  slug: inworld-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Inworld AI Rate Limits
  slug: inworld-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Inworld AI API Rules
  rule_count: 53
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 4
  slug: inworld-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.99
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/inworld/inworld-2026-06-20T183534.png
security:
- kind: authentication
  name: Inworld AI Authentication
  slug: inworld-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Inworld AI Domain Security
  slug: inworld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Inworld AI Vulnerability Disclosure
  slug: inworld-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Inworld AI Trust Center
  slug: inworld-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 3
skills:
- name: inworld-design-and-publish-voice
  slug: inworld-design-and-publish-voice
  url: https://artifacts.apis.io/inworld/skills/inworld-design-and-publish-voice.md
- name: inworld-router-crud
  slug: inworld-router-crud
  url: https://artifacts.apis.io/inworld/skills/inworld-router-crud.md
- name: inworld-tts-synthesis
  slug: inworld-tts-synthesis
  url: https://artifacts.apis.io/inworld/skills/inworld-tts-synthesis.md
slug: inworld
tags:
- Artificial Intelligence
- Voice
- Characters
- Games
- Conversational AI
- A2A
website: https://inworld.ai/
---
