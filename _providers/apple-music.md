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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Apple Music Agentic Access
  operation_count: 24
  slug: apple-music-agentic-access
  summary_line: 24 operations · 1 acting
api_count: 1
apis:
- description: 'REST API for Apple Music: catalog (songs, albums, artists, music videos, playlists, stations), search, charts, recommendations, and the authenticated user''s library, playlists, and ratings.'
  name: Apple Music API
  slug: catalog-library
- baseURL: https://api.music.apple.com/v1
  baseurl_source: declared
  description: Apple Music catalog resources
  name: Apple Music Catalog API
  slug: apple-music-catalog-api
- baseURL: https://api.music.apple.com/v1
  baseurl_source: declared
  description: The Charts API from Apple Music — 1 operation(s) for charts.
  name: Apple Music Charts API
  slug: apple-music-charts-api
- baseURL: https://api.music.apple.com/v1
  baseurl_source: declared
  description: Authenticated user library resources
  name: Apple Music Library API
  slug: apple-music-library-api
- baseURL: https://api.music.apple.com/v1
  baseurl_source: declared
  description: The Search API from Apple Music — 2 operation(s) for search.
  name: Apple Music Search API
  slug: apple-music-search-api
- baseURL: https://api.music.apple.com/v1
  baseurl_source: declared
  description: The Storefronts API from Apple Music — 3 operation(s) for storefronts.
  name: Apple Music Storefronts API
  slug: apple-music-storefronts-api
artifact_total: 20
collections:
- collection_type: open
  name: Apple Music Catalog API
  slug: open-apple-music-catalog-api
- collection_type: open
  name: Apple Music Catalog Charts API
  slug: open-apple-music-charts-api
- collection_type: open
  name: Apple Music Catalog Library API
  slug: open-apple-music-library-api
- collection_type: open
  name: Apple Music Catalog Search API
  slug: open-apple-music-search-api
- collection_type: open
  name: Apple Music Catalog Storefronts API
  slug: open-apple-music-storefronts-api
- collection_type: open
  name: Apple Music API
  slug: open-apple-music
common:
- group: other
  href: https://artifacts.apis.io/apple-music/capabilities/apple-music-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/apple-music-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apple-music/agentic-access/apple-music-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apple-music-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apple-music/security/apple-music-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apple-music-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apple-music/security/apple-music-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apple-music-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apple-music/authentication/apple-music-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apple-music-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://developer.apple.com/apple-music/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.apple.com/documentation/applemusicapi
- group: commercial
  href: https://artifacts.apis.io/apple-music/plans/apple-music-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apple-music-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apple-music/rate-limits/apple-music-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apple-music-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apple-music/finops/apple-music-finops.yml
  title: ''
  type: FinOps
  url: finops/apple-music-finops.yml
- group: other
  href: https://artifacts.apis.io/apple-music/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-05-08'
description: Apple Music is Apple's streaming music service. The Apple Music API and MusicKit framework give developers access to the Apple Music catalog, user library, charts, recommendations, search, and playback control. Authentication is via Apple Developer Program JWT tokens; user library access requires a MusicKit Music User Token.
finops:
- has_sources: true
  method: generated
  name: Apple Music Finops
  primary_unit: ''
  service_category: Music Streaming
  slug: apple-music-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apple-music.png
layout: provider
modified: '2026-05-30'
name: Apple Music
nav: Providers
network: true
overview: 'Apple Music publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Catalog API, Charts API, Library API, and 3 more. Tagged areas include Music, Streaming, Apple, Music Kit, and Catalog.


  The Apple Music catalog on APIs.io includes 1 Spectral governance ruleset.


  Apple Music''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Apple Music Plans Pricing
  plan_count: 2
  slug: apple-music-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: Apple Music Rate Limits
  slug: apple-music-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Apple Music API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: apple-music-rules
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 18.4
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 38.1
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 30.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apple-music/apple-music-2026-06-20T172322.png
security:
- kind: authentication
  name: Apple Music Authentication
  slug: apple-music-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Apple Music Domain Security
  slug: apple-music-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apple Music Vulnerability Disclosure
  slug: apple-music-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apple-music
tags:
- Music
- Streaming
- Apple
- Music Kit
- Catalog
- Library
- Audio
website: https://developer.apple.com/apple-music/
---
