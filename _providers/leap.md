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
  - sandbox
  trial: false
  try_now: false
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 23
  human_in_the_loop: 7
  name: Leap Agentic Access
  operation_count: 48
  slug: leap-agentic-access
  summary_line: 48 operations · 23 acting · 7 human-in-the-loop
api_count: 10
apis:
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The create meters API from Leap — 4 operation(s) for create meters.
  name: Leap create meters API
  slug: leap-create-meters-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: Endpoints for group dispatches
  name: Leap Group Dispatches API
  slug: leap-group-dispatches-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The Meter Details API from Leap — 2 operation(s) for meter details.
  name: Leap Meter Details API
  slug: leap-meter-details-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: Endpoints for meter dispatches
  name: Leap Meter Dispatches API
  slug: leap-meter-dispatches-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The meter enrollment API from Leap — 2 operation(s) for meter enrollment.
  name: Leap meter enrollment API
  slug: leap-meter-enrollment-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The nominations API from Leap — 5 operation(s) for nominations.
  name: Leap Nominations API
  slug: leap-nominations-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The performance API from Leap — 1 operation(s) for performance.
  name: Leap Performance API
  slug: leap-performance-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The provisional assets API from Leap — 2 operation(s) for provisional assets.
  name: Leap provisional assets API
  slug: leap-provisional-assets-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The revenue API from Leap — 8 operation(s) for revenue.
  name: Leap Revenue API
  slug: leap-revenue-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The webhooks API from Leap — 3 operation(s) for webhooks.
  name: Leap Webhooks API
  slug: leap-webhooks-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The interval_data_upload API from Leap — 6 operation(s) for interval_data_upload.
  name: Leap Interval Data Upload API
  slug: leap-interval-data-upload-api
artifact_total: 80
asyncapis:
- description: Leap delivers two independent webhook surfaces to partner-hosted HTTPS receivers. 1. The general webhook platform — connect-session and meter/enrollment lifecycle events, with subscriptions managed th
  name: Leap Webhook Events
  slug: leap-events-asyncapi
- description: ''
  name: Leap Webhooks
  slug: leap-webhooks
collections:
- collection_type: open
  name: create meters API
  slug: open-leap-create-meters-api
- collection_type: open
  name: create meters group-dispatches API
  slug: open-leap-group-dispatches-api
- collection_type: open
  name: create meters Meter Details API
  slug: open-leap-meter-details-api
- collection_type: open
  name: create meters meter-dispatches API
  slug: open-leap-meter-dispatches-api
- collection_type: open
  name: create meters meter enrollment API
  slug: open-leap-meter-enrollment-api
- collection_type: open
  name: create meters nominations API
  slug: open-leap-nominations-api
- collection_type: open
  name: create meters performance API
  slug: open-leap-performance-api
- collection_type: open
  name: create meters provisional assets API
  slug: open-leap-provisional-assets-api
- collection_type: open
  name: create meters revenue API
  slug: open-leap-revenue-api
- collection_type: open
  name: create meters webhooks API
  slug: open-leap-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/leap/agentic-access/leap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leap-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/leap/rules/leap-rules.yml
  title: ''
  type: Spectral
  url: rules/leap-rules.yml
- group: design
  href: https://artifacts.apis.io/leap/json-ld/leap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leap-context.jsonld
- group: design
  href: https://artifacts.apis.io/leap/vocabulary/leap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leap-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leap/asyncapi/leap-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leap-webhooks.yml
- group: design
  href: https://artifacts.apis.io/leap/errors/leap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/leap-error-codes.yml
- group: other
  href: https://artifacts.apis.io/leap/hosts/leap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leap-hosts.yml
- group: other
  href: https://artifacts.apis.io/leap/vendors/leap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leap-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.leap.energy/news
- group: other
  href: https://artifacts.apis.io/leap/capabilities/leap-capability-edges.yml
  title: Leap Business Capability Map
  type: CapabilityMap
  url: capabilities/leap-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/leap/overlays/leap-create-meters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leap-create-meters-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/leap/security/leap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leap.energy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.leap.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.leap.energy/docs/home
- group: docs
  title: ''
  type: APIReference
  url: https://developer.leap.energy/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.leap.energy/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.leap.energy/support/solutions
- group: company
  title: ''
  type: Blog
  url: https://www.leap.energy/blog
- group: start
  title: ''
  type: SignUp
  url: https://partner.leap.energy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leap.energy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leap.energy/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leap.energy/
- group: operate
  href: https://artifacts.apis.io/leap/changelog/leap-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/leap-changelog.yml
- group: operate
  href: https://artifacts.apis.io/leap/lifecycle/leap-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/leap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leap/lifecycle/leap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leap-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/leap/llms/leap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leap-llms.txt
- group: auth
  href: https://artifacts.apis.io/leap/authentication/leap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leap-authentication.yml
- group: design
  href: https://artifacts.apis.io/leap/conventions/leap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leap-conventions.yml
- group: design
  href: https://artifacts.apis.io/leap/errors/leap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/leap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/leap/errors/leap-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/leap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/leap/conformance/leap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leap-conformance.yml
- group: start
  href: https://artifacts.apis.io/leap/sandbox/leap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/leap-sandbox.yml
- group: design
  href: https://artifacts.apis.io/leap/data-model/leap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leap-data-model.yml
- group: design
  href: https://artifacts.apis.io/leap/asyncapi/leap-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/leap-events-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/leap/asyncapi/leap-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/leap-events-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/leap/mcp/leap-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/leap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/leap/well-known/leap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leap-well-known.yml
- group: design
  href: https://artifacts.apis.io/leap/components/leap-components.yml
  title: ''
  type: Components
  url: components/leap-components.yml
- group: agent
  href: https://artifacts.apis.io/leap/skills/leap-onboard-meters.md
  title: ''
  type: AgentSkill
  url: skills/leap-onboard-meters.md
- group: agent
  href: https://artifacts.apis.io/leap/skills/leap-process-dispatch.md
  title: ''
  type: AgentSkill
  url: skills/leap-process-dispatch.md
- group: agent
  href: https://artifacts.apis.io/leap/skills/leap-subscribe-webhooks.md
  title: ''
  type: AgentSkill
  url: skills/leap-subscribe-webhooks.md
- group: agent
  href: https://artifacts.apis.io/leap/skills/leap-revenue-reporting.md
  title: ''
  type: AgentSkill
  url: skills/leap-revenue-reporting.md
- group: agent
  href: https://artifacts.apis.io/leap/skills/leap-manage-nominations.md
  title: ''
  type: AgentSkill
  url: skills/leap-manage-nominations.md
- group: commercial
  href: https://artifacts.apis.io/leap/terms/leap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leap/privacy/leap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leap/eligibility/leap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leap/ai-preferences/leap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leap/data-license/leap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leap-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Documentation pages return HTTP 429 rate limiting and no OpenAPI spec could be retrieved.
  evidence:
  - status: 404
    url: https://api.leap.energy/openapi.json
  - status: 404
    url: https://developer.leap.energy/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Leap is a San Francisco-based energy software company that lets technology brands build and scale virtual power plants (VPPs). Its platform aggregates distributed energy resources — residential and commercial battery storage, smart thermostats and heat pumps, and EV charging — and gives them a single point of integration into wholesale electricity markets and utility grid-service programs across CAISO, NYISO and other regions. Leap exposes a universal REST API covering meter onboarding and bulk creation, utility data authorization (Leap Connect), enrollment and participation management, market nominations and bidding, real-time dispatch delivery over webhooks or polling, event performance and interval data, and revenue settlement reporting. Partners authenticate with environment-scoped bearer API keys against separate staging and production hosts, and Leap publishes OpenAPI definitions, a dated changelog, an llms.txt index and a public status page.
image: https://www.leap.energy/favicon.ico
json_schemas:
- name: CommunicationTestMeterDispatchRequest
  property_count: 7
  slug: leap-communication-test-meter-dispatch-request
- name: CommunicationTestMeterDispatchResponse
  property_count: 9
  slug: leap-communication-test-meter-dispatch-response
- name: CreateAssetRequest
  property_count: 2
  slug: leap-create-asset-request
- name: CreateMeterBatchJobRequest
  property_count: 1
  slug: leap-create-meter-batch-job-request
- name: GetIntervalDataFilePreviewResponse
  property_count: 6
  slug: leap-get-interval-data-file-preview-response
- name: getMeterNominationSuggestions_200_response_suggestions_inner
  property_count: 10
  slug: leap-get-meter-nomination-suggestions-200-response-suggestions-inner
- name: GetUploadIngestionErrorsResponse
  property_count: 4
  slug: leap-get-upload-ingestion-errors-response
- name: GetUploadsResponse
  property_count: 2
  slug: leap-get-uploads-response
- name: IngestionResponse
  property_count: 1
  slug: leap-ingestion-response
- name: JobAndAssets
  property_count: 11
  slug: leap-job-and-assets
- name: ListMeterDetailsResponse
  property_count: 2
  slug: leap-list-meter-details-response
- name: ListProvisionalAssetsFiltersResponse
  property_count: 1
  slug: leap-list-provisional-assets-filters-response
- name: ListProvisionalAssetsResponse
  property_count: 2
  slug: leap-list-provisional-assets-response
- name: MeterDetailsResponse
  property_count: 18
  slug: leap-meter-details-response
- name: MeterEnrollmentResponse
  property_count: 15
  slug: leap-meter-enrollment-response
- name: MeterFilterRequest
  property_count: 18
  slug: leap-meter-filter-request
- name: MeterJobFiltersResponse
  property_count: 1
  slug: leap-meter-job-filters-response
- name: MonthlyUnresponsiveMetersRequest
  property_count: 12
  slug: leap-monthly-unresponsive-meters-request
- name: MonthlyUnresponsiveMetersResponse
  property_count: 4
  slug: leap-monthly-unresponsive-meters-response
- name: PagedJobs
  property_count: 2
  slug: leap-paged-jobs
- name: PeriodicMarketGroupAggregationResponse
  property_count: 2
  slug: leap-periodic-market-group-aggregation-response
- name: PeriodicMeterAggregationResponse
  property_count: 2
  slug: leap-periodic-meter-aggregation-response
- name: PeriodicReportResponse
  property_count: 20
  slug: leap-periodic-report-response
- name: PeriodicSearchAggregationRequest
  property_count: 8
  slug: leap-periodic-search-aggregation-request
- name: PeriodicUtilityAggregationResponse
  property_count: 2
  slug: leap-periodic-utility-aggregation-response
- name: postMeterNominationSuggestions_request_inner
  property_count: 4
  slug: leap-post-meter-nomination-suggestions-request-inner
- name: postNominationSuggestions_request_inner_1
  property_count: 5
  slug: leap-post-nomination-suggestions-request-inner-1
- name: postNominationSuggestions_request_inner
  property_count: 5
  slug: leap-post-nomination-suggestions-request-inner
- name: ProvisionalAsset
  property_count: 7
  slug: leap-provisional-asset
- name: SearchGroupDispatchEventRequest
  property_count: 7
  slug: leap-search-group-dispatch-event-request
- name: SearchGroupDispatchEventResponse
  property_count: 2
  slug: leap-search-group-dispatch-event-response
- name: SearchMeterDispatchEventRequest
  property_count: 7
  slug: leap-search-meter-dispatch-event-request
- name: SearchMeterDispatchEventResponse
  property_count: 2
  slug: leap-search-meter-dispatch-event-response
- name: searchMeterEnrollments_200_response
  property_count: 2
  slug: leap-search-meter-enrollments-200-response
- name: SearchMissingIntervalDataRequest
  property_count: 8
  slug: leap-search-missing-interval-data-request
- name: SearchMissingIntervalDataResponse
  property_count: 2
  slug: leap-search-missing-interval-data-response
- name: searchNominationSuggestions_request
  property_count: 8
  slug: leap-search-nomination-suggestions-request
- name: searchNominations_request
  property_count: 7
  slug: leap-search-nominations-request
- name: SuccessResponse
  property_count: 1
  slug: leap-success-response
- name: TestWebhookResponse
  property_count: 4
  slug: leap-test-webhook-response
- name: WebhookGroupDispatchIntegrationTestRequest
  property_count: 1
  slug: leap-webhook-group-dispatch-integration-test-request
- name: WebhookIntegrationTestResponse
  property_count: 6
  slug: leap-webhook-integration-test-response
- name: WebhookListResponse
  property_count: 1
  slug: leap-webhook-list-response
- name: WebhookMeterDispatchIntegrationTestRequest
  property_count: 1
  slug: leap-webhook-meter-dispatch-integration-test-request
- name: WebhookResponse
  property_count: 1
  slug: leap-webhook-response
- name: Webhook
  property_count: 2
  slug: leap-webhook
- name: YearlyOverview
  property_count: 5
  slug: leap-yearly-overview
jsonld:
- class_count: 120
  name: Leap Context
  property_count: 244
  slug: leap-context
layout: provider
modified: '2026-07-19'
name: Leap
nav: Providers
network: true
overview: 'Leap publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including create meters API, Group Dispatches API, Meter Details API, and 8 more. Tagged areas include Company, Energy, Electricity, Virtual Power Plant, and Demand Response.


  The Leap catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Leap''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 43 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Leap API Rules
  rule_count: 65
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 9
  slug: leap-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.2
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.12
  coverage:
    artifact_dirs: 45
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 79.8
    developer_ergonomics: 57.6
    discoverability: 80.4
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/leap/leap-2026-07-25T224743.png
security:
- kind: authentication
  name: Leap Authentication
  slug: leap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Leap Domain Security
  slug: leap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: leap-manage-nominations
  slug: leap-manage-nominations
- name: leap-onboard-meters
  slug: leap-onboard-meters
- name: leap-process-dispatch
  slug: leap-process-dispatch
- name: leap-revenue-reporting
  slug: leap-revenue-reporting
- name: leap-subscribe-webhooks
  slug: leap-subscribe-webhooks
slug: leap
tags:
- Company
- Energy
- Electricity
- Virtual Power Plant
- Demand Response
- Distributed Energy Resources
- Grid Services
- Energy Markets
- Battery Storage
- EV Charging
- Smart Buildings
- Metering
- Webhook
- Climate Tech
website: https://www.leap.energy/
---
