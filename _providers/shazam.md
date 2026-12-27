---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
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
  score: 26.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Shazam Agentic Access
  operation_count: 12
  slug: shazam-agentic-access
  summary_line: 12 operations · 1 acting
api_count: 1
apis:
- description: 'ShazamKit is Apple''s official framework for integrating Shazam music recognition into iOS, macOS, tvOS, visionOS, watchOS, and Android applications. It supports matching audio against Shazam''s global '
  name: ShazamKit
  slug: shazamkit
- baseURL: https://developer.apple.com/shazamkit/
  baseurl_source: declared
  description: Album metadata
  name: Shazam Albums API
  slug: shazam-albums-api
- baseURL: https://developer.apple.com/shazamkit/
  baseurl_source: declared
  description: Artist profiles and albums
  name: Shazam Artists API
  slug: shazam-artists-api
- baseURL: https://developer.apple.com/shazamkit/
  baseurl_source: declared
  conformant_ops: 1
  description: Music charts by country, city, and genre
  name: Shazam Charts API
  slug: shazam-charts-api
- baseURL: https://developer.apple.com/shazamkit/
  baseurl_source: declared
  description: Audio fingerprint recognition against the Shazam catalog
  name: Shazam Recognition API
  slug: shazam-recognition-api
- baseURL: https://developer.apple.com/shazamkit/
  baseurl_source: declared
  description: Full-text search across Shazam's track and artist catalog
  name: Shazam Search API
  slug: shazam-search-api
- baseURL: https://developer.apple.com/shazamkit/
  baseurl_source: declared
  description: Track metadata, related tracks, and listening counters
  name: Shazam Tracks API
  slug: shazam-tracks-api
artifact_total: 38
collections:
- collection_type: open
  name: Shazam REST Albums API
  slug: open-shazam-albums-api
- collection_type: open
  name: Shazam REST Albums Artists API
  slug: open-shazam-artists-api
- collection_type: open
  name: Shazam REST Albums Charts API
  slug: open-shazam-charts-api
- collection_type: open
  name: Shazam REST Albums Recognition API
  slug: open-shazam-recognition-api
- collection_type: open
  name: Shazam REST Albums Search API
  slug: open-shazam-search-api
- collection_type: open
  name: Shazam REST Albums Tracks API
  slug: open-shazam-tracks-api
common:
- group: agent
  href: https://artifacts.apis.io/shazam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shazam/rules/shazam-rules.yml
  title: ''
  type: Spectral
  url: rules/shazam-rules.yml
- group: design
  href: https://artifacts.apis.io/shazam/rules/shazam-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/shazam-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/shazam/json-ld/shazam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shazam-context.jsonld
- group: design
  href: https://artifacts.apis.io/shazam/vocabulary/shazam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shazam-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shazam/data-model/shazam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shazam-data-model.yml
- group: design
  href: https://artifacts.apis.io/shazam/conformance/shazam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shazam-conformance.yml
- group: other
  href: https://artifacts.apis.io/shazam/overlays/shazam-charts-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shazam-charts-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shazam/llms/shazam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shazam-llms.txt
- group: other
  href: https://artifacts.apis.io/shazam/hosts/shazam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shazam-hosts.yml
- group: other
  href: https://artifacts.apis.io/shazam/vendors/shazam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shazam-vendors.yml
- group: other
  href: https://artifacts.apis.io/shazam/capabilities/shazam-capability-edges.yml
  title: Shazam Business Capability Map
  type: CapabilityMap
  url: capabilities/shazam-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/shazam/plans/shazam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shazam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shazam/rate-limits/shazam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shazam-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shazam/finops/shazam-finops.yml
  title: ''
  type: FinOps
  url: finops/shazam-finops.yml
- group: other
  title: Apple
  type: ParentCompany
  url: https://apis.io/providers/apple/
- group: agent
  href: https://artifacts.apis.io/shazam/agentic-access/shazam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shazam-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shazam/security/shazam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shazam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shazam/authentication/shazam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shazam-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.shazam.com
- group: other
  title: ''
  type: Developer
  url: https://developer.apple.com/shazamkit/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shazamio
- group: auth
  title: ''
  type: Authentication
  url: https://developer.apple.com/help/account/capabilities/create-a-media-identifier-and-private-key/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apple.com/legal/internet-services/terms/site.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apple.com/legal/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shazam
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Shazam
- group: operate
  title: ''
  type: Forums
  url: https://developer.apple.com/forums/tags/shazamkit
coverage:
  checked: '2026-12-12'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://developer.apple.com/shazamkit/
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Shazam, owned by Apple, offers a music recognition service that lets users identify songs playing around them by capturing short audio snippets. The platform provides access to song identification, detailed track metadata, artist information, lyrics, and music charts. It powers the popular Shazam app and integrates with Apple Music, enabling users to discover new music, explore popular charts, and save identified tracks to their libraries. The API supports developers in building music‑discovery experiences and accessing a vast catalog of songs and related data.red by Apple in 2018, Shazam processes over 1 billion song identifications per month. Official developer access is available via Apple's ShazamKit framework for iOS, macOS, tvOS, visionOS, watchOS, and Android. A third-party REST API is also available through RapidAPI for song detection, chart data, and artist lookups.
examples:
- key_count: 6
  name: Recognize Response
  slug: recognize-response
- key_count: 2
  name: Track Search Response
  slug: track-search-response
finops:
- has_sources: true
  method: generated
  name: Shazam Finops
  primary_unit: ''
  service_category: Music Recognition
  slug: shazam-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shazam.png
json_schemas:
- name: Album
  property_count: 3
  slug: shazam-album
- name: AlbumsResponse
  property_count: 2
  slug: shazam-albums-response
- name: Artist
  property_count: 4
  slug: shazam-artist
- name: ArtistSearchResponse
  property_count: 1
  slug: shazam-artist-search-response
- name: ListeningCounterResponse
  property_count: 2
  slug: shazam-listening-counter-response
- name: LocationsResponse
  property_count: 2
  slug: shazam-locations-response
- name: PlaylistTracksResponse
  property_count: 2
  slug: shazam-playlist-tracks-response
- name: RecognizeRequest
  property_count: 5
  slug: shazam-recognize-request
- name: Shazam Recognize Request
  property_count: 5
  slug: shazam-recognize-request
- name: RecognizeResponse
  property_count: 6
  slug: shazam-recognize-response
- name: RelatedTracksResponse
  property_count: 1
  slug: shazam-related-tracks-response
- name: Track
  property_count: 11
  slug: shazam-track
- name: TrackSearchResponse
  property_count: 1
  slug: shazam-track-search-response
- name: Shazam Track
  property_count: 10
  slug: shazam-track
jsonld:
- class_count: 16
  name: Shazam Context
  property_count: 9
  slug: shazam-context
layout: provider
modified: '2026-06-13'
name: Shazam
nav: Providers
network: true
overview: 'Shazam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Albums API, Artists API, Charts API, and 4 more. Tagged areas include Music, Audio Recognition, Song Identification, Charts, and Artists.


  The Shazam catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shazam''s developer surface includes authentication and 27 more developer resources.'
plans:
- name: Shazam Plans Pricing
  plan_count: 7
  slug: shazam-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 11
  name: Shazam Rate Limits
  slug: shazam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Shazam — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: shazam-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Shazam API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: shazam-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 32
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 66.9
    developer_ergonomics: 43.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 44.7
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shazam/shazam-2026-06-20T193748.png
security:
- kind: authentication
  name: Shazam Authentication
  slug: shazam-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Shazam Domain Security
  slug: shazam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shazam
tags:
- Music
- Audio Recognition
- Song Identification
- Charts
- Artists
- Tracks
- Fingerprinting
- Audio
website: https://www.shazam.com
---
