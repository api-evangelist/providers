---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Equinor Agentic Access
  operation_count: 161
  slug: equinor-agentic-access
  summary_line: 161 operations · 58 acting
api_count: 17
apis:
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Allowed Locations API from Equinor — 1 operation(s) for allowed locations.
  name: Equinor Allowed Locations API
  slug: equinor-allowed-locations-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The Create API from Equinor — 1 operation(s) for create.
  name: Equinor Create API
  slug: equinor-create-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Data API from Equinor — 5 operation(s) for data.
  name: Equinor Data API
  slug: equinor-data-api
- baseURL: https://api.gateway.equinor.com/iiot/ae
  baseurl_source: declared
  description: The Events API from Equinor — 2 operation(s) for events.
  name: Equinor Events API
  slug: equinor-events-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Facility API from Equinor — 2 operation(s) for facility.
  name: Equinor Facility API
  slug: equinor-facility-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Getoradd API from Equinor — 1 operation(s) for getoradd.
  name: Equinor Getoradd API
  slug: equinor-getoradd-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The History API from Equinor — 2 operation(s) for history.
  name: Equinor History API
  slug: equinor-history-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The IMS Export Subscriptions API API from Equinor — 2 operation(s) for ims export subscriptions api.
  name: Equinor IMS Export Subscriptions API
  slug: equinor-ims-export-subscriptions-api-api
- baseURL: https://api.gateway.equinor.com/plant/ims-metadata
  baseurl_source: contract
  description: The IMS Metadata API API from Equinor — 3 operation(s) for ims metadata api.
  name: Equinor IMS Metadata API
  slug: equinor-ims-metadata-api-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Locations API from Equinor — 5 operation(s) for locations.
  name: Equinor Locations API
  slug: equinor-locations-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Parameter Sets API from Equinor — 2 operation(s) for parameter sets.
  name: Equinor Parameter Sets API
  slug: equinor-parameter-sets-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Parameters API from Equinor — 2 operation(s) for parameters.
  name: Equinor Parameters API
  slug: equinor-parameters-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Query API from Equinor — 3 operation(s) for query.
  name: Equinor Query API
  slug: equinor-query-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The Realtime API from Equinor — 4 operation(s) for realtime.
  name: Equinor Realtime API
  slug: equinor-realtime-api
- baseURL: https://api.gateway.equinor.com/iiot/ae
  baseurl_source: declared
  description: The Sources API from Equinor — 1 operation(s) for sources.
  name: Equinor Sources API
  slug: equinor-sources-api
- baseURL: https://api.gateway.equinor.com/bluebook
  baseurl_source: contract
  description: The Table A1s API from Equinor — 3 operation(s) for table a1s.
  name: Equinor Table A1s API
  slug: equinor-table-a1s-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Threshold API from Equinor — 2 operation(s) for threshold.
  name: Equinor Threshold API
  slug: equinor-threshold-api
- baseURL: https://api.gateway.equinor.com/plant/timeseries
  baseurl_source: contract
  description: The Timeseries API API from Equinor — 2 operation(s) for timeseries api.
  name: Equinor Timeseries API
  slug: equinor-timeseries-api-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: contract
  description: The Timeseriesid API from Equinor — 1 operation(s) for timeseriesid.
  name: Equinor Timeseriesid API
  slug: equinor-timeseriesid-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Unit Profiles API from Equinor — 2 operation(s) for unit profiles.
  name: Equinor Unit Profiles API
  slug: equinor-unit-profiles-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Units API from Equinor — 2 operation(s) for units.
  name: Equinor Units API
  slug: equinor-units-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: contract
  description: The Weather API from Equinor — 2 operation(s) for weather.
  name: Equinor Weather API
  slug: equinor-weather-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The log-recognition API from Equinor — 2 operation(s) for log-recognition.
  name: Equinor Log Recognition API
  slug: equinor-log-recognition-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Marker API from Equinor — 4 operation(s) for marker.
  name: Equinor Marker API
  slug: equinor-marker-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The PPFGDataset v3 API from Equinor — 9 operation(s) for ppfgdataset v3.
  name: Equinor PPFGDataset v3 API
  slug: equinor-ppfgdataset-v3-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Trajectory v3 API from Equinor — 9 operation(s) for trajectory v3.
  name: Equinor Trajectory v3 API
  slug: equinor-trajectory-v3-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Well API from Equinor — 4 operation(s) for well.
  name: Equinor Well API
  slug: equinor-well-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Wellbore API from Equinor — 4 operation(s) for wellbore.
  name: Equinor Wellbore API
  slug: equinor-wellbore-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Wellbore DDMS API from Equinor — 3 operation(s) for wellbore ddms.
  name: Equinor Wellbore DDMS API
  slug: equinor-wellbore-ddms-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The Wellbore IntervalSet API from Equinor — 4 operation(s) for wellbore intervalset.
  name: Equinor Wellbore IntervalSet API
  slug: equinor-wellbore-intervalset-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The WellLog Acquisition API from Equinor — 4 operation(s) for welllog acquisition.
  name: Equinor WellLog Acquisition API
  slug: equinor-welllog-acquisition-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The WellLog API from Equinor — 11 operation(s) for welllog.
  name: Equinor Well Log API
  slug: equinor-welllog-api
- baseURL: https://api.gateway.equinor.com/stormgeo/v1
  baseurl_source: declared
  description: The WellPressureTestRawMeasurement v3 API from Equinor — 9 operation(s) for wellpressuretestrawmeasurement v3.
  name: Equinor WellPressureTestRawMeasurement v3 API
  slug: equinor-wellpressuretestrawmeasurement-v3-api
- baseURL: https://api.gateway.equinor.com/plant/ims-metadata
  baseurl_source: declared
  description: The Facets API from Equinor — 1 operation(s) for facets.
  name: Equinor Facets API
  slug: equinor-facets-api
- baseURL: https://api.gateway.equinor.com/plant/ims-metadata
  baseurl_source: declared
  description: The Search API from Equinor — 4 operation(s) for search.
  name: Equinor Search API
  slug: equinor-search-api
- baseURL: https://api.gateway.equinor.com/iiot/ae
  baseurl_source: declared
  description: The Streaming API from Equinor — 4 operation(s) for streaming.
  name: Equinor Streaming API
  slug: equinor-streaming-api
- baseURL: https://api.gateway.equinor.com/plant/ims-subscriptions
  baseurl_source: declared
  description: The Uid API from Equinor — 3 operation(s) for uid.
  name: Equinor Uid API
  slug: equinor-uid-api
artifact_total: 81
common:
- group: build
  href: https://artifacts.apis.io/equinor/integrations/equinor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/equinor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/equinor/capabilities/equinor-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/equinor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/equinor/agentic-access/equinor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/equinor-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/equinor/rules/equinor-stormgeo-api-docs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/equinor-stormgeo-api-docs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/equinor/rules/equinor-rules.yml
  title: ''
  type: Spectral
  url: rules/equinor-rules.yml
- group: design
  href: https://artifacts.apis.io/equinor/json-ld/equinor-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/equinor-context.jsonld
- group: design
  href: https://artifacts.apis.io/equinor/vocabulary/equinor-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/equinor-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/equinor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/equinor/data-model/equinor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/equinor-data-model.yml
- group: operate
  href: https://artifacts.apis.io/equinor/changelog/equinor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/equinor-changelog.yml
- group: design
  href: https://artifacts.apis.io/equinor/conventions/equinor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/equinor-conventions.yml
- group: start
  href: https://artifacts.apis.io/equinor/sandbox/equinor-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/equinor-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/equinor/security/equinor-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/equinor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/equinor/scopes/equinor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/equinor-scopes.yml
- group: operate
  href: https://artifacts.apis.io/equinor/lifecycle/equinor-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/equinor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/equinor/lifecycle/equinor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/equinor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/equinor/errors/equinor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/equinor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/equinor/conformance/equinor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/equinor-conformance.yml
- group: other
  href: https://artifacts.apis.io/equinor/overlays/equinor-alarm-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/equinor-alarm-events-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/equinor/well-known/equinor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/equinor-security.txt
- group: auth
  href: https://artifacts.apis.io/equinor/well-known/equinor-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/equinor-data-security.txt
- group: agent
  href: https://artifacts.apis.io/equinor/well-known/equinor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/equinor-well-known.yml
- group: other
  href: https://artifacts.apis.io/equinor/hosts/equinor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/equinor-hosts.yml
- group: other
  href: https://artifacts.apis.io/equinor/vendors/equinor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/equinor-vendors.yml
- group: build
  href: https://artifacts.apis.io/equinor/packages/equinor-packages.yml
  title: ''
  type: SDKs
  url: packages/equinor-packages.yml
- group: build
  href: https://artifacts.apis.io/equinor/packages/equinor-packages.yml
  title: ''
  type: Packages
  url: packages/equinor-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.equinor.com/
- group: auth
  href: https://artifacts.apis.io/equinor/authentication/equinor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/equinor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/equinor/security/equinor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/equinor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/equinor/security/equinor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equinor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.equinor.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.equinor.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.equinor.com/apis
- group: start
  title: ''
  type: Login
  url: https://api.equinor.com/signin
- group: docs
  title: ''
  type: APIDesignGuidelines
  url: https://github.com/equinor/api-strategy/blob/master/docs/rest_guidelines.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/equinor
- group: company
  title: ''
  type: News
  url: https://www.equinor.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.equinor.com/about-us/contact-us
- group: other
  title: ''
  type: OpenData
  url: https://www.equinor.com/energy/data-sharing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.equinor.com/about-us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.equinor.com/about-us/privacy-policy
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/equinor/stormgeo-api-docs/blob/232483b73728eff43a7f46ad40e485222bc8212c/openapi-linter/.spectral.yml
- group: commercial
  href: https://artifacts.apis.io/equinor/terms/equinor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equinor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equinor/privacy/equinor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equinor-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/equinor/data-license/equinor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/equinor-data-license.yml
coverage:
  checked: '2026-11-09'
  detail: developer.equinor.com redirects to Microsoft OAuth login, blocking access to API docs.
  evidence:
  - status: 302
    url: https://developer.equinor.com
  reason: auth-required
  state: gated
created: '2026-10-09'
description: Equinor ASA is an international energy company headquartered in Norway, with around 25,000 employees and offices in more than 20 countries (per equinor.com). It operates oil, gas, renewables and low-carbon businesses, runs a public Equinor API portal at api.equinor.com (built on Azure API Management) listing its APIs and products, publishes REST API guidelines in its api-strategy GitHub repository, shares open energy data, and maintains a large open-source presence at github.com/equinor.
image: https://cdn.equinor.com/images/h61q9gi9/global/a8acf96481d898337d1a0ac4374880b88e3afb75-6489x4326.jpg?rect=0,468,6489,3391&w=1200&h=627&fit=crop&auto=format
json_schemas:
- name: Allowedlocations
  property_count: 2
  slug: equinor-allowedlocations
- name: CountDto
  property_count: 4
  slug: equinor-count-dto
- name: DatapointsResponseDto
  property_count: 5
  slug: equinor-datapoints-response-dto
- name: DestinationSetModel
  property_count: 1
  slug: equinor-destination-set-model
- name: EventDto
  property_count: 6
  slug: equinor-event-dto
- name: FacetResponse
  property_count: 1
  slug: equinor-facet-response
- name: Forecast
  property_count: 7
  slug: equinor-forecast
- name: MessageModel
  property_count: 3
  slug: equinor-message-model
- name: MetadataItemResponse_v2
  property_count: 2
  slug: equinor-metadata-item-response-v2
- name: MetadataPagedResponse_v2
  property_count: 4
  slug: equinor-metadata-paged-response-v2
- name: Point
  property_count: 9
  slug: equinor-point
- name: PostRequest-27
  property_count: 0
  slug: equinor-post-request-27
- name: PostRequest-28
  property_count: 0
  slug: equinor-post-request-28
- name: PostRequest-29
  property_count: 0
  slug: equinor-post-request-29
- name: RawDatapointsResponseDto
  property_count: 5
  slug: equinor-raw-datapoints-response-dto
- name: RtSubscriptionsDto
  property_count: 2
  slug: equinor-rt-subscriptions-dto
- name: SourceModelDto
  property_count: 1
  slug: equinor-source-model-dto
- name: SubscriptionCreateModel
  property_count: 5
  slug: equinor-subscription-create-model
- name: SubscriptionListResponse
  property_count: 1
  slug: equinor-subscription-list-response
- name: SubscriptionsCompleteDto
  property_count: 3
  slug: equinor-subscriptions-complete-dto
- name: TableA1Response
  property_count: 3
  slug: equinor-table-a1-response
- name: TableA1SummaryResponseTableA1ListResponse
  property_count: 1
  slug: equinor-table-a1-summary-response-table-a1-list-response
- name: TimeseriesPagedResponse
  property_count: 4
  slug: equinor-timeseries-paged-response
- name: TimeseriesPatchRequestModel
  property_count: 8
  slug: equinor-timeseries-patch-request-model
- name: TimeseriesPutRequestModel
  property_count: 8
  slug: equinor-timeseries-put-request-model
- name: TimeseriesRequestModel
  property_count: 8
  slug: equinor-timeseries-request-model
- name: UidPostRequest
  property_count: 0
  slug: equinor-uid-post-request
jsonld:
- class_count: 95
  name: Equinor Context
  property_count: 160
  slug: equinor-context
layout: provider
modified: '2026-10-09'
name: Equinor
nav: Providers
network: true
overview: 'Equinor publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Allowed Locations API, Create API, Data API, and 34 more. Tagged areas include Company, Energy, Oil and Gas, Renewables, and Norway.


  The Equinor catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Equinor''s developer surface includes changelog, sandbox, documentation, authentication, API reference, product news, support, and 38 more developer resources.'
plans:
- name: Equinor Plans Pricing
  plan_count: 0
  slug: equinor-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Equinor Rate Limits
  slug: equinor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Equinor API Rules
  rule_count: 55
  severity_counts:
    error: 33
    hint: 0
    info: 4
    warn: 18
  slug: equinor-rules
- authorship: provider
  effective_rule_count: 42
  extends:
  - spectral:oas
  name: Equinor — stormgeo api docs rules
  rule_count: 1
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 0
  slug: equinor-stormgeo-api-docs-spectral-rules
scopes:
- name: Equinor Scopes
  scope_count: 3
  slug: equinor-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 13.2
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 47.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.55
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -7.4
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 67.7
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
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
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 70.3
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 32.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: falling
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/equinor/equinor-2026-10-11T104250.png
security:
- kind: authentication
  name: Equinor Authentication
  slug: equinor-authentication
  summary_line: apiKey/oauth2 · 5 schemes
- kind: domain-security
  name: Equinor Domain Security
  slug: equinor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Equinor Vulnerability Disclosure
  slug: equinor-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: bluebook-table-a1
  slug: equinor-bluebook-table-a1
- name: ims-realtime-subscription
  slug: equinor-ims-realtime-subscription
- name: lookup-ims-tag
  slug: equinor-lookup-ims-tag
- name: query-alarms-and-events
  slug: equinor-query-alarms-and-events
- name: read-timeseries-data
  slug: equinor-read-timeseries-data
- name: stormgeo-location-forecast
  slug: equinor-stormgeo-location-forecast
- name: write-timeseries-data
  slug: equinor-write-timeseries-data
slug: equinor
tags:
- Company
- Energy
- Oil and Gas
- Renewables
- Norway
- Open Data
- Open Source
website: https://www.equinor.com/
---
