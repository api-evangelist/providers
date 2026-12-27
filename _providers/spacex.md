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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SpaceX (Community API) Agentic Access
  operation_count: 43
  slug: spacex-agentic-access
  summary_line: 43 operations
api_count: 15
apis:
- description: Community-maintained GraphQL gateways over the SpaceX REST data, providing typed schema access and nested-field selection across launches, rockets, missions, payloads, ships, and crew. Multiple commun
  name: SpaceX GraphQL API (community)
  slug: graphql-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info for serialized Dragon capsules.
  name: SpaceX (Community API) Capsules API
  slug: spacex-capsules-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about SpaceX as a company (single document).
  name: SpaceX (Community API) Company API
  slug: spacex-company-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info for serialized first-stage cores.
  name: SpaceX (Community API) Cores API
  slug: spacex-cores-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info on Dragon crew members.
  name: SpaceX (Community API) Crew API
  slug: spacex-crew-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about Dragon capsule versions.
  name: SpaceX (Community API) Dragons API
  slug: spacex-dragons-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info on SpaceX historical events.
  name: SpaceX (Community API) History API
  slug: spacex-history-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about landing pads and droneships.
  name: SpaceX (Community API) Landpads API
  slug: spacex-landpads-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about SpaceX launches (v4 and v5).
  name: SpaceX (Community API) Launches API
  slug: spacex-launches-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about launchpads.
  name: SpaceX (Community API) Launchpads API
  slug: spacex-launchpads-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about launch payloads.
  name: SpaceX (Community API) Payloads API
  slug: spacex-payloads-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about Elon Musk's Tesla Roadster ephemeris.
  name: SpaceX (Community API) Roadster API
  slug: spacex-roadster-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about rocket versions.
  name: SpaceX (Community API) Rockets API
  slug: spacex-rockets-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about ships in the SpaceX fleet.
  name: SpaceX (Community API) Ships API
  slug: spacex-ships-api
- baseURL: https://api.spacexdata.com
  baseurl_source: declared
  description: Detailed info about Starlink satellites and orbits.
  name: SpaceX (Community API) Starlink API
  slug: spacex-starlink-api
artifact_total: 82
collections:
- collection_type: open
  name: SpaceX REST Capsules API
  slug: open-spacex-capsules-api
- collection_type: open
  name: SpaceX REST Capsules Company API
  slug: open-spacex-company-api
- collection_type: open
  name: SpaceX REST Capsules Cores API
  slug: open-spacex-cores-api
- collection_type: open
  name: SpaceX REST Capsules Crew API
  slug: open-spacex-crew-api
- collection_type: open
  name: SpaceX REST Capsules Dragons API
  slug: open-spacex-dragons-api
- collection_type: open
  name: SpaceX REST Capsules History API
  slug: open-spacex-history-api
- collection_type: open
  name: SpaceX REST Capsules Landpads API
  slug: open-spacex-landpads-api
- collection_type: open
  name: SpaceX REST Capsules Launches API
  slug: open-spacex-launches-api
- collection_type: open
  name: SpaceX REST Capsules Launchpads API
  slug: open-spacex-launchpads-api
- collection_type: open
  name: SpaceX REST Capsules Payloads API
  slug: open-spacex-payloads-api
- collection_type: open
  name: SpaceX REST API
  slug: open-spacex-rest-api
- collection_type: open
  name: SpaceX REST Capsules Roadster API
  slug: open-spacex-roadster-api
- collection_type: open
  name: SpaceX REST Capsules Rockets API
  slug: open-spacex-rockets-api
- collection_type: open
  name: SpaceX REST Capsules Ships API
  slug: open-spacex-ships-api
- collection_type: open
  name: SpaceX REST Capsules Starlink API
  slug: open-spacex-starlink-api
common:
- group: design
  href: https://artifacts.apis.io/spacex/rules/spacex-rules.yml
  title: ''
  type: Spectral
  url: rules/spacex-rules.yml
- group: design
  href: https://artifacts.apis.io/spacex/rules/spacex-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/spacex-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/spacex/json-ld/spacex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spacex-context.jsonld
- group: design
  href: https://artifacts.apis.io/spacex/data-model/spacex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spacex-data-model.yml
- group: operate
  href: https://artifacts.apis.io/spacex/changelog/spacex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/spacex-changelog.yml
- group: design
  href: https://artifacts.apis.io/spacex/conventions/spacex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spacex-conventions.yml
- group: operate
  href: https://artifacts.apis.io/spacex/lifecycle/spacex-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/spacex-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spacexdata.com
- group: design
  href: https://artifacts.apis.io/spacex/lifecycle/spacex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spacex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spacex/errors/spacex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spacex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spacex/conformance/spacex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spacex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spacex/well-known/spacex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spacex-well-known.yml
- group: other
  href: https://artifacts.apis.io/spacex/hosts/spacex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spacex-hosts.yml
- group: other
  href: https://artifacts.apis.io/spacex/vendors/spacex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spacex-vendors.yml
- group: build
  href: https://artifacts.apis.io/spacex/packages/spacex-packages.yml
  title: ''
  type: Packages
  url: packages/spacex-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spacexdata.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SpaceXLand/api/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/SpaceXLand/api/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/SpaceXLand/api/blob/master/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/spacex/agentic-access/spacex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spacex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spacex/security/spacex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spacex/authentication/spacex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spacex-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://github.com/r-spacex/SpaceX-API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/r-spacex
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/r-spacex/SpaceX-API
- group: commercial
  title: Apache License 2.0
  type: License
  url: https://github.com/r-spacex/SpaceX-API/blob/master/LICENSE
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/r-spacex/SpaceX-API/tree/master/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/r-spacex/SpaceX-API/blob/master/README.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/r-spacex/SpaceX-API/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/r-spacex/SpaceX-API/issues
- group: other
  title: ''
  type: PullRequests
  url: https://github.com/r-spacex/SpaceX-API/pulls
- group: operate
  title: ''
  type: Status
  url: https://status.spacexdata.com
- group: other
  title: ''
  type: Backups
  url: https://backups.spacexdata.com
- group: other
  title: ''
  type: DockerImage
  url: https://hub.docker.com/r/jakewmeyer/spacex-api/
- group: build
  title: ''
  type: Clients
  url: https://github.com/r-spacex/SpaceX-API/blob/master/docs/clients.md
- group: other
  title: ''
  type: Apps
  url: https://github.com/r-spacex/SpaceX-API/blob/master/docs/apps.md
- group: docs
  title: ''
  type: APIStyleGuide
  url: https://github.com/r-spacex/api-style-guide
- group: other
  title: ''
  type: Subreddit
  url: https://www.reddit.com/r/spacex/
- group: design
  href: https://artifacts.apis.io/spacex/rules/spacex-rules.yml
  title: ''
  type: SpectralRules
  url: rules/spacex-rules.yml
- group: design
  href: https://artifacts.apis.io/spacex/vocabulary/spacex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spacex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spacex/json-ld/spacex-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/spacex-context.jsonld
- group: build
  title: MCP Server (community)
  type: Tools
  url: https://github.com/fercervantesx/lnl-spacex-mcp-server
created: '2026-05-23'
description: Community-maintained, open-source REST and GraphQL API for SpaceX data — launches, rockets, capsules, cores, crew, dragons, payloads, ships, landpads, launchpads, Starlink satellites, the Tesla Roadster ephemeris, company info, and historical events. Operated by the r-spacex community (the same group behind the r/SpaceX subreddit) and licensed Apache 2.0. The canonical hosted base URL is https://api.spacexdata.com and the canonical source repository is https://github.com/r-spacex/SpaceX-API. The API is currently in MAINTENANCE-ONLY MODE as of 2024. New launches and missions are NOT being added to the dataset; the project remains online for historical lookups and as a teaching/sample API. This makes it an excellent fixture for SDK tutorials, MCP server demos, and API design exercises, but it is no longer a live source of upcoming SpaceX flight data. The data is organized as a MongoDB document store with cross-resource UUID references; the /query endpoints expose mongoose-paginate-v2
  with full MongoDB find()/options semantics. Authentication is only required for destructive (create/update/delete) admin routes; all read operations are public. This community project is not affiliated with, endorsed by, or officially connected to Space Exploration Technologies Corp.
examples:
- key_count: 9
  name: SpaceX (Community API) Getcapsule Example
  slug: spacex-getcapsule-example
- key_count: 16
  name: SpaceX (Community API) Getcompany Example
  slug: spacex-getcompany-example
- key_count: 11
  name: SpaceX (Community API) Getcore Example
  slug: spacex-getcore-example
- key_count: 7
  name: SpaceX (Community API) Getcrewmember Example
  slug: spacex-getcrewmember-example
- key_count: 23
  name: SpaceX (Community API) Getdragon Example
  slug: spacex-getdragon-example
- key_count: 6
  name: SpaceX (Community API) Gethistoryevent Example
  slug: spacex-gethistoryevent-example
- key_count: 15
  name: SpaceX (Community API) Getlandpad Example
  slug: spacex-getlandpad-example
- key_count: 27
  name: SpaceX (Community API) Getlatestlaunch Example
  slug: spacex-getlatestlaunch-example
- key_count: 15
  name: SpaceX (Community API) Getlaunchpad Example
  slug: spacex-getlaunchpad-example
- key_count: 27
  name: SpaceX (Community API) Getnextlaunch Example
  slug: spacex-getnextlaunch-example
- key_count: 28
  name: SpaceX (Community API) Getpayload Example
  slug: spacex-getpayload-example
- key_count: 27
  name: SpaceX (Community API) Getroadster Example
  slug: spacex-getroadster-example
- key_count: 22
  name: SpaceX (Community API) Getrocket Example
  slug: spacex-getrocket-example
- key_count: 24
  name: SpaceX (Community API) Getship Example
  slug: spacex-getship-example
- key_count: 8
  name: SpaceX (Community API) Getstarlinksatellite Example
  slug: spacex-getstarlinksatellite-example
graphqls:
- description: Community-maintained GraphQL gateways over the SpaceX REST data, providing typed schema access and nested-field selection across launches, rockets, missions, payloads, ships, and crew. Multiple commun
  name: SpaceX (Community API) GraphQL API
  slug: spacex-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spacex.png
json_schemas:
- name: SpaceX Capsule
  property_count: 10
  slug: spacex-capsule
- name: SpaceX Company
  property_count: 16
  slug: spacex-company
- name: SpaceX Core
  property_count: 11
  slug: spacex-core
- name: SpaceX CrewMember
  property_count: 7
  slug: spacex-crew
- name: SpaceX Dragon
  property_count: 23
  slug: spacex-dragon
- name: SpaceX HistoryEvent
  property_count: 6
  slug: spacex-history
- name: SpaceX Landpad
  property_count: 14
  slug: spacex-landpad
- name: SpaceX Launch
  property_count: 26
  slug: spacex-launch
- name: SpaceX Launchpad
  property_count: 13
  slug: spacex-launchpad
- name: SpaceX Payload
  property_count: 28
  slug: spacex-payload
- name: SpaceX Roadster
  property_count: 27
  slug: spacex-roadster
- name: SpaceX Rocket
  property_count: 22
  slug: spacex-rocket
- name: SpaceX Ship
  property_count: 24
  slug: spacex-ship
- name: SpaceX StarlinkSat
  property_count: 8
  slug: spacex-starlink
json_structures:
- name: SpaceX (Community API) Capsule Structure
  property_count: 10
  slug: spacex-capsule-structure
- name: SpaceX (Community API) Company Structure
  property_count: 16
  slug: spacex-company-structure
- name: SpaceX (Community API) Core Structure
  property_count: 11
  slug: spacex-core-structure
- name: SpaceX (Community API) Crew Structure
  property_count: 7
  slug: spacex-crew-structure
- name: SpaceX (Community API) Dragon Structure
  property_count: 23
  slug: spacex-dragon-structure
- name: SpaceX (Community API) History Structure
  property_count: 6
  slug: spacex-history-structure
- name: SpaceX (Community API) Landpad Structure
  property_count: 14
  slug: spacex-landpad-structure
- name: SpaceX (Community API) Launch Structure
  property_count: 26
  slug: spacex-launch-structure
- name: SpaceX (Community API) Launchpad Structure
  property_count: 13
  slug: spacex-launchpad-structure
- name: SpaceX (Community API) Payload Structure
  property_count: 28
  slug: spacex-payload-structure
- name: SpaceX (Community API) Roadster Structure
  property_count: 27
  slug: spacex-roadster-structure
- name: SpaceX (Community API) Rocket Structure
  property_count: 22
  slug: spacex-rocket-structure
- name: SpaceX (Community API) Ship Structure
  property_count: 24
  slug: spacex-ship-structure
- name: SpaceX (Community API) Starlink Structure
  property_count: 8
  slug: spacex-starlink-structure
jsonld:
- class_count: 0
  name: Spacex Context
  property_count: 14
  slug: spacex-context
layout: provider
modified: '2026-05-29'
name: SpaceX (Community API)
nav: Providers
network: true
overview: 'SpaceX (Community API) is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Capsules API, Company API, Cores API, and 12 more. Tagged areas include Space, Launches, Satellite, Starlink, and Falcon 9.


  The SpaceX (Community API) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SpaceX (Community API)''s developer surface includes changelog, authentication, documentation, getting-started guide, status page, tooling, and 36 more developer resources.'
plans:
- name: SpaceX (Community API) Plans Pricing
  plan_count: 0
  slug: spacex-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: SpaceX (Community API) Rate Limits
  slug: spacex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SpaceX (Community API) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spacex-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SpaceX (Community API) API Rules
  rule_count: 32
  severity_counts:
    error: 10
    hint: 0
    info: 7
    warn: 15
  slug: spacex-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 13.3
      score: 11.3
      weight: 0.15
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.4
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 29.1
    developer_ergonomics: 62.8
    discoverability: 69.6
    operational_transparency: 40.5
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 15
      marker_coverage: 100.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/spacex/spacex-2026-06-20T194240.png
security:
- kind: authentication
  name: SpaceX (Community API) Authentication
  slug: spacex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SpaceX (Community API) Domain Security
  slug: spacex-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: spacex
tags:
- Space
- Launches
- Satellite
- Starlink
- Falcon 9
- Falcon Heavy
- Dragon
- Rockets
- Open Source
- Community
- REST
- GraphQL
- Open Data
website: https://docs.spacexdata.com/
---
