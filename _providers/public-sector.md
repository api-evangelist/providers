---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Public Sector Agentic Access
  operation_count: 11
  slug: public-sector-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- description: Free API management gateway operated by the U.S. General Services Administration's Technology Transformation Services. Fronts the API keys, rate limiting, and analytics for over 450 APIs across roughl
  name: api.data.gov
  slug: apidatagov
- description: The U.S. federal open data catalog at catalog.data.gov, powered by the open-source CKAN platform. The CKAN Action API at https://catalog.data.gov/api/3/action/ exposes dataset metadata (package_search
  name: data.gov (CKAN catalog)
  slug: datagov-ckan-catalog
- description: The Regulations.gov v4 REST API exposes federal regulatory dockets, documents (Proposed Rules, Rules, Supporting & Related Material, Other), and public comments. Read endpoints follow api.data.gov rat
  name: Regulations.gov API
  slug: regulationsgov-api
- description: JSON REST API for the daily Federal Register published by the Office of the Federal Register and GPO. Exposes documents (Notice, Proposed Rule, Rule, Presidential Document), agencies, public-inspectio
  name: Federal Register API
  slug: federal-register-api
- description: 'U.S. Government Publishing Office (GPO) GovInfo developer hub. The Collections API at api.govinfo.gov delivers self-describing packages of authoritative federal content — Congressional bills, Federal '
  name: GovInfo API
  slug: govinfo-api
- description: System for Award Management (SAM.gov), the U.S. federal procurement and financial assistance system, exposes 11 production APIs catalogued at open.gsa.gov including Entity Management, Exclusions, Fede
  name: SAM.gov APIs
  slug: samgov-apis
- description: The USAspending API, maintained by the U.S. Department of the Treasury, provides public access to comprehensive U.S. government spending data including federal contracts, grants, loans, direct payment
  name: USAspending.gov API
  slug: usaspendinggov-api
- description: Bureau of the Fiscal Service API at api.fiscaldata.treasury.gov exposing Treasury's authoritative fiscal datasets — Debt to the Penny, Monthly Treasury Statement, Daily Treasury Statement, Exchange Ra
  name: Treasury Fiscal Data API
  slug: treasury-fiscal-data-api
- description: 'The api.congress.gov REST API, maintained by the Library of Congress, exposes structured legislative data — bills, amendments, summaries, members, committees, committee reports, congressional record, '
  name: Congress.gov API
  slug: congressgov-api
- description: Federal Election Commission's openFEC REST API at api.open.fec.gov exposes campaign finance data — candidates, committees (PACs, parties, campaigns), filings, contributions, disbursements, independent
  name: FEC openFEC API
  slug: fec-openfec-api
- description: 'National Weather Service REST + JSON-LD API at api.weather.gov delivering open weather forecasts, alerts, and observations. Endpoints include /points/{lat,lon}, /gridpoints/{office}/{x},{y}/forecast, '
  name: api.weather.gov (NOAA NWS)
  slug: apiweathergov-noaa-nws
- description: Aggregated NASA Open APIs hub at api.nasa.gov. Includes Astronomy Picture of the Day (APOD), Asteroids NeoWs, DONKI (Space Weather), Earth Imagery, EONET (Earth Observatory Natural Event Tracker), EPI
  name: api.nasa.gov
  slug: apinasagov
- description: U.S. Census Bureau Data API at api.census.gov serving approximately 1,784 datasets across major survey programs — Decennial Census, American Community Survey (ACS 1-year and 5-year), Population Estima
  name: Census Data API
  slug: census-data-api
- description: BEA Data API exposing GDP, national income, personal income, corporate profits, international trade and investment, regional accounts, and industry accounts. JSON and XML responses. API key obtained f
  name: Bureau of Economic Analysis (BEA) API
  slug: bureau-of-economic-analysis-bea-api
- description: OpenStates v3 REST API at v3.openstates.org, operated by Plural Policy, providing JSON access to U.S. state legislative information — bills, people (legislators and governors), jurisdictions, committe
  name: OpenStates API (Plural Policy)
  slug: openstates-api-plural-policy
- description: GovTrack.us civic-tech site tracking U.S. Congress — bills, votes, members, committees, congressional districts. Originally one of the first civic-tech APIs; today its bulk data downloads at govtrack.
  name: GovTrack
  slug: govtrack
- description: Open Civic Data is a community-maintained set of specifications and shared identifiers for civic information — Open Civic Data Division Identifiers (OCD-IDs) for political geographies, plus normalized
  name: Open Civic Data
  slug: open-civic-data
- description: Socrata Open Data API (SODA) is the read/write JSON API powering open data portals at federal, state, county, and city governments worldwide. Queries use SoQL (Socrata Query Language), responses are J
  name: Socrata Open Data API (Tyler Data and Insights)
  slug: socrata-open-data-api-tyler-data-and-insights
- description: 'Largest U.S. vendor of mission-critical software to state and local government. Product portfolio spans Courts & Justice (case management, e-filing, jury management, prosecution), Enterprise Resource '
  name: Tyler Technologies
  slug: tyler-technologies
- description: OpenGov sells a cloud ERP, budgeting, financial-reporting, permitting, licensing, and procurement suite to U.S. state and local governments. Originally a Sunlight Foundation spinout, OpenGov has conso
  name: OpenGov
  slug: opengov
- description: Kin Lane's 2026-05-05 roundup at apievangelist.com indexes 211 U.S. federal agencies and their public-facing APIs, RSS feeds, open-data surfaces, and referenced internal systems. Each agency has its o
  name: API Evangelist Federal Agencies Roundup
  slug: api-evangelist-federal-agencies-roundup
- baseURL: https://api.data.gov
  baseurl_source: declared
  description: Discover new and updated documents based on GovInfo lastModified date/time
  name: Public Sector Collections API
  slug: public-sector-collections-api
- baseURL: https://api.data.gov
  baseurl_source: declared
  description: Return content and metadata for individual packages
  name: Public Sector Packages API
  slug: public-sector-packages-api
- baseURL: https://api.data.gov
  baseurl_source: declared
  description: Discover documents on GovInfo based on official publication date
  name: Public Sector Published API
  slug: public-sector-published-api
- baseURL: https://api.data.gov
  baseurl_source: declared
  description: Discover relationships between documents available on GovInfo
  name: Public Sector Related API
  slug: public-sector-related-api
- baseURL: https://api.data.gov
  baseurl_source: declared
  description: Discover documents on GovInfo using search queries and field operators available in the GovInfo UI
  name: Public Sector Search API
  slug: public-sector-search-api
artifact_total: 46
common:
- group: operate
  href: https://artifacts.apis.io/public-sector/changelog/public-sector-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/public-sector-changelog.yml
- group: agent
  href: https://artifacts.apis.io/public-sector/agentic-access/public-sector-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/public-sector-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/public-sector/rules/public-sector-rules.yml
  title: ''
  type: Spectral
  url: rules/public-sector-rules.yml
- group: design
  href: https://artifacts.apis.io/public-sector/rules/public-sector-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/public-sector-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/public-sector/json-ld/public-sector-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/public-sector-context.jsonld
- group: design
  href: https://artifacts.apis.io/public-sector/vocabulary/public-sector-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/public-sector-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/public-sector/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/public-sector/data-model/public-sector-data-model.yml
  title: ''
  type: DataModel
  url: data-model/public-sector-data-model.yml
- group: design
  href: https://artifacts.apis.io/public-sector/conventions/public-sector-conventions.yml
  title: ''
  type: Conventions
  url: conventions/public-sector-conventions.yml
- group: auth
  href: https://artifacts.apis.io/public-sector/authentication/public-sector-authentication.yml
  title: ''
  type: Authentication
  url: authentication/public-sector-authentication.yml
- group: design
  href: https://artifacts.apis.io/public-sector/errors/public-sector-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/public-sector-problem-types.yml
- group: design
  href: https://artifacts.apis.io/public-sector/conformance/public-sector-conformance.yml
  title: ''
  type: Conformance
  url: conformance/public-sector-conformance.yml
- group: other
  href: https://artifacts.apis.io/public-sector/hosts/public-sector-hosts.yml
  title: ''
  type: Hosts
  url: hosts/public-sector-hosts.yml
- group: other
  href: https://artifacts.apis.io/public-sector/vendors/public-sector-vendors.yml
  title: ''
  type: Vendors
  url: vendors/public-sector-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.socrata.com/blog/2014/10/08/webinar-wrap-getting-started-civic-application-development.html
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/18F/api.data.gov/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/GSA/api.data.gov/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/GSA/api.data.gov/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/GSA/api.data.gov/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/public-sector/security/public-sector-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/public-sector-domain-security.yml
created: '2026-05-23'
description: Industry-vertical index for the public-sector / government API landscape across U.S. federal, state, and local levels. Catalogs the federal API gateway api.data.gov (operated by GSA's Technology Transformation Services under the Open Government Data Act of 2018, used by 25 agencies for over 450 APIs), the catalog.data.gov CKAN metadata catalog, headline federal programmatic surfaces (Regulations.gov, Federal Register, GovInfo, SAM.gov, USAspending.gov, Treasury Fiscal Data, Congress.gov, FEC openFEC, api.weather.gov, api.nasa.gov, Census Data API, Bureau of Economic Analysis), state and local infrastructure (Socrata / Tyler Data and Insights, Tyler Technologies courts/ERP/public-safety stack, OpenGov ERP/budgeting/permitting cloud), and the civic-tech layer (OpenStates / Plural Policy, GovTrack, Open Civic Data). Cross-references Kin Lane's 2026-05-05 roundup of 211 U.S. federal agencies and their APIs on apievangelist.com. The catalog focuses on the data-schema shape of a government
  dataset / agency / regulation record so that civic-tech and enterprise consumers can normalize across federal, state, and local publishers.
examples:
- key_count: 17
  name: Public Sector Agency Example
  slug: public-sector-agency-example
- key_count: 21
  name: Public Sector Dataset Example
  slug: public-sector-dataset-example
- key_count: 22
  name: Public Sector Regulation Example
  slug: public-sector-regulation-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/public-sector.png
json_schemas:
- name: PublicSectorAgency
  property_count: 16
  slug: public-sector-agency
- name: CollectionContainer
  property_count: 5
  slug: public-sector-collection-container
- name: CollectionSummary
  property_count: 1
  slug: public-sector-collection-summary
- name: PublicSectorDataset
  property_count: 20
  slug: public-sector-dataset
- name: GranuleContainer
  property_count: 7
  slug: public-sector-granule-container
- name: PublicSectorRegulation
  property_count: 20
  slug: public-sector-regulation
- name: SearchRequest
  property_count: 6
  slug: public-sector-search-request
- name: SearchResponse
  property_count: 3
  slug: public-sector-search-response
json_structures:
- name: Public Sector Agency Structure
  property_count: 0
  slug: public-sector-agency-structure
- name: Public Sector Dataset Structure
  property_count: 0
  slug: public-sector-dataset-structure
- name: Public Sector Regulation Structure
  property_count: 0
  slug: public-sector-regulation-structure
jsonld:
- class_count: 37
  name: Public Sector Context
  property_count: 31
  slug: public-sector-context
layout: provider
modified: '2026-05-23'
name: Public Sector
nav: Providers
network: true
overview: 'Public Sector publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Collections API, Packages API, Published API, and 23 more. Tagged areas include Public Sector, Government, Federal, States, and Local.


  The Public Sector catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Public Sector''s developer surface includes changelog, authentication, getting-started guide, and 17 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Public Sector — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: public-sector-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Public Sector API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 4
  slug: public-sector-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 13.3
      score: 21.3
      weight: 0.15
    base: 39.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.51
  coverage:
    artifact_dirs: 28
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 31.8
    contract_quality: 57.3
    developer_ergonomics: 48.1
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/public-sector/public-sector-2026-06-20T192241.png
security:
- kind: authentication
  name: Public Sector Authentication
  slug: public-sector-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Public Sector Domain Security
  slug: public-sector-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: public-sector
tags:
- Public Sector
- Government
- Federal
- States
- Local
- Civic Tech
- Open Data
- Regulations
- Procurement
- Open Government
- Topic
---
