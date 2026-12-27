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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for transcription of social video, audio, and podcasts. Provides endpoints for YouTube, TikTok, Instagram, Facebook, LinkedIn, Rumble, X, Twitch, Kick, Spotify, and Apple Podcasts.
  name: TranscriptMagic API
  slug: transcriptmagic-api
- baseURL: https://api.transcriptmagic.com
  baseurl_source: declared
  description: TranscriptMagic API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TranscriptMagic API
  slug: transcriptmagic-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/transcriptmagic-com/capabilities/transcriptmagic-com-capability-edges.yml
  title: TranscriptMagic Business Capability Map
  type: CapabilityMap
  url: capabilities/transcriptmagic-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/transcriptmagic-com/rate-limits/transcriptmagic-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transcriptmagic-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transcriptmagic-com/plans/transcriptmagic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcriptmagic-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transcriptmagic-com/rules/transcriptmagic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transcriptmagic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transcriptmagic-com/json-ld/transcriptmagic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcriptmagic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcriptmagic-com/vocabulary/transcriptmagic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcriptmagic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transcriptmagic-com/data-model/transcriptmagic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcriptmagic-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/transcriptmagic-com/authentication/transcriptmagic-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcriptmagic-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcriptmagic-com/conformance/transcriptmagic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcriptmagic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcriptmagic-com/llms/transcriptmagic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcriptmagic-com-llms.txt
- group: other
  href: https://artifacts.apis.io/transcriptmagic-com/a2a/transcriptmagic-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/transcriptmagic-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/transcriptmagic-com/hosts/transcriptmagic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcriptmagic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcriptmagic-com/vendors/transcriptmagic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcriptmagic-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcriptmagic.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcriptmagic.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://transcriptmagic.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.transcriptmagic.com/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.transcriptmagic.com/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.transcriptmagic.com`
- group: auth
  href: https://artifacts.apis.io/transcriptmagic-com/security/transcriptmagic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcriptmagic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcriptmagic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://transcriptmagic.com/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://transcriptmagic.com/pricing
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI or other machine-readable contract found despite public API reference pages.
  evidence:
  - status: 405
    url: https://api.transcriptmagic.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TranscriptMagic provides instant, accurate transcription services for social video and audio content. Users can upload files or submit URLs from platforms such as YouTube, TikTok, Instagram, Facebook, LinkedIn, Rumble, X, Twitch, and Kick. The service generates timestamped transcripts, captions, subtitles, and translations, and also offers tools for blog post creation, podcast summarization, and video summarization. It includes an API for developers to integrate transcription capabilities into their applications, with support for various media formats and pricing plans for different usage levels.
image: https://transcriptmagic.com/logo.png
json_schemas:
- name: PostApiFacebookTranscriptRequest
  property_count: 1
  slug: transcriptmagic-com-post-api-facebook-transcript-request
- name: PostApiInstagramTranscriptRequest
  property_count: 1
  slug: transcriptmagic-com-post-api-instagram-transcript-request
- name: PostApiLinkedinTranscriptRequest
  property_count: 1
  slug: transcriptmagic-com-post-api-linkedin-transcript-request
- name: PostApiPodcastTranscriptRequest
  property_count: 1
  slug: transcriptmagic-com-post-api-podcast-transcript-request
- name: PostApiTwitterTranscriptRequest
  property_count: 1
  slug: transcriptmagic-com-post-api-twitter-transcript-request
- name: PostApiYoutubeTranscriptRequest
  property_count: 1
  slug: transcriptmagic-com-post-api-youtube-transcript-request
jsonld:
- class_count: 22
  name: Transcriptmagic Com Context
  property_count: 3
  slug: transcriptmagic-com-context
layout: provider
modified: '2026-11-26'
name: TranscriptMagic
nav: Providers
network: true
overview: 'TranscriptMagic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Transcription, Video, Audio, Artificial Intelligence, and Software-as-a-Service.


  The TranscriptMagic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TranscriptMagic''s developer surface includes authentication, engineering blog, API reference, getting-started guide, documentation, pricing, and 17 more developer resources.'
plans:
- name: TranscriptMagic Plans Pricing
  plan_count: 3
  slug: transcriptmagic-com-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: TranscriptMagic Rate Limits
  slug: transcriptmagic-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: TranscriptMagic API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: transcriptmagic-com-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 38.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.12
  coverage:
    artifact_dirs: 23
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TranscriptMagic Authentication
  slug: transcriptmagic-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TranscriptMagic Domain Security
  slug: transcriptmagic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transcriptmagic-com
tags:
- Transcription
- Video
- Audio
- Artificial Intelligence
- Software-as-a-Service
website: https://transcriptmagic.com/
---
