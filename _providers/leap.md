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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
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
  phrasing_intents:
  - id: listMeterBatchJobs
    intent: List meter upload jobs
    question: Which meter upload jobs have I run and what is their status?
  - id: createMeterBatchJob
    intent: Create meters in bulk
    question: How do I upload a batch of meters from a CSV or JSON file?
  - id: listMeterBatchJobsFilters
    intent: List filters for meter jobs
    question: What filters can I use to search my meter upload jobs?
  - id: getMeterBatchJob
    intent: Check a meter upload job's status
    question: Did my meter upload job succeed?
  - id: createSingleMeter
    intent: Create one meter
    question: How do I create a single meter on the platform?
  phrasing_ops: 5
  slug: leap-create-meters-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: Endpoints for group dispatches
  name: Leap Group Dispatches API
  phrasing_intents:
  - id: searchGroupDispatches
    intent: Search group dispatches
    question: Which group dispatches were issued for a market group over a date range?
  - id: deleteGroupDispatchWebhook
    intent: Remove the group dispatch webhook
    question: How do I stop dispatch notifications from being sent to a webhook?
  - id: getGroupDispatchWebhook
    intent: Get the group dispatch webhook URL
    question: What URL is registered to receive group dispatch webhooks?
  - id: createOrUpdateGroupDispatchWebhook
    intent: Set the group dispatch webhook URL
    question: How do I register a webhook to receive group dispatch notifications?
  - id: triggerTestGroupDispatchNotification
    intent: Send a test group dispatch notification
    question: Can I test my dispatch webhook by sending it a sample dispatch?
  phrasing_ops: 5
  slug: leap-group-dispatches-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The Meter Details API from Leap — 2 operation(s) for meter details.
  name: Leap Meter Details API
  phrasing_intents:
  - id: getMeterDetails
    intent: Get a meter's customer, utility and site
    question: Which customer and utility is a given meter assigned to?
  - id: searchMeterDetails
    intent: Search meters by customer, type or status
    question: How do I find all meters for a customer group?
  phrasing_ops: 2
  slug: leap-meter-details-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: Endpoints for meter dispatches
  name: Leap Meter Dispatches API
  phrasing_intents:
  - id: searchMeterDispatches
    intent: Search meter dispatches
    question: Which meter dispatches happened between two dates?
  - id: triggerCommunicationTestMeterDispatch
    intent: Trigger a meter communication test
    question: How do I test that my meters receive dispatches?
  - id: deleteMeterDispatchWebhook
    intent: Remove the meter dispatch webhook URL
    question: How do I stop meter dispatches from being sent to my webhook?
  - id: getMeterDispatchWebhook
    intent: Get the meter dispatch webhook URL
    question: Where is my webhook receiving meter dispatches?
  - id: createOrUpdateMeterDispatchWebhook
    intent: Set the meter dispatch webhook URL
    question: How do I register a webhook for meter dispatches?
  - id: triggerTestMeterDispatchNotification
    intent: Send a test meter dispatch notification
    question: How do I test that my webhook receives meter dispatches?
  phrasing_ops: 6
  slug: leap-meter-dispatches-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The meter enrollment API from Leap — 2 operation(s) for meter enrollment.
  name: Leap meter enrollment API
  phrasing_intents:
  - id: getMeterEnrollment
    intent: Get a meter's enrollment status
    question: Is a specific meter enrolled in a program and what does it need to do?
  - id: searchMeterEnrollments
    intent: Search meter enrollments
    question: Which meters in a transmission region are enrolled and need partner action?
  phrasing_ops: 2
  slug: leap-meter-enrollment-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The nominations API from Leap — 5 operation(s) for nominations.
  name: Leap Nominations API
  phrasing_intents:
  - id: getMeterNominationSuggestions
    intent: Get nomination suggestions for a meter
    question: What nominations does Leap suggest for a meter?
  - id: postMeterNominationSuggestions
    intent: Suggest nominations for a meter
    question: How do I suggest nominations for one meter?
  - id: deleteMeterNominationSuggestion
    intent: Delete a nomination suggestion
    question: Can I remove a nomination suggestion I no longer need?
  - id: postNominationSuggestions
    intent: Suggest nominations for many meters
    question: Can I suggest nominations for several meters at once?
  - id: searchNominationSuggestions
    intent: Search nomination suggestions
    question: Which nomination suggestions have been made across all meters?
  - id: searchNominations
    intent: Search actual nominations
    question: What nominations have been approved for my meters?
  phrasing_ops: 6
  slug: leap-nominations-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The performance API from Leap — 1 operation(s) for performance.
  name: Leap Performance API
  phrasing_intents:
  - id: postMonthlyUnresponsiveMetersPerformance
    intent: Diagnose unresponsive meters for a month
    question: Which meters failed to report for a given month?
  phrasing_ops: 1
  slug: leap-performance-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The provisional assets API from Leap — 2 operation(s) for provisional assets.
  name: Leap provisional assets API
  phrasing_intents:
  - id: listProvisionalAssets
    intent: List provisional assets from meter batch jobs
    question: Which provisional assets were created by my meter batch jobs?
  - id: listProvisionalAssetsFilters
    intent: List filters for provisional assets
    question: What filters can I use to narrow provisional assets?
  phrasing_ops: 2
  slug: leap-provisional-assets-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The revenue API from Leap — 8 operation(s) for revenue.
  name: Leap Revenue API
  phrasing_intents:
  - id: postCustomerSearchPeriodicAggregationSearch
    intent: Get revenue by customer
    question: How much revenue did each customer generate in a month?
  - id: postLoadTypeSearchPeriodicAggregationSearch
    intent: Get revenue by load type
    question: How do I see revenue broken down by load type?
  - id: postMarketGroupSearchPeriodicAggregationSearch
    intent: Get revenue by market group
    question: Which market groups made the most revenue?
  - id: postMeterSearchPeriodicAggregationSearch
    intent: Get revenue by meter
    question: How much revenue did each meter generate?
  - id: postUtilitySearchPeriodicAggregationSearch
    intent: Get revenue by utility
    question: Which utilities generated the most revenue?
  - id: getPeriodicReports
    intent: Get monthly revenue reports
    question: What monthly revenue reports exist for a date range?
  - id: getPeriodicReportVersions
    intent: List versions of a monthly revenue report
    question: What versions of a monthly revenue report exist?
  - id: getYearlyOverview
    intent: Get annual revenue data
    question: What was the total revenue for a year?
  phrasing_ops: 8
  slug: leap-revenue-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The webhooks API from Leap — 3 operation(s) for webhooks.
  name: Leap Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for event notifications?
  - id: createWebhook
    intent: Create a webhook
    question: How do I start receiving event notifications at my own URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop receiving event notifications for a webhook?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL or events of an existing webhook?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: Can I send a test event to my webhook to check it works?
  phrasing_ops: 5
  slug: leap-webhooks-api
- baseURL: https://api.leap.energy
  baseurl_source: declared
  description: The interval_data_upload API from Leap — 6 operation(s) for interval_data_upload.
  name: Leap Interval Data Upload API
  phrasing_intents:
  - id: listIntervalDataUploads
    intent: List interval data upload statuses
    question: Which interval data files have been uploaded to Leap?
  - id: listIntervalDataUploadErrors
    intent: List validation errors for an interval data upload
    question: What validation errors did Leap find in an uploaded interval file?
  - id: intervalDataPresignedUrl
    intent: Get a download link for an interval data file
    question: How do I download the interval data file I uploaded?
  - id: intervalDataFilePreview
    intent: Preview interval data from an upload
    question: Can I preview the interval data that was processed in an upload?
  - id: searchMissingIntervalData
    intent: Find missing interval data for meters
    question: Which intervals are missing for my meters in a given time window?
  - id: uploadIntervalData
    intent: Upload a load interval data file
    question: How do I upload a file of load interval data?
  phrasing_ops: 6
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
  delta: 0.0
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
  previous_composite: 56.1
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
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
  url: https://artifacts.apis.io/leap/skills/leap-manage-nominations.md
- name: leap-onboard-meters
  slug: leap-onboard-meters
  url: https://artifacts.apis.io/leap/skills/leap-onboard-meters.md
- name: leap-process-dispatch
  slug: leap-process-dispatch
  url: https://artifacts.apis.io/leap/skills/leap-process-dispatch.md
- name: leap-revenue-reporting
  slug: leap-revenue-reporting
  url: https://artifacts.apis.io/leap/skills/leap-revenue-reporting.md
- name: leap-subscribe-webhooks
  slug: leap-subscribe-webhooks
  url: https://artifacts.apis.io/leap/skills/leap-subscribe-webhooks.md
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
