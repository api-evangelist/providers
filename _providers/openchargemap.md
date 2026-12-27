---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Open Charge Map Agentic Access
  operation_count: 6
  slug: openchargemap-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 3
apis:
- description: Primary REST API for searching and retrieving EV charging station data (Points of Interest) from the Open Charge Map global registry. Supports geographic search by latitude/longitude with distance rad
  name: Open Charge Map POI API
  slug: open-charge-map-poi-api
- description: REST API endpoint returning core reference data used for interpreting POI results, including connection types, charging levels, operators, countries, status types, usage types, supply types (AC/DC), a
  name: Open Charge Map Reference Data API
  slug: open-charge-map-reference-data-api
- description: 'REST API endpoint for contributing new EV charging station data or updating existing POI records in the Open Charge Map global registry. Requires an authenticated API key associated with a registered '
  name: Open Charge Map POI Submit API
  slug: open-charge-map-poi-submit-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The Comment API from Open Charge Map — 1 operation(s) for comment.
  name: Open Charge Map Comment API
  slug: openchargemap-comment-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The Mediaitem API from Open Charge Map — 1 operation(s) for mediaitem.
  name: Open Charge Map Mediaitem API
  slug: openchargemap-mediaitem-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The Poi API from Open Charge Map — 1 operation(s) for poi.
  name: Open Charge Map Poi API
  slug: openchargemap-poi-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The Profile API from Open Charge Map — 1 operation(s) for profile.
  name: Open Charge Map Profile API
  slug: openchargemap-profile-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The cdrs-controller API from Open Charge Map, for cdrs-controller.
  name: Open Charge Map Cdrs Controller API
  slug: openchargemap-cdrs-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The charging-profiles-controller API from Open Charge Map, for charging-profiles-controller.
  name: Open Charge Map Charging Profiles Controller API
  slug: openchargemap-charging-profiles-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The commands-controller API from Open Charge Map, for commands-controller.
  name: Open Charge Map Commands Controller API
  slug: openchargemap-commands-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The credentials-controller API from Open Charge Map, for credentials-controller.
  name: Open Charge Map Credentials Controller API
  slug: openchargemap-credentials-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The locations-controller API from Open Charge Map, for locations-controller.
  name: Open Charge Map Locations Controller API
  slug: openchargemap-locations-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The sessions-controller API from Open Charge Map, for sessions-controller.
  name: Open Charge Map Sessions Controller API
  slug: openchargemap-sessions-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The tariffs-controller API from Open Charge Map, for tariffs-controller.
  name: Open Charge Map Tariffs Controller API
  slug: openchargemap-tariffs-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The tokens-controller API from Open Charge Map, for tokens-controller.
  name: Open Charge Map Tokens Controller API
  slug: openchargemap-tokens-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The versions-controller API from Open Charge Map, for versions-controller.
  name: Open Charge Map Versions Controller API
  slug: openchargemap-versions-controller-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The Open API API from Open Charge Map, for open api.
  name: Open Charge Map Open API
  slug: openchargemap-open-api-api
- baseURL: https://api.openchargemap.io/v3
  baseurl_source: declared
  description: The Reference Data API from Open Charge Map, for reference data.
  name: Open Charge Map Reference Data API
  slug: openchargemap-reference-data-api
artifact_total: 100
collections:
- collection_type: open
  name: Open Charge Map Comment API
  slug: open-openchargemap-comment-api
- collection_type: open
  name: Open Charge Map Comment Mediaitem API
  slug: open-openchargemap-mediaitem-api
- collection_type: open
  name: Open Charge Map Comment Openapi API
  slug: open-openchargemap-openapi-api
- collection_type: open
  name: Open Charge Map Comment Poi API
  slug: open-openchargemap-poi-api
- collection_type: open
  name: Open Charge Map Comment Profile API
  slug: open-openchargemap-profile-api
- collection_type: open
  name: Open Charge Map Comment Referencedata API
  slug: open-openchargemap-referencedata-api
common:
- group: design
  href: https://artifacts.apis.io/openchargemap/rules/openchargemap-rules.yml
  title: ''
  type: Spectral
  url: rules/openchargemap-rules.yml
- group: design
  href: https://artifacts.apis.io/openchargemap/rules/openchargemap-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/openchargemap-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/openchargemap/json-ld/openchargemap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openchargemap-context.jsonld
- group: design
  href: https://artifacts.apis.io/openchargemap/vocabulary/openchargemap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openchargemap-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openchargemap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openchargemap/data-model/openchargemap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openchargemap-data-model.yml
- group: design
  href: https://artifacts.apis.io/openchargemap/errors/openchargemap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openchargemap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openchargemap/conformance/openchargemap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openchargemap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openchargemap/llms/openchargemap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openchargemap-llms.txt
- group: other
  href: https://artifacts.apis.io/openchargemap/hosts/openchargemap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openchargemap-hosts.yml
- group: build
  href: https://artifacts.apis.io/openchargemap/integrations/openchargemap-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openchargemap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openchargemap/vendors/openchargemap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openchargemap-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://openchargemap.org/loginprovider/register
- group: docs
  title: ''
  type: APIReference
  url: https://openchargemap.org/develop/api
- group: agent
  href: https://artifacts.apis.io/openchargemap/agentic-access/openchargemap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openchargemap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openchargemap/security/openchargemap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openchargemap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openchargemap/authentication/openchargemap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openchargemap-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://openchargemap.org/
- group: docs
  title: ''
  type: Documentation
  url: https://openchargemap.org/site/develop/api
- group: other
  title: ''
  type: Developer
  url: https://openchargemap.org/site/develop
- group: build
  title: ''
  type: GitHub
  url: https://github.com/openchargemap/ocm-system
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/openchargemap
- group: operate
  title: ''
  type: Community
  url: https://community.openchargemap.org/
- group: other
  title: ''
  type: Apps
  url: https://openchargemap.org/site/develop/apps
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openchargemap.org/site/about/terms
- group: company
  title: ''
  type: About
  url: https://openchargemap.org/site/about
- group: commercial
  href: https://artifacts.apis.io/openchargemap/plans/openchargemap-plans.yml
  title: ''
  type: Plans
  url: plans/openchargemap-plans.yml
- group: operate
  href: https://artifacts.apis.io/openchargemap/rate-limits/openchargemap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openchargemap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openchargemap/finops/openchargemap-finops.yml
  title: ''
  type: FinOps
  url: finops/openchargemap-finops.yml
- group: commercial
  href: https://artifacts.apis.io/openchargemap/terms/openchargemap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openchargemap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openchargemap/eligibility/openchargemap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openchargemap-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/openchargemap/data-license/openchargemap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openchargemap-data-license.yml
created: '2026-06-13'
description: Open Charge Map is the global public registry of electric vehicle charging locations, established in 2011 as a non-commercial, community-driven project. The platform maintains a crowdsourced dataset of 300,000+ charging points worldwide, combining manually entered data with imported open data from government registries and charging networks. The REST API enables developers to search and retrieve POI (Points of Interest) data on EV charging stations, including location details, equipment specifications, connection types, operator information, and user-submitted check-ins and photos. Data can be filtered by geographic coordinates, bounding box, country, operator, connection type, charging level, and operational status. The API is free to use with an API key registration and supports both read (GET) and write (POST) operations for contributing new charging location data.
examples:
- key_count: 3
  name: Authenticate
  slug: authenticate
- key_count: 3
  name: Geo Bounding Box Search
  slug: geo-bounding-box-search
- key_count: 3
  name: Poi Search
  slug: poi-search
- key_count: 3
  name: Reference Data
  slug: reference-data
finops:
- has_sources: false
  method: generated
  name: Open Charge Map Finops
  primary_unit: ''
  service_category: ''
  slug: openchargemap-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openchargemap.png
json_schemas:
- name: AddressInfo
  property_count: 18
  slug: AddressInfo
- name: AuthenticationResult
  property_count: 2
  slug: AuthenticationResult
- name: CheckinStatusType
  property_count: 4
  slug: CheckinStatusType
- name: ConnectionInfo
  property_count: 15
  slug: ConnectionInfo
- name: ConnectionType
  property_count: 5
  slug: ConnectionType
- name: CoreReferenceData
  property_count: 13
  slug: CoreReferenceData
- name: Country
  property_count: 4
  slug: Country
- name: DataProvider
  property_count: 10
  slug: DataProvider
- name: LevelType
  property_count: 4
  slug: LevelType
- name: MediaItem
  property_count: 11
  slug: MediaItem
- name: OperatorInfo
  property_count: 12
  slug: OperatorInfo
- name: POI
  property_count: 30
  slug: POI
- name: StatusType
  property_count: 4
  slug: StatusType
- name: SubmissionStatusType
  property_count: 3
  slug: SubmissionStatusType
- name: SupplyType
  property_count: 2
  slug: SupplyType
- name: UsageType
  property_count: 5
  slug: UsageType
- name: UserComment
  property_count: 11
  slug: UserComment
- name: UserCommentType
  property_count: 2
  slug: UserCommentType
- name: UserInfo
  property_count: 4
  slug: UserInfo
- name: UserProfile
  property_count: 14
  slug: UserProfile
- name: ActiveChargingProfile
  property_count: 2
  slug: openchargemap-active-charging-profile
- name: CDR
  property_count: 29
  slug: openchargemap-cdr
- name: ChargingPreferences
  property_count: 4
  slug: openchargemap-charging-preferences
- name: CommandResult
  property_count: 2
  slug: openchargemap-command-result
- name: Connector
  property_count: 10
  slug: openchargemap-connector
- name: CoreReferenceData
  property_count: 13
  slug: openchargemap-core-reference-data
- name: Credentials
  property_count: 3
  slug: openchargemap-credentials
- name: Evse
  property_count: 13
  slug: openchargemap-evse
- name: GenericChargingProfileResult
  property_count: 2
  slug: openchargemap-generic-charging-profile-result
- name: LocationReferences
  property_count: 3
  slug: openchargemap-location-references
- name: Location
  property_count: 26
  slug: openchargemap-location
- name: OcpiResponseAuthorizationInfo
  property_count: 4
  slug: openchargemap-ocpi-response-authorization-info
- name: OcpiResponseCDR
  property_count: 4
  slug: openchargemap-ocpi-response-cdr
- name: OcpiResponseCDRList
  property_count: 4
  slug: openchargemap-ocpi-response-cdrlist
- name: OcpiResponseChargingPreferencesResponse
  property_count: 4
  slug: openchargemap-ocpi-response-charging-preferences-response
- name: OcpiResponseChargingProfileResponse
  property_count: 4
  slug: openchargemap-ocpi-response-charging-profile-response
- name: OcpiResponseCommandResponse
  property_count: 4
  slug: openchargemap-ocpi-response-command-response
- name: OcpiResponseConnector
  property_count: 4
  slug: openchargemap-ocpi-response-connector
- name: OcpiResponseCredentials
  property_count: 4
  slug: openchargemap-ocpi-response-credentials
- name: OcpiResponseListVersion
  property_count: 4
  slug: openchargemap-ocpi-response-list-version
- name: OcpiResponseLocationList
  property_count: 4
  slug: openchargemap-ocpi-response-location-list
- name: OcpiResponseLocation
  property_count: 4
  slug: openchargemap-ocpi-response-location
- name: OcpiResponse
  property_count: 4
  slug: openchargemap-ocpi-response
- name: OcpiResponseSessionList
  property_count: 4
  slug: openchargemap-ocpi-response-session-list
- name: OcpiResponseSession
  property_count: 4
  slug: openchargemap-ocpi-response-session
- name: OcpiResponseTariffList
  property_count: 4
  slug: openchargemap-ocpi-response-tariff-list
- name: OcpiResponseTariff
  property_count: 4
  slug: openchargemap-ocpi-response-tariff
- name: OcpiResponseTokenList
  property_count: 4
  slug: openchargemap-ocpi-response-token-list
- name: OcpiResponseToken
  property_count: 4
  slug: openchargemap-ocpi-response-token
- name: OcpiResponseUnit
  property_count: 4
  slug: openchargemap-ocpi-response-unit
- name: OcpiResponseVersionDetail
  property_count: 4
  slug: openchargemap-ocpi-response-version-detail
- name: ReserveNow
  property_count: 7
  slug: openchargemap-reserve-now
- name: Session
  property_count: 18
  slug: openchargemap-session
- name: SetChargingProfile
  property_count: 2
  slug: openchargemap-set-charging-profile
- name: StartSession
  property_count: 5
  slug: openchargemap-start-session
- name: Tariff
  property_count: 14
  slug: openchargemap-tariff
- name: Token
  property_count: 14
  slug: openchargemap-token
- name: UnlockConnector
  property_count: 4
  slug: openchargemap-unlock-connector
- name: UserProfile
  property_count: 14
  slug: openchargemap-user-profile
jsonld:
- class_count: 88
  name: Openchargemap Context
  property_count: 267
  slug: openchargemap-context
layout: provider
modified: '2026-06-13'
name: Open Charge Map
nav: Providers
network: true
overview: 'Open Charge Map publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Comment API, Mediaitem API, Poi API, and 15 more. Tagged areas include Electric Vehicles, EV Charging, Charging Stations, Points of Interest, and Open Data.


  The Open Charge Map catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Open Charge Map''s developer surface includes signup flow, API reference, authentication, documentation, GitHub presence, and 27 more developer resources.'
plans:
- name: Open Charge Map Plans
  plan_count: 2
  slug: openchargemap-plans
random_paper: 10
rate_limits:
- limit_count: 4
  name: Open Charge Map Rate Limits
  slug: openchargemap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Open Charge Map — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: openchargemap-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Open Charge Map API Rules
  rule_count: 56
  severity_counts:
    error: 43
    hint: 0
    info: 6
    warn: 7
  slug: openchargemap-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 13.2
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.12
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 73.9
    developer_ergonomics: 25.0
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 41.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openchargemap/openchargemap-2026-06-20T190925.png
security:
- kind: authentication
  name: Open Charge Map Authentication
  slug: openchargemap-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Open Charge Map Domain Security
  slug: openchargemap-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: openchargemap-credentials-management
  slug: openchargemap-credentials-management
  url: https://artifacts.apis.io/openchargemap/skills/openchargemap-credentials-management.md
- name: openchargemap-fetch-and-authorize-token
  slug: openchargemap-fetch-and-authorize-token
  url: https://artifacts.apis.io/openchargemap/skills/openchargemap-fetch-and-authorize-token.md
- name: openchargemap-manage-charging-profile
  slug: openchargemap-manage-charging-profile
  url: https://artifacts.apis.io/openchargemap/skills/openchargemap-manage-charging-profile.md
- name: openchargemap-manage-charging-session
  slug: openchargemap-manage-charging-session
  url: https://artifacts.apis.io/openchargemap/skills/openchargemap-manage-charging-session.md
slug: openchargemap
tags:
- Electric Vehicles
- EV Charging
- Charging Stations
- Points of Interest
- Open Data
- Geospatial
- Transportation
- Clean Energy
- Crowdsourced
- Registry
website: https://openchargemap.org/
---
