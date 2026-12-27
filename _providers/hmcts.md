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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 2
  name: HM Courts & Tribunals Service Agentic Access
  operation_count: 78
  slug: hmcts-agentic-access
  summary_line: 78 operations · 35 acting · 2 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: Administrative operations such as jobs can be run from this set of endpoints.
  name: HM Courts & Tribunals Service Admin API
  phrasing_intents:
  - id: getJobStatus
    intent: Check a background job's status
    question: Is my background job still running?
  - id: enableDisableDatabaseJobByName
    intent: Enable or disable a database job
    question: How do I turn a database job on or off?
  - id: getDatabaseJobRetentionPeriodByName
    intent: Get a database job's retention period
    question: How long are closed application lists kept before deletion?
  - id: updateDatabaseJobRetentionPeriodByName
    intent: Change a database job's retention period
    question: Can I change how long a database job keeps its data?
  - id: triggerCsdsIngress
    intent: Run CSDS ingress on demand
    question: Can I run the CSDS data import right now instead of waiting for the schedule?
  phrasing_ops: 5
  slug: hmcts-admin-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: 'Application Codes are reference data, not managed in App Reg. They are required to provide a set repeatable data that can be used by Application List Entries, such as the title, wording or whether an '
  name: HM Courts & Tribunals Service Application Codes API
  phrasing_intents:
  - id: getApplicationCodes
    intent: List application codes
    question: What application codes are available for a given date?
  - id: getApplicationCodeByCodeAndDate
    intent: Get an application code valid on a date
    question: What does a specific application code mean on a given date?
  phrasing_ops: 2
  slug: hmcts-application-codes-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: An Application List Entry records all details of an individual Application. This will always belong to an Application List.
  name: HM Courts & Tribunals Service Application List Entries API
  phrasing_intents:
  - id: getEntries
    intent: List application list entries across all lists
    question: How do I pull every application list entry across all lists?
  - id: bulkActionPreview
    intent: Preview a global bulk action across all lists
    question: Can I see which entries a global bulk action would affect before applying it?
  - id: getApplicationListEntries
    intent: List entries on one application list
    question: How do I list the entries on a single application list?
  - id: createApplicationListEntry
    intent: Add an entry to an application list
    question: How do I add a new application to an application list?
  - id: applicationListEntryBulkActionPreview
    intent: Preview a bulk action on one application list
    question: Can I preview a bulk action on entries within a single application list?
  - id: replaceApplicationListEntryOfficials
    intent: Replace officials on several list entries
    question: How do I set the deciding officials on multiple entries at once?
  - id: bulkUpdateApplicationListEntryFees
    intent: Append fee status rows to several list entries
    question: How do I add new fee status rows to several application list entries in one go?
  - id: deleteApplicationListEntry
    intent: Delete an entry from an application list
    question: How do I permanently remove an entry from an application list?
  phrasing_ops: 15
  slug: hmcts-application-list-entries-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: An Application List Entry Result records the result of an individual Application. Each Application can have multiple child Results and Results cannot exist without a parent Application.
  name: HM Courts & Tribunals Service Application List Entry Results API
  phrasing_intents:
  - id: bulkResultApplicationListEntries
    intent: Result many entries on one list with the same result
    question: How do I apply the same result code to several entries on one application list?
  - id: bulkDeleteResultEntries
    intent: Delete several application list entry results
    question: How do I delete a batch of application list entry results?
  - id: bulkResultEntries
    intent: Result entries across several application lists
    question: Can I apply the same result to entries on different application lists at once?
  - id: getApplicationListEntryResults
    intent: List results for an application list entry
    question: What results have been recorded for an application list entry?
  - id: createApplicationListEntryResult
    intent: Record a result for an application list entry
    question: How do I record a result code against an application list entry?
  - id: updateApplicationListEntryResult
    intent: Replace an application list entry result
    question: How do I fully replace an existing result on an application list entry?
  phrasing_ops: 6
  slug: hmcts-application-list-entry-results-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: An Application List records the date, time and location at which one or more Applications is to be considered by a magistrate or delegated authority.
  name: HM Courts & Tribunals Service Application Lists API
  phrasing_intents:
  - id: getApplicationLists
    intent: List application lists
    question: Which application lists are scheduled for today?
  - id: createApplicationList
    intent: Create an application list
    question: How do I schedule a new application list for a court hearing?
  - id: printApplicationLists
    intent: Print application lists
    question: Can I print several application lists together for a hearing day?
  - id: deleteApplicationList
    intent: Delete an application list
    question: How do I permanently remove an application list?
  - id: getApplicationList
    intent: Get an application list
    question: What date, time and status does a specific application list have?
  - id: updateApplicationList
    intent: Update an application list
    question: How do I reschedule an existing application list?
  phrasing_ops: 6
  slug: hmcts-application-lists-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The Caseworkers API from HM Courts & Tribunals Service — 5 operation(s) for caseworkers.
  name: HM Courts & Tribunals Service Caseworkers API
  phrasing_intents:
  - id: getCaseworkersByUidProfile
    intent: Get my caseworker profile
    question: What user data does the caseworker profile return?
  - id: getCaseworkersByUidJurisdictionsByJidCaseTypesByCtidInputs
    intent: List search inputs for a case type
    question: Which fields can I search on for a given case type?
  - id: getCaseworkersByUidCases
    intent: Search a caseworker's cases
    question: How do I find the cases assigned to a caseworker?
  - id: getCaseworkersByUidCasesByCid
    intent: Fetch a case for display
    question: How do I fetch a single case for display?
  - id: getCaseworkersByUidCasesByCidEventTriggersByEtid
    intent: Validate a case event trigger
    question: Can I check the pre-state conditions for an event trigger on a case?
  phrasing_ops: 5
  slug: hmcts-caseworkers-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: Court Locations are reference data, not managed in App Reg. They are a consolidation of both crown and magistrates courts where an application will be heard and resulted.
  name: HM Courts & Tribunals Service Court Locations API
  phrasing_intents:
  - id: getCourtLocations
    intent: List court locations
    question: Which court locations are available for a given date?
  - id: getCourtLocationByCodeAndDate
    intent: Get a court location valid on a date
    question: What are the details of a specific court location on a given date?
  phrasing_ops: 2
  slug: hmcts-court-locations-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: Criminal Justice Areas are reference data, not managed in App Reg. They are officially recognized justice regions and used to classify records by jurisdiction.
  name: HM Courts & Tribunals Service Criminal Justice Areas API
  phrasing_intents:
  - id: getCriminalJusticeAreas
    intent: List criminal justice areas
    question: Which criminal justice areas exist in the applications register?
  - id: getCriminalJusticeAreaByCode
    intent: Get a criminal justice area
    question: What is the description of a criminal justice area?
  phrasing_ops: 2
  slug: hmcts-criminal-justice-areas-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The Data API from HM Courts & Tribunals Service — 2 operation(s) for data.
  name: HM Courts & Tribunals Service Data API
  phrasing_intents:
  - id: getDataCaseTypeById
    intent: Get a case type's schema
    question: What does the schema of a case type look like?
  - id: getDataJurisdictionsByJurisdictionIdCaseType
    intent: List case types in a jurisdiction
    question: Which case types exist in a given jurisdiction?
  - id: postDataJurisdictionsByJurisdictionIdCaseType
    intent: Create a case type in a jurisdiction
    question: How do I add a new case type to a jurisdiction?
  phrasing_ops: 3
  slug: hmcts-data-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The Display API from HM Courts & Tribunals Service — 4 operation(s) for display.
  name: HM Courts & Tribunals Service Display API
  phrasing_intents:
  - id: getDisplayTabStructureById
    intent: Get a case type's tab layout
    question: How do I see the tab structure for a case type?
  - id: getDisplayWorkBasketDefinitionById
    intent: Get a case type's work basket UI
    question: How do I see the work basket layout for a case type?
  - id: getDisplaySearchInputDefinitionById
    intent: Get a case type's search input fields
    question: How do I see the search input fields for a case type?
  - id: getDisplaySearchResultDefinitionById
    intent: Get a case type's search result fields
    question: How do I see the search result fields for a case type?
  phrasing_ops: 4
  slug: hmcts-display-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The Internal API from HM Courts & Tribunals Service — 1 operation(s) for internal.
  name: HM Courts & Tribunals Service Internal API
  phrasing_intents:
  - id: createNotification
    intent: Notify me when a hearing result document is ready
    question: How do I get notified when a verdict or sentence notes are published for a hearing?
  phrasing_ops: 1
  slug: hmcts-internal-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: Background job operations for asynchronous tasks (polling status across all job types).
  name: HM Courts & Tribunals Service Jobs API
  phrasing_intents:
  - id: getJobStatusById
    intent: Check a background job's status
    question: Has my background job finished?
  phrasing_ops: 1
  slug: hmcts-jobs-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The Notification API from HM Courts & Tribunals Service — 1 operation(s) for notification.
  name: HM Courts & Tribunals Service Notification API
  phrasing_intents:
  - id: getDocument
    intent: Download a crime hearing result document
    question: How do I download the PDF of a crime hearing result document?
  phrasing_ops: 1
  slug: hmcts-notification-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: Endpoints to generate and retrieve CSV reports asynchronously.
  name: HM Courts & Tribunals Service Reports API
  phrasing_intents:
  - id: createActivityAuditReport
    intent: Audit user activity in the register
    question: Who logged in and out of the register over a date range?
  - id: createFeesReport
    intent: Report applications that incurred a fee
    question: Which applications attracted a fee over a date range?
  - id: createListMaintenanceReport
    intent: Report open application lists by date
    question: Which application lists were open within a date range?
  - id: createSearchWarrantsReport
    intent: Report search warrants by date and location
    question: Which search warrants were issued over a date range?
  - id: createWorkloadReport
    intent: Report processed applications by date and location
    question: How many applications were processed over a date range?
  - id: createDurationReport
    intent: Report duration of closed application lists
    question: How long did closed application lists take to process?
  - id: createPrivateProsecutorsIndexReport
    intent: Report private prosecution applications
    question: Which applications commenced a private prosecution?
  - id: downloadReport
    intent: Download a completed report
    question: Where do I download the CSV once a report job completes?
  phrasing_ops: 8
  slug: hmcts-reports-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: Result codes are reference data, not managed in App Reg. They are required to provide a set of ways an Application List Entry can be resulted. e.g. Approved/Denied.
  name: HM Courts & Tribunals Service Result Codes API
  phrasing_intents:
  - id: getResultCodes
    intent: List result codes
    question: What result codes are available for a given code or title?
  - id: getResultCodeByCodeAndDate
    intent: Get a result code valid on a date
    question: Which result code was in effect for a given code on a specific date?
  phrasing_ops: 2
  slug: hmcts-result-codes-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The root API from HM Courts & Tribunals Service — 1 operation(s) for root.
  name: HM Courts & Tribunals Service Root API
  phrasing_intents:
  - id: getRoot
    intent: Get the root of the results validation service
    question: What is the root endpoint of the results validation service?
  phrasing_ops: 1
  slug: hmcts-root-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: Standard Applicants are reference data, not managed in App Reg. Only code, name and usage dates are exposed by reference-data endpoints and exports. Personal and contact details are excluded, includin
  name: HM Courts & Tribunals Service Standard Applicants API
  phrasing_intents:
  - id: getStandardApplicants
    intent: List standard applicants
    question: Which standard applicants match a code or name?
  - id: printStandardApplicants
    intent: Print standard applicants
    question: How do I get a print-ready list of standard applicants?
  - id: getStandardApplicantByCode
    intent: Get a standard applicant
    question: What details are stored for one standard applicant code?
  - id: standardApplicantsExport
    intent: Export active standard applicants
    question: Can I export all currently active standard applicants to CSV?
  phrasing_ops: 4
  slug: hmcts-standard-applicants-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The Subscription API from HM Courts & Tribunals Service — 4 operation(s) for subscription.
  name: HM Courts & Tribunals Service Subscription API
  phrasing_intents:
  - id: GetEventTypes
    intent: List event types for hearing result notifications
    question: Which event types can I subscribe to for crime hearing results?
  - id: createClientSubscription
    intent: Subscribe to hearing result events
    question: How do I get notified when a crime hearing result is published?
  - id: getClientSubscription
    intent: Get a hearing result subscription
    question: What callback and event types does my hearing result subscription use?
  - id: updateClientSubscription
    intent: Replace a hearing result subscription
    question: How do I change the callback URL on an existing hearing result subscription?
  - id: deleteClientSubscription
    intent: Delete a hearing result subscription
    question: How do I stop hearing result notifications for good?
  - id: rotateClientSubscriptionSecret
    intent: Rotate a hearing result subscription's HMAC secret
    question: How do I rotate the HMAC secret on a hearing result subscription?
  phrasing_ops: 6
  slug: hmcts-subscription-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The validation API from HM Courts & Tribunals Service — 1 operation(s) for validation.
  name: HM Courts & Tribunals Service Validation API
  phrasing_intents:
  - id: validateDraftResults
    intent: Validate draft hearing results
    question: Can I check a draft verdict for errors before submitting it?
  phrasing_ops: 1
  slug: hmcts-validation-api
- baseURL: https://api-cp-crime-hearing-results-document-subscription.net/{version}
  baseurl_source: declared
  description: The validation-rules API from HM Courts & Tribunals Service — 2 operation(s) for validation-rules.
  name: HM Courts & Tribunals Service Validation Rules API
  phrasing_intents:
  - id: listValidationRules
    intent: List all registered validation rules
    question: What validation rules are registered for draft hearing results?
  - id: getValidationRuleById
    intent: Get a validation rule
    question: What does a specific validation rule check, and is it enabled?
  - id: updateValidationRule
    intent: Enable, disable or change a validation rule's severity
    question: How do I turn a validation rule on or off?
  phrasing_ops: 3
  slug: hmcts-validation-rules-api
artifact_total: 84
asyncapis:
- description: ''
  name: Hmcts Webhooks
  slug: hmcts-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hmcts/capabilities/hmcts-capability-edges.yml
  title: HM Courts & Tribunals Service Business Capability Map
  type: CapabilityMap
  url: capabilities/hmcts-capability-edges.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gov.uk/government/news/plans-announced-for-regional-growth-and-technology-centres
- group: agent
  href: https://artifacts.apis.io/hmcts/agentic-access/hmcts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hmcts-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hmcts/rules/hmcts-rules.yml
  title: ''
  type: Spectral
  url: rules/hmcts-rules.yml
- group: design
  href: https://artifacts.apis.io/hmcts/rules/hmcts-api-cp-crime-hearing-results-document-subscription-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/hmcts-api-cp-crime-hearing-results-document-subscription-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/hmcts/json-ld/hmcts-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hmcts-context.jsonld
- group: design
  href: https://artifacts.apis.io/hmcts/vocabulary/hmcts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hmcts-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hmcts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hmcts/asyncapi/hmcts-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hmcts-webhooks.yml
- group: design
  href: https://artifacts.apis.io/hmcts/data-model/hmcts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hmcts-data-model.yml
- group: design
  href: https://artifacts.apis.io/hmcts/components/hmcts-components.yml
  title: ''
  type: Components
  url: components/hmcts-components.yml
- group: design
  href: https://artifacts.apis.io/hmcts/conventions/hmcts-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hmcts-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gov.uk/help/report-vulnerability
- group: design
  href: https://artifacts.apis.io/hmcts/lifecycle/hmcts-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hmcts-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hmcts/errors/hmcts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hmcts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hmcts/conformance/hmcts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hmcts-conformance.yml
- group: other
  href: https://artifacts.apis.io/hmcts/overlays/hmcts-applications-register-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hmcts-applications-register-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/hmcts/well-known/hmcts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hmcts-security.txt
- group: auth
  href: https://artifacts.apis.io/hmcts/well-known/hmcts-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hmcts-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hmcts/well-known/hmcts-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hmcts-well-known.yml
- group: other
  href: https://artifacts.apis.io/hmcts/hosts/hmcts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hmcts-hosts.yml
- group: other
  href: https://artifacts.apis.io/hmcts/vendors/hmcts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hmcts-vendors.yml
- group: build
  href: https://artifacts.apis.io/hmcts/packages/hmcts-packages.yml
  title: ''
  type: SDKs
  url: packages/hmcts-packages.yml
- group: build
  href: https://artifacts.apis.io/hmcts/packages/hmcts-packages.yml
  title: ''
  type: Packages
  url: packages/hmcts-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.gov.uk/government/publications/register-a-food-business-privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://www.gov.uk/government/news/we-need-your-help
- group: auth
  href: https://artifacts.apis.io/hmcts/authentication/hmcts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hmcts-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hmcts/security/hmcts-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hmcts-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hmcts/security/hmcts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hmcts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gov.uk/government/organisations/hm-courts-and-tribunals-service
- group: docs
  title: ''
  type: Documentation
  url: https://hmcts.github.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hmcts
- group: company
  title: ''
  type: Blog
  url: https://insidehmcts.blog.gov.uk/
- group: company
  title: ''
  type: About
  url: https://www.gov.uk/government/organisations/hm-courts-and-tribunals-service/about
- group: operate
  title: ''
  type: Support
  url: https://www.gov.uk/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gov.uk/help/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gov.uk/government/organisations/hm-courts-and-tribunals-service/about/personal-information-charter
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hmctsgovuk
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HMCTSgovuk
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC5Altka7XMeXog5ZFzBT9dA
- group: other
  title: ''
  type: x-coverage
  url: ''
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/hmcts/api-cp-crime-hearing-results-document-subscription/blob/9f3ab203a23196e728b1e8ae68092245b98ddb7b/.spectral.yml
- group: other
  href: https://artifacts.apis.io/hmcts/privacy/hmcts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hmcts-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hmcts/agentic-plugins-marketplace
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hmcts/claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hmcts/dtsse-agent-hub
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hmcts/apim-claude-template
created: '2026-10-09'
description: HM Courts & Tribunals Service (HMCTS) is the executive agency of the UK Ministry of Justice responsible for administering the criminal, civil and family courts in England and Wales and the reserved unified tribunals across the United Kingdom. Its engineering teams publish open source code on GitHub (github.com/hmcts) and the "HMCTS way" engineering standards at hmcts.github.io, including Spectral API linting rulesets used in its API repositories.
image: https://avatars.githubusercontent.com/u/22817111?v=4
json_schemas:
- name: admin-job-status
  property_count: 2
  slug: hmcts-admin-job-status
- name: application-code-get-detail-dto
  property_count: 14
  slug: hmcts-application-code-get-detail-dto
- name: application-list-create-dto
  property_count: 9
  slug: hmcts-application-list-create-dto
- name: application-list-get-detail-dto
  property_count: 13
  slug: hmcts-application-list-get-detail-dto
- name: application-list-get-print-dto
  property_count: 7
  slug: hmcts-application-list-get-print-dto
- name: application-list-page
  property_count: 9
  slug: hmcts-application-list-page
- name: application-list-update-dto
  property_count: 9
  slug: hmcts-application-list-update-dto
- name: bulk-delete-results-dto
  property_count: 1
  slug: hmcts-bulk-delete-results-dto
- name: bulk-get-application-list-entries-request-dto
  property_count: 2
  slug: hmcts-bulk-get-application-list-entries-request-dto
- name: bulk-result-dto
  property_count: 2
  slug: hmcts-bulk-result-dto
- name: CaseEventTrigger
  property_count: 5
  slug: hmcts-case-event-trigger
- name: CaseTabCollection
  property_count: 3
  slug: hmcts-case-tab-collection
- name: CaseType
  property_count: 7
  slug: hmcts-case-type
- name: CaseView
  property_count: 7
  slug: hmcts-case-view
- name: ClientSubscriptionRequest
  property_count: 2
  slug: hmcts-client-subscription-request
- name: ClientSubscription
  property_count: 6
  slug: hmcts-client-subscription
- name: court-location-get-detail-dto
  property_count: 4
  slug: hmcts-court-location-get-detail-dto
- name: court-location-page
  property_count: 9
  slug: hmcts-court-location-page
- name: criminal-justice-area-get-dto
  property_count: 2
  slug: hmcts-criminal-justice-area-get-dto
- name: criminal-justice-area-page
  property_count: 9
  slug: hmcts-criminal-justice-area-page
- name: DraftValidationRequest
  property_count: 7
  slug: hmcts-draft-validation-request
- name: DraftValidationResponse
  property_count: 8
  slug: hmcts-draft-validation-response
- name: entry-create-dto
  property_count: 13
  slug: hmcts-entry-create-dto
- name: entry-get-detail-dto_1
  property_count: 15
  slug: hmcts-entry-get-detail-dto-1
- name: entry-get-detail-dto
  property_count: 15
  slug: hmcts-entry-get-detail-dto
- name: entry-update-dto
  property_count: 12
  slug: hmcts-entry-update-dto
- name: EventPayload
  property_count: 7
  slug: hmcts-event-payload
- name: EventTypeResponse
  property_count: 1
  slug: hmcts-event-type-response
- name: HmacCredentials
  property_count: 2
  slug: hmcts-hmac-credentials
- name: job-acknowledgement
  property_count: 8
  slug: hmcts-job-acknowledgement
- name: job-retention-policy
  property_count: 1
  slug: hmcts-job-retention-policy
- name: Profile
  property_count: 4
  slug: hmcts-profile
- name: result-code-get-detail-dto
  property_count: 5
  slug: hmcts-result-code-get-detail-dto
- name: result-code-page
  property_count: 9
  slug: hmcts-result-code-page
- name: result-create-dto
  property_count: 2
  slug: hmcts-result-create-dto
- name: result-get-dto
  property_count: 5
  slug: hmcts-result-get-dto
- name: result-page
  property_count: 9
  slug: hmcts-result-page
- name: result-update-dto
  property_count: 2
  slug: hmcts-result-update-dto
- name: RotateSecretRequest
  property_count: 1
  slug: hmcts-rotate-secret-request
- name: RuleDetailResponse
  property_count: 6
  slug: hmcts-rule-detail-response
- name: RuleListResponse
  property_count: 3
  slug: hmcts-rule-list-response
- name: SearchInputDefinition
  property_count: 1
  slug: hmcts-search-input-definition
- name: SearchInput
  property_count: 3
  slug: hmcts-search-input
- name: SearchResultDefinition
  property_count: 1
  slug: hmcts-search-result-definition
- name: SearchResultView
  property_count: 2
  slug: hmcts-search-result-view
- name: standard-applicant-get-detail-dto
  property_count: 4
  slug: hmcts-standard-applicant-get-detail-dto
- name: standard-applicant-page
  property_count: 9
  slug: hmcts-standard-applicant-page
- name: standard-applicant-print-dto
  property_count: 5
  slug: hmcts-standard-applicant-print-dto
- name: UpdateRuleRequest
  property_count: 2
  slug: hmcts-update-rule-request
- name: WorkBasketResult
  property_count: 1
  slug: hmcts-work-basket-result
jsonld:
- class_count: 103
  name: Hmcts Context
  property_count: 226
  slug: hmcts-context
layout: provider
modified: '2026-10-09'
name: HM Courts & Tribunals Service
nav: Providers
network: true
overview: 'HM Courts & Tribunals Service publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Admin API, Application Codes API, Application List Entries API, and 17 more. Tagged areas include Company, Government, Courts, Justice, and Public Sector.


  The HM Courts & Tribunals Service catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  HM Courts & Tribunals Service''s developer surface includes pricing, signup flow, authentication, documentation, engineering blog, support, YouTube channel, and 39 more developer resources.'
plans:
- name: HM Courts & Tribunals Service Plans Pricing
  plan_count: 0
  slug: hmcts-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: HM Courts & Tribunals Service Rate Limits
  slug: hmcts-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: HM Courts & Tribunals Service — api cp crime hearing results document subscription rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: hmcts-api-cp-crime-hearing-results-document-subscription-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: HM Courts & Tribunals Service API Rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 4
    warn: 4
  slug: hmcts-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.75
  coverage:
    artifact_dirs: 34
    catalog_earned: 63.3
    catalog_earned_first_party: 0.0
    catalog_gap: 51.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 28.0
    contract_quality: 71.1
    developer_ergonomics: 36.6
    discoverability: 83.9
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/hmcts/hmcts-2026-10-11T105332.png
security:
- kind: authentication
  name: HM Courts & Tribunals Service Authentication
  slug: hmcts-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: HM Courts & Tribunals Service Domain Security
  slug: hmcts-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: HM Courts & Tribunals Service Vulnerability Disclosure
  slug: hmcts-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: hmcts-record-application-list-entries
  slug: hmcts-record-application-list-entries
  url: https://artifacts.apis.io/hmcts/skills/hmcts-record-application-list-entries.md
- name: hmcts-run-applications-register-report
  slug: hmcts-run-applications-register-report
  url: https://artifacts.apis.io/hmcts/skills/hmcts-run-applications-register-report.md
- name: hmcts-subscribe-to-hearing-result-documents
  slug: hmcts-subscribe-to-hearing-result-documents
  url: https://artifacts.apis.io/hmcts/skills/hmcts-subscribe-to-hearing-result-documents.md
- name: hmcts-validate-draft-hearing-results
  slug: hmcts-validate-draft-hearing-results
  url: https://artifacts.apis.io/hmcts/skills/hmcts-validate-draft-hearing-results.md
slug: hmcts
tags:
- Company
- Government
- Courts
- Justice
- Public Sector
- United Kingdom
website: https://www.gov.uk/government/organisations/hm-courts-and-tribunals-service
---
