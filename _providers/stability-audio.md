---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for generating music and SFX clips with Stable Audio 2.5. Hosted on the Stability Developer Platform at https://api.stability.ai. Authentication via API key; credit-based billing.
  name: Stable Audio API
  slug: stable-audio
- baseURL: https://api.stability.ai
  baseurl_source: declared
  description: Stability AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Stability AI API
  slug: stability-audio-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/stability-audio/rules/stability-audio-rules.yml
  title: ''
  type: Spectral
  url: rules/stability-audio-rules.yml
- group: design
  href: https://artifacts.apis.io/stability-audio/json-ld/stability-audio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stability-audio-context.jsonld
- group: design
  href: https://artifacts.apis.io/stability-audio/vocabulary/stability-audio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stability-audio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stability-audio/data-model/stability-audio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stability-audio-data-model.yml
- group: operate
  href: https://artifacts.apis.io/stability-audio/changelog/stability-audio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stability-audio-changelog.yml
- group: auth
  href: https://artifacts.apis.io/stability-audio/authentication/stability-audio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stability-audio-authentication.yml
- group: design
  href: https://artifacts.apis.io/stability-audio/conformance/stability-audio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stability-audio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stability-audio/llms/stability-audio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stability-audio-llms.txt
- group: agent
  href: https://artifacts.apis.io/stability-audio/well-known/stability-audio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stability-audio-well-known.yml
- group: other
  href: https://artifacts.apis.io/stability-audio/hosts/stability-audio-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stability-audio-hosts.yml
- group: other
  href: https://artifacts.apis.io/stability-audio/vendors/stability-audio-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stability-audio-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.stability.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stability.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stability.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stability.ai/privacypolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.stability.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://stability.ai/news
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stability.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stability.ai/getting-started
- group: auth
  href: https://artifacts.apis.io/stability-audio/security/stability-audio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stability-audio-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stability-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stability-ai
- group: company
  title: ''
  type: Website
  url: https://stability.ai/stable-audio
- group: docs
  title: ''
  type: Documentation
  url: https://platform.stability.ai/docs
- group: commercial
  href: https://artifacts.apis.io/stability-audio/plans/stability-audio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stability-audio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stability-audio/rate-limits/stability-audio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stability-audio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stability-audio/finops/stability-audio-finops.yml
  title: ''
  type: FinOps
  url: finops/stability-audio-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://stability.ai/partners
- group: company
  title: ''
  type: Blog
  url: https://stability.ai/news-updates
created: '2026-05-08'
description: Stable Audio (by Stability AI) is a generative audio model for music and sound-effect generation. The Stability Developer Platform exposes Stable Audio 2.5 endpoints alongside image, video, and 3D generation. Pricing is credit-based at 1 credit = $0.01; Stable Audio 2.5 generations are reported at $0.20 per generation regardless of duration.
finops:
- has_sources: true
  method: generated
  name: Stability AI Finops
  primary_unit: ''
  service_category: AI
  slug: stability-audio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stability-audio.png
json_schemas:
- name: PostV2BetaAudioStableAudio2AudioToAudioRequest
  property_count: 9
  slug: stability-audio-post-v2-beta-audio-stable-audio2-audio-to-audio-request
- name: PostV2BetaAudioStableAudio2AudioToAudioResponse
  property_count: 6
  slug: stability-audio-post-v2-beta-audio-stable-audio2-audio-to-audio-response
- name: PostV2BetaAudioStableAudio2InpaintRequest
  property_count: 8
  slug: stability-audio-post-v2-beta-audio-stable-audio2-inpaint-request
- name: PostV2BetaAudioStableAudio2InpaintResponse
  property_count: 6
  slug: stability-audio-post-v2-beta-audio-stable-audio2-inpaint-response
- name: PostV2BetaAudioStableAudio2TextToAudioRequest
  property_count: 3
  slug: stability-audio-post-v2-beta-audio-stable-audio2-text-to-audio-request
- name: PostV2BetaAudioStableAudio2TextToAudioResponse
  property_count: 1
  slug: stability-audio-post-v2-beta-audio-stable-audio2-text-to-audio-response
jsonld:
- class_count: 7
  name: Stability Audio Context
  property_count: 12
  slug: stability-audio-context
layout: provider
modified: '2026-05-08'
name: Stability AI
nav: Providers
network: true
overview: 'Stability AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Audio, Music Generation, SFX, and Stability.


  The Stability AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stability AI''s developer surface includes changelog, authentication, pricing, API reference, getting-started guide, documentation, engineering blog, and 22 more developer resources.'
plans:
- name: Stability AI Plans Pricing
  plan_count: 3
  slug: stability-audio-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Stability AI Rate Limits
  slug: stability-audio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Stability AI API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: stability-audio-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 17.9
      score: 22.8
      weight: 0.15
    base: 40.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.21
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 41.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stability-audio/stability-audio-2026-06-20T194441.png
security:
- kind: authentication
  name: Stability AI Authentication
  slug: stability-audio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stability AI Domain Security
  slug: stability-audio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stability-audio
tags:
- Artificial Intelligence
- Audio
- Music Generation
- SFX
- Stability
website: https://stability.ai/stable-audio
---
