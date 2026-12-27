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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Qobuz Agentic Access
  operation_count: 12
  slug: qobuz-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://www.qobuz.com/api.json/0.2
  baseurl_source: declared
  description: Album metadata retrieval and search
  name: Qobuz Albums API
  slug: qobuz-albums-api
- baseURL: https://www.qobuz.com/api.json/0.2
  baseurl_source: declared
  description: Artist metadata retrieval and search
  name: Qobuz Artists API
  slug: qobuz-artists-api
- baseURL: https://www.qobuz.com/api.json/0.2
  baseurl_source: declared
  description: User login and session management
  name: Qobuz Authentication API
  slug: qobuz-authentication-api
- baseURL: https://www.qobuz.com/api.json/0.2
  baseurl_source: declared
  description: Playlist retrieval and search
  name: Qobuz Playlists API
  slug: qobuz-playlists-api
- baseURL: https://www.qobuz.com/api.json/0.2
  baseurl_source: declared
  description: Cross-catalog search across all content types
  name: Qobuz Search API
  slug: qobuz-search-api
- baseURL: https://www.qobuz.com/api.json/0.2
  baseurl_source: declared
  description: Track metadata, streaming, and download URL generation
  name: Qobuz Tracks API
  slug: qobuz-tracks-api
artifact_total: 47
collections:
- collection_type: postman
  name: Qobuz Music Albums API
  slug: postman-qobuz-albums-api
- collection_type: postman
  name: Qobuz Music Albums Artists API
  slug: postman-qobuz-artists-api
- collection_type: postman
  name: Qobuz Music Albums Authentication API
  slug: postman-qobuz-authentication-api
- collection_type: postman
  name: Qobuz Music Albums Playlists API
  slug: postman-qobuz-playlists-api
- collection_type: postman
  name: Qobuz Music Albums Search API
  slug: postman-qobuz-search-api
- collection_type: postman
  name: Qobuz Music Albums Tracks API
  slug: postman-qobuz-tracks-api
- collection_type: open
  name: Qobuz Music Albums API
  slug: open-qobuz-albums-api
- collection_type: open
  name: Qobuz Music Albums Artists API
  slug: open-qobuz-artists-api
- collection_type: open
  name: Qobuz Music Albums Authentication API
  slug: open-qobuz-authentication-api
- collection_type: open
  name: Qobuz Music Albums Playlists API
  slug: open-qobuz-playlists-api
- collection_type: open
  name: Qobuz Music Albums Search API
  slug: open-qobuz-search-api
- collection_type: open
  name: Qobuz Music Albums Tracks API
  slug: open-qobuz-tracks-api
common:
- group: design
  href: https://artifacts.apis.io/qobuz/rules/qobuz-rules.yml
  title: ''
  type: Spectral
  url: rules/qobuz-rules.yml
- group: design
  href: https://artifacts.apis.io/qobuz/rules/qobuz-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/qobuz-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/qobuz/json-ld/qobuz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qobuz-context.jsonld
- group: design
  href: https://artifacts.apis.io/qobuz/vocabulary/qobuz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qobuz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qobuz/data-model/qobuz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qobuz-data-model.yml
- group: design
  href: https://artifacts.apis.io/qobuz/errors/qobuz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qobuz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qobuz/conformance/qobuz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qobuz-conformance.yml
- group: other
  href: https://artifacts.apis.io/qobuz/hosts/qobuz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qobuz-hosts.yml
- group: build
  href: https://artifacts.apis.io/qobuz/integrations/qobuz-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/qobuz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/qobuz/vendors/qobuz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qobuz-vendors.yml
- group: build
  href: https://artifacts.apis.io/qobuz/packages/qobuz-packages.yml
  title: ''
  type: SDKs
  url: packages/qobuz-packages.yml
- group: build
  href: https://artifacts.apis.io/qobuz/packages/qobuz-packages.yml
  title: ''
  type: Packages
  url: packages/qobuz-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.qobuz.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/qobuz/overview
- group: agent
  href: https://artifacts.apis.io/qobuz/agentic-access/qobuz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qobuz-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qobuz/security/qobuz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qobuz-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qobuz/authentication/qobuz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qobuz-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.qobuz.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/DJDoubleD/QobuzApiSharp
- group: commercial
  title: ''
  type: TermsOfService
  url: http://static.qobuz.com/apps/api/QobuzAPI-TermsofUse.pdf
- group: docs
  title: ''
  type: IntegrationGuidelines
  url: https://static.qobuz.com/apps/api/Qobuz-AppsGuidelines-V1.0.pdf
- group: operate
  title: ''
  type: Contact
  url: mailto:api@qobuz.com
- group: start
  title: ''
  type: Signup
  url: https://www.qobuz.com/us-en/music/streaming/offers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qobuz.com/us-en/music/streaming/offers
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qobuz.com/
- group: company
  title: ''
  type: Blog
  url: https://www.qobuz.com/us-en/magazine
- group: company
  title: ''
  type: AppsPartners
  url: https://www.qobuz.com/us-en/discover/apps-partners
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qobuz/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Qobuz
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/qobuz
- group: build
  title: ''
  type: GitHub
  url: https://github.com/DJDoubleD/QobuzApiSharp
- group: commercial
  href: https://artifacts.apis.io/qobuz/plans/qobuz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qobuz-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qobuz/rate-limits/qobuz-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qobuz-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qobuz/finops/qobuz-finops.yml
  title: ''
  type: FinOps
  url: finops/qobuz-finops.yml
- group: commercial
  href: https://artifacts.apis.io/qobuz/terms/qobuz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qobuz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qobuz/eligibility/qobuz-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qobuz-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/qobuz/data-license/qobuz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qobuz-data-license.yml
created: '2026-06-13'
description: Qobuz is a French hi-res audio streaming and download platform founded in 2007 and operated by Xandrie SA. It offers lossless FLAC streaming up to 24-bit/192 kHz and a hi-res download store covering over 100 million tracks across all genres. The Qobuz REST API (v0.2) is a partner-only interface that enables third-party applications — hi-fi hardware manufacturers, DAPs, music players, and streaming integrators — to search the catalog, retrieve album and artist metadata, generate authenticated streaming URLs, manage user playlists and favorites, and process purchases from the hi-res download store. API access requires contacting Qobuz directly at api@qobuz.com to obtain an app_id and app_secret. Consumer subscription plans (Studio Solo, Studio Duo, Studio Family, Sublime) provide the underlying access entitlement; partners and integrators are subject to the Qobuz API Terms of Use governed by French law. The service is deployed across France, Germany, and Canada infrastructure
  nodes monitored via a public status page.
examples:
- key_count: 34
  name: Album Get Response
  slug: album-get-response
- key_count: 25
  name: Track Get Response
  slug: track-get-response
- key_count: 8
  name: Track Getfileurl Response
  slug: track-getfileurl-response
- key_count: 2
  name: User Login Response
  slug: user-login-response
finops:
- has_sources: true
  method: generated
  name: Qobuz Finops
  primary_unit: ''
  service_category: Media and Entertainment
  slug: qobuz-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qobuz.png
json_schemas:
- name: Album
  property_count: 38
  slug: album
- name: Artist
  property_count: 10
  slug: artist
- name: FileUrl
  property_count: 8
  slug: file-url
- name: AlbumList
  property_count: 4
  slug: qobuz-album-list
- name: Album
  property_count: 38
  slug: qobuz-album
- name: ArtistList
  property_count: 4
  slug: qobuz-artist-list
- name: Artist
  property_count: 12
  slug: qobuz-artist
- name: FileUrl
  property_count: 8
  slug: qobuz-file-url
- name: LoginResponse
  property_count: 2
  slug: qobuz-login-response
- name: PlaylistList
  property_count: 4
  slug: qobuz-playlist-list
- name: Playlist
  property_count: 22
  slug: qobuz-playlist
- name: SearchResults
  property_count: 5
  slug: qobuz-search-results
- name: TrackList
  property_count: 4
  slug: qobuz-track-list
- name: Track
  property_count: 28
  slug: qobuz-track
- name: UserFavorites
  property_count: 3
  slug: qobuz-user-favorites
- name: Track
  property_count: 27
  slug: track
jsonld:
- class_count: 9
  name: Qobuz Context
  property_count: 45
  slug: qobuz-context
layout: provider
modified: '2026-06-13'
name: Qobuz
nav: Providers
network: true
overview: 'Qobuz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Albums API, Artists API, Authentication API, and 3 more. Tagged areas include Music Streaming, Hi-Res Audio, FLAC, Lossless Audio, and Music Downloads.


  The Qobuz catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Qobuz''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, GitHub presence, and 30 more developer resources.'
plans:
- name: Qobuz Plans Pricing
  plan_count: 6
  slug: qobuz-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Qobuz Rate Limits
  slug: qobuz-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Qobuz — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: qobuz-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Qobuz API Rules
  rule_count: 74
  severity_counts:
    error: 71
    hint: 0
    info: 1
    warn: 2
  slug: qobuz-rules
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 48.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.55
  coverage:
    artifact_dirs: 36
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 72.1
    developer_ergonomics: 40.7
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 48.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/qobuz/qobuz-2026-06-20T192346.png
security:
- kind: authentication
  name: Qobuz Authentication
  slug: qobuz-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Qobuz Domain Security
  slug: qobuz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qobuz
tags:
- Music Streaming
- Hi-Res Audio
- FLAC
- Lossless Audio
- Music Downloads
- Catalog Search
- Streaming URLs
- Music Metadata
- Audiophile
- France
- Music
website: https://www.qobuz.com/
---
