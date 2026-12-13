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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
  score: 17.4
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: API reference for Atmee.ai avatars and related endpoints.
  name: Atmee.ai API
  slug: atmeeai-api-2
- description: Atmee.ai API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Atmee.ai API
  slug: atmeeai-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/atmeeai/rules/atmeeai-rules.yml
  title: ''
  type: Spectral
  url: rules/atmeeai-rules.yml
- group: design
  href: https://artifacts.apis.io/atmeeai/json-ld/atmeeai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atmeeai-context.jsonld
- group: design
  href: https://artifacts.apis.io/atmeeai/vocabulary/atmeeai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atmeeai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/atmeeai/data-model/atmeeai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atmeeai-data-model.yml
- group: build
  href: https://artifacts.apis.io/atmeeai/cli/atmeeai-cli.yml
  title: ''
  type: CLI
  url: cli/atmeeai-cli.yml
- group: design
  href: https://artifacts.apis.io/atmeeai/conventions/atmeeai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/atmeeai-conventions.yml
- group: design
  href: https://artifacts.apis.io/atmeeai/conventions/atmeeai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/atmeeai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/atmeeai/authentication/atmeeai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atmeeai-authentication.yml
- group: design
  href: https://artifacts.apis.io/atmeeai/conformance/atmeeai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atmeeai-conformance.yml
- group: other
  href: https://artifacts.apis.io/atmeeai/hosts/atmeeai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atmeeai-hosts.yml
- group: other
  href: https://artifacts.apis.io/atmeeai/vendors/atmeeai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atmeeai-vendors.yml
- group: build
  href: https://artifacts.apis.io/atmeeai/packages/atmeeai-packages.yml
  title: ''
  type: SDKs
  url: packages/atmeeai-packages.yml
- group: build
  href: https://artifacts.apis.io/atmeeai/packages/atmeeai-packages.yml
  title: ''
  type: Packages
  url: packages/atmeeai-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.atmee.ai/docs/api/reference/avatars/getAvatar
- group: start
  title: ''
  type: GettingStarted
  url: https://www.atmee.ai/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/atmeeai/security/atmeeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atmeeai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atmee.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.atmee.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://www.atmee.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/ujmfxzKHpD
- group: start
  title: ''
  type: SignUp
  url: https://www.atmee.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atmee.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atmee.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/atmeeai/terms/atmeeai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atmeeai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atmeeai/privacy/atmeeai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atmeeai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atmeeai/eligibility/atmeeai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atmeeai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atmeeai/ai-preferences/atmeeai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atmeeai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atmeeai/data-license/atmeeai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atmeeai-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.atmee.ai/docs/api/reference/avatars/getAvatar
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Atmee.ai is a consumer platform for creating and video-calling AI avatars and personas, made by Atmanity (founded 2024). Anyone can build custom AI avatars or browse thousands of community-created personas across comedy, companion, productivity, and lifestyle categories, then hold real-time voice and video conversations with them. The platform includes identity verification with a Verified badge, a creator monetization program that pays people when others talk to their persona, and LoRAvatar, an adaptation method that personalizes avatars while preserving identity-specific details like wrinkles, tattoos, and facial textures. A developer API is documented as "coming soon"; today Atmee is a finished consumer product rather than a developer toolkit. Backed by Forerunner Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atmeeai.png
json_schemas:
- name: GetV1GenerationResponse
  property_count: 1
  slug: atmeeai-get-v1-generation-response
- name: PostV1AvatarsResponse
  property_count: 8
  slug: atmeeai-post-v1-avatars-response
- name: PostV1GenerationEnhancementsRequest
  property_count: 2
  slug: atmeeai-post-v1-generation-enhancements-request
- name: PostV1GenerationEnhancementsResponse
  property_count: 3
  slug: atmeeai-post-v1-generation-enhancements-response
- name: PostV1GenerationPortraitsResponse
  property_count: 3
  slug: atmeeai-post-v1-generation-portraits-response
- name: PostV1GenerationVoicesResponse
  property_count: 3
  slug: atmeeai-post-v1-generation-voices-response
jsonld:
- class_count: 11
  name: Atmeeai Context
  property_count: 20
  slug: atmeeai-context
layout: provider
modified: '2026-07-18'
name: Atmee.ai
nav: Providers
network: true
overview: 'Atmee.ai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Avatars, Conversational AI, and Voice.


  The Atmee.ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Atmee.ai''s developer surface includes CLI, authentication, API reference, getting-started guide, documentation, engineering blog, support, and 21 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Atmee.ai API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: atmeeai-rules
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 28.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 20.7
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atmeeai/atmeeai-2026-07-25T201558.png
security:
- kind: authentication
  name: Atmee.ai Authentication
  slug: atmeeai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Atmee.ai Domain Security
  slug: atmeeai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atmeeai
tags:
- Company
- Artificial Intelligence
- Avatars
- Conversational AI
- Voice
- Video
- Personas
- Digital Twin
- Consumer
website: https://www.atmee.ai
---
