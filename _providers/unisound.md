---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Multi-modal MaaS API for Unisound U2 models: OpenAI-compatible chat completions and Anthropic-compatible messages for the U2 and U2-Med LLMs (streaming, function calling, structured output, context ca'
  name: Unisound Token Hub API
  slug: unisound-token-hub-api
- description: REST chat-completions WebAPI for the Shanhai (山海 / UniGPT) large language model on the Unisound AI Open Platform. POST rest/v1.1/chat/completions with signature-based authentication (SHA-256 over appk
  name: Unisound Shanhai (UniGPT) LLM WebAPI
  slug: unisound-shanhai-unigpt-llm-webapi
- description: 'WebSocket speech APIs on the Unisound AI Open Platform: one-sentence speech recognition (Mandarin, Cantonese, Sichuanese, English; domain models for medical, finance, law, and more), real-time transcr'
  name: Unisound AI Open Platform Speech WebAPI
  slug: unisound-ai-open-platform-speech-webapi
artifact_total: 8
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.unisound.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/unisound/security/unisound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unisound-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unisound.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ai.unisound.com
- group: docs
  title: ''
  type: Documentation
  url: https://maas.unisound.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://maas.unisound.com/docs/api/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://maas.unisound.com/docs/guide/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://maas.unisound.com/docs/price/overview
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maas.unisound.com/docs/protocol/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maas.unisound.com/docs/protocol/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://maas.unisound.com/docs/guide/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unisound
- group: start
  title: ''
  type: SignUp
  url: https://maas.unisound.com/
- group: operate
  href: https://artifacts.apis.io/unisound/rate-limits/unisound-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unisound-rate-limits.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://maas.unisound.com/docs/api/rate-limits
- group: operate
  title: ''
  type: ChangeLog
  url: https://maas.unisound.com/docs/release/notes
- group: operate
  href: https://artifacts.apis.io/unisound/changelog/unisound-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unisound-changelog.yml
- group: build
  href: https://artifacts.apis.io/unisound/packages/unisound-packages.yml
  title: ''
  type: Packages
  url: packages/unisound-packages.yml
- group: build
  href: https://artifacts.apis.io/unisound/packages/unisound-packages.yml
  title: ''
  type: SDKs
  url: packages/unisound-packages.yml
- group: agent
  href: https://artifacts.apis.io/unisound/llms/unisound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unisound-llms.txt
- group: design
  href: https://artifacts.apis.io/unisound/conformance/unisound-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unisound-conformance.yml
- group: design
  href: https://artifacts.apis.io/unisound/errors/unisound-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unisound-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unisound/lifecycle/unisound-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unisound-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/unisound/authentication/unisound-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unisound-authentication.yml
- group: start
  href: https://artifacts.apis.io/unisound/sandbox/unisound-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/unisound-sandbox.yml
- group: design
  href: https://artifacts.apis.io/unisound/conventions/unisound-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unisound-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/unisound/plans/unisound-plans.yml
  title: ''
  type: Plans
  url: plans/unisound-plans.yml
- group: other
  href: https://artifacts.apis.io/unisound/privacy/unisound-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unisound-privacy-policy.yml
created: '2026-07-17'
description: Unisound (云知声) is a Chinese AGI technology company delivering conversational AI across smart living and smart healthcare. Its Token Hub MaaS platform exposes OpenAI- and Anthropic-compatible APIs for the Unisound U2 agent-native large language model and U2-Med medical model, plus U2-ASR speech transcription, U2-TTS synthesis and voice cloning, voiceprint, and U1-OCR document parsing services, alongside the legacy AI Open Platform WebSocket speech APIs and the Shanhai (UniGPT) LLM WebAPI.
finops:
- has_sources: true
  method: derived
  name: Unisound Finops
  primary_unit: ''
  service_category: ''
  slug: unisound-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unisound.png
layout: provider
modified: '2026-10-06'
name: Unisound
nav: Providers
network: true
overview: 'Unisound is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Speech Recognition, Text-to-Speech, and Voice Cloning.


  Unisound''s developer surface includes documentation, API reference, getting-started guide, pricing, support, signup flow, changelog, and 21 more developer resources.'
plans:
- name: Unisound Plans
  plan_count: 3
  slug: unisound-plans
random_paper: 5
rate_limits:
- limit_count: 9
  name: Unisound Rate Limits
  slug: unisound-rate-limits
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 12.1
      score: 13.8
      weight: 0.15
    base: 41.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.31
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 78.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 41.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/unisound/unisound-2026-08-17T082618.png
security:
- kind: authentication
  name: Unisound Authentication
  slug: unisound-authentication
  summary_line: apiKey/signature · 3 schemes
- kind: domain-security
  name: Unisound Domain Security
  slug: unisound-domain-security
  summary_line: TLSv1.3
slug: unisound
tags:
- Company
- Artificial Intelligence
- Speech Recognition
- Text-to-Speech
- Voice Cloning
- LLM
- OCR
- Healthcare
- Machine Learning
- Voice
website: https://www.unisound.com
---
