---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: AccuLynx Agentic Access
  operation_count: 127
  slug: acculynx-agentic-access
  summary_line: 127 operations · 38 acting
api_count: 2
apis:
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: The accuLynxCommon API from AccuLynx — 5 operation(s) for acculynxcommon.
  name: AccuLynx Accu Lynx Common API
  phrasing_intents:
  - id: getAccuLynxUnitsOfMeasure
    intent: List units of measure
    question: What units of measure does AccuLynx support for product weights and sizes?
  - id: getAccuLynxCountries
    intent: List supported countries
    question: Which countries does AccuLynx support?
  - id: getAccuLynxCountry
    intent: Get a supported country
    question: What states are in a particular country?
  - id: getAccuLynxStates
    intent: List states in a country
    question: What states are available in a given country?
  - id: getAccuLynxState
    intent: Get a state in a country
    question: Can I look up one state by its ID within a country?
  phrasing_ops: 5
  slug: acculynx-acculynxcommon-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage company calendars and their appointments.
  name: AccuLynx Calendar API
  phrasing_intents:
  - id: getCalendars
    intent: List a location's calendars
    question: Which calendars are set up for my location?
  - id: getAppointments
    intent: List appointments on a calendar
    question: What appointments are scheduled on a calendar between two dates?
  - id: getAppointmentById
    intent: Get one appointment's details
    question: What are the details of a single appointment on a calendar?
  phrasing_ops: 3
  slug: acculynx-calendar-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage company-level configuration, including job file settings, lead sources, workflow milestones, account types, and payment methods.
  name: AccuLynx Company API
  phrasing_intents:
  - id: getCompanySettings
    intent: Get company settings
    question: What settings are configured for my company location?
  - id: getCompanySettingsCustomFields
    intent: List custom field definitions
    question: What custom fields are defined for contacts and jobs?
  - id: getCompanyDocumentFolders
    intent: List document folders
    question: What document folders are set up for the company?
  - id: getInsuranceCompanies
    intent: List insurance companies
    question: Which insurance companies are configured for the company?
  - id: getCompanySettingsJobSettingsJobCategories
    intent: List job categories
    question: What job categories are defined for the company?
  - id: getPhotoVideoTags
    intent: List photo and video tags
    question: What photo and video tags are available?
  - id: getCompanySettingsJobSettingsTradeTypes
    intent: List trade types
    question: What trade types are configured for the company?
  - id: getCompanySettingsJobSettingsWorkTypes
    intent: List work types
    question: What work types are defined for the company?
  phrasing_ops: 17
  slug: acculynx-company-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage contacts and their associated phone numbers, email addresses, notes, logs, and job relationships.
  name: AccuLynx Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts
    question: How do I list all the contacts in my company?
  - id: postContacts
    intent: Create a contact
    question: How do I add a new contact with a company name and job title?
  - id: getContactTypes
    intent: List contact types
    question: What contact types are available for my company?
  - id: postContactSearch
    intent: Search contacts by name and date range
    question: How do I find contacts created between two dates?
  - id: getContact
    intent: Get a contact by ID
    question: How do I look up one contact's details by ID?
  - id: getContactCustomFields
    intent: List a contact's custom fields
    question: How do I see all the custom fields set on a contact?
  - id: PutContactCustomFields
    intent: Update many custom fields on a contact
    question: How do I update several custom field values on a contact at once?
  - id: getContactCustomFieldById
    intent: Get one custom field on a contact
    question: How do I read a single custom field value for a contact?
  phrasing_ops: 18
  slug: acculynx-contacts-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Verify API availability and connectivity.
  name: AccuLynx Diagnostics API
  phrasing_intents:
  - id: getPing
    intent: Check that the API server is responsive
    question: Is the AccuLynx API server up and responding right now?
  phrasing_ops: 1
  slug: acculynx-diagnostics-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage estimates and their sections and line items.
  name: AccuLynx Estimates API
  phrasing_intents:
  - id: getEstimates
    intent: List estimates for the current location
    question: What estimates have been created at my current location?
  - id: getEstimateById
    intent: Get one estimate
    question: How do I pull up a single estimate by its ID?
  - id: getEstimateSections
    intent: List sections of an estimate
    question: What sections make up a given estimate?
  - id: getEstimateSectionById
    intent: Get one section of an estimate
    question: How do I read a single section of an estimate?
  - id: getEstimateSectionItems
    intent: List items in an estimate section
    question: What line items are in a particular section of an estimate?
  - id: getEstimateSectionItem
    intent: Get one item in an estimate section
    question: How do I read a single line item inside an estimate section?
  phrasing_ops: 6
  slug: acculynx-estimates-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage financial records, worksheets, worksheet items, and amendments for a job.
  name: AccuLynx Financials API
  phrasing_intents:
  - id: getFinancialsByFinancialId
    intent: Get a financial record
    question: Can I fetch a financial record with its worksheet and amendments?
  - id: getWorksheetAmendmentsById
    intent: List amendments on a financial
    question: Which amendments have been made to a financial record?
  - id: getWorksheetAmendmentById
    intent: Get one financial amendment
    question: Can I read a single amendment on a financial record?
  - id: getWorksheetById
    intent: Get a financial's worksheet
    question: Can I pull the worksheet for a financial record?
  - id: postWorksheetSectionItem
    intent: Add an item to a financial worksheet
    question: How do I add a line item to a worksheet?
  phrasing_ops: 5
  slug: acculynx-financials-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage invoice records.
  name: AccuLynx Invoices API
  phrasing_intents:
  - id: getInvoiceById
    intent: Get an invoice
    question: Can I fetch one invoice by its ID?
  phrasing_ops: 1
  slug: acculynx-invoices-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage jobs and their associated data, including address, contacts, custom fields, financials, history, insurance, measurements, messages, milestones, payments, and representatives.
  name: AccuLynx Jobs API
  phrasing_intents:
  - id: getJobs
    intent: List jobs
    question: How do I list all jobs in a date range?
  - id: createJob
    intent: Create a new job
    question: How do I create a new job from a contact?
  - id: getJobExternalReferences
    intent: Get external references for a job
    question: How do I find the project a job is linked to in an external system?
  - id: postCreateJobExternalReference
    intent: Link a job to an external project
    question: How do I link an AccuLynx job to a project in another system?
  - id: searchJobs
    intent: Search jobs by text or location
    question: How do I find jobs that mention a keyword?
  - id: getJob
    intent: Get a job's details
    question: How do I view the details of one job?
  - id: getAccountingIntegrationsSyncChangesForJob
    intent: Check a job's accounting sync status
    question: Has the accounting integration synced changes for this job?
  - id: putJobLocationAddress
    intent: Update a job's address
    question: How do I update the address on a job?
  phrasing_ops: 52
  slug: acculynx-jobs-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage lead records and their history.
  name: AccuLynx Leads API
  phrasing_intents:
  - id: getLeadHistory
    intent: Get the action history for a lead
    question: What has happened to a lead over time?
  phrasing_ops: 1
  slug: acculynx-leads-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage scheduled report instances and their recipients.
  name: AccuLynx Reports API
  phrasing_intents:
  - id: getReportsByInstanceInstanceRunsByScheduleId
    intent: List runs of a scheduled report
    question: How do I see every time a scheduled report has run?
  - id: getReportLatestInstance
    intent: Get the latest run of a scheduled report
    question: What was the most recent result of a scheduled report?
  - id: getReportByInstanceId
    intent: Get a scheduled report run
    question: How do I fetch one specific run of a scheduled report?
  - id: getReportsRecipientsByInstanceId
    intent: List recipients of a scheduled report run
    question: Who received a scheduled report run?
  - id: getReportInstaceRecipientById
    intent: Get one recipient of a scheduled report run
    question: How do I look up a single recipient of a scheduled report run?
  phrasing_ops: 5
  slug: acculynx-reports-api
- baseURL: https://api.acculynx.com/webhooks/v2
  baseurl_source: declared
  description: Subscription related endpoints
  name: AccuLynx Subscriptions API
  phrasing_intents:
  - id: getSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up for my company?
  - id: postSubscription
    intent: Create a webhook subscription
    question: How do I get webhook events sent to my server when a customer is added?
  - id: getSubscription
    intent: Get a webhook subscription
    question: What topics and status does a specific webhook subscription have?
  - id: updateSubscription
    intent: Update a webhook subscription
    question: Can I change the technical contact email on an existing webhook subscription?
  - id: deleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop webhook events from being sent to a URL I no longer use?
  - id: postSendTestEvent
    intent: Send a test event to a webhook
    question: How can I check that my webhook endpoint is receiving events?
  phrasing_ops: 6
  slug: acculynx-subscriptions-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage insurance supplement claims and their associated items and notations.
  name: AccuLynx Supplements API
  phrasing_intents:
  - id: getFinancialsSupplementsForCompany
    intent: List supplements for a job
    question: Which supplements were added to a job?
  - id: getSupplementById
    intent: Get a supplement
    question: What is in a particular supplement?
  - id: getFinancialsSupplementItemCollection
    intent: List items in a supplement
    question: What items make up a supplement?
  - id: getFinancialsSupplementNotationCollection
    intent: List notations on a supplement
    question: What notes are on a supplement?
  phrasing_ops: 4
  slug: acculynx-supplements-api
- baseURL: https://api.acculynx.com/webhooks/v2
  baseurl_source: declared
  description: Topics related endpoints
  name: AccuLynx Topics API
  phrasing_intents:
  - id: getTopics
    intent: List webhook topics
    question: Which webhook topics can I subscribe to?
  phrasing_ops: 1
  slug: acculynx-topics-api
- baseURL: https://api.acculynx.com/api/v2
  baseurl_source: declared
  description: Manage user accounts within the company.
  name: AccuLynx Users API
  phrasing_intents:
  - id: getUsers
    intent: List company users
    question: Who are the users in my company?
  - id: getUser
    intent: Get a company user
    question: What are the details of one user?
  phrasing_ops: 2
  slug: acculynx-users-api
- baseURL: https://api.acculynx.com/webhooks/v2
  baseurl_source: declared
  description: The Webhooks API API from AccuLynx — 0 operation(s) for webhooks api.
  name: AccuLynx Webhooks API
  slug: acculynx-webhooks-api-api
artifact_total: 84
asyncapis:
- description: ''
  name: Acculynx Webhooks
  slug: acculynx-webhooks
common:
- group: design
  href: https://artifacts.apis.io/acculynx/conventions/acculynx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/acculynx-conventions.yml
- group: auth
  href: https://artifacts.apis.io/acculynx/well-known/acculynx-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/acculynx-status-security.txt
- group: build
  href: https://artifacts.apis.io/acculynx/packages/acculynx-packages.yml
  title: ''
  type: SDKs
  url: packages/acculynx-packages.yml
- group: build
  href: https://artifacts.apis.io/acculynx/packages/acculynx-packages.yml
  title: ''
  type: Packages
  url: packages/acculynx-packages.yml
- group: agent
  href: https://artifacts.apis.io/acculynx/agentic-access/acculynx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acculynx-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/acculynx/rate-limits/acculynx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acculynx-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/acculynx/rules/acculynx-rules.yml
  title: ''
  type: Spectral
  url: rules/acculynx-rules.yml
- group: design
  href: https://artifacts.apis.io/acculynx/json-ld/acculynx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acculynx-context.jsonld
- group: design
  href: https://artifacts.apis.io/acculynx/vocabulary/acculynx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acculynx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acculynx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acculynx/asyncapi/acculynx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/acculynx-webhooks.yml
- group: design
  href: https://artifacts.apis.io/acculynx/data-model/acculynx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/acculynx-data-model.yml
- group: design
  href: https://artifacts.apis.io/acculynx/errors/acculynx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acculynx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acculynx/conformance/acculynx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acculynx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acculynx/llms/acculynx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acculynx-llms.txt
- group: agent
  href: https://artifacts.apis.io/acculynx/well-known/acculynx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acculynx-well-known.yml
- group: other
  href: https://artifacts.apis.io/acculynx/hosts/acculynx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acculynx-hosts.yml
- group: other
  href: https://artifacts.apis.io/acculynx/vendors/acculynx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acculynx-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.acculynx.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.acculynx.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.acculynx.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.acculynx.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.acculynx.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AccuLynx
- group: auth
  href: https://artifacts.apis.io/acculynx/authentication/acculynx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acculynx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acculynx/security/acculynx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acculynx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acculynx.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://acculynx.com/demonstration-request/
- group: commercial
  title: ''
  type: Pricing
  url: https://acculynx.com/pricing-request/
- group: company
  title: ''
  type: Blog
  url: https://acculynx.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://acculynx.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acculynx.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/acculynx/privacy/acculynx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acculynx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acculynx/compliance/acculynx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/acculynx-compliance.yml
coverage:
  checked: '2026-10-28'
  detail: The provider’s website offers only HTML pages without any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://acculynx.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: AccuLynx provides a cloud‑based roofing CRM and business management platform that helps roofing contractors manage sales pipelines, production, finance, crew coordination, and customer relationships. The SaaS solution includes mobile field apps, integrated payment processing, document automation, and extensive reporting, targeting the construction and roofing industry.
image: https://acculynx.com/wp-content/uploads/2020/06/AcculynxLogoStack-RGB-1.png
json_schemas:
- name: calendarCollection
  property_count: 4
  slug: acculynx-calendar-collection
- name: calendarEvent
  property_count: 11
  slug: acculynx-calendar-event
- name: calendarSearchEventCollection
  property_count: 4
  slug: acculynx-calendar-search-event-collection
- name: companyAccountType
  property_count: 4
  slug: acculynx-company-account-type
- name: companySettings
  property_count: 4
  slug: acculynx-company-settings
- name: companyUserCollection
  property_count: 4
  slug: acculynx-company-user-collection
- name: companyUser
  property_count: 11
  slug: acculynx-company-user
- name: contactJobCollection
  property_count: 4
  slug: acculynx-contact-job-collection
- name: contactPost
  property_count: 12
  slug: acculynx-contact-post
- name: contact
  property_count: 13
  slug: acculynx-contact
- name: contactSearchPost
  property_count: 5
  slug: acculynx-contact-search-post
- name: countryCollection
  property_count: 1
  slug: acculynx-country-collection
- name: country
  property_count: 4
  slug: acculynx-country
- name: customField
  property_count: 8
  slug: acculynx-custom-field
- name: date
  property_count: 1
  slug: acculynx-date
- name: estimateCollection
  property_count: 4
  slug: acculynx-estimate-collection
- name: estimateItemCollection
  property_count: 1
  slug: acculynx-estimate-item-collection
- name: estimateItem
  property_count: 19
  slug: acculynx-estimate-item
- name: estimate
  property_count: 16
  slug: acculynx-estimate
- name: estimateSectionCollection
  property_count: 1
  slug: acculynx-estimate-section-collection
- name: estimateSection
  property_count: 12
  slug: acculynx-estimate-section
- name: financials
  property_count: 8
  slug: acculynx-financials
- name: idPost
  property_count: 1
  slug: acculynx-id-post
- name: invoice
  property_count: 16
  slug: acculynx-invoice
- name: jobContact
  property_count: 5
  slug: acculynx-job-contact
- name: jobMeasurementsPostFiles
  property_count: 11
  slug: acculynx-job-measurements-post-files
- name: jobPhotoVideoFormPost
  property_count: 6
  slug: acculynx-job-photo-video-form-post
- name: jobPost
  property_count: 8
  slug: acculynx-job-post
- name: job
  property_count: 18
  slug: acculynx-job
- name: leadActionCollection
  property_count: 1
  slug: acculynx-lead-action-collection
- name: leadSourceChild
  property_count: 4
  slug: acculynx-lead-source-child
- name: leadSource
  property_count: 4
  slug: acculynx-lead-source
- name: leadSourcesCollection
  property_count: 4
  slug: acculynx-lead-sources-collection
- name: paymentReceived
  property_count: 6
  slug: acculynx-payment-received
- name: phoneNumber
  property_count: 7
  slug: acculynx-phone-number
- name: reportInstanceCollection
  property_count: 4
  slug: acculynx-report-instance-collection
- name: reportInstanceRecipientCollection
  property_count: 4
  slug: acculynx-report-instance-recipient-collection
- name: reportInstanceRecipient
  property_count: 5
  slug: acculynx-report-instance-recipient
- name: reportInstance
  property_count: 4
  slug: acculynx-report-instance
- name: stateCollection
  property_count: 1
  slug: acculynx-state-collection
- name: state
  property_count: 4
  slug: acculynx-state
- name: subscriptionBodyPost
  property_count: 4
  slug: acculynx-subscription-body-post
- name: subscriptionBodyPut
  property_count: 2
  slug: acculynx-subscription-body-put
- name: subscriptionCollection
  property_count: 4
  slug: acculynx-subscription-collection
- name: subscriptionPostResponseOk
  property_count: 1
  slug: acculynx-subscription-post-response-ok
- name: subscription
  property_count: 9
  slug: acculynx-subscription
- name: supplementCollection
  property_count: 4
  slug: acculynx-supplement-collection
- name: supplementItemCollection
  property_count: 4
  slug: acculynx-supplement-item-collection
- name: supplementNotationCollection
  property_count: 4
  slug: acculynx-supplement-notation-collection
- name: supplement
  property_count: 17
  slug: acculynx-supplement
- name: testEventBodyPost
  property_count: 1
  slug: acculynx-test-event-body-post
- name: topicCollection
  property_count: 4
  slug: acculynx-topic-collection
- name: unitOfMeasureCollection
  property_count: 1
  slug: acculynx-unit-of-measure-collection
- name: workflowMilestoneStatusItem
  property_count: 2
  slug: acculynx-workflow-milestone-status-item
- name: worksheetAmendmentCollection
  property_count: 4
  slug: acculynx-worksheet-amendment-collection
- name: worksheetAmendment
  property_count: 9
  slug: acculynx-worksheet-amendment
- name: worksheetItemPost
  property_count: 9
  slug: acculynx-worksheet-item-post
- name: worksheet
  property_count: 7
  slug: acculynx-worksheet
jsonld:
- class_count: 120
  name: Acculynx Context
  property_count: 184
  slug: acculynx-context
layout: provider
modified: '2026-10-28'
name: AccuLynx
nav: Providers
network: true
overview: 'AccuLynx publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accu Lynx Common API, Calendar API, Company API, and 13 more. Tagged areas include Company, Roofing, CRM, Software-as-a-Service, and Construction.


  The AccuLynx catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AccuLynx''s developer surface includes changelog, API reference, documentation, authentication, getting-started guide, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: AccuLynx Plans Pricing
  plan_count: 0
  slug: acculynx-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: AccuLynx Rate Limits
  slug: acculynx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: AccuLynx API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 9
  slug: acculynx-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 85.8
    developer_ergonomics: 47.1
    discoverability: 75.0
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/acculynx/acculynx-2026-11-03T120202.png
security:
- kind: authentication
  name: AccuLynx Authentication
  slug: acculynx-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AccuLynx Domain Security
  slug: acculynx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: acculynx-create-contact-with-communication
  slug: acculynx-create-contact-with-communication
  url: https://artifacts.apis.io/acculynx/skills/acculynx-create-contact-with-communication.md
- name: acculynx-financials-create-worksheet-item
  slug: acculynx-financials-create-worksheet-item
  url: https://artifacts.apis.io/acculynx/skills/acculynx-financials-create-worksheet-item.md
slug: acculynx
tags:
- Company
- Roofing
- CRM
- Software-as-a-Service
- Construction
website: https://acculynx.com/
---
