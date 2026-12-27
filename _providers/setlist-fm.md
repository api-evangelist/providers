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
    pagination_ratio: na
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: setlist.fm Agentic Access
  operation_count: 31
  slug: setlist-fm-agentic-access
  summary_line: 31 operations
api_count: 2
apis:
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/artist/{mbid} API from setlist.fm — 1 operation(s) for /1.0/artist/{mbid}.
  name: setlist.fm /1.0/artist/{mbid} API
  slug: setlist-fm-1-0-artist-mbid-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/artist/{mbid}/setlists API from setlist.fm — 1 operation(s) for /1.0/artist/{mbid}/setlists.
  name: setlist.fm /1.0/artist/{mbid}/setlists API
  slug: setlist-fm-1-0-artist-mbid-setlists-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/city/{geoId} API from setlist.fm — 1 operation(s) for /1.0/city/{geoid}.
  name: setlist.fm /1.0/city/{geoId} API
  slug: setlist-fm-1-0-city-geoid-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/search/artists API from setlist.fm — 1 operation(s) for /1.0/search/artists.
  name: setlist.fm /1.0/search/artists API
  slug: setlist-fm-1-0-search-artists-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/search/cities API from setlist.fm — 1 operation(s) for /1.0/search/cities.
  name: setlist.fm /1.0/search/cities API
  slug: setlist-fm-1-0-search-cities-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/search/countries API from setlist.fm — 1 operation(s) for /1.0/search/countries.
  name: setlist.fm /1.0/search/countries API
  slug: setlist-fm-1-0-search-countries-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/search/setlists API from setlist.fm — 1 operation(s) for /1.0/search/setlists.
  name: setlist.fm /1.0/search/setlists API
  slug: setlist-fm-1-0-search-setlists-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/search/venues API from setlist.fm — 1 operation(s) for /1.0/search/venues.
  name: setlist.fm /1.0/search/venues API
  slug: setlist-fm-1-0-search-venues-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/setlist/{setlistId} API from setlist.fm — 1 operation(s) for /1.0/setlist/{setlistid}.
  name: setlist.fm /1.0/setlist/{setlistId} API
  slug: setlist-fm-1-0-setlist-setlistid-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/setlist/version/{versionId} API from setlist.fm — 1 operation(s) for /1.0/setlist/version/{versionid}.
  name: setlist.fm /1.0/setlist/version/{versionId} API
  slug: setlist-fm-1-0-setlist-version-versionid-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/user/{userId} API from setlist.fm — 1 operation(s) for /1.0/user/{userid}.
  name: setlist.fm /1.0/user/{userId} API
  slug: setlist-fm-1-0-user-userid-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/user/{userId}/attended API from setlist.fm — 1 operation(s) for /1.0/user/{userid}/attended.
  name: setlist.fm /1.0/user/{userId}/attended API
  slug: setlist-fm-1-0-user-userid-attended-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/user/{userId}/edited API from setlist.fm — 1 operation(s) for /1.0/user/{userid}/edited.
  name: setlist.fm /1.0/user/{userId}/edited API
  slug: setlist-fm-1-0-user-userid-edited-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/venue/{venueId} API from setlist.fm — 1 operation(s) for /1.0/venue/{venueid}.
  name: setlist.fm /1.0/venue/{venueId} API
  slug: setlist-fm-1-0-venue-venueid-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The /1.0/venue/{venueId}/setlists API from setlist.fm — 1 operation(s) for /1.0/venue/{venueid}/setlists.
  name: setlist.fm /1.0/venue/{venueId}/setlists API
  slug: setlist-fm-1-0-venue-venueid-setlists-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: Artists keyed by MusicBrainz MBID and their setlists.
  name: setlist.fm Artists API
  slug: setlist-fm-artists-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: Cities resolved by GeoNames geoId.
  name: setlist.fm Cities API
  slug: setlist-fm-cities-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: The reference list of countries.
  name: setlist.fm Countries API
  slug: setlist-fm-countries-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: Full-text search across artists, venues, cities, and setlists.
  name: setlist.fm Search API
  slug: setlist-fm-search-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: Individual setlists and their historical versions.
  name: setlist.fm Setlists API
  slug: setlist-fm-setlists-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: Community members and their attended/edited setlists.
  name: setlist.fm User API
  slug: setlist-fm-user-api
- baseURL: https://api.setlist.fm/rest
  baseurl_source: declared
  description: Concert venues and the setlists performed at them.
  name: setlist.fm Venues API
  slug: setlist-fm-venues-api
artifact_total: 68
collections:
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/artist/{mbid} API
  slug: open-setlist-fm-1-0-artist-mbid-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/artist/{mbid}/setlists API
  slug: open-setlist-fm-1-0-artist-mbid-setlists-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/city/{geoId} API
  slug: open-setlist-fm-1-0-city-geoid-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/search/artists API
  slug: open-setlist-fm-1-0-search-artists-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/search/cities API
  slug: open-setlist-fm-1-0-search-cities-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/search/countries API
  slug: open-setlist-fm-1-0-search-countries-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/search/setlists API
  slug: open-setlist-fm-1-0-search-setlists-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/search/venues API
  slug: open-setlist-fm-1-0-search-venues-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/setlist/{setlistId} API
  slug: open-setlist-fm-1-0-setlist-setlistid-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/setlist/version/{versionId} API
  slug: open-setlist-fm-1-0-setlist-version-versionid-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/user/{userId} API
  slug: open-setlist-fm-1-0-user-userid-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/user/{userId}/attended API
  slug: open-setlist-fm-1-0-user-userid-attended-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/user/{userId}/edited API
  slug: open-setlist-fm-1-0-user-userid-edited-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/venue/{venueId} API
  slug: open-setlist-fm-1-0-venue-venueid-api
- collection_type: open
  name: setlist.fm /1.0/artist/{mbid} /1.0/artist/{mbid} /1.0/venue/{venueId}/setlists API
  slug: open-setlist-fm-1-0-venue-venueid-setlists-api
- collection_type: open
  name: setlist.fm REST Artists API
  slug: open-setlist-fm-artists-api
- collection_type: open
  name: setlist.fm REST Artists Cities API
  slug: open-setlist-fm-cities-api
- collection_type: open
  name: setlist.fm REST Artists Countries API
  slug: open-setlist-fm-countries-api
- collection_type: open
  name: setlist.fm REST Artists Search API
  slug: open-setlist-fm-search-api
- collection_type: open
  name: setlist.fm REST Artists Setlists API
  slug: open-setlist-fm-setlists-api
- collection_type: open
  name: setlist.fm REST Artists User API
  slug: open-setlist-fm-user-api
- collection_type: open
  name: setlist.fm REST Artists Venues API
  slug: open-setlist-fm-venues-api
- collection_type: open
  name: setlist.fm REST API
  slug: open-setlistfm
common:
- group: company
  title: ''
  type: Blog
  url: https://www.setlist.fm/news
- group: agent
  href: https://artifacts.apis.io/setlist-fm/agentic-access/setlist-fm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/setlist-fm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/setlist-fm/security/setlist-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/setlist-fm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.setlist.fm
- group: docs
  title: ''
  type: Documentation
  url: https://api.setlist.fm/docs/1.0/resources.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/topics/setlist-fm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/setlist-fm
- group: company
  title: ''
  type: Blog
  url: https://blog.setlist.fm
- group: commercial
  title: ''
  type: Pricing
  url: https://www.setlist.fm/faq
- group: other
  title: ''
  type: X
  url: https://x.com/setlistfm
- group: commercial
  href: https://artifacts.apis.io/setlist-fm/plans/setlist-fm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/setlist-fm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/setlist-fm/rate-limits/setlist-fm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/setlist-fm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/setlist-fm/finops/setlist-fm-finops.yml
  title: ''
  type: FinOps
  url: finops/setlist-fm-finops.yml
- group: auth
  href: https://artifacts.apis.io/setlist-fm/authentication/setlist-fm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/setlist-fm-authentication.yml
created: '2026-06-13'
description: setlist.fm is a concert setlist database providing a REST API for accessing setlists, searching by artist or venue, tracking tour dates, and accessing live music performance data. The API supports JSON and XML responses, uses MusicBrainz IDs for artist identification, and provides endpoints for artists, venues, cities, countries, and user attendance data.
finops:
- has_sources: false
  method: generated
  name: setlist.fm Finops
  primary_unit: ''
  service_category: ''
  slug: setlist-fm-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/setlist-fm.png
json_schemas:
- name: artist
  property_count: 6
  slug: setlist-fm-Artist
- name: artists
  property_count: 4
  slug: setlist-fm-Artists
- name: cities
  property_count: 4
  slug: setlist-fm-Cities
- name: city
  property_count: 6
  slug: setlist-fm-City
- name: coords
  property_count: 2
  slug: setlist-fm-Coords
- name: countries
  property_count: 4
  slug: setlist-fm-Countries
- name: country
  property_count: 2
  slug: setlist-fm-Country
- name: error
  property_count: 4
  slug: setlist-fm-Error
- name: set
  property_count: 3
  slug: setlist-fm-Set
- name: setlist
  property_count: 11
  slug: setlist-fm-Setlist
- name: setlists
  property_count: 4
  slug: setlist-fm-Setlists
- name: song
  property_count: 5
  slug: setlist-fm-Song
- name: tour
  property_count: 1
  slug: setlist-fm-Tour
- name: user
  property_count: 9
  slug: setlist-fm-User
- name: venue
  property_count: 4
  slug: setlist-fm-Venue
- name: venues
  property_count: 4
  slug: setlist-fm-Venues
layout: provider
modified: '2026-10-06'
name: setlist.fm
nav: Providers
network: true
overview: 'setlist.fm publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including /1.0/artist/{mbid} API, /1.0/artist/{mbid}/setlists API, /1.0/city/{geoId} API, and 19 more. Tagged areas include Music, Concerts, Setlists, Live Music, and Venues.


  The setlist.fm catalog on APIs.io includes 1 Spectral governance ruleset.


  setlist.fm''s developer surface includes engineering blog, documentation, pricing, authentication, and 10 more developer resources.'
plans:
- name: setlist.fm Plans Pricing
  plan_count: 2
  slug: setlist-fm-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: setlist.fm Rate Limits
  slug: setlist-fm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: setlist.fm — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: setlist-fm-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 28.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.83
  coverage:
    artifact_dirs: 19
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 50.8
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 31.8
      derived: 0
      marker_coverage: 68.2
      total: 22
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/setlist-fm/setlist-fm-2026-06-20T193734.png
security:
- kind: authentication
  name: setlist.fm Authentication
  slug: setlist-fm-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: setlist.fm Domain Security
  slug: setlist-fm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: setlist-fm
tags:
- Music
- Concerts
- Setlists
- Live Music
- Venues
- Artists
- tour dates
- Event
website: https://www.setlist.fm
---
