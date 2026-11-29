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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenTripMap Agentic Access
  operation_count: 5
  slug: opentripmap-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.opentripmap.com/0.1
  baseurl_source: declared
  description: The Geographic coordinates of populated place API from OpenTripMap — 1 operation(s) for geographic coordinates of populated place.
  name: OpenTripMap Geographic coordinates of populated place API
  slug: opentripmap-geographic-coordinates-of-populated-place-api
- baseURL: https://api.opentripmap.com/0.1
  baseurl_source: declared
  description: The Object properties API from OpenTripMap — 1 operation(s) for object properties.
  name: OpenTripMap Object properties API
  slug: opentripmap-object-properties-api
- baseURL: https://api.opentripmap.com/0.1
  baseurl_source: declared
  description: The Objects list API from OpenTripMap — 3 operation(s) for objects list.
  name: OpenTripMap Objects list API
  slug: opentripmap-objects-list-api
artifact_total: 24
collections:
- collection_type: open
  name: OpenTripMap Geographic coordinates of populated place API
  slug: open-opentripmap-geographic-coordinates-of-populated-place-api
- collection_type: open
  name: OpenTripMap Geographic coordinates of populated place Object properties API
  slug: open-opentripmap-object-properties-api
- collection_type: open
  name: OpenTripMap Geographic coordinates of populated place Objects list API
  slug: open-opentripmap-objects-list-api
common:
- group: agent
  href: https://artifacts.apis.io/opentripmap/agentic-access/opentripmap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opentripmap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opentripmap/security/opentripmap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opentripmap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opentripmap/authentication/opentripmap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opentripmap-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://opentripmap.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.opentripmap.org/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/opentripmap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/opentripmap
- group: company
  title: ''
  type: Blog
  url: https://opentripmap.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://dev.opentripmap.org/price
- group: operate
  title: ''
  type: StatusPage
  url: https://dev.opentripmap.org/
- group: other
  title: ''
  type: X
  url: https://twitter.com/hashtag/opentripmap
- group: commercial
  href: https://artifacts.apis.io/opentripmap/plans/opentripmap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opentripmap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/opentripmap/rate-limits/opentripmap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/opentripmap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/opentripmap/finops/opentripmap-finops.yml
  title: ''
  type: FinOps
  url: finops/opentripmap-finops.yml
created: '2026-06-13'
description: OpenTripMap provides a travel points of interest REST API with access to over 10 million POIs worldwide including attractions, restaurants, hotels, museums, and natural features. The API integrates data from OpenStreetMap, Wikidata, Wikipedia, and government cultural and environmental registries to deliver rich POI details with descriptions, coordinates, categorization, and Wikipedia links across more than 150 attraction types. Developers can query by bounding box, radius, name, category, and rating, with responses available in JSON and GeoJSON formats. Licensed under the Open Data Commons Open Database License (ODbL), which permits caching, indexing, and redistribution of data.
examples:
- key_count: 7
  name: Geoname Response
  slug: geoname-response
- key_count: 15
  name: Place Detail Response
  slug: place-detail-response
- key_count: 2
  name: Radius Geojson Response
  slug: radius-geojson-response
finops:
- has_sources: false
  method: generated
  name: OpenTripMap Finops
  primary_unit: ''
  service_category: ''
  slug: opentripmap-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opentripmap.png
json_schemas:
- name: Feature
  property_count: 4
  slug: feature
- name: FeatureCollection
  property_count: 2
  slug: featurecollection
- name: Geometry
  property_count: 2
  slug: geometry
- name: Geoname
  property_count: 7
  slug: geoname
- name: Places
  property_count: 17
  slug: places
- name: SimpleFeature
  property_count: 7
  slug: simplefeature
- name: SimpleSuggestFeature
  property_count: 8
  slug: simplesuggestfeature
jsonld:
- class_count: 22
  name: Opentripmap Context
  property_count: 5
  slug: opentripmap-context
layout: provider
modified: '2026-06-13'
name: OpenTripMap
nav: Providers
network: true
overview: 'OpenTripMap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Geographic coordinates of populated place API, Object properties API, and Objects list API. Tagged areas include Travel, Points of Interest, POI, Tourism, and Maps.


  The OpenTripMap catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenTripMap''s developer surface includes authentication, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: OpenTripMap Plans Pricing
  plan_count: 4
  slug: opentripmap-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: OpenTripMap Rate Limits
  slug: opentripmap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenTripMap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: opentripmap-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    base: 34.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 65.2
    developer_ergonomics: 23.8
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/opentripmap/opentripmap-2026-06-20T191049.png
security:
- kind: authentication
  name: OpenTripMap Authentication
  slug: opentripmap-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenTripMap Domain Security
  slug: opentripmap-domain-security
  summary_line: TLSv1.2
slug: opentripmap
tags:
- Travel
- Points of Interest
- POI
- Tourism
- Maps
- Geospatial
- OpenStreetMap
- Wikipedia
- Attractions
- Restaurant
- Hotels
- Museums
- REST API
website: https://opentripmap.com/en/
---
