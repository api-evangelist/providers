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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    pagination_ratio: partial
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
  score: 24.4
  scored_at: '2026-12-26'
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
artifact_total: 24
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
- group: design
  href: https://artifacts.apis.io/reccobeats/rules/reccobeats-rules.yml
  title: ''
  type: Spectral
  url: rules/reccobeats-rules.yml
- group: design
  href: https://artifacts.apis.io/reccobeats/json-ld/reccobeats-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reccobeats-context.jsonld
- group: design
  href: https://artifacts.apis.io/reccobeats/vocabulary/reccobeats-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reccobeats-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reccobeats/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reccobeats/data-model/reccobeats-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reccobeats-data-model.yml
- group: operate
  href: https://artifacts.apis.io/reccobeats/changelog/reccobeats-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reccobeats-changelog.yml
- group: design
  href: https://artifacts.apis.io/reccobeats/errors/reccobeats-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reccobeats-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reccobeats/conformance/reccobeats-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reccobeats-conformance.yml
- group: other
  href: https://artifacts.apis.io/reccobeats/hosts/reccobeats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reccobeats-hosts.yml
- group: other
  href: https://artifacts.apis.io/reccobeats/vendors/reccobeats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reccobeats-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reccobeats.com/docs/documentation/terms-of-service
- group: operate
  title: ''
  type: ChangeLog
  url: https://reccobeats.com/docs/changelog
- group: other
  href: https://artifacts.apis.io/reccobeats/capabilities/reccobeats-capability-edges.yml
  title: ReccoBeats Business Capability Map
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
- group: operate
  title: ''
  type: Support
  url: mailto:support@lattebits.com
coverage:
  checked: '2026-12-12'
  detail: The OpenAPI spec at https://api.reccobeats.com/openapi.json returns 401 Unauthorized, indicating the API contracts are behind authentication.
  evidence:
  - status: 401
    url: https://api.reccobeats.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-03'
description: ReccoBeats is a free music recommendation and database API service that provides developers with a RESTful interface to a massive catalog of music tracks, artists, and albums. The platform includes a machine‑learning recommendation engine that can suggest tracks based on seed tracks, artists, or albums, and offers Spotify‑style audio feature extraction such as acousticness, danceability, energy, instrumentalness, liveness, loudness, speechiness, tempo, and valence. Users can query resources using ReccoBeats UUIDs or Spotify IDs, and the API operates without requiring any API key or authentication, making it fully open and free for both personal and commercial use.
finops:
- has_sources: true
  method: generated
  name: ReccoBeats Finops
  primary_unit: ''
  service_category: Machine Learning and Media
  slug: reccobeats-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reccobeats.png
json_schemas:
- name: Album
  property_count: 5
  slug: reccobeats-album
- name: Artist
  property_count: 3
  slug: reccobeats-artist
- name: AudioFeatures
  property_count: 10
  slug: reccobeats-audio-features
- name: Track
  property_count: 10
  slug: reccobeats-track
jsonld:
- class_count: 4
  name: Reccobeats Context
  property_count: 22
  slug: reccobeats-context
layout: provider
modified: '2026-07-03'
name: ReccoBeats
nav: Providers
network: true
overview: 'ReccoBeats publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Album API, Artist API, Audio Analysis API, and 3 more. Tagged areas include Music, Recommendations, Audio Features, Audio Analysis, and Music Database.


  The ReccoBeats catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReccoBeats'' developer surface includes changelog, engineering blog, documentation, support, and 18 more developer resources.'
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
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ReccoBeats API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: reccobeats-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 62.6
    developer_ergonomics: 30.7
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
