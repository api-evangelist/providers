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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Lazybird Agentic Access
  operation_count: 35
  slug: lazybird-app-agentic-access
  summary_line: 35 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Auth API from Lazybird — 2 operation(s) for auth.
  name: Lazybird Auth API
  slug: lazybird-app-auth-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Checkout API from Lazybird — 1 operation(s) for checkout.
  name: Lazybird Checkout API
  slug: lazybird-app-checkout-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Generate Speech API from Lazybird — 1 operation(s) for generate speech.
  name: Lazybird Generate Speech API
  slug: lazybird-app-generate-speech-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Me API from Lazybird — 1 operation(s) for me.
  name: Lazybird Me API
  slug: lazybird-app-me-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Music API from Lazybird — 1 operation(s) for music.
  name: Lazybird Music API
  slug: lazybird-app-music-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Projects API from Lazybird — 11 operation(s) for projects.
  name: Lazybird Projects API
  slug: lazybird-app-projects-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Status API from Lazybird — 1 operation(s) for status.
  name: Lazybird Status API
  slug: lazybird-app-status-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Stock API from Lazybird — 2 operation(s) for stock.
  name: Lazybird Stock API
  slug: lazybird-app-stock-api
- baseURL: https://api.lazybird.app/v2
  baseurl_source: declared
  description: The Voices API from Lazybird — 7 operation(s) for voices.
  name: Lazybird Voices API
  slug: lazybird-app-voices-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/lazybird-app/agentic-access/lazybird-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lazybird-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lazybird-app/plans/lazybird-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lazybird-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/rules/lazybird-app-rules.yml
  title: ''
  type: Spectral
  url: rules/lazybird-app-rules.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/json-ld/lazybird-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lazybird-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/lazybird-app/vocabulary/lazybird-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lazybird-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lazybird-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/data-model/lazybird-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lazybird-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/errors/lazybird-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lazybird-app-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/lazybird-app/authentication/lazybird-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lazybird-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/lazybird-app/conformance/lazybird-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lazybird-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lazybird-app/llms/lazybird-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lazybird-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/lazybird-app/well-known/lazybird-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lazybird-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/hosts/lazybird-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lazybird-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/vendors/lazybird-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lazybird-app-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.lazybird.app/roadmap
- group: start
  title: ''
  type: Login
  url: https://www.lazybird.app/studio/login
- group: auth
  href: https://artifacts.apis.io/lazybird-app/security/lazybird-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lazybird-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lazybird.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.lazybird.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.lazybird.app/docs/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.lazybird.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lazybird.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lazybird.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lazybird.app/privacy
- group: commercial
  href: https://artifacts.apis.io/lazybird-app/terms/lazybird-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lazybird-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/privacy/lazybird-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lazybird-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lazybird-app/eligibility/lazybird-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lazybird-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lazybird-app/ai-preferences/lazybird-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lazybird-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lazybird-app/data-license/lazybird-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lazybird-app-data-license.yml
created: '2026-10-22'
description: Lazybird is an AI voiceover generator for creators, enabling realistic text‑to‑speech for videos, podcasts, audiobooks, courses, and product demos. Users can import scripts, select from a variety of AI voices, generate audio, and download it, with a free tier to start. The platform also offers multilingual support and customizable voice options, aiming to streamline content creation for creators and businesses alike.
image: https://www.lazybird.app/og/home
json_schemas:
- name: Account
  property_count: 4
  slug: lazybird-app-account
- name: ExportRequest
  property_count: 6
  slug: lazybird-app-export-request
- name: Export
  property_count: 11
  slug: lazybird-app-export
- name: GenerateSpeechRequest
  property_count: 5
  slug: lazybird-app-generate-speech-request
- name: ProjectEditResult
  property_count: 5
  slug: lazybird-app-project-edit-result
- name: ProjectRead
  property_count: 3
  slug: lazybird-app-project-read
- name: ProjectSummary
  property_count: 10
  slug: lazybird-app-project-summary
- name: UpdateVoiceRequest
  property_count: 5
  slug: lazybird-app-update-voice-request
- name: Upload
  property_count: 9
  slug: lazybird-app-upload
- name: Voice
  property_count: 24
  slug: lazybird-app-voice
jsonld:
- class_count: 14
  name: Lazybird App Context
  property_count: 80
  slug: lazybird-app-context
layout: provider
modified: '2026-10-22'
name: Lazybird
nav: Providers
network: true
overview: 'Lazybird publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Auth API, Checkout API, Generate Speech API, and 6 more. Tagged areas include Company, Artificial Intelligence, Voiceover, Text-to-Speech, and Creator Tools.


  The Lazybird catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lazybird''s developer surface includes authentication, documentation, API reference, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Lazybird Plans Pricing
  plan_count: 4
  slug: lazybird-app-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Lazybird API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 5
  slug: lazybird-app-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 17.9
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.15
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 32.7
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lazybird-app/lazybird-app-2026-11-03T134731.png
security:
- kind: authentication
  name: Lazybird Authentication
  slug: lazybird-app-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Lazybird Domain Security
  slug: lazybird-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lazybird-app-create-voice-and-generate-speech
  slug: lazybird-app-create-voice-and-generate-speech
slug: lazybird-app
tags:
- Company
- Artificial Intelligence
- Voiceover
- Text-to-Speech
- Creator Tools
- Multilingual
website: https://www.lazybird.app/
---
