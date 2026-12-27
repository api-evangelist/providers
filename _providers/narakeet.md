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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Narakeet Agentic Access
  operation_count: 6
  slug: narakeet-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.narakeet.com
  baseurl_source: declared
  description: Check remaining account credits.
  name: Narakeet Account API
  slug: narakeet-account-api
- baseURL: https://api.narakeet.com
  baseurl_source: declared
  description: Build narrated audio (MP3, M4A, WAV) from text, SubRip, or WebVTT input.
  name: Narakeet Text to Speech API
  slug: narakeet-text-to-speech-api
- baseURL: https://api.narakeet.com
  baseurl_source: declared
  description: Build video from a Markdown script and assets packaged as a zip archive.
  name: Narakeet Video API
  slug: narakeet-video-api
- baseURL: https://api.narakeet.com
  baseurl_source: declared
  description: List the voices available for audio and video production.
  name: Narakeet Voices API
  slug: narakeet-voices-api
artifact_total: 16
collections:
- collection_type: open
  name: Narakeet Account API
  slug: open-narakeet-account-api
- collection_type: open
  name: Narakeet Account Text to Speech API
  slug: open-narakeet-text-to-speech-api
- collection_type: open
  name: Narakeet Account Video API
  slug: open-narakeet-video-api
- collection_type: open
  name: Narakeet Account Voices API
  slug: open-narakeet-voices-api
- collection_type: open
  name: Narakeet API
  slug: open-narakeet
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.narakeet.com/docs/pricing/
- group: other
  href: https://artifacts.apis.io/narakeet/capabilities/narakeet-capability-edges.yml
  title: Narakeet Business Capability Map
  type: CapabilityMap
  url: capabilities/narakeet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/narakeet/agentic-access/narakeet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/narakeet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/narakeet/security/narakeet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/narakeet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/narakeet/authentication/narakeet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/narakeet-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/narakeet
- group: company
  title: ''
  type: Website
  url: https://www.narakeet.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.narakeet.com/docs/automating/
- group: commercial
  href: https://artifacts.apis.io/narakeet/plans/narakeet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/narakeet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/narakeet/rate-limits/narakeet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/narakeet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/narakeet/finops/narakeet-finops.yml
  title: ''
  type: FinOps
  url: finops/narakeet-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.narakeet.com/news/
created: '2026-07-11'
description: Narakeet turns text and Markdown scripts into realistic narrated audio and video using AI text-to-speech voices - 900 voices across 100 languages. Beyond its web app, Narakeet exposes a documented REST API (base https://api.narakeet.com) for building speech audio (MP3, M4A, WAV) from text, building video from Markdown scripts and assets, listing available voices, and checking account credits. Audio builds run either as a short-content streaming call that returns bytes directly or as a long-content asynchronous build that returns a status URL to poll; video builds always upload a zip, trigger a build, and poll for the finished MP4. All build requests authenticate with an x-api-key header, and API access requires a top-up or metered commercial account.
finops:
- has_sources: true
  method: generated
  name: Narakeet Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: narakeet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/narakeet.png
layout: provider
modified: '2026-07-11'
name: Narakeet
nav: Providers
network: true
overview: 'Narakeet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Text to Speech API, Video API, and 1 more. Tagged areas include Text-to-Speech, Voice, Audio, Video, and Artificial Intelligence.


  The Narakeet catalog on APIs.io includes 1 Spectral governance ruleset.


  Narakeet''s developer surface includes pricing, authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Narakeet Plans Pricing
  plan_count: 5
  slug: narakeet-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 7
  name: Narakeet Rate Limits
  slug: narakeet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Narakeet API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: narakeet-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 17.9
      score: 7.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 56.6
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/narakeet/narakeet-2026-08-07T184630.png
security:
- kind: authentication
  name: Narakeet Authentication
  slug: narakeet-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Narakeet Domain Security
  slug: narakeet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: narakeet
tags:
- Text-to-Speech
- Voice
- Audio
- Video
- Artificial Intelligence
- Media Generation
website: https://www.narakeet.com
---
