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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SoundStat Agentic Access
  operation_count: 20
  slug: soundstat-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://soundstat.info/api/v1
  baseurl_source: declared
  description: The Genres API from SoundStat — 1 operation(s) for genres.
  name: SoundStat Genres API
  slug: soundstat-genres-api
- baseURL: https://soundstat.info/api/v1
  baseurl_source: declared
  description: The Recommendations API from SoundStat — 15 operation(s) for recommendations.
  name: SoundStat Recommendations API
  slug: soundstat-recommendations-api
- baseURL: https://soundstat.info/api/v1
  baseurl_source: declared
  description: The Stats API from SoundStat — 1 operation(s) for stats.
  name: SoundStat Stats API
  slug: soundstat-stats-api
- baseURL: https://soundstat.info/api/v1
  baseurl_source: declared
  description: The Track API from SoundStat — 2 operation(s) for track.
  name: SoundStat Track API
  slug: soundstat-track-api
- baseURL: https://soundstat.info/api/v1
  baseurl_source: declared
  description: The Tracks API from SoundStat — 1 operation(s) for tracks.
  name: SoundStat Tracks API
  slug: soundstat-tracks-api
artifact_total: 18
collections:
- collection_type: open
  name: SoundStat Genres API
  slug: open-soundstat-genres-api
- collection_type: open
  name: SoundStat Genres Recommendations API
  slug: open-soundstat-recommendations-api
- collection_type: open
  name: SoundStat Genres Stats API
  slug: open-soundstat-stats-api
- collection_type: open
  name: SoundStat Genres Track API
  slug: open-soundstat-track-api
- collection_type: open
  name: SoundStat Genres Tracks API
  slug: open-soundstat-tracks-api
- collection_type: open
  name: SoundStat API
  slug: open-soundstat
common:
- group: other
  href: https://artifacts.apis.io/soundstat/capabilities/soundstat-capability-edges.yml
  title: SoundStat Business Capability Map
  type: CapabilityMap
  url: capabilities/soundstat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/soundstat/agentic-access/soundstat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soundstat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/soundstat/security/soundstat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundstat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/soundstat/authentication/soundstat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soundstat-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://soundstat.info
- group: docs
  title: ''
  type: Documentation
  url: https://soundstat.info/api/v1/docs
- group: start
  title: ''
  type: SignUp
  url: https://soundstat.info/auth.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundstat.info/terms.html
- group: commercial
  href: https://artifacts.apis.io/soundstat/plans/soundstat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soundstat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soundstat/rate-limits/soundstat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soundstat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soundstat/finops/soundstat-finops.yml
  title: ''
  type: FinOps
  url: finops/soundstat-finops.yml
- group: commercial
  href: https://artifacts.apis.io/soundstat/terms/soundstat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soundstat-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/soundstat/ai-preferences/soundstat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/soundstat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/soundstat/data-license/soundstat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soundstat-data-license.yml
created: '2026-07-03'
description: SoundStat is an independent audio analysis API that returns detailed per-track features - tempo (BPM), key, mode, energy, danceability, valence, instrumentalness, acousticness, loudness, plus segment and beat structure - for music tracks referenced by Spotify track ID. Launched in early 2025 as an alternative after Spotify deprecated its public audio-features and recommendations endpoints, SoundStat has analyzed several million tracks and layers a rich recommendation engine (similar, feature-target, mixed-seed, mood, activity, time-of-day, cross-genre, DJ-compatible, contrast, hidden-gems, and more) plus genre-and-feature search on top of its analysis corpus. The REST API is authenticated with an x-api-key header and billed per unique track analyzed.
finops:
- has_sources: true
  method: generated
  name: SoundStat Finops
  primary_unit: ''
  service_category: Analytics and Media Intelligence
  slug: soundstat-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soundstat.png
layout: provider
modified: '2026-07-03'
name: SoundStat
nav: Providers
network: true
overview: 'SoundStat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Genres API, Recommendations API, Stats API, and 2 more. Tagged areas include Music, Audio Analysis, Audio Features, Recommendations, and Track Analysis.


  The SoundStat catalog on APIs.io includes 1 Spectral governance ruleset.


  SoundStat''s developer surface includes authentication, documentation, signup flow, and 11 more developer resources.'
plans:
- name: SoundStat Plans Pricing
  plan_count: 5
  slug: soundstat-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: SoundStat Rate Limits
  slug: soundstat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: SoundStat API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 6
  slug: soundstat-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 61.9
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/soundstat/soundstat-2026-08-17T082005.png
security:
- kind: authentication
  name: SoundStat Authentication
  slug: soundstat-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SoundStat Domain Security
  slug: soundstat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: soundstat
tags:
- Music
- Audio Analysis
- Audio Features
- Recommendations
- Track Analysis
- Spotify Alternative
website: https://soundstat.info
---
