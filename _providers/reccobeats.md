---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ReccoBeats Agentic Access
  operation_count: 14
  slug: reccobeats-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.reccobeats.com/v1
  baseurl_source: declared
  description: Album metadata and tracklists.
  name: ReccoBeats Album API
  slug: reccobeats-album-api
- baseURL: https://api.reccobeats.com/v1
  baseurl_source: declared
  description: Artist metadata and discography.
  name: ReccoBeats Artist API
  slug: reccobeats-artist-api
- baseURL: https://api.reccobeats.com/v1
  baseurl_source: declared
  description: Extract audio features directly from an uploaded audio file.
  name: ReccoBeats Audio Analysis API
  slug: reccobeats-audio-analysis-api
- baseURL: https://api.reccobeats.com/v1
  baseurl_source: declared
  description: Spotify-style audio features for a catalog track.
  name: ReccoBeats Audio Features API
  slug: reccobeats-audio-features-api
- baseURL: https://api.reccobeats.com/v1
  baseurl_source: declared
  description: Track recommendations generated from seeds.
  name: ReccoBeats Recommendation API
  slug: reccobeats-recommendation-api
- baseURL: https://api.reccobeats.com/v1
  baseurl_source: declared
  description: Track metadata lookup by ReccoBeats or Spotify ID.
  name: ReccoBeats Track API
  slug: reccobeats-track-api
artifact_total: 19
collections:
- collection_type: open
  name: ReccoBeats Album API
  slug: open-reccobeats-album-api
- collection_type: open
  name: ReccoBeats Album Artist API
  slug: open-reccobeats-artist-api
- collection_type: open
  name: ReccoBeats Album Audio Analysis API
  slug: open-reccobeats-audio-analysis-api
- collection_type: open
  name: ReccoBeats Album Audio Features API
  slug: open-reccobeats-audio-features-api
- collection_type: open
  name: ReccoBeats Album Recommendation API
  slug: open-reccobeats-recommendation-api
- collection_type: open
  name: ReccoBeats Album Track API
  slug: open-reccobeats-track-api
- collection_type: open
  name: ReccoBeats API
  slug: open-reccobeats
common:
- group: other
  href: https://artifacts.apis.io/reccobeats/capabilities/reccobeats-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/reccobeats-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/reccobeats/agentic-access/reccobeats-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reccobeats-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reccobeats/security/reccobeats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reccobeats-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://reccobeats.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://reccobeats.com
- group: docs
  title: ''
  type: Documentation
  url: https://reccobeats.com/docs/documentation/introduction
- group: commercial
  href: https://artifacts.apis.io/reccobeats/plans/reccobeats-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reccobeats-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reccobeats/rate-limits/reccobeats-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reccobeats-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reccobeats/finops/reccobeats-finops.yml
  title: ''
  type: FinOps
  url: finops/reccobeats-finops.yml
created: '2026-07-03'
description: ReccoBeats is a free music recommendation and database API service. It exposes a REST API over a database of millions of tracks, artists, and albums, and a machine-learning recommendation engine that suggests tracks from seed tracks, artists, or albums. ReccoBeats also extracts Spotify-style audio features - acousticness, danceability, energy, instrumentalness, liveness, loudness, speechiness, tempo, and valence - either for a catalog track by ID or directly from an uploaded audio file. Resources can be addressed by ReccoBeats UUID or by Spotify ID, and the API requires no API key or authentication.
finops:
- has_sources: true
  method: generated
  name: ReccoBeats Finops
  primary_unit: ''
  service_category: Machine Learning and Media
  slug: reccobeats-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reccobeats.png
layout: provider
modified: '2026-07-03'
name: ReccoBeats
nav: Providers
network: true
overview: 'ReccoBeats publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Album API, Artist API, Audio Analysis API, and 3 more. Tagged areas include Music, Recommendations, Audio Features, Audio Analysis, and Music Database.


  The ReccoBeats catalog on APIs.io includes 1 Spectral governance ruleset.


  ReccoBeats'' developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: ReccoBeats Plans Pricing
  plan_count: 1
  slug: reccobeats-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: ReccoBeats Rate Limits
  slug: reccobeats-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ReccoBeats API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: reccobeats-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 20.2
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 23.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reccobeats/reccobeats-2026-09-02T153043.png
security:
- kind: domain-security
  name: ReccoBeats Domain Security
  slug: reccobeats-domain-security
  summary_line: TLSv1.3
slug: reccobeats
tags:
- Music
- Recommendations
- Audio Features
- Audio Analysis
- Music Database
- Spotify Alternative
website: https://reccobeats.com
---
