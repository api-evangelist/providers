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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.reson8.dev/v1
  baseurl_source: declared
  description: Exchange an API key for a short-lived access token.
  name: Reson8 Auth API
  slug: reson8-auth-api
- baseURL: https://api.reson8.dev/v1
  baseurl_source: declared
  description: Domain adaptation via custom phrase models.
  name: Reson8 Custom Models API
  slug: reson8-custom-models-api
- baseURL: https://api.reson8.dev/v1
  baseurl_source: declared
  description: Realtime, turn-level, and prerecorded transcription.
  name: Reson8 Speech to Text API
  slug: reson8-speech-to-text-api
artifact_total: 14
collections:
- collection_type: open
  name: Reson8 Speech-to-Text Auth API
  slug: open-reson8-auth-api
- collection_type: open
  name: Reson8 Speech-to-Text Auth Custom Models API
  slug: open-reson8-custom-models-api
- collection_type: open
  name: Reson8 Speech-to-Text Auth Speech to Text API
  slug: open-reson8-speech-to-text-api
common:
- group: commercial
  href: https://artifacts.apis.io/reson8/plans/reson8-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reson8-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/reson8/security/reson8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reson8-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reson8.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.reson8.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reson8.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reson8.dev/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reson8.dev/
- group: company
  title: ''
  type: Blog
  url: https://www.reson8.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reson8labs
- group: start
  title: ''
  type: SignUp
  url: https://console.reson8.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reson8.dev/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reson8.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reson8.dev/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reson8.dev
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.reson8.dev/
- group: auth
  href: https://artifacts.apis.io/reson8/authentication/reson8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reson8-authentication.yml
- group: design
  href: https://artifacts.apis.io/reson8/conventions/reson8-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reson8-conventions.yml
- group: design
  href: https://artifacts.apis.io/reson8/conventions/reson8-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reson8-conventions.yml
- group: design
  href: https://artifacts.apis.io/reson8/errors/reson8-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/reson8-error-codes.yml
- group: design
  href: https://artifacts.apis.io/reson8/lifecycle/reson8-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reson8-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/reson8/packages/reson8-packages.yml
  title: ''
  type: Packages
  url: packages/reson8-packages.yml
- group: build
  href: https://artifacts.apis.io/reson8/packages/reson8-packages.yml
  title: ''
  type: SDKs
  url: packages/reson8-packages.yml
- group: agent
  href: https://artifacts.apis.io/reson8/mcp/reson8-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/reson8-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reson8/llms/reson8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reson8-llms.txt
- group: other
  href: https://artifacts.apis.io/reson8/overlays/reson8-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reson8-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/reson8/conformance/reson8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reson8-conformance.yml
- group: design
  href: https://artifacts.apis.io/reson8/data-model/reson8-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reson8-data-model.yml
- group: agent
  href: https://artifacts.apis.io/reson8/well-known/reson8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reson8-well-known.yml
- group: agent
  href: https://artifacts.apis.io/reson8/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/reson8/terms/reson8-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reson8-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reson8/privacy/reson8-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reson8-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reson8/compliance/reson8-compliance.yml
  title: ''
  type: Attestations
  url: compliance/reson8-compliance.yml
- group: other
  href: https://artifacts.apis.io/reson8/eligibility/reson8-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reson8-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reson8/ai-preferences/reson8-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reson8-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reson8/data-license/reson8-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reson8-data-license.yml
created: '2026-07-17'
description: 'Reson8 (Resonate Labs B.V.) is a Balderton Capital-backed speech-recognition company offering an infrastructure-grade automatic speech recognition (ASR) API. Its differentiator is text-based, hyper-custom domain adaptation: feed up to ~1M tokens of domain vocabulary and a custom model adapts in under 60 seconds with no audio datasets or fine-tuning, cutting word error rate versus generic engines. The v1 API at api.reson8.dev provides realtime WebSocket streaming, turn-level events for conversational voice agents, prerecorded file transcription, speaker diarization, and custom-model phrase management across ten European languages, on EU-hosted infrastructure with zero audio retention.'
finops:
- has_sources: true
  method: derived
  name: Reson8 Finops
  primary_unit: credits
  service_category: ''
  slug: reson8-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reson8.png
layout: provider
modified: '2026-07-20'
name: Reson8
nav: Providers
network: true
overview: 'Reson8 is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Auth API, Custom Models API, and Speech to Text API. Tagged areas include Speech Recognition, Speech-to-Text, Voice AI, Transcription, and Diarization.


  The Reson8 catalog on APIs.io includes 1 Spectral governance ruleset.


  Reson8''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, pricing, authentication, and 28 more developer resources.'
plans:
- name: Reson8 Plans Pricing
  plan_count: 4
  slug: reson8-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Reson8 API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 1
  slug: reson8-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.45
  coverage:
    artifact_dirs: 35
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 17.7
    developer_ergonomics: 50.6
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 43.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reson8/reson8-2026-08-17T081533.png
security:
- kind: authentication
  name: Reson8 Authentication
  slug: reson8-authentication
  summary_line: apiKey/http-bearer · 3 schemes
- kind: domain-security
  name: Reson8 Domain Security
  slug: reson8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Reson8 Trust Center
  slug: reson8-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Create and maintain a custom model
  slug: reson8-manage-custom-model
  url: https://artifacts.apis.io/reson8/skills/reson8-manage-custom-model.md
- name: Transcribe a prerecorded audio file
  slug: reson8-transcribe-prerecorded
  url: https://artifacts.apis.io/reson8/skills/reson8-transcribe-prerecorded.md
slug: reson8
tags:
- Speech Recognition
- Speech-to-Text
- Voice AI
- Transcription
- Diarization
- Machine Learning
- Developers
website: https://www.reson8.dev/
---
