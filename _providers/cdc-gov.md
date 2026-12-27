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
    error_semantics: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Cdc Agentic Access
  operation_count: 33
  slug: cdc-agentic-access
  summary_line: 33 operations · 20 acting
api_count: 12
apis:
- description: API for the DIBBs eCR Refiner tool providing user and configuration management.
  name: DIBBs eCR Refiner API
  slug: dibbs-ecr-refiner
- description: The CDC WONDER (Wide-ranging Online Data for Epidemiologic Research) API enables automated data queries in XML format over HTTP. Supports access to online databases covering mortality, natality, cance
  name: CDC WONDER API
  slug: cdc-wonder-api
- description: Allows querying of data from the CDC National Environmental Public Health Tracking Network. Returns JSON-formatted responses covering environmental health indicators such as air quality, water quality
  name: CDC Environmental Public Health Tracking Network API
  slug: cdc-environmental-public-health-tracking-network-api
- description: Enables CDC to offer web content to other sites and applications. Provides structured access to CDC health content including articles, health topics, media, and tools in JSON and XML formats for syndi
  name: CDC Content Syndication API
  slug: cdc-content-syndication-api
- description: 'The Public Health Information Network Vocabulary Access and Distribution System (PHIN VADS) is a web-based enterprise vocabulary system for accessing, searching, and distributing vocabularies used in '
  name: PHIN VADS API
  slug: phin-vads-api
- description: PLACES (Population Level Analysis and Community Estimates) provides model-based small-area estimates for chronic disease risk factors, health outcomes, and prevention practices for counties, ZCTAs, ce
  name: CDC PLACES / 500 Cities API
  slug: cdc-places-api
- description: 'The National Notifiable Diseases Surveillance System (NNDSS) and Morbidity and Mortality Weekly Report (MMWR) tables are published as Socrata datasets on data.cdc.gov, providing weekly and historical '
  name: CDC NNDSS / MMWR Socrata Data
  slug: cdc-tb-nndss-socrata
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The app-notifications API from CDC — 1 operation(s) for app-notifications.
  name: CDC App Notifications API
  slug: cdc-gov-app-notifications-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The code-systems API from CDC — 1 operation(s) for code-systems.
  name: CDC Code Systems API
  slug: cdc-gov-code-systems-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The conditions API from CDC — 2 operation(s) for conditions.
  name: CDC Conditions API
  slug: cdc-gov-conditions-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The configurations API from CDC — 15 operation(s) for configurations.
  name: CDC Configurations API
  slug: cdc-gov-configurations-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The events API from CDC — 2 operation(s) for events.
  name: CDC Events API
  slug: cdc-gov-events-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The Query API from CDC — 1 operation(s) for query.
  name: CDC Query API
  slug: cdc-gov-query-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The Query Connector API OpenAPI 3.0 API from CDC — 1 operation(s) for query connector api openapi 3.0.
  name: CDC Query Connector API OpenAPI 3.0 API
  slug: cdc-gov-query-connector-api-openapi-3-0-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The releases API from CDC — 1 operation(s) for releases.
  name: CDC Releases API
  slug: cdc-gov-releases-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The simulator API from CDC — 3 operation(s) for simulator.
  name: CDC Simulator API
  slug: cdc-gov-simulator-api
- baseURL: https://wonder.cdc.gov/controller/datarequest
  baseurl_source: declared
  description: The user API from CDC — 1 operation(s) for user.
  name: CDC User API
  slug: cdc-gov-user-api
artifact_total: 54
collections:
- collection_type: open
  name: DIBBs eCR Refiner app-notifications API
  slug: open-cdc-app-notifications-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications code-systems API
  slug: open-cdc-code-systems-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications conditions API
  slug: open-cdc-conditions-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications configurations API
  slug: open-cdc-configurations-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications events API
  slug: open-cdc-events-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications Query API
  slug: open-cdc-query-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications Query Connector API OpenAPI 3.0 API
  slug: open-cdc-query-connector-api-openapi-3-0-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications releases API
  slug: open-cdc-releases-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications simulator API
  slug: open-cdc-simulator-api
- collection_type: open
  name: DIBBs eCR Refiner app-notifications user API
  slug: open-cdc-user-api
common:
- group: agent
  href: https://artifacts.apis.io/cdc-gov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/cdc-gov/changelog/cdc-gov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cdc-gov-changelog.yml
- group: design
  href: https://artifacts.apis.io/cdc-gov/rules/cdc-gov-rules.yml
  title: ''
  type: Spectral
  url: rules/cdc-gov-rules.yml
- group: design
  href: https://artifacts.apis.io/cdc-gov/json-ld/cdc-gov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cdc-gov-context.jsonld
- group: design
  href: https://artifacts.apis.io/cdc-gov/vocabulary/cdc-gov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cdc-gov-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cdc-gov/data-model/cdc-gov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cdc-gov-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cdc-gov/authentication/cdc-gov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cdc-gov-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socrata.com
- group: design
  href: https://artifacts.apis.io/cdc-gov/lifecycle/cdc-gov-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cdc-gov-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cdc-gov/errors/cdc-gov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cdc-gov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cdc-gov/conformance/cdc-gov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cdc-gov-conformance.yml
- group: other
  href: https://artifacts.apis.io/cdc-gov/hosts/cdc-gov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cdc-gov-hosts.yml
- group: other
  href: https://artifacts.apis.io/cdc-gov/vendors/cdc-gov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cdc-gov-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.socrata.com/blog/2014/10/08/webinar-wrap-getting-started-civic-application-development.html
- group: auth
  href: https://artifacts.apis.io/cdc-gov/security/cdc-gov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cdc-gov-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cdc-gov/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/cdc-gov/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cdc-gov/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.cdc.gov/
- group: agent
  href: https://artifacts.apis.io/cdc-gov/agentic-access/cdc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cdc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cdc-gov/security/cdc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cdc-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://open.cdc.gov/apis.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CDCgov
- group: auth
  title: ''
  type: Authentication
  url: https://dev.socrata.com/docs/app-tokens.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cdc.gov/other/policies.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cdc.gov/other/privacy.html
- group: other
  title: ''
  type: Licensing
  url: https://www.cdc.gov/other/policies.html#linking
- group: docs
  title: ''
  type: Documentation
  url: https://tools.cdc.gov/api/docs/info.aspx
- group: docs
  title: ''
  type: APIReference
  url: https://wonder.cdc.gov/wonder/help/wonder-api.html
- group: other
  href: https://artifacts.apis.io/cdc-gov/privacy/cdc-gov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cdc-gov-privacy-policy.yml
coverage:
  checked: '2026-12-09'
  detail: CDC provides HTML documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract was found.
  evidence:
  - status: 200
    url: https://wonder.cdc.gov/wonder/help/wonder-api.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: The US Centers for Disease Control and Prevention (CDC) provides a suite of public APIs for accessing disease surveillance data, vaccination rates, health statistics, environmental public health tracking, and public health datasets. Key offerings include the CDC WONDER API for querying mortality and disease databases, the Open Data API powered by Socrata for thousands of datasets across categories such as flu vaccinations, STDs, injury, and NCHS statistics, the Environmental Public Health Tracking Network API for environmental health data, and the PHIN VADS vocabulary service for public health terminology.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cdc.png
json_schemas:
- name: Body_discoverConfigurations
  property_count: 1
  slug: cdc-gov-body-discover-configurations
- name: Body_uploadEcr
  property_count: 2
  slug: cdc-gov-body-upload-ecr
- name: CodeSystemsReponse
  property_count: 4
  slug: cdc-gov-code-systems-reponse
- name: ConfigurationCustomCodeResponse
  property_count: 4
  slug: cdc-gov-configuration-custom-code-response
- name: CustomCodeUploadEventResponse
  property_count: 4
  slug: cdc-gov-custom-code-upload-event-response
- name: DiscoveredConfigurationsResponse
  property_count: 1
  slug: cdc-gov-discovered-configurations-response
- name: EventsResponse
  property_count: 3
  slug: cdc-gov-events-response
- name: GetConditionResponse
  property_count: 5
  slug: cdc-gov-get-condition-response
- name: GetConditionsResponse
  property_count: 2
  slug: cdc-gov-get-conditions-response
- name: GetConfigurationResponse
  property_count: 19
  slug: cdc-gov-get-configuration-response
- name: ReleasesResponse
  property_count: 1
  slug: cdc-gov-releases-response
- name: SectionUpdateInput
  property_count: 6
  slug: cdc-gov-section-update-input
- name: SimulatorUploadResponse
  property_count: 6
  slug: cdc-gov-simulator-upload-response
- name: UpdateCustomCodeInput
  property_count: 6
  slug: cdc-gov-update-custom-code-input
- name: UpdateUserNotificationsRequest
  property_count: 1
  slug: cdc-gov-update-user-notifications-request
- name: UploadCustomCodesPreviewResponse
  property_count: 4
  slug: cdc-gov-upload-custom-codes-preview-response
- name: UploadCustomCodesResponse
  property_count: 4
  slug: cdc-gov-upload-custom-codes-response
- name: UserResponse
  property_count: 4
  slug: cdc-gov-user-response
jsonld:
- class_count: 67
  name: Cdc Gov Context
  property_count: 107
  slug: cdc-gov-context
layout: provider
modified: '2026-06-13'
name: CDC
nav: Providers
network: true
overview: 'CDC publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including App Notifications API, Code Systems API, Conditions API, and 14 more. Tagged areas include Public Health, Disease Surveillance, Vaccination, Health Statistics, and Government.


  The CDC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CDC''s developer surface includes changelog, authentication, getting-started guide, developer portal, GitHub presence, documentation, API reference, and 23 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 35
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: CDC API Rules
  rule_count: 48
  severity_counts:
    error: 34
    hint: 0
    info: 9
    warn: 5
  slug: cdc-gov-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.06
      facet: regulatory
      mean: 13.3
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.62
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 55.1
    discoverability: 62.5
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cdc-gov/cdc-2026-06-20T174105.png
security:
- kind: authentication
  name: CDC Authentication
  slug: cdc-gov-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cdc Domain Security
  slug: cdc-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: domain-security
  name: CDC Domain Security
  slug: cdc-gov-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: cdc-gov
tags:
- Public Health
- Disease Surveillance
- Vaccination
- Health Statistics
- Government
- Open Data
- Environmental Health
- Mortality
- CDC WONDER
- Epidemiology
- Federal Government
- Healthcare
- Socrata
- WONDER
website: https://www.cdc.gov/
---
