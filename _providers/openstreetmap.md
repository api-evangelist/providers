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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: OpenStreetMap Agentic Access
  operation_count: 22
  slug: openstreetmap-agentic-access
  summary_line: 22 operations · 8 acting
api_count: 2
apis:
- description: The Overpass API is a read-only database engine for complex geospatial queries against the OSM dataset. Accepts Overpass QL or XML queries and returns results in XML, JSON, GeoJSON, or CSV. Safe usage
  name: OpenStreetMap Overpass API
  slug: overpass-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  conformant_ops: 0
  description: API version and limits
  name: OpenStreetMap Capabilities API
  phrasing_intents:
  - id: getCapabilities
    intent: Get API capabilities and limits
    question: What rate limits and maximum area does the OpenStreetMap API enforce?
  phrasing_ops: 1
  slug: openstreetmap-capabilities-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  description: Changeset management for grouped edits
  name: OpenStreetMap Changesets API
  phrasing_intents:
  - id: createChangeset
    intent: Start a new changeset
    question: How do I start a new changeset to group my edits?
  - id: getChangeset
    intent: Get a changeset's details
    question: What tags, timestamps and bounding box does a changeset have?
  - id: updateChangeset
    intent: Change a changeset's tags
    question: Can I change the tags on a changeset I own?
  - id: closeChangeset
    intent: Close a changeset
    question: How do I close a changeset so no more edits can be added?
  - id: uploadChangeset
    intent: Upload edits to a changeset
    question: How do I upload a batch of edits to a changeset?
  phrasing_ops: 5
  slug: openstreetmap-changesets-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  description: Bulk map data retrieval by bounding box
  name: OpenStreetMap Map Data API
  phrasing_intents:
  - id: getMapData
    intent: Get map data for a bounding box
    question: How do I download the map data for an area?
  phrasing_ops: 1
  slug: openstreetmap-map-data-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  description: OSM node (point) operations
  name: OpenStreetMap Nodes API
  phrasing_intents:
  - id: getNode
    intent: Get a node
    question: How do I fetch the current coordinates of a node?
  - id: updateNode
    intent: Update a node's coordinates
    question: How do I move a node to a new latitude and longitude?
  - id: deleteNode
    intent: Delete a node
    question: How do I remove a node from the map?
  - id: createNode
    intent: Create a new node
    question: How do I add a new point to the map?
  - id: getNodeVersion
    intent: Get a historical version of a node
    question: How do I see where a node was at an earlier version?
  phrasing_ops: 5
  slug: openstreetmap-nodes-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  description: Community map notes
  name: OpenStreetMap Notes API
  phrasing_intents:
  - id: searchNotes
    intent: Search map notes
    question: How do I find OpenStreetMap notes in a bounding box?
  - id: createNote
    intent: Post a map note
    question: How do I report a missing building on a map?
  - id: getNote
    intent: Get a map note
    question: What does a specific note say?
  phrasing_ops: 3
  slug: openstreetmap-notes-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  description: OSM relation operations
  name: OpenStreetMap Relations API
  phrasing_intents:
  - id: getRelation
    intent: Get an OSM relation and its members
    question: What does a relation contain, its members?
  phrasing_ops: 1
  slug: openstreetmap-relations-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  description: User account information
  name: OpenStreetMap Users API
  phrasing_intents:
  - id: getUserDetails
    intent: Get the authenticated user's details
    question: What are my own user details on OpenStreetMap?
  phrasing_ops: 1
  slug: openstreetmap-users-api
- baseURL: https://api.openstreetmap.org/api/0.6
  baseurl_source: declared
  description: OSM way (line/polygon) operations
  name: OpenStreetMap Ways API
  phrasing_intents:
  - id: getWay
    intent: Get a way and its nodes
    question: What nodes make up a way?
  phrasing_ops: 1
  slug: openstreetmap-ways-api
- baseURL: https://overpass-api.de/api
  baseurl_source: declared
  description: Forward geocoding, reverse geocoding, and OSM object lookup
  name: OpenStreetMap Geocoding API
  phrasing_intents:
  - id: geocodeSearch
    intent: Find coordinates for an address or place
    question: How do I get latitude and longitude for a city or street name?
  - id: geocodeReverse
    intent: Get an address from coordinates
    question: How do I turn latitude and longitude into a street address?
  - id: lookupOSMObjects
    intent: Look up address details for OSM objects
    question: How do I get the address details for a specific OpenStreetMap node, way or relation?
  phrasing_ops: 3
  slug: openstreetmap-geocoding-api
- baseURL: https://overpass-api.de/api
  baseurl_source: declared
  description: Server status and version information
  name: OpenStreetMap Status API
  phrasing_intents:
  - id: getStatus
    intent: Check Nominatim server status
    question: Is the Nominatim geocoding service up and running?
  phrasing_ops: 1
  slug: openstreetmap-status-api
artifact_total: 72
collections:
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities API
  slug: postman-openstreetmap-capabilities-api
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities Changesets API
  slug: postman-openstreetmap-changesets-api
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities Map Data API
  slug: postman-openstreetmap-map-data-api
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities Nodes API
  slug: postman-openstreetmap-nodes-api
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities Notes API
  slug: postman-openstreetmap-notes-api
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities Relations API
  slug: postman-openstreetmap-relations-api
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities Users API
  slug: postman-openstreetmap-users-api
- collection_type: postman
  name: OpenStreetMap API v0.6 Capabilities Ways API
  slug: postman-openstreetmap-ways-api
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities API
  slug: open-openstreetmap-capabilities-api
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities Changesets API
  slug: open-openstreetmap-changesets-api
- collection_type: open
  name: OpenStreetMap Nominatim Geocoding API
  slug: open-openstreetmap-geocoding-api
- collection_type: open
  name: OpenStreetMap API v0.6
  slug: open-openstreetmap-main
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities Map Data API
  slug: open-openstreetmap-map-data-api
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities Nodes API
  slug: open-openstreetmap-nodes-api
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities Notes API
  slug: open-openstreetmap-notes-api
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities Relations API
  slug: open-openstreetmap-relations-api
- collection_type: open
  name: OpenStreetMap Nominatim Geocoding Status API
  slug: open-openstreetmap-status-api
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities Users API
  slug: open-openstreetmap-users-api
- collection_type: open
  name: OpenStreetMap API v0.6 Capabilities Ways API
  slug: open-openstreetmap-ways-api
common:
- group: operate
  href: https://artifacts.apis.io/openstreetmap/rate-limits/openstreetmap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openstreetmap-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/openstreetmap/rules/openstreetmap-rules.yml
  title: ''
  type: Spectral
  url: rules/openstreetmap-rules.yml
- group: design
  href: https://artifacts.apis.io/openstreetmap/rules/openstreetmap-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openstreetmap-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/openstreetmap/json-ld/openstreetmap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openstreetmap-context.jsonld
- group: design
  href: https://artifacts.apis.io/openstreetmap/vocabulary/openstreetmap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openstreetmap-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openstreetmap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openstreetmap/data-model/openstreetmap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openstreetmap-data-model.yml
- group: operate
  href: https://artifacts.apis.io/openstreetmap/changelog/openstreetmap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openstreetmap-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/openstreetmap/operations/blob/master/SECURITY.md
- group: design
  href: https://artifacts.apis.io/openstreetmap/errors/openstreetmap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openstreetmap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openstreetmap/conformance/openstreetmap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openstreetmap-conformance.yml
- group: other
  href: https://artifacts.apis.io/openstreetmap/overlays/openstreetmap-capabilities-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openstreetmap-capabilities-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/openstreetmap/well-known/openstreetmap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openstreetmap-security.txt
- group: auth
  href: https://artifacts.apis.io/openstreetmap/well-known/openstreetmap-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openstreetmap-api-security.txt
- group: agent
  href: https://artifacts.apis.io/openstreetmap/well-known/openstreetmap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openstreetmap-well-known.yml
- group: other
  href: https://artifacts.apis.io/openstreetmap/hosts/openstreetmap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openstreetmap-hosts.yml
- group: build
  href: https://artifacts.apis.io/openstreetmap/integrations/openstreetmap-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openstreetmap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openstreetmap/vendors/openstreetmap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openstreetmap-vendors.yml
- group: other
  href: https://artifacts.apis.io/openstreetmap/capabilities/openstreetmap-capability-edges.yml
  title: OpenStreetMap Business Capability Map
  type: CapabilityMap
  url: capabilities/openstreetmap-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openstreetmap/plans/openstreetmap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openstreetmap-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/openstreetmap/finops/openstreetmap-finops.yml
  title: ''
  type: FinOps
  url: finops/openstreetmap-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/openstreetmap/overview
- group: agent
  href: https://artifacts.apis.io/openstreetmap/agentic-access/openstreetmap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openstreetmap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openstreetmap/security/openstreetmap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openstreetmap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openstreetmap/security/openstreetmap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openstreetmap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openstreetmap/authentication/openstreetmap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openstreetmap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openstreetmap/scopes/openstreetmap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/openstreetmap-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openstreetmap-foundation
- group: company
  title: OpenStreetMap
  type: Website
  url: https://www.openstreetmap.org/
- group: start
  title: OSM Map
  type: Portal
  url: https://www.openstreetmap.org/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://wiki.openstreetmap.org/wiki/API
- group: docs
  title: API v0.6 Reference
  type: Reference
  url: https://wiki.openstreetmap.org/wiki/API_v0.6
- group: operate
  title: API Usage Policy and Rate Limits
  type: RateLimits
  url: https://operations.osmfoundation.org/policies/api/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://osmfoundation.org/wiki/Terms_of_Use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://osmfoundation.org/wiki/Privacy_Policy
- group: company
  title: OSM Blog
  type: Blog
  url: https://blog.openstreetmap.org/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/openstreetmap
- group: commercial
  title: Copyright and License
  type: License
  url: https://www.openstreetmap.org/copyright
- group: commercial
  title: ODbL 1.0 (Map Data)
  type: License
  url: https://opendatacommons.org/licenses/odbl/
- group: docs
  title: OSM Wiki
  type: Documentation
  url: https://wiki.openstreetmap.org/wiki/Main_Page
- group: operate
  title: OSM Community Forum
  type: Forums
  url: https://community.openstreetmap.org/
- group: operate
  title: Help
  type: Support
  url: https://help.openstreetmap.org/
- group: auth
  title: OAuth 2.0 Authentication
  type: Authentication
  url: https://www.openstreetmap.org/copyright
- group: docs
  title: OSM Main API OpenAPI
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/openstreetmap/refs/heads/main/openapi/openstreetmap-main-openapi.yml
- group: docs
  title: Nominatim OpenAPI
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/openstreetmap/refs/heads/main/openapi/openstreetmap-nominatim-openapi.yml
- group: docs
  title: OSM Node JSON Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/openstreetmap/refs/heads/main/json-schema/openstreetmap-node-schema.json
- group: design
  title: OSM JSON-LD Context
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/openstreetmap/refs/heads/main/json-ld/openstreetmap-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/openstreetmap/terms/openstreetmap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openstreetmap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openstreetmap/privacy/openstreetmap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openstreetmap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openstreetmap/eligibility/openstreetmap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openstreetmap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/openstreetmap/data-license/openstreetmap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openstreetmap-data-license.yml
created: '2026-03-18'
description: 'OpenStreetMap (OSM) is a collaborative project to create a free, editable map of the world. The OSM ecosystem exposes a family of public REST APIs: the main editing API (v0.6) for CRUD operations on map data, the Overpass API for complex read-only geospatial queries, and the Nominatim API for forward and reverse geocoding. Map data is licensed under the Open Database License (ODbL) 1.0 and tile imagery under CC BY-SA 2.0.'
features:
- Free open OSM data under ODbL license
- Public API (osm.org) free for personal/educational use
- AUP requires self-hosting or 3rd-party for production / heavy use
- 'Tile server: 2 req/sec/IP cap'
- 'Nominatim: 1 req/sec/IP cap'
- 'Overpass API: 2 concurrent/IP cap'
- 'Self-hosting: osm2pgsql + Nominatim + tile renderer (Tilemaker, Mapnik)'
- 'Third-party providers: Mapbox, MapTiler, Geoapify, Stadia Maps, TomTom'
- Editing API for contributing data (free for verified users)
- Planet downloads (XML or PBF)
- Diff replication (minutely/hourly/daily)
- Vector tiles via OpenMapTiles, Shortbread, Versatiles
- Funded by OpenStreetMap Foundation (OSMF) donations + corporate sponsors
- Data updated continuously by ~10K daily contributors
- 'Foundation policy: https://operations.osmfoundation.org/policies/'
- 'Wiki: wiki.openstreetmap.org'
finops:
- has_sources: true
  method: generated
  name: OpenStreetMap Finops
  primary_unit: ''
  service_category: Open Geospatial Data
  slug: openstreetmap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openstreetmap.png
json_schemas:
- name: Capabilities
  property_count: 6
  slug: openstreetmap-capabilities
- name: Changeset
  property_count: 13
  slug: openstreetmap-changeset
- name: OpenStreetMap Node
  property_count: 11
  slug: openstreetmap-node
- name: Note
  property_count: 3
  slug: openstreetmap-note
- name: NoteCollection
  property_count: 2
  slug: openstreetmap-notecollection
- name: OSMData
  property_count: 9
  slug: openstreetmap-osmdata
- name: Relation
  property_count: 7
  slug: openstreetmap-relation
- name: ReverseResult
  property_count: 16
  slug: openstreetmap-reverse-result
- name: SearchResults
  property_count: 0
  slug: openstreetmap-search-results
- name: Status
  property_count: 5
  slug: openstreetmap-status
- name: User
  property_count: 8
  slug: openstreetmap-user
- name: Way
  property_count: 10
  slug: openstreetmap-way
json_structures:
- name: OpenStreetMap Structure
  property_count: 0
  slug: openstreetmap-structure
jsonld:
- class_count: 21
  name: Openstreetmap Context
  property_count: 13
  slug: openstreetmap-context
layout: provider
modified: '2026-05-19'
name: OpenStreetMap
nav: Providers
network: true
overview: 'OpenStreetMap publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Capabilities API, Changesets API, Map Data API, and 8 more. Tagged areas include Geospatial, Mapping, Open Data, Geocoding, and Editing.


  The OpenStreetMap catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenStreetMap''s developer surface includes changelog, authentication, developer portal, documentation, engineering blog, support, and 45 more developer resources.'
plans:
- name: OpenStreetMap Plans Pricing
  plan_count: 3
  slug: openstreetmap-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: OpenStreetMap Rate Limits
  slug: openstreetmap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenStreetMap — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: openstreetmap-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: OpenStreetMap API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 6
  slug: openstreetmap-rules
scopes:
- name: OpenStreetMap Scopes
  scope_count: 7
  slug: openstreetmap-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.11
      facet: regulatory
      mean: 13.3
      score: 40.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.83
  coverage:
    artifact_dirs: 42
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 70.5
    developer_ergonomics: 47.1
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 40.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openstreetmap/openstreetmap-2026-06-20T191043.png
security:
- kind: authentication
  name: OpenStreetMap Authentication
  slug: openstreetmap-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: OpenStreetMap Domain Security
  slug: openstreetmap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenStreetMap Vulnerability Disclosure
  slug: openstreetmap-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: openstreetmap-create-upload-close-changeset
  slug: openstreetmap-create-upload-close-changeset
  url: https://artifacts.apis.io/openstreetmap/skills/openstreetmap-create-upload-close-changeset.md
- name: openstreetmap-notes-create-and-retrieve
  slug: openstreetmap-notes-create-and-retrieve
  url: https://artifacts.apis.io/openstreetmap/skills/openstreetmap-notes-create-and-retrieve.md
slug: openstreetmap
tags:
- Geospatial
- Mapping
- Open Data
- Geocoding
- Editing
- OpenStreetMap
website: https://www.openstreetmap.org/
---
