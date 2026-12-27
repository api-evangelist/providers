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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: VoiceLabs Agentic Access
  operation_count: 9
  slug: voicelabs-now-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- baseURL: https://voicelabs.now
  baseurl_source: declared
  description: VoiceLabs API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: VoiceLabs API
  slug: voicelabs-now-api
- baseURL: https://app.voicelabs.now
  baseurl_source: declared
  description: Create speech and transcribe audio.
  name: VoiceLabs Generation API
  slug: voicelabs-now-generation-api
- baseURL: https://app.voicelabs.now
  baseurl_source: declared
  description: Create a cloned voice from a recording. Requires the `voice:clone` scope.
  name: VoiceLabs Voice cloning API
  slug: voicelabs-now-voice-cloning-api
- baseURL: https://app.voicelabs.now
  baseurl_source: declared
  description: Read the voices, captures, and generations on an account.
  name: VoiceLabs Voices & history API
  slug: voicelabs-now-voices-history-api
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/voicelabs-now/plans/voicelabs-now-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voicelabs-now-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voicelabs-now/rules/voicelabs-now-rules.yml
  title: ''
  type: Spectral
  url: rules/voicelabs-now-rules.yml
- group: design
  href: https://artifacts.apis.io/voicelabs-now/json-ld/voicelabs-now-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voicelabs-now-context.jsonld
- group: design
  href: https://artifacts.apis.io/voicelabs-now/vocabulary/voicelabs-now-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voicelabs-now-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voicelabs-now/data-model/voicelabs-now-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voicelabs-now-data-model.yml
- group: auth
  href: https://artifacts.apis.io/voicelabs-now/security/voicelabs-now-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/voicelabs-now-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voicelabs-now/authentication/voicelabs-now-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voicelabs-now-authentication.yml
- group: design
  href: https://artifacts.apis.io/voicelabs-now/conformance/voicelabs-now-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voicelabs-now-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voicelabs-now/llms/voicelabs-now-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicelabs-now-llms.txt
- group: auth
  href: https://artifacts.apis.io/voicelabs-now/well-known/voicelabs-now-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voicelabs-now-security.txt
- group: auth
  href: https://artifacts.apis.io/voicelabs-now/well-known/voicelabs-now-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voicelabs-now-app-security.txt
- group: agent
  href: https://artifacts.apis.io/voicelabs-now/well-known/voicelabs-now-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voicelabs-now-well-known.yml
- group: other
  href: https://artifacts.apis.io/voicelabs-now/hosts/voicelabs-now-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voicelabs-now-hosts.yml
- group: other
  href: https://artifacts.apis.io/voicelabs-now/vendors/voicelabs-now-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voicelabs-now-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voicelabs.now/terms
- group: operate
  title: ''
  type: Support
  url: https://voicelabs.now/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.voicelabs.now/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voicelabs.now/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://voicelabs.now/pricing
- group: start
  title: ''
  type: Login
  url: https://app.voicelabs.now/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://voicelabs.now/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://voicelabs.now/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voicelabs.now/
- group: docs
  title: ''
  type: APIReference
  url: https://voicelabs.now/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/voicelabs-now/security/voicelabs-now-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voicelabs-now-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voicelabs-now/security/voicelabs-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicelabs-now-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicelabs.now/
coverage:
  checked: '2026-11-28'
  detail: Provider documentation is only available as rendered HTML pages without machine‑readable specs.
  evidence:
  - status: 200
    url: https://www.voicelabs.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: VoiceLabs provides a browser‑based AI voice studio offering realistic text‑to‑speech and instant voice cloning. Users can generate high‑quality speech with multiple engines, start for free with 30 minutes per month, and upgrade to paid plans for higher limits. The platform runs on GPU‑accelerated inference and streams results directly to the browser, eliminating server‑side processing.
image: https://voicelabs.now/opengraph-image?b9eddec25c4d7f2a
json_schemas:
- name: PostApiToolsSpeechTimeResponse
  property_count: 7
  slug: voicelabs-now-post-api-tools-speech-time-response
- name: PostApiToolsSrtToVttRequest
  property_count: 3
  slug: voicelabs-now-post-api-tools-srt-to-vtt-request
- name: PostApiToolsSrtToVttResponse
  property_count: 4
  slug: voicelabs-now-post-api-tools-srt-to-vtt-response
- name: PostApiToolsSsmlValidatorResponse
  property_count: 5
  slug: voicelabs-now-post-api-tools-ssml-validator-response
- name: PostV1AudioSpeechRequest
  property_count: 6
  slug: voicelabs-now-post-v1-audio-speech-request
- name: PostV1VoicesCloneResponse
  property_count: 4
  slug: voicelabs-now-post-v1-voices-clone-response
jsonld:
- class_count: 17
  name: Voicelabs Now Context
  property_count: 41
  slug: voicelabs-now-context
layout: provider
modified: '2026-11-28'
name: VoiceLabs
nav: Providers
network: true
overview: 'VoiceLabs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Generation API, Voice cloning API, and 2 more. Tagged areas include Text-to-Speech, Voice Cloning, AI Studio, Browser-Based, and Cloud GPU.


  The VoiceLabs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VoiceLabs'' developer surface includes authentication, support, pricing, changelog, getting-started guide, documentation, API reference, and 20 more developer resources.'
plans:
- name: VoiceLabs Plans Pricing
  plan_count: 3
  slug: voicelabs-now-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: VoiceLabs API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: voicelabs-now-rules
scopes:
- name: VoiceLabs Scopes
  scope_count: 9
  slug: voicelabs-now-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 17.9
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.0
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 25.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: VoiceLabs Authentication
  slug: voicelabs-now-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: VoiceLabs Domain Security
  slug: voicelabs-now-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VoiceLabs Vulnerability Disclosure
  slug: voicelabs-now-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: voicelabs-now
tags:
- Text-to-Speech
- Voice Cloning
- AI Studio
- Browser-Based
- Cloud GPU
- Synthetic Audio
website: https://voicelabs.now/
---
