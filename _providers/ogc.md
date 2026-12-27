---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Open Geospatial Consortium (OGC) Agentic Access
  operation_count: 134
  slug: ogc-agentic-access
  summary_line: 134 operations · 14 acting
api_count: 23
apis:
- baseURL: https://example.org/data
  baseurl_source: spec
  description: description of a catalog offered by this API
  name: Open Geospatial Consortium (OGC) Collection API
  slug: ogc-collection-api
- baseURL: https://example.org/edr
  baseurl_source: spec
  description: Data queries available.
  name: Open Geospatial Consortium (OGC) Collection data queries API
  slug: ogc-collection-data-queries-api
- baseURL: https://example.org/edr
  baseurl_source: spec
  description: Description of the information available from the collections
  name: Open Geospatial Consortium (OGC) Collection metadata API
  slug: ogc-collection-metadata-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The ConformanceDeclaration API from Open Geospatial Consortium (OGC) — 1 operation(s) for conformancedeclaration.
  name: Open Geospatial Consortium (OGC) Conformance Declaration API
  slug: ogc-conformancedeclaration-api
- baseURL: https://maps.ecere.com/ogcapi
  baseurl_source: spec
  description: The Coverage Tiles API from Open Geospatial Consortium (OGC) — 3 operation(s) for coverage tiles.
  name: Open Geospatial Consortium (OGC) Coverage Tiles API
  slug: ogc-coverage-tiles-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  description: The Custom Projection CRS API from Open Geospatial Consortium (OGC) — 1 operation(s) for custom projection crs.
  name: Open Geospatial Consortium (OGC) Custom Projection CRS API
  slug: ogc-custom-projection-crs-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  conformant_ops: 0
  description: The DGGRS Description API from Open Geospatial Consortium (OGC) — 6 operation(s) for dggrs description.
  name: Open Geospatial Consortium (OGC) DGGRS Description API
  slug: ogc-dggrs-description-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  description: The DGGS Data Retrieval API from Open Geospatial Consortium (OGC) — 2 operation(s) for dggs data retrieval.
  name: Open Geospatial Consortium (OGC) DGGS Data Retrieval API
  slug: ogc-dggs-data-retrieval-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  description: The DGGS Zone Query API from Open Geospatial Consortium (OGC) — 2 operation(s) for dggs zone query.
  name: Open Geospatial Consortium (OGC) DGGS Zone Query API
  slug: ogc-dggs-zone-query-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The Dismiss API from Open Geospatial Consortium (OGC) — 1 operation(s) for dismiss.
  name: Open Geospatial Consortium (OGC) Dismiss API
  slug: ogc-dismiss-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The Execute API from Open Geospatial Consortium (OGC) — 1 operation(s) for execute.
  name: Open Geospatial Consortium (OGC) Execute API
  slug: ogc-execute-api
- description: The Functions API from Open Geospatial Consortium (OGC) — 1 operation(s) for functions.
  name: Open Geospatial Consortium (OGC) Functions API
  slug: ogc-functions-api
- baseURL: https://example.org/edr
  baseurl_source: spec
  description: Data queries available on instances of the collection.
  name: Open Geospatial Consortium (OGC) Instance data queries API
  slug: ogc-instance-data-queries-api
- baseURL: https://example.org/edr
  baseurl_source: spec
  description: Description of the information available from the instances of a collection
  name: Open Geospatial Consortium (OGC) Instance metadata API
  slug: ogc-instance-metadata-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The JobList API from Open Geospatial Consortium (OGC) — 1 operation(s) for joblist.
  name: Open Geospatial Consortium (OGC) Job List API
  slug: ogc-joblist-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  description: The Maps API from Open Geospatial Consortium (OGC) — 4 operation(s) for maps.
  name: Open Geospatial Consortium (OGC) Maps API
  slug: ogc-maps-api
- description: Collections of moving features to be logically managed by a user.
  name: Open Geospatial Consortium (OGC) Moving Feature Collection API
  slug: ogc-movingfeaturecollection-api
- description: Moving feature data, including the temporal geometry, temporal properties, etc.
  name: Open Geospatial Consortium (OGC) Moving Features API
  slug: ogc-movingfeatures-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The ProcessDescription API from Open Geospatial Consortium (OGC) — 1 operation(s) for processdescription.
  name: Open Geospatial Consortium (OGC) Process Description API
  slug: ogc-processdescription-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The ProcessList API from Open Geospatial Consortium (OGC) — 1 operation(s) for processlist.
  name: Open Geospatial Consortium (OGC) Process List API
  slug: ogc-processlist-api
- baseURL: https://example.org/data
  baseurl_source: spec
  description: access to a single record
  name: Open Geospatial Consortium (OGC) Record API
  slug: ogc-record-api
- baseURL: https://example.org/data
  baseurl_source: spec
  description: access to records
  name: Open Geospatial Consortium (OGC) Records API
  slug: ogc-records-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The Result API from Open Geospatial Consortium (OGC) — 1 operation(s) for result.
  name: Open Geospatial Consortium (OGC) Result API
  slug: ogc-result-api
- baseURL: https://example.org/data
  baseurl_source: spec
  description: list of record properties by which responses can be sorted
  name: Open Geospatial Consortium (OGC) Sortables API
  slug: ogc-sortables-api
- baseURL: http://example.org/ogcapi
  baseurl_source: spec
  description: The Status API from Open Geospatial Consortium (OGC) — 1 operation(s) for status.
  name: Open Geospatial Consortium (OGC) Status API
  slug: ogc-status-api
- description: The spatial change over time (temporal geometry), representing the movement of the rigid or nonrigid body of a feature.
  name: Open Geospatial Consortium (OGC) Temporal Geometry API
  slug: ogc-temporalgeometry-api
- description: Queryable resources for the temporal primitive geometry.
  name: Open Geospatial Consortium (OGC) Temporal Geometry Query API
  slug: ogc-temporalgeometryquery-api
- description: The thematic change over time (temporal property), representing the variation of the value of any descriptive characteristic of a feature.
  name: Open Geospatial Consortium (OGC) Temporal Property API
  slug: ogc-temporalproperty-api
- baseURL: https://maps.ecere.com/ogcapi
  baseurl_source: spec
  conformant_ops: 0
  description: The Vector Tiles API from Open Geospatial Consortium (OGC) — 12 operation(s) for vector tiles.
  name: Open Geospatial Consortium (OGC) Vector Tiles API
  slug: ogc-vector-tiles-api
- baseURL: https://maps.ecere.com/ogcapi
  baseurl_source: spec
  description: The Coverage Collections API from Open Geospatial Consortium (OGC) — 1 operation(s) for coverage collections.
  name: Open Geospatial Consortium (OGC) Coverage Collections API
  slug: ogc-coverage-collections-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  conformant_ops: 0
  description: The Dggs API from Open Geospatial Consortium (OGC) — 1 operation(s) for dggs.
  name: Open Geospatial Consortium (OGC) Dggs API
  slug: ogc-dggs-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  conformant_ops: 0
  description: The OGC API Discrete Global Grid Systems API from Open Geospatial Consortium (OGC) — 1 operation(s) for ogc api discrete global grid systems.
  name: Open Geospatial Consortium (OGC) OGC API Discrete Global Grid Systems API
  slug: ogc-ogc-api-discrete-global-grid-systems-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: spec
  conformant_ops: 0
  description: The OGC API Maps API from Open Geospatial Consortium (OGC) — 1 operation(s) for ogc api maps.
  name: Open Geospatial Consortium (OGC) OGC API Maps API
  slug: ogc-ogc-api-maps-api
- baseURL: https://maps.ecere.com/ogcapi
  baseurl_source: spec
  conformant_ops: 0
  description: The OGC API Tiles API from Open Geospatial Consortium (OGC) — 1 operation(s) for ogc api tiles.
  name: Open Geospatial Consortium (OGC) OGC API Tiles API
  slug: ogc-ogc-api-tiles-api
- baseURL: https://maps.ecere.com/ogcapi
  baseurl_source: spec
  conformant_ops: 0
  description: The VectorTiles Collections API from Open Geospatial Consortium (OGC) — 1 operation(s) for vectortiles collections.
  name: Open Geospatial Consortium (OGC) VectorTiles Collections API
  slug: ogc-vectortiles-collections-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  conformant_ops: 0
  description: The All Collections API from Open Geospatial Consortium (OGC), for all collections.
  name: Open Geospatial Consortium (OGC) All Collections API
  slug: ogc-all-collections-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  description: Essential characteristics of the information available from the API.
  name: Open Geospatial Consortium (OGC) Capabilities API
  slug: ogc-capabilities-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  description: The Collections API from Open Geospatial Consortium (OGC), for collections.
  name: Open Geospatial Consortium (OGC) Collections API
  slug: ogc-collections-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  conformant_ops: 0
  description: The Conformance API from Open Geospatial Consortium (OGC), for conformance.
  name: Open Geospatial Consortium (OGC) Conformance API
  slug: ogc-conformance-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  description: The Data Collections API from Open Geospatial Consortium (OGC), for data collections.
  name: Open Geospatial Consortium (OGC) Data Collections API
  slug: ogc-data-collections-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  conformant_ops: 0
  description: The Landing Page API from Open Geospatial Consortium (OGC), for landing page.
  name: Open Geospatial Consortium (OGC) Landing Page API
  slug: ogc-landing-page-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  conformant_ops: 0
  description: The Map Tiles API from Open Geospatial Consortium (OGC), for map tiles.
  name: Open Geospatial Consortium (OGC) Map Tiles API
  slug: ogc-map-tiles-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  conformant_ops: 0
  description: The Styles API from Open Geospatial Consortium (OGC), for styles.
  name: Open Geospatial Consortium (OGC) Styles API
  slug: ogc-styles-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  conformant_ops: 0
  description: The TileMatrixSets API from Open Geospatial Consortium (OGC), for tilematrixsets.
  name: Open Geospatial Consortium (OGC) Tile Matrix Sets API
  slug: ogc-tilematrixsets-api
- baseURL: https://maps.gnosis.earth/ogcapi
  baseurl_source: declared
  conformant_ops: 0
  description: The Tiling Schemes API from Open Geospatial Consortium (OGC), for tiling schemes.
  name: Open Geospatial Consortium (OGC) Tiling Schemes API
  slug: ogc-tiling-schemes-api
artifact_total: 64
asyncapis:
- description: ''
  name: Ogc Webhooks
  slug: ogc-webhooks
common:
- group: other
  href: https://artifacts.apis.io/ogc/vendors/ogc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ogc-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ogc/agentic-access/ogc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ogc-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ogc/rules/ogc-rules.yml
  title: ''
  type: Spectral
  url: rules/ogc-rules.yml
- group: design
  href: https://artifacts.apis.io/ogc/json-ld/ogc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ogc-context.jsonld
- group: design
  href: https://artifacts.apis.io/ogc/vocabulary/ogc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ogc-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ogc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ogc/asyncapi/ogc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ogc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ogc/data-model/ogc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ogc-data-model.yml
- group: design
  href: https://artifacts.apis.io/ogc/conventions/ogc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ogc-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ogc/security/ogc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ogc-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ogc/errors/ogc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ogc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ogc/conformance/ogc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ogc-conformance.yml
- group: other
  href: https://artifacts.apis.io/ogc/overlays/ogc-coverage-collections-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ogc-coverage-collections-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ogc/llms/ogc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ogc-llms.txt
- group: auth
  href: https://artifacts.apis.io/ogc/well-known/ogc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ogc-security.txt
- group: agent
  href: https://artifacts.apis.io/ogc/well-known/ogc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ogc-well-known.yml
- group: other
  href: https://artifacts.apis.io/ogc/hosts/ogc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ogc-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ogc.org/portal/en/home
- group: start
  title: ''
  type: SignUp
  url: https://www.ogc.org/compliance/register-your-product/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.ogc.org/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ogc.org/about-ogc/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ogc.org/news/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ogc.org/
- group: auth
  href: https://artifacts.apis.io/ogc/authentication/ogc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ogc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ogc/security/ogc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ogc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ogc/security/ogc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ogc-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ogc.org/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ogc.org/feed/
- group: company
  title: ''
  type: Website
  url: https://www.ogc.org/
- group: docs
  title: ''
  type: Specification
  url: https://schemas.opengis.net/ogcapi/
- group: other
  title: ''
  type: Standards
  url: https://www.ogc.org/standards/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opengeospatial
- group: other
  title: ''
  type: Governance
  url: https://www.ogc.org/about/governance/
- group: other
  title: ''
  type: Policies
  url: https://www.ogc.org/about/policies/
- group: other
  title: ''
  type: Membership
  url: https://www.ogc.org/membership/
- group: other
  title: ''
  type: Participants
  url: https://www.ogc.org/ogc-member-directory/
- group: auth
  title: ''
  type: Certification
  url: https://www.ogc.org/compliance/
- group: other
  href: https://artifacts.apis.io/ogc/working-groups/ogc-working-groups.yml
  title: ''
  type: WorkingGroups
  url: working-groups/ogc-working-groups.yml
- group: other
  href: https://artifacts.apis.io/ogc/companies/ogc-companies.yml
  title: ''
  type: Companies
  url: companies/ogc-companies.yml
- group: other
  href: https://artifacts.apis.io/ogc/leads/ogc-new-company-leads.yml
  title: ''
  type: Leads
  url: leads/ogc-new-company-leads.yml
- group: other
  href: https://artifacts.apis.io/ogc/taxonomy/ogc-taxonomy.yml
  title: ''
  type: Taxonomy
  url: taxonomy/ogc-taxonomy.yml
- group: other
  href: https://artifacts.apis.io/ogc/repositories/ogc-repositories.yml
  title: ''
  type: Repositories
  url: repositories/ogc-repositories.yml
- group: other
  href: https://artifacts.apis.io/ogc/contributors/ogc-contributors.yml
  title: ''
  type: Contributors
  url: contributors/ogc-contributors.yml
- group: operate
  href: https://artifacts.apis.io/ogc/releases/ogc-releases.yml
  title: ''
  type: Releases
  url: releases/ogc-releases.yml
- group: other
  href: https://artifacts.apis.io/ogc/people/ogc-people.yml
  title: ''
  type: People
  url: people/ogc-people.yml
created: '2026-08-20'
description: 'The Open Geospatial Consortium is the standards body for geospatial interoperability — a member-funded consortium founded in 1994 and headquartered in the United States, with 362 member organizations plus 159 individual members across government, commercial, academic and non-profit sectors. OGC wrote the web-mapping layer the public sector has run on for two decades — WMS, WFS, WCS, WMTS and CSW, the OWS suite — and is now replacing it with the OGC API family: a set of resource-oriented, OpenAPI-described standards sharing a common core, of which eleven are approved (Features, Common, EDR, Tiles, Processes, Maps, Moving Features, Records, Connected Systems, DGGS and SensorThings) and seven more are in draft. Its API posture is genuinely open where it counts and closed where most standards bodies are: every adopted standard is a free download, the schemas and OpenAPI documents are served anonymously from schemas.opengis.net, and drafting happens in public on GitHub across 361
  repositories — while portal.ogc.org, where Technical Committee documents, votes and delegate rosters live, returns HTTP 401 to the public. OGC runs a compliance and certification programme (CITE) and publishes its active member roster as a CSV, which is unusual and makes the coalition measurable. The distinction this repo keeps is that OGC publishes SPECIFICATIONS, not services: the contracts here have templated servers and describe what a conformant implementation must offer, so they must never be read as a callable API.'
json_schemas:
- name: collection-body
  property_count: 4
  slug: ogc-collection-body
- name: functions
  property_count: 1
  slug: ogc-functions
- name: MF-JSON MovingFeatureCollection
  property_count: 7
  slug: ogc-moving-feature-collection
- name: MF-JSON MovingFeature
  property_count: 10
  slug: ogc-moving-feature-mfjson
- name: MF-JSON TemporalPrimitiveGeometry
  property_count: 8
  slug: ogc-temporal-primitive-geometry
- name: temporalPrimitiveValue
  property_count: 3
  slug: ogc-temporal-primitive-value
- name: MF-JSON TemporalProperties
  property_count: 0
  slug: ogc-temporal-properties-mfjson
- name: Information for a specific Discrete Global Grid System zone
  property_count: 13
  slug: ogc-zone-info
jsonld:
- class_count: 75
  name: Ogc Context
  property_count: 129
  slug: ogc-context
layout: provider
modified: '2026-10-06'
name: Open Geospatial Consortium (OGC)
nav: Providers
network: true
overview: 'Open Geospatial Consortium (OGC) publishes 23 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Collection API, Collection data queries API, Collection metadata API, and 42 more. Tagged areas include OGC, OGC API, Geospatial, GIS, and Standards.


  The Open Geospatial Consortium (OGC) catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Open Geospatial Consortium (OGC)''s developer surface includes support, signup flow, documentation, authentication, engineering blog, and 40 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Open Geospatial Consortium (OGC) API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 12
  slug: ogc-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.59
  coverage:
    artifact_dirs: 37
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 46.7
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ogc/ogc-2026-09-02T150837.png
security:
- kind: authentication
  name: Open Geospatial Consortium (OGC) Authentication
  slug: ogc-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Open Geospatial Consortium (OGC) Domain Security
  slug: ogc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Open Geospatial Consortium (OGC) Vulnerability Disclosure
  slug: ogc-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: ogc-instance-data-point-query
  slug: ogc-instance-data-point-query
  url: https://artifacts.apis.io/ogc/skills/ogc-instance-data-point-query.md
- name: ogc-moving-feature-collection-lifecycle
  slug: ogc-moving-feature-collection-lifecycle
  url: https://artifacts.apis.io/ogc/skills/ogc-moving-feature-collection-lifecycle.md
- name: ogc-movingfeatures-workflow
  slug: ogc-movingfeatures-workflow
  url: https://artifacts.apis.io/ogc/skills/ogc-movingfeatures-workflow.md
- name: ogc-temporal-property-management
  slug: ogc-temporal-property-management
  url: https://artifacts.apis.io/ogc/skills/ogc-temporal-property-management.md
slug: ogc
tags:
- OGC
- OGC API
- Geospatial
- GIS
- Standards
- Specification
- Interoperability
- WMS
- WFS
- WMTS
- Sensor Things
- Earth Observation
- Consortium
website: https://www.ogc.org/
---
