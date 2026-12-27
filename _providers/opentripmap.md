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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenTripMap Agentic Access
  operation_count: 5
  slug: opentripmap-agentic-access
  summary_line: 5 operations
api_count: 2
apis:
- baseURL: https://api.opentripmap.com/0.1
  baseurl_source: declared
  description: The Object properties API from OpenTripMap, for object properties.
  name: OpenTripMap Object properties API
  slug: opentripmap-object-properties-api
- baseURL: https://api.opentripmap.com/0.1
  baseurl_source: declared
  description: The Objects list API from OpenTripMap, for objects list.
  name: OpenTripMap Objects list API
  slug: opentripmap-objects-list-api
- baseURL: https://api.opentripmap.com/0.1
  baseurl_source: declared
  description: The Geographic coordinates of populated place API from OpenTripMap, for geographic coordinates of populated place.
  name: OpenTripMap Geographic coordinates of populated place API
  slug: opentripmap-geographic-coordinates-of-populated-place-api
artifact_total: 31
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
- group: design
  href: https://artifacts.apis.io/opentripmap/rules/opentripmap-rules.yml
  title: ''
  type: Spectral
  url: rules/opentripmap-rules.yml
- group: design
  href: https://artifacts.apis.io/opentripmap/rules/opentripmap-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/opentripmap-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/opentripmap/json-ld/opentripmap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opentripmap-context.jsonld
- group: design
  href: https://artifacts.apis.io/opentripmap/vocabulary/opentripmap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opentripmap-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/opentripmap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/opentripmap/data-model/opentripmap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opentripmap-data-model.yml
- group: design
  href: https://artifacts.apis.io/opentripmap/errors/opentripmap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opentripmap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opentripmap/conformance/opentripmap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opentripmap-conformance.yml
- group: other
  href: https://artifacts.apis.io/opentripmap/hosts/opentripmap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opentripmap-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.opentripmap.com/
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
- name: FeatureCollection
  property_count: 2
  slug: opentripmap-feature-collection
- name: Geoname
  property_count: 7
  slug: opentripmap-geoname
- name: Places
  property_count: 17
  slug: opentripmap-places
- name: SimpleFeature
  property_count: 7
  slug: opentripmap-simple-feature
- name: SimpleSuggestFeature
  property_count: 8
  slug: opentripmap-simple-suggest-feature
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
overview: 'OpenTripMap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Object properties API, Objects list API, and Geographic coordinates of populated place API. Tagged areas include Travel, Points of Interest, POI, Tourism, and Maps.


  The OpenTripMap catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenTripMap''s developer surface includes authentication, documentation, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: OpenTripMap Plans Pricing
  plan_count: 4
  slug: opentripmap-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 4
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
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: OpenTripMap API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: opentripmap-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 40.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 34.3
    discoverability: 66.1
    operational_transparency: 26.2
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
skill_count: 1
skills:
- name: get-place-by-xid
  slug: opentripmap-get-place-by-xid
  url: https://artifacts.apis.io/opentripmap/skills/opentripmap-get-place-by-xid.md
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
