---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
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
    auth_clarity: false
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
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Digitraffic (Fintraffic) Agentic Access
  operation_count: 201
  slug: digitraffic-fi-agentic-access
  summary_line: 201 operations
api_count: 3
apis:
- description: GraphQL interface to Finnish rail traffic data (trains, locations, compositions, stations, passenger information) with a public GraphiQL explorer; introspection is open.
  name: Digitraffic Rail GraphQL API
  slug: rail-graphql-api
- baseURL: https://meri.digitraffic.fi
  baseurl_source: declared
  description: Automatic Identification System (AIS) APIs
  name: Digitraffic (Fintraffic) AIS V1 API
  slug: digitraffic-fi-ais-v1-api
- baseURL: https://meri.digitraffic.fi
  baseurl_source: declared
  description: The Aton Fault V1 API from Digitraffic (Fintraffic) — 1 operation(s) for aton fault v1.
  name: Digitraffic (Fintraffic) Aton Fault V1 API
  slug: digitraffic-fi-aton-fault-v1-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns compositions of trains
  name: Digitraffic (Fintraffic) Compositions API
  slug: digitraffic-fi-compositions-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: The Counting site V2 API from Digitraffic (Fintraffic) — 7 operation(s) for counting site v2.
  name: Digitraffic (Fintraffic) Counting site V2 API
  slug: digitraffic-fi-counting-site-v2-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns trains as gtfs
  name: Digitraffic (Fintraffic) Gtfs API
  slug: digitraffic-fi-gtfs-api
- baseURL: https://meri.digitraffic.fi
  baseurl_source: declared
  description: The Info V1 API from Digitraffic (Fintraffic) — 1 operation(s) for info v1.
  name: Digitraffic (Fintraffic) Info V1 API
  slug: digitraffic-fi-info-v1-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: The last-updated API from Digitraffic (Fintraffic) — 1 operation(s) for last-updated.
  name: Digitraffic (Fintraffic) Last Updated API
  slug: digitraffic-fi-last-updated-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns trains that have been recently active
  name: Digitraffic (Fintraffic) Live Trains API
  slug: digitraffic-fi-live-trains-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Road maintenance
  name: Digitraffic (Fintraffic) Maintenance V1 API
  slug: digitraffic-fi-maintenance-v1-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns supporting metadata. For example list of stations
  name: Digitraffic (Fintraffic) Metadata API
  slug: digitraffic-fi-metadata-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns data in NeTEx Nordic format
  name: Digitraffic (Fintraffic) Netex API
  slug: digitraffic-fi-netex-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: The passenger-information API from Digitraffic (Fintraffic) — 2 operation(s) for passenger-information.
  name: Digitraffic (Fintraffic) Passenger Information API
  slug: digitraffic-fi-passenger-information-api
- baseURL: https://meri.digitraffic.fi
  baseurl_source: declared
  description: Port Call APIs
  name: Digitraffic (Fintraffic) Port Call V1 API
  slug: digitraffic-fi-port-call-v1-api
- baseURL: https://meri.digitraffic.fi
  baseurl_source: declared
  description: The Port Call V2 API from Digitraffic (Fintraffic) — 2 operation(s) for port call v2.
  name: Digitraffic (Fintraffic) Port Call V2 API
  slug: digitraffic-fi-port-call-v2-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns routesets
  name: Digitraffic (Fintraffic) Routesets API
  slug: digitraffic-fi-routesets-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns real-time data in SIRI Nordic format
  name: Digitraffic (Fintraffic) Siri API
  slug: digitraffic-fi-siri-api
- baseURL: https://meri.digitraffic.fi
  baseurl_source: declared
  description: Sea State Estimate (SSE) APIs
  name: Digitraffic (Fintraffic) SSE V1 API
  slug: digitraffic-fi-sse-v1-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Traffic measurement system (TMS / LAM)
  name: Digitraffic (Fintraffic) TMS V1 API
  slug: digitraffic-fi-tms-v1-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns track work notifications
  name: Digitraffic (Fintraffic) Track Work Notifications API
  slug: digitraffic-fi-track-work-notifications-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Traffic messages
  name: Digitraffic (Fintraffic) Traffic message V1 API
  slug: digitraffic-fi-traffic-message-v1-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Traffic messages
  name: Digitraffic (Fintraffic) Traffic message V2 API
  slug: digitraffic-fi-traffic-message-v2-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns traffic restriction notifications
  name: Digitraffic (Fintraffic) Traffic Restriction Notifications API
  slug: digitraffic-fi-traffic-restriction-notifications-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Train locations
  name: Digitraffic (Fintraffic) Train Locations API
  slug: digitraffic-fi-train-locations-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: Returns detailed information about train's location
  name: Digitraffic (Fintraffic) Train Tracking API
  slug: digitraffic-fi-train-tracking-api
- baseURL: https://rata.digitraffic.fi
  baseurl_source: declared
  description: The trains API from Digitraffic (Fintraffic) — 5 operation(s) for trains.
  name: Digitraffic (Fintraffic) Trains API
  slug: digitraffic-fi-trains-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Variable signs
  name: Digitraffic (Fintraffic) Variable Sign V1 API
  slug: digitraffic-fi-variable-sign-v1-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Road weather stations and road weather forecasts
  name: Digitraffic (Fintraffic) Weather V1 API
  slug: digitraffic-fi-weather-v1-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Road weather stations and road weather forecasts
  name: Digitraffic (Fintraffic) Weather V2 API
  slug: digitraffic-fi-weather-v2-api
- baseURL: https://tie.digitraffic.fi
  baseurl_source: declared
  description: Weather cameras
  name: Digitraffic (Fintraffic) Weathercam V1 API
  slug: digitraffic-fi-weathercam-v1-api
- baseURL: https://meri.digitraffic.fi
  baseurl_source: declared
  description: The Winter Navigation V2 API from Digitraffic (Fintraffic) — 5 operation(s) for winter navigation v2.
  name: Digitraffic (Fintraffic) Winter Navigation V2 API
  slug: digitraffic-fi-winter-navigation-v2-api
artifact_total: 85
common:
- group: other
  href: https://artifacts.apis.io/digitraffic-fi/capabilities/digitraffic-fi-capability-edges.yml
  title: Digitraffic (Fintraffic) Business Capability Map
  type: CapabilityMap
  url: capabilities/digitraffic-fi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/digitraffic-fi/agentic-access/digitraffic-fi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digitraffic-fi-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/digitraffic-fi/rate-limits/digitraffic-fi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/digitraffic-fi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/digitraffic-fi/plans/digitraffic-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/digitraffic-fi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/rules/digitraffic-fi-rules.yml
  title: ''
  type: Spectral
  url: rules/digitraffic-fi-rules.yml
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/json-ld/digitraffic-fi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digitraffic-fi-context.jsonld
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/vocabulary/digitraffic-fi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digitraffic-fi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/digitraffic-fi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/data-model/digitraffic-fi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digitraffic-fi-data-model.yml
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/conventions/digitraffic-fi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digitraffic-fi-conventions.yml
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/lifecycle/digitraffic-fi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digitraffic-fi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/errors/digitraffic-fi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digitraffic-fi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digitraffic-fi/conformance/digitraffic-fi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digitraffic-fi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/digitraffic-fi/llms/digitraffic-fi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/digitraffic-fi-llms.txt
- group: other
  href: https://artifacts.apis.io/digitraffic-fi/hosts/digitraffic-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digitraffic-fi-hosts.yml
- group: other
  href: https://artifacts.apis.io/digitraffic-fi/vendors/digitraffic-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digitraffic-fi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/digitraffic-fi/security/digitraffic-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitraffic-fi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digitraffic.fi/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.digitraffic.fi/en/support/instructions/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.digitraffic.fi/en/support/instructions/
- group: operate
  title: ''
  type: Support
  url: https://www.digitraffic.fi/en/support/support-channels/
- group: operate
  title: ''
  type: Contact
  url: https://www.digitraffic.fi/en/support/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.digitraffic.fi/en/support/api-changes/
- group: company
  title: ''
  type: Blog
  url: https://www.digitraffic.fi/en/news
- group: operate
  title: ''
  type: Roadmap
  url: https://www.digitraffic.fi/en/development-roadmap
- group: operate
  title: ''
  type: StatusPage
  url: https://status.digitraffic.fi/
- group: start
  title: ''
  type: SignUp
  url: https://www.digitraffic.fi/en/sign-up-your-application
- group: build
  title: ''
  type: CodeExamples
  url: https://www.digitraffic.fi/en/support/code-examples/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tmfg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitraffic.fi/en/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitraffic.fi/en/privacy-policy
- group: commercial
  title: ''
  type: License
  url: https://creativecommons.org/licenses/by/4.0/
created: '2026-11-11'
description: Digitraffic is the open traffic data service of Fintraffic, the Finnish state-owned traffic management company. It publishes free, open real-time and historical road, rail and marine traffic data (CC BY 4.0) through REST APIs documented with OpenAPI at tie, rata and meri.digitraffic.fi, a rail GraphQL API, GTFS/GTFS-RT feeds and MQTT over WebSockets streams, with no API key required.
image: https://www.digitraffic.fi/favicon/apple-touch-icon.png
json_schemas:
- name: CameraHistory
  property_count: 2
  slug: digitraffic-fi-camera-history
- name: CodeDescriptionsV1
  property_count: 4
  slug: digitraffic-fi-code-descriptions-v1
- name: Composition
  property_count: 8
  slug: digitraffic-fi-composition
- name: CSVDataModel
  property_count: 0
  slug: digitraffic-fi-csvdata-model
- name: DirectionsResponseModel
  property_count: 0
  slug: digitraffic-fi-directions-response-model
- name: Dirways
  property_count: 2
  slug: digitraffic-fi-dirways
- name: DomainsResponseModel
  property_count: 0
  slug: digitraffic-fi-domains-response-model
- name: FaultsModel
  property_count: 2
  slug: digitraffic-fi-faults-model
- name: FeatureCollection
  property_count: 2
  slug: digitraffic-fi-feature-collection
- name: ForecastSectionFeatureV1
  property_count: 4
  slug: digitraffic-fi-forecast-section-feature-v1
- name: ForecastSectionWeatherDataDtoV2
  property_count: 3
  slug: digitraffic-fi-forecast-section-weather-data-dto-v2
- name: ForecastSectionWeatherDtoV1
  property_count: 3
  slug: digitraffic-fi-forecast-section-weather-dto-v1
- name: JsonDataResponseModel
  property_count: 0
  slug: digitraffic-fi-json-data-response-model
- name: LocationTypesDtoV1
  property_count: 4
  slug: digitraffic-fi-location-types-dto-v1
- name: Locations
  property_count: 2
  slug: digitraffic-fi-locations
- name: MaintenanceTrackingFeatureV1
  property_count: 3
  slug: digitraffic-fi-maintenance-tracking-feature-v1
- name: PassengerInformationMessages
  property_count: 0
  slug: digitraffic-fi-passenger-information-messages
- name: PortCallsV1
  property_count: 2
  slug: digitraffic-fi-port-calls-v1
- name: PortLocationDtoV1
  property_count: 4
  slug: digitraffic-fi-port-location-dto-v1
- name: PresetHistory
  property_count: 3
  slug: digitraffic-fi-preset-history
- name: Routeset
  property_count: 8
  slug: digitraffic-fi-routeset
- name: SitesModel
  property_count: 3
  slug: digitraffic-fi-sites-model
- name: SpatialTrackWorkNotification
  property_count: 13
  slug: digitraffic-fi-spatial-track-work-notification
- name: SpatialTrafficRestrictionNotification
  property_count: 14
  slug: digitraffic-fi-spatial-traffic-restriction-notification
- name: SseFeatureCollectionV1
  property_count: 4
  slug: digitraffic-fi-sse-feature-collection-v1
- name: SvgModel
  property_count: 0
  slug: digitraffic-fi-svg-model
- name: ThirdCategoryCode
  property_count: 7
  slug: digitraffic-fi-third-category-code
- name: TmsRawHistoryCsv
  property_count: 16
  slug: digitraffic-fi-tms-raw-history-csv
- name: TrafficSignHistoryV1
  property_count: 5
  slug: digitraffic-fi-traffic-sign-history-v1
- name: TrainLocation
  property_count: 7
  slug: digitraffic-fi-train-location
- name: TrainRunningMessage
  property_count: 12
  slug: digitraffic-fi-train-running-message
- name: Train
  property_count: 14
  slug: digitraffic-fi-train
- name: TravelModesResponseModel
  property_count: 0
  slug: digitraffic-fi-travel-modes-response-model
- name: UpdateInfosDtoV1
  property_count: 2
  slug: digitraffic-fi-update-infos-dto-v1
- name: VariableSignDescriptions
  property_count: 2
  slug: digitraffic-fi-variable-sign-descriptions
- name: VariableSignFeatureCollectionV1
  property_count: 3
  slug: digitraffic-fi-variable-sign-feature-collection-v1
- name: VesselDetails
  property_count: 13
  slug: digitraffic-fi-vessel-details
- name: VesselMetadataJsonV1
  property_count: 14
  slug: digitraffic-fi-vessel-metadata-json-v1
- name: Vessels
  property_count: 2
  slug: digitraffic-fi-vessels
- name: VisitModel
  property_count: 28
  slug: digitraffic-fi-visit-model
- name: VisitsModel
  property_count: 0
  slug: digitraffic-fi-visits-model
- name: WeathercamStationDataV1
  property_count: 3
  slug: digitraffic-fi-weathercam-station-data-v1
- name: WeathercamStationFeatureCollectionSimpleV1
  property_count: 3
  slug: digitraffic-fi-weathercam-station-feature-collection-simple-v1
- name: WeathercamStationFeatureV1Detailed
  property_count: 4
  slug: digitraffic-fi-weathercam-station-feature-v1-detailed
- name: WeathercamStationsPresetsPublicityHistoryV1
  property_count: 2
  slug: digitraffic-fi-weathercam-stations-presets-publicity-history-v1
- name: XmlModel
  property_count: 0
  slug: digitraffic-fi-xml-model
jsonld:
- class_count: 120
  name: Digitraffic Fi Context
  property_count: 425
  slug: digitraffic-fi-context
layout: provider
modified: '2026-11-11'
name: Digitraffic (Fintraffic)
nav: Providers
network: true
overview: 'Digitraffic (Fintraffic) publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including AIS V1 API, Aton Fault V1 API, Compositions API, and 28 more. Tagged areas include Transportation, Open Data, Government, Traffic, and Railways.


  The Digitraffic (Fintraffic) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Digitraffic (Fintraffic)''s developer surface includes documentation, getting-started guide, support, changelog, engineering blog, signup flow, code examples, and 25 more developer resources.'
plans:
- name: Digitraffic (Fintraffic) Plans Pricing
  plan_count: 1
  slug: digitraffic-fi-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Digitraffic (Fintraffic) Rate Limits
  slug: digitraffic-fi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Digitraffic (Fintraffic) API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 7
    warn: 9
  slug: digitraffic-fi-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 13.3
      score: 12.0
      weight: 0.15
    base: 51.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.64
  coverage:
    artifact_dirs: 27
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 65.6
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Digitraffic (Fintraffic) Domain Security
  slug: digitraffic-fi-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: track-a-train
  slug: digitraffic-fi-track-a-train
  url: https://artifacts.apis.io/digitraffic-fi/skills/digitraffic-fi-track-a-train.md
- name: weather-cameras
  slug: digitraffic-fi-weather-cameras
  url: https://artifacts.apis.io/digitraffic-fi/skills/digitraffic-fi-weather-cameras.md
slug: digitraffic-fi
tags:
- Transportation
- Open Data
- Government
- Traffic
- Railways
- Maritime
- Roads
- Finland
- Real-Time
website: https://www.digitraffic.fi/en/
---
