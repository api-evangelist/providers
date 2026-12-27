---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 654
  human_in_the_loop: 3
  name: Blackbaud Agentic Access
  operation_count: 1587
  slug: blackbaud-agentic-access
  summary_line: 1587 operations · 654 acting · 3 human-in-the-loop
api_count: 52
apis:
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: This API is used to provide access to academics information, such as grades, attendance and scheduling.
  name: Blackbaud Academics API
  phrasing_intents:
  - id: V1AcademicsCourserequestsGet
    intent: List course requests
    question: Which students have requested a course that hasn't been approved yet?
  - id: V1AcademicsCoursesGet
    intent: List academic courses
    question: What courses are offered in a particular department?
  - id: V1AcademicsCoursesByCourse_idCustomfieldsListPost
    intent: Add custom field data to a course
    question: How do I add custom fields to a course?
  - id: V1AcademicsCoursesByCourse_idCustomfieldsListPatch
    intent: Update custom field data on a course
    question: Can I change the custom field values on a course?
  - id: V1AcademicsDepartmentsGet
    intent: List academic departments
    question: Which academic departments exist in the school?
  - id: V1AcademicsEnrollmentsChangesGet
    intent: List students with enrollment changes
    question: Which students enrolled or dropped courses since a date?
  - id: V1AcademicsEnrollmentsByUser_idGet
    intent: List a student's enrolled sections
    question: Which courses is a student enrolled in?
  - id: V1AcademicsRostersGet
    intent: List academic rosters
    question: Who is enrolled in each class section this year?
  phrasing_ops: 23
  slug: blackbaud-academics-api
- baseURL: https://api.sky.blackbaud.com/commpref
  baseurl_source: contract
  description: This API manages consent information.
  name: Blackbaud Consent API
  phrasing_intents:
  - id: ListConsentCategories
    intent: List consent categories
    question: What consent categories are available for constituents?
  - id: ListConsentChannelCategories
    intent: List valid consent channel categories
    question: Which channel and category combinations can I use for consent?
  - id: ListConsentChannels
    intent: List consent channels
    question: Which communication channels can I record consent for?
  - id: CreateConstituentConsent
    intent: Record a constituent's consent
    question: How do I record that a constituent opted in to email?
  - id: ListConsentSources
    intent: List consent sources
    question: Where did a constituent's consent come from?
  phrasing_ops: 5
  slug: blackbaud-consent-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: This API manages constituent information and related entities such as addresses, phones, emails, and notes.
  name: Blackbaud Constituent API
  phrasing_intents:
  - id: ListConstituentMemberships
    intent: List a constituent's memberships
    question: Which memberships does a particular donor hold?
  phrasing_ops: 1
  slug: blackbaud-constituent-api
- baseURL: https://api.sky.blackbaud.com/enrichment
  baseurl_source: declared
  description: 'This API manages enrichment information and related entities, enabling users to enrich constituent data with analytics and predictive insights. To learn about how to set up your developer account and '
  name: Blackbaud Enrichment API
  phrasing_intents:
  - id: GetIdentityThreadMatch
    intent: Match records to identity threads
    question: How do I find which identity thread a person or household record belongs to?
  phrasing_ops: 1
  slug: blackbaud-enrichment-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: This API manages event information and related entities such as participant.
  name: Blackbaud Event API
  phrasing_intents:
  - id: ListEventRegistrationOptions
    intent: List registration options for an event
    question: What registration options are available for an event?
  phrasing_ops: 1
  slug: blackbaud-event-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: This API enables users to accept and manage payments via Blackbaud Merchant Services.
  name: Blackbaud Payments API
  phrasing_intents:
  - id: CreateRevenuePayment
    intent: Record a payment for a constituent
    question: How do I record a cash or check payment from a donor?
  - id: SearchRevenuePayments
    intent: Search revenue payments
    question: Which payments were posted in a given date range?
  - id: DeleteRevenuePayment
    intent: Delete a revenue payment
    question: Can I delete a revenue payment that has no constituent record?
  - id: EditRevenuePayment
    intent: Edit a revenue payment
    question: Can I change the amount or date of a revenue payment?
  - id: GetRevenuePayment
    intent: Get a revenue payment
    question: What are the details of a revenue payment?
  - id: AssignPaymentCancel
    intent: Cancel a grantmaking payment
    question: How do I cancel a grantmaking payment?
  - id: GetPaymentClassifications
    intent: List payment classifications
    question: What classifications are used for payments?
  - id: AssignPaymentPaid
    intent: Mark a grantmaking payment as paid
    question: How do I mark a grantmaking payment as paid?
  phrasing_ops: 24
  slug: blackbaud-payments-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: This API enables you to manage prospects, track cultivation stages, and monitor prospect status to drive fundraising outcomes.
  name: Blackbaud Prospect API
  phrasing_intents:
  - id: ListStewardshipPlans
    intent: List stewardship plans for a constituent
    question: What stewardship plans are set up for a donor?
  - id: ListProspectInformationSources
    intent: List information sources for prospect financial data
    question: Which information sources feed prospect financial data?
  - id: ListProspectFinancialDataTypes
    intent: List financial data types for prospects
    question: What financial data types can I track for prospects?
  phrasing_ops: 3
  slug: blackbaud-prospect-api
- baseURL: https://api.sky.blackbaud.com/volunteer
  baseurl_source: declared
  description: This API manages volunteer information.
  name: Blackbaud Volunteer API
  phrasing_intents:
  - id: CreateEvent
    intent: Create a volunteer event
    question: How do I create a volunteer event with a charity attached?
  - id: SearchEvents
    intent: Search volunteer events
    question: Which volunteer events are happening this month?
  - id: GetVolunteerEventDetailsById
    intent: Get a volunteer event's details
    question: What are the details of a specific volunteer event?
  - id: GetEventParticipantsSummary
    intent: List participants in a volunteer event
    question: Who is signed up for a volunteer event?
  - id: CreateEmployeeEventSignup
    intent: Sign an employee up for a volunteer event
    question: How do I sign an employee up for a volunteer event?
  - id: GetSkills
    intent: List volunteer skills
    question: What volunteer skills are available in our organization?
  - id: EditEvent
    intent: Edit a volunteer event
    question: How do I change the date of a volunteer event?
  phrasing_ops: 7
  slug: blackbaud-volunteer-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The AcademicSessions API from Blackbaud — 2 operation(s) for academicsessions.
  name: Blackbaud Academic Sessions API
  phrasing_intents:
  - id: getAllAcademicSessions
    intent: List academic sessions
    question: What academic sessions are set up in my OneRoster instance?
  - id: getAcademicSession
    intent: Get an academic session
    question: How do I look up one academic session by its id?
  phrasing_ops: 2
  slug: blackbaud-academicsessions-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Accounts API from Blackbaud — 9 operation(s) for accounts.
  name: Blackbaud Accounts API
  phrasing_intents:
  - id: SearchAccounts
    intent: Search general ledger accounts
    question: How do I find a chart of accounts by number or description?
  - id: ListAccountCashflows
    intent: List cashflow values for accounts
    question: What cashflow values can I assign to an account?
  - id: ListAccountCodes
    intent: List account codes
    question: What account codes are set up in the chart of accounts?
  - id: ListAccountCustomFields
    intent: List custom field options for accounts
    question: Which custom fields are available on accounts?
  - id: ListAccountFunds
    intent: List account funds
    question: What funds can I assign to an account?
  - id: GetAccountSegment
    intent: Get an account segment value
    question: What value does a particular account segment have?
  - id: ListAccountStructures
    intent: List account structures
    question: What account structures are defined?
  - id: ListAccountWorkingCapitals
    intent: List working capital values for accounts
    question: What working capital values can I assign to an account?
  phrasing_ops: 9
  slug: blackbaud-accounts-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Actionlocations API from Blackbaud — 1 operation(s) for actionlocations.
  name: Blackbaud Actionlocations API
  phrasing_intents:
  - id: ListActionLocations
    intent: List active action locations
    question: What action locations are currently active?
  phrasing_ops: 1
  slug: blackbaud-actionlocations-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Actions API from Blackbaud — 14 operation(s) for actions.
  name: Blackbaud Actions API
  phrasing_intents:
  - id: CreateAction
    intent: Log a constituent action
    question: How do I record a phone call or meeting with a donor?
  - id: ListActionsAllConstituents
    intent: List constituent actions
    question: How do I see all the actions logged for my constituents?
  - id: CreateActionAttachment
    intent: Attach a file or link to an action
    question: How do I attach a PDF or image to a constituent action?
  - id: DeleteActionAttachment
    intent: Delete an attachment on an action
    question: How do I remove an attachment from an action?
  - id: EditActionAttachment
    intent: Edit an attachment on an action
    question: Can I rename or retag an attachment on an action?
  - id: CreateActionCustomField
    intent: Add a custom field to an action
    question: How do I add a custom field to a constituent action?
  - id: ListActionCustomFieldCategories
    intent: List action custom field categories
    question: What custom field categories exist for actions?
  - id: ListActionCustomFieldCategoryDetails
    intent: Get details of action custom field categories
    question: What details are available for each action custom field category?
  phrasing_ops: 21
  slug: blackbaud-actions-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Actionstatustypes API from Blackbaud — 1 operation(s) for actionstatustypes.
  name: Blackbaud Actionstatustypes API
  phrasing_intents:
  - id: ListActionStatusTypes
    intent: List action status types
    question: What action status types are available for tracking constituent actions?
  phrasing_ops: 1
  slug: blackbaud-actionstatustypes-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Actiontypes API from Blackbaud — 1 operation(s) for actiontypes.
  name: Blackbaud Actiontypes API
  phrasing_intents:
  - id: ListActionTypes
    intent: List action types
    question: What action types are available for tracking constituent actions?
  phrasing_ops: 1
  slug: blackbaud-actiontypes-api
- baseURL: https://api.sky.blackbaud.com/grantmaking
  baseurl_source: contract
  description: The Activities API from Blackbaud — 6 operation(s) for activities.
  name: Blackbaud Activities API
  phrasing_intents:
  - id: GetActivityClassifications
    intent: List activity classifications
    question: What activity classifications are available for grantmaking activities?
  - id: SearchActivity
    intent: Search grantmaking activities
    question: How do I find grantmaking activities done by a staff member?
  - id: GetActivity
    intent: Get a grantmaking activity
    question: How do I look up one grantmaking activity by its ID?
  - id: SearchGrantActivities
    intent: Search grant program activities
    question: How do I see the activities for a grant application?
  - id: V1ActivitiesRostersGet
    intent: Get activity rosters for a school year
    question: How do I get the activity rosters for a school year?
  - id: V1ActivitiesSectionsGet
    intent: Get activity sections by school level
    question: How do I get the activity sections for a school level?
  phrasing_ops: 6
  slug: blackbaud-activities-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Activitytypes API from Blackbaud — 1 operation(s) for activitytypes.
  name: Blackbaud Activitytypes API
  phrasing_intents:
  - id: ListActivityTypes
    intent: List activity types
    question: What activity types are available for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-activitytypes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Addresses API from Blackbaud — 4 operation(s) for addresses.
  name: Blackbaud Addresses API
  phrasing_intents:
  - id: CreateConstituentAddress
    intent: Add an address for a constituent
    question: How do I add a new mailing address for a constituent?
  - id: ListConstituentAddressesAllConstituents
    intent: List addresses for all constituents
    question: How do I get every address on file across all constituents?
  - id: SearchConstituentAddresses
    intent: Find a constituent's addresses
    question: How do I find a donor's addresses in Altru by city or zip?
  - id: DeleteConstituentAddress
    intent: Delete a constituent address
    question: How do I remove an address from a constituent?
  - id: EditConstituentAddress
    intent: Edit a constituent address
    question: How do I change the city on an existing address?
  - id: GetConstituentAddress
    intent: Get a constituent address
    question: How do I look up one address by its ID?
  - id: ViewConstituentAddress
    intent: View a constituent address
    question: How do I view the basic details of an address?
  phrasing_ops: 7
  slug: blackbaud-addresses-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Addresstypes API from Blackbaud — 1 operation(s) for addresstypes.
  name: Blackbaud Addresstypes API
  phrasing_intents:
  - id: ListAddressTypes
    intent: List address types
    question: What address types are available for constituents?
  phrasing_ops: 1
  slug: blackbaud-addresstypes-api
- baseURL: https://api.sky.blackbaud.com/alt-anamg
  baseurl_source: contract
  description: The Adhocqueries API from Blackbaud — 5 operation(s) for adhocqueries.
  name: Blackbaud Adhocqueries API
  phrasing_intents:
  - id: SaveAdHocQuery
    intent: Save or update an ad-hoc query
    question: How do I save a new ad-hoc query or overwrite an existing one?
  - id: CreateAdHocQueryExecution
    intent: Run an ad-hoc query
    question: How do I run a saved ad-hoc query?
  - id: DeleteAdHocQueryExecution
    intent: Cancel a deferred ad-hoc query
    question: Can I cancel a long-running ad-hoc query that I ran asynchronously?
  - id: GetAdHocQueryExecution
    intent: Get a deferred ad-hoc query result
    question: How do I fetch the results of a query I ran asynchronously?
  - id: GetAdHocQueryId
    intent: Look up an ad-hoc query by name
    question: What is the query ID of an ad-hoc query I know the name of?
  - id: ListAdHocQueryEntries
    intent: List entries from an ad-hoc query
    question: How do I page through the rows returned by an ad-hoc query?
  phrasing_ops: 6
  slug: blackbaud-adhocqueries-api
- baseURL: https://api.sky.blackbaud.com/alt-anamg
  baseurl_source: contract
  description: The AdHocQuery API from Blackbaud — 1 operation(s) for adhocquery.
  name: Blackbaud Ad Hoc Query API
  phrasing_intents:
  - id: AdHocQueryGetDefinition
    intent: Get an ad-hoc query definition
    question: What fields, filters and sorts does a saved ad-hoc query include?
  phrasing_ops: 1
  slug: blackbaud-adhocquery-api
- baseURL: https://api.sky.blackbaud.com/treasury/v1
  baseurl_source: contract
  description: The Adjustments API from Blackbaud — 1 operation(s) for adjustments.
  name: Blackbaud Adjustments API
  phrasing_intents:
  - id: GetBankAccountAdjustment
    intent: Get a bank account adjustment
    question: What details are on a bank account adjustment?
  phrasing_ops: 1
  slug: blackbaud-adjustments-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Admissions API from Blackbaud — 4 operation(s) for admissions.
  name: Blackbaud Admissions API
  phrasing_intents:
  - id: V1AdmissionsCandidatesPost
    intent: Add a student to admissions
    question: How do I add a new student to the admissions process?
  - id: V1AdmissionsCandidatesGet
    intent: List admissions candidates
    question: Which students are on our admissions waitlist?
  - id: V1AdmissionsChecklistsGet
    intent: List admissions checklists
    question: What checklists are used for admissions?
  - id: V1AdmissionsCheckliststatusGet
    intent: List admissions checklist statuses
    question: What is the status of each admissions checklist?
  - id: V1AdmissionsStatusGet
    intent: List admissions statuses
    question: What statuses can an admissions candidate have?
  phrasing_ops: 5
  slug: blackbaud-admissions-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Advisories API from Blackbaud — 2 operation(s) for advisories.
  name: Blackbaud Advisories API
  phrasing_intents:
  - id: V1AdvisoriesRostersGet
    intent: Get advisory rosters
    question: Which students are in each advisory group for a school year?
  - id: V1AdvisoriesSectionsGet
    intent: List advisory sections
    question: What advisory sections exist at a given grade level?
  phrasing_ops: 2
  slug: blackbaud-advisories-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Aliases API from Blackbaud — 2 operation(s) for aliases.
  name: Blackbaud Aliases API
  phrasing_intents:
  - id: CreateConstituentAlias
    intent: Add an alias for a constituent
    question: How do I add a nickname or alternate name for a donor?
  - id: DeleteConstituentAlias
    intent: Delete a constituent alias
    question: How do I remove a duplicate name from a constituent record?
  - id: EditConstituentAlias
    intent: Change a constituent alias
    question: How do I change the name of an existing alias?
  phrasing_ops: 3
  slug: blackbaud-aliases-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Aliastypes API from Blackbaud — 1 operation(s) for aliastypes.
  name: Blackbaud Aliastypes API
  phrasing_intents:
  - id: ListAliasTypes
    intent: List alias types
    question: What alias types are defined for constituent aliases?
  phrasing_ops: 1
  slug: blackbaud-aliastypes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Alternatelookupids API from Blackbaud — 2 operation(s) for alternatelookupids.
  name: Blackbaud Alternatelookupids API
  phrasing_intents:
  - id: CreateConstituentAlternateLookupId
    intent: Add an alternate lookup ID for a constituent
    question: How do I add a new alternate lookup ID for a donor?
  - id: DeleteConstituentAlternateLookupId
    intent: Delete a constituent's alternate lookup ID
    question: How do I remove an alternate lookup ID from a donor?
  - id: EditConstituentAlternateLookupId
    intent: Edit a constituent's alternate lookup ID
    question: Can I change the value of an existing alternate lookup ID?
  - id: GetConstituentAlternateLookupId
    intent: Get a constituent's alternate lookup ID
    question: What alternate lookup ID is stored for a donor?
  phrasing_ops: 4
  slug: blackbaud-alternatelookupids-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Appeals API from Blackbaud — 14 operation(s) for appeals.
  name: Blackbaud Appeals API
  phrasing_intents:
  - id: EditEventAppeal
    intent: Edit an event appeal
    question: How do I change the appeals on a fundraising event?
  - id: GetEventAppeal
    intent: Get an event appeal
    question: What is the goal and dates of an event appeal?
  - id: CreateMarketingAppeal
    intent: Create a marketing appeal
    question: How do I create a new fundraising appeal?
  - id: ListAppeals
    intent: List appeals
    question: Which appeals were created on a given date?
  - id: ListMarketingAppeals
    intent: List marketing appeals
    question: What appeals are in the marketing appeals list?
  - id: SearchMarketingAppeals
    intent: Search marketing appeals
    question: Can I search marketing appeals by name or category?
  - id: DeleteMarketingAppeal
    intent: Delete a marketing appeal
    question: How do I delete a marketing appeal?
  - id: EditMarketingAppeal
    intent: Edit a marketing appeal
    question: Can I change the goal of a marketing appeal?
  phrasing_ops: 20
  slug: blackbaud-appeals-api
- baseURL: https://api.sky.blackbaud.com/list
  baseurl_source: contract
  description: The Appendidstolist API from Blackbaud — 1 operation(s) for appendidstolist.
  name: Blackbaud Appendidstolist API
  phrasing_intents:
  - id: AppendIdsToList
    intent: Add identifiers to a list
    question: How do I add a batch of record IDs to an existing list?
  phrasing_ops: 1
  slug: blackbaud-appendidstolist-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Applicants API from Blackbaud — 1 operation(s) for applicants.
  name: Blackbaud Applicants API
  phrasing_intents:
  - id: SearchApplicants
    intent: Search applicants
    question: How do I find applicants who applied to a specific application?
  phrasing_ops: 1
  slug: blackbaud-applicants-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Applications API from Blackbaud — 6 operation(s) for applications.
  name: Blackbaud Applications API
  phrasing_intents:
  - id: SearchApplications
    intent: Search grant applications
    question: Which grant applications have been submitted to a program?
  - id: GetApplicationApplicants
    intent: List applicants and collaborators on an application
    question: Who are the applicants and collaborators on a grant application?
  - id: GetApplicationFileUploads
    intent: List file uploads on an application
    question: What files have been uploaded to a grant application?
  - id: GetApplicationFileUpload
    intent: Download an application PDF
    question: How do I download a grant application as a PDF?
  - id: GetApplicationForms
    intent: List forms on an application
    question: What forms are attached to a grant application?
  - id: GetApplicationInKindItems
    intent: List in-kind items awarded on an application
    question: Which in-kind items were awarded to a grant application?
  phrasing_ops: 6
  slug: blackbaud-applications-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Applicationusers API from Blackbaud — 2 operation(s) for applicationusers.
  name: Blackbaud Applicationusers API
  phrasing_intents:
  - id: EditApplicationUserThirdPartyAuthBulk
    intent: Add third-party auth users in bulk
    question: How do I add several third-party authentication users to the system at once?
  - id: EditApplicationUser
    intent: Edit an application user
    question: How do I change an application user's username or currency set?
  - id: GetApplicationUser
    intent: Get an application user
    question: How do I look up an application user's details?
  phrasing_ops: 3
  slug: blackbaud-applicationusers-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Appusersystemroles API from Blackbaud — 1 operation(s) for appusersystemroles.
  name: Blackbaud Appusersystemroles API
  phrasing_intents:
  - id: CreateAppUserSystemRole
    intent: Give an application user a system role
    question: How do I give a staff member a system role in the app?
  phrasing_ops: 1
  slug: blackbaud-appusersystemroles-api
- baseURL: https://api.sky.blackbaud.com/fixedassets
  baseurl_source: contract
  description: The Assets API from Blackbaud — 2 operation(s) for assets.
  name: Blackbaud Assets API
  phrasing_intents:
  - id: CreateAsset
    intent: Create a fixed asset
    question: How do I record a new computer as a fixed asset?
  - id: ListAssets
    intent: List fixed assets
    question: Which fixed assets have been disposed of?
  - id: GetAsset
    intent: Get a fixed asset
    question: What are the details of one fixed asset?
  phrasing_ops: 3
  slug: blackbaud-assets-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Athletics API from Blackbaud — 16 operation(s) for athletics.
  name: Blackbaud Athletics API
  phrasing_intents:
  - id: V1AthleticsHighlightsByHighlight_idGet
    intent: Get highlights for an athletic game
    question: How do I get the highlights for a game that already has them?
  - id: V1AthleticsLocationsPost
    intent: Create an athletic location
    question: How do I add a new venue or athletic location?
  - id: V1AthleticsLocationsGet
    intent: List athletic venues and locations
    question: Which athletic venues and locations are set up in the athletics system?
  - id: V1AthleticsOpponentsPost
    intent: Create an athletic opponent
    question: How do I add a new opponent team to athletics?
  - id: V1AthleticsOpponentsGet
    intent: List athletic opponents
    question: Who are the athletic opponents in the athletics system?
  - id: V1AthleticsResultPost
    intent: Record a game result or score
    question: How do I record the final score of an athletic game?
  - id: V1AthleticsRostersGet
    intent: List athletic rosters
    question: Who are the athletes on a team's roster for a given year?
  - id: V1AthleticsSchedulesGet
    intent: List athletic games and practices
    question: What games and practices are scheduled for a team this season?
  phrasing_ops: 20
  slug: blackbaud-athletics-api
- baseURL: https://api.sky.blackbaud.com/afe-edcor
  baseurl_source: contract
  description: The Attachments API from Blackbaud — 1 operation(s) for attachments.
  name: Blackbaud Attachments API
  phrasing_intents:
  - id: V1AttachmentsGet
    intent: Get a temporary upload location for an attachment
    question: How do I upload a test score or user record attachment to Education Management?
  phrasing_ops: 1
  slug: blackbaud-attachments-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Attachmenttags API from Blackbaud — 1 operation(s) for attachmenttags.
  name: Blackbaud Attachmenttags API
  phrasing_intents:
  - id: ListAttachmentTags
    intent: List attachment tags
    question: What tags can I attach to documents?
  phrasing_ops: 1
  slug: blackbaud-attachmenttags-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Attendance API from Blackbaud — 3 operation(s) for attendance.
  name: Blackbaud Attendance API
  phrasing_intents:
  - id: V1AttendanceGet
    intent: Get attendance for a day
    question: How do I pull attendance records for a single day?
  - id: V1AttendancePost
    intent: Record a student's attendance
    question: How do I record a student's absence for a day?
  - id: V1AttendanceAttendancetakenPatch
    intent: Mark today's attendance taken
    question: How do I mark all meetings as attendance taken for today?
  - id: V1AttendanceSectionsBySection_idAttendancePost
    intent: Record attendance for a section
    question: How do I record attendance for every student in a class?
  phrasing_ops: 4
  slug: blackbaud-attendance-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Awards API from Blackbaud — 2 operation(s) for awards.
  name: Blackbaud Awards API
  phrasing_intents:
  - id: SearchAwards
    intent: Search awards
    question: Which awards were given to a particular application?
  - id: GetAwardInKindItems
    intent: List in-kind items in an award
    question: What in-kind items were included in an award?
  phrasing_ops: 2
  slug: blackbaud-awards-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The BackgroundProcess API from Blackbaud — 2 operation(s) for backgroundprocess.
  name: Blackbaud Background Process API
  phrasing_intents:
  - id: GetBackgroundProcessResult
    intent: Get the result of a background process
    question: How do I get the record ID a background process created?
  - id: GetBackgroundProcessStatus
    intent: Check a background process's status
    question: Has my background process finished yet?
  phrasing_ops: 2
  slug: blackbaud-backgroundprocess-api
- baseURL: https://api.sky.blackbaud.com/treasury/v1
  baseurl_source: contract
  description: The Bankaccounts API from Blackbaud — 8 operation(s) for bankaccounts.
  name: Blackbaud Bankaccounts API
  phrasing_intents:
  - id: ListBankAccounts
    intent: List bank accounts
    question: Which bank accounts are set up in my treasury?
  - id: GetBankAccounts
    intent: Get a bank account
    question: What are the details of one bank account?
  - id: ListAdjusmentCategoriesSingleBankAccount
    intent: List adjustment categories for a bank account
    question: What adjustment categories exist for a bank account?
  - id: CreateBankAccountAdjustment
    intent: Post an adjustment to a bank account
    question: How do I record an adjustment to a bank account?
  - id: ListAdjustmentsSingleBankAccount
    intent: List adjustments on a bank account
    question: What adjustments have been posted to a bank account?
  - id: ListChecksSingleBankAccount
    intent: List checks on a bank account
    question: What checks have been issued against a bank account?
  - id: CreateDeposit
    intent: Add a deposit to a bank account
    question: How do I record a new deposit into a bank account?
  - id: ListDepositsSingleBankAccount
    intent: List deposits on a bank account
    question: What deposits have been posted to a bank account?
  phrasing_ops: 10
  slug: blackbaud-bankaccounts-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Batches API from Blackbaud — 5 operation(s) for batches.
  name: Blackbaud Batches API
  phrasing_intents:
  - id: CreateBatch
    intent: Create a batch from a template
    question: How do I create a batch of records from a batch template?
  - id: CreateRevenueBatchRow
    intent: Add a revenue row to a batch
    question: How do I add a payment or pledge to a batch?
  - id: PostCardTransactionBatch
    intent: Process a batch of card transactions
    question: How do I upload and process a batch of credit card transactions?
  - id: PostDirectDebitTransactionBatch
    intent: Process a batch of direct debit transactions
    question: How do I upload and process a batch of direct debit transactions?
  - id: GetTransactionBatch
    intent: Check a card or direct debit batch
    question: Has my card transaction batch finished processing?
  phrasing_ops: 5
  slug: blackbaud-batches-api
- baseURL: https://api.sky.blackbaud.com/gft-gifts
  baseurl_source: contract
  description: The Batchgifts API from Blackbaud — 2 operation(s) for batchgifts.
  name: Blackbaud Batchgifts API
  phrasing_intents:
  - id: EditBatchGift
    intent: Edit a batch gift
    question: How do I change the amount or gift date of a batch gift?
  - id: GetBatchGift
    intent: Get a batch gift
    question: How do I look up one batch gift by its ID?
  - id: AddGiftsToBatch
    intent: Add gifts to a batch
    question: How do I add several gifts to an existing batch?
  phrasing_ops: 3
  slug: blackbaud-batchgifts-api
- baseURL: https://api.sky.blackbaud.com/tms-bmapi
  baseurl_source: contract
  description: The Batchimports API from Blackbaud — 3 operation(s) for batchimports.
  name: Blackbaud Batchimports API
  phrasing_intents:
  - id: CreateChargeImportBatch
    intent: Import a batch of charges
    question: How do I import a batch of charges into Billing Management?
  - id: CreateCreditImportBatch
    intent: Import a batch of credits
    question: How do I import a batch of credits into Billing Management?
  - id: GetTransactionBatchImportSummary
    intent: Check a batch import summary
    question: Has my charge or credit batch import finished processing?
  phrasing_ops: 3
  slug: blackbaud-batchimports-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Batchinstances API from Blackbaud — 1 operation(s) for batchinstances.
  name: Blackbaud Batchinstances API
  phrasing_intents:
  - id: EditBatchInstance
    intent: Edit a batch instance
    question: Can I change the batch number on an existing batch instance?
  - id: GetBatchInstance
    intent: Get a batch instance
    question: How do I look up one batch instance by its ID?
  phrasing_ops: 2
  slug: blackbaud-batchinstances-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Batchtemplatemetadata API from Blackbaud — 1 operation(s) for batchtemplatemetadata.
  name: Blackbaud Batchtemplatemetadata API
  phrasing_intents:
  - id: GetBatchTemplateMetaData
    intent: Get a batch template's metadata
    question: What metadata is stored for a batch template?
  phrasing_ops: 1
  slug: blackbaud-batchtemplatemetadata-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Batchtemplates API from Blackbaud — 2 operation(s) for batchtemplates.
  name: Blackbaud Batchtemplates API
  phrasing_intents:
  - id: ListBatchTemplates
    intent: List batch templates
    question: Which batch templates are available for importing data?
  - id: EditBatchTemplate
    intent: Edit a batch template
    question: How do I change the fields or workflow of an existing batch template?
  - id: GetBatchTemplate
    intent: Get a batch template
    question: How do I view the fields and settings of one batch template?
  phrasing_ops: 3
  slug: blackbaud-batchtemplates-api
- baseURL: https://api.sky.blackbaud.com/receivables
  baseurl_source: contract
  description: The Billingitems API from Blackbaud — 2 operation(s) for billingitems.
  name: Blackbaud Billingitems API
  phrasing_intents:
  - id: ListBillingItems
    intent: List billing items
    question: What billing items have been created for a customer?
  - id: GetBillingItem
    intent: Get a billing item
    question: How do I look up one billing item by ID?
  phrasing_ops: 2
  slug: blackbaud-billingitems-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Boxnumbers API from Blackbaud — 1 operation(s) for boxnumbers.
  name: Blackbaud Boxnumbers API
  phrasing_intents:
  - id: ListBoxNumberValues
    intent: List 1099 box number values
    question: What 1099 box number values are available?
  phrasing_ops: 1
  slug: blackbaud-boxnumbers-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Budgets API from Blackbaud — 11 operation(s) for budgets.
  name: Blackbaud Budgets API
  phrasing_intents:
  - id: CreateBudget
    intent: Create a budget scenario
    question: How do I create a new budget scenario with start and end periods?
  - id: ListBudgets
    intent: List budget scenarios
    question: What budget scenarios exist in my Blackbaud account?
  - id: CreateBudgetScenario
    intent: Create a budget scenario ID
    question: How do I create a new budget scenario ID?
  - id: ListBudgetScenarios
    intent: List budget scenario IDs
    question: Which budget scenario IDs are available?
  - id: EditBudget
    intent: Edit a budget scenario
    question: How do I edit an existing budget scenario?
  - id: GetBudget
    intent: Get a budget scenario's periods
    question: What does a budget scenario contain for each fiscal period?
  - id: ListBudgetAccounts
    intent: List accounts in a budget scenario
    question: Which accounts are included in a budget scenario?
  - id: GetBudgetDetail
    intent: Get a budget scenario's details
    question: What are the overall details of a budget scenario?
  phrasing_ops: 14
  slug: blackbaud-budgets-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Businessprocess API from Blackbaud — 2 operation(s) for businessprocess.
  name: Blackbaud Businessprocess API
  phrasing_intents:
  - id: LaunchBusinessProcess
    intent: Launch a business process
    question: How do I start a business process with a parameter set?
  - id: ViewBusinessProcess
    intent: View a business process's status
    question: What is the current status of a business process?
  phrasing_ops: 2
  slug: blackbaud-businessprocess-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Businessprocessinstances API from Blackbaud — 1 operation(s) for businessprocessinstances.
  name: Blackbaud Businessprocessinstances API
  phrasing_intents:
  - id: ListBusinessProcessInstances
    intent: List business process instances
    question: Which business process instances have been run in our CRM?
  phrasing_ops: 1
  slug: blackbaud-businessprocessinstances-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Businessprocessparameterset API from Blackbaud — 1 operation(s) for businessprocessparameterset.
  name: Blackbaud Businessprocessparameterset API
  phrasing_intents:
  - id: SearchBusinessProcessParameters
    intent: Search business process parameter sets
    question: How do I find the parameter set used for a given business process?
  phrasing_ops: 1
  slug: blackbaud-businessprocessparameterset-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Businessprocessstatus API from Blackbaud — 1 operation(s) for businessprocessstatus.
  name: Blackbaud Businessprocessstatus API
  phrasing_intents:
  - id: ListBusinessProcessStatuses
    intent: List business process statuses
    question: Which business processes are in progress or completed?
  phrasing_ops: 1
  slug: blackbaud-businessprocessstatus-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Buyers API from Blackbaud — 1 operation(s) for buyers.
  name: Blackbaud Buyers API
  phrasing_intents:
  - id: ListBuyers
    intent: List buyers
    question: Which buyers are set up in the buyer system?
  phrasing_ops: 1
  slug: blackbaud-buyers-api
- baseURL: https://api.sky.blackbaud.com/alt-fndmg
  baseurl_source: contract
  description: The Campaigns API from Blackbaud — 12 operation(s) for campaigns.
  name: Blackbaud Campaigns API
  phrasing_intents:
  - id: SearchCampaign
    intent: Search campaigns
    question: How do I find a fundraising campaign by name?
  - id: ListCampaigns
    intent: List fundraising campaigns
    question: Which fundraising campaigns have been created recently?
  - id: CreateCampaignAttachment
    intent: Add an attachment to a campaign
    question: How do I attach a file to a campaign?
  - id: DeleteCampaignAttachment
    intent: Delete a campaign attachment
    question: How do I remove an attachment from a campaign?
  - id: EditCampaignAttachment
    intent: Edit a campaign attachment
    question: How do I change the URL of a link attachment?
  - id: ListCampaignCategories
    intent: List campaign categories
    question: What categories are campaigns grouped into?
  - id: CreateCampaignCustomField
    intent: Add a custom field to a campaign
    question: How do I add a custom field to a campaign?
  - id: ListCampaignCustomFieldCategories
    intent: List campaign custom field categories
    question: What custom field categories are available for campaigns?
  phrasing_ops: 14
  slug: blackbaud-campaigns-api
- baseURL: https://api.sky.blackbaud.com/afe-edems
  baseurl_source: contract
  description: The Candidates API from Blackbaud — 2 operation(s) for candidates.
  name: Blackbaud Candidates API
  phrasing_intents:
  - id: V1CandidatesPost
    intent: Create a candidate record
    question: How do I add a new student to the candidate pool for an entry year?
  - id: V1CandidatesGet
    intent: List admission candidates
    question: Which students are on our waiting list for a given school year?
  - id: V1CandidatesByCandidate_idPatch
    intent: Update a candidate's record
    question: How do I mark a candidate as withdrawn from the admissions process?
  - id: V1CandidatesByCandidate_idGet
    intent: Get a candidate's record
    question: What are the details of a specific candidate's application?
  phrasing_ops: 4
  slug: blackbaud-candidates-api
- baseURL: https://api.sky.blackbaud.com/afe-edems
  baseurl_source: contract
  description: The Candidatestatuses API from Blackbaud — 2 operation(s) for candidatestatuses.
  name: Blackbaud Candidatestatuses API
  phrasing_intents:
  - id: V1CandidatestatusesGet
    intent: List candidate status changes
    question: What status changes have candidates had this admissions year?
  - id: V1CandidatestatusesByCandidate_idGet
    intent: Get one candidate's status history
    question: What has been the status history of a single applicant?
  phrasing_ops: 2
  slug: blackbaud-candidatestatuses-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Cards API from Blackbaud — 1 operation(s) for cards.
  name: Blackbaud Cards API
  phrasing_intents:
  - id: GetCard
    intent: Get a stored credit card
    question: What details are stored for a saved credit card?
  phrasing_ops: 1
  slug: blackbaud-cards-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Cardtokens API from Blackbaud — 1 operation(s) for cardtokens.
  name: Blackbaud Cardtokens API
  phrasing_intents:
  - id: CreateCardToken
    intent: Tokenize a card for future payments
    question: How do I store a donor's card so I can charge it later?
  phrasing_ops: 1
  slug: blackbaud-cardtokens-api
- baseURL: https://api.sky.blackbaud.com/treasury/v1
  baseurl_source: contract
  description: The Cashreceipts API from Blackbaud — 3 operation(s) for cashreceipts.
  name: Blackbaud Cashreceipts API
  phrasing_intents:
  - id: CreateCashReceiptAttachment
    intent: Attach a file or link to a cash receipt
    question: How do I attach a scanned copy of a receipt to a cash receipt?
  - id: ListCashReceiptCustomFields
    intent: List custom field options for cash receipts
    question: What custom fields can I set on a cash receipt?
  - id: GetCashReceipt
    intent: Get a cash receipt
    question: How do I look up one cash receipt by id?
  phrasing_ops: 3
  slug: blackbaud-cashreceipts-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Categories API from Blackbaud — 2 operation(s) for categories.
  name: Blackbaud Categories API
  phrasing_intents:
  - id: getAllCategories
    intent: List all categories
    question: What categories exist in the OneRoster catalog?
  - id: AddQueryCategory
    intent: Create a query category
    question: How do I add a new category to the query API?
  - id: getCategory
    intent: Get a query category
    question: What are the details of one query category?
  - id: putCategory
    intent: Create or update a query category
    question: How do I create a query category with a specific ID?
  - id: DeleteQueryCategory
    intent: Delete a query category
    question: How do I delete a query category?
  - id: EditQueryCategory
    intent: Edit a query category
    question: Can I change the name of an existing query category?
  phrasing_ops: 6
  slug: blackbaud-categories-api
- baseURL: https://api.sky.blackbaud.com/receivables
  baseurl_source: contract
  description: The Charges API from Blackbaud — 2 operation(s) for charges.
  name: Blackbaud Charges API
  phrasing_intents:
  - id: ListCharges
    intent: List receivable charges
    question: Which charges have been posted to my customers' accounts?
  - id: GetCharge
    intent: Get a receivable charge
    question: What are the details of one charge?
  phrasing_ops: 2
  slug: blackbaud-charges-api
- baseURL: https://api.sky.blackbaud.com/csr-connect
  baseurl_source: contract
  description: The Charities API from Blackbaud — 2 operation(s) for charities.
  name: Blackbaud Charities API
  phrasing_intents:
  - id: SearchAffiliateCharities
    intent: Search charities in my affiliate bucket
    question: How do I find charities in the bucket my affiliate is in?
  - id: SearchCharities
    intent: Search charities in a charity bucket
    question: How do I search the charities in a specific bucket?
  phrasing_ops: 2
  slug: blackbaud-charities-api
- baseURL: https://api.sky.blackbaud.com/afe-edems
  baseurl_source: contract
  description: The Checklists API from Blackbaud — 2 operation(s) for checklists.
  name: Blackbaud Checklists API
  phrasing_intents:
  - id: V1ChecklistsByCandidate_idGet
    intent: Get a candidate's checklist
    question: What does a candidate need to complete before an admissions decision?
  - id: V1ChecklistsByCandidate_idStepsPatch
    intent: Update a candidate's checklist step
    question: How do I mark a checklist step as completed for a candidate?
  phrasing_ops: 2
  slug: blackbaud-checklists-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Checkout API from Blackbaud — 4 operation(s) for checkout.
  name: Blackbaud Checkout API
  phrasing_intents:
  - id: GetPublicKey
    intent: Get the checkout public key
    question: Where do I get the public key for integrating Blackbaud Checkout?
  - id: GetSecurityToken
    intent: Get a checkout security token
    question: How long does a checkout security token stay valid?
  - id: CreateCheckoutTransaction
    intent: Charge an authorized checkout transaction
    question: How do I capture a transaction that was authorized through Blackbaud Checkout?
  - id: GetCheckoutTransaction
    intent: Look up a checkout authorization
    question: What are the details of a transaction I authorized through Blackbaud Checkout?
  phrasing_ops: 4
  slug: blackbaud-checkout-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Classes API from Blackbaud — 9 operation(s) for classes.
  name: Blackbaud Classes API
  phrasing_intents:
  - id: ListClasses
    intent: List classes
    question: What classes are offered in my course catalog?
  - id: getCategoriesForClass
    intent: List categories for a class
    question: What categories are used in a particular class?
  - id: getLineItemsForClass
    intent: List line items for a class
    question: What line items make up a class's offerings?
  - id: getResultsForLineItemForClass
    intent: List results for a class line item
    question: What results were recorded for one line item in a class?
  - id: getResultsForClass
    intent: List results for a class
    question: What overall results were recorded for a class?
  - id: getStudentsForClass
    intent: List students in a class
    question: Which students are enrolled in a class?
  - id: getResultsForStudentForClass
    intent: List a student's results in a class
    question: What results did one student earn in a class?
  - id: getTeachersForClass
    intent: List teachers for a class
    question: Who are the teachers assigned to a class?
  phrasing_ops: 9
  slug: blackbaud-classes-api
- baseURL: https://api.sky.blackbaud.com/receivables
  baseurl_source: contract
  description: The Clients API from Blackbaud — 2 operation(s) for clients.
  name: Blackbaud Clients API
  phrasing_intents:
  - id: ListClients
    intent: List receivables clients
    question: Which clients have accounts receivable?
  - id: GetClient
    intent: Get a receivables client
    question: What is the name and address of one client?
  phrasing_ops: 2
  slug: blackbaud-clients-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Codetables API from Blackbaud — 10 operation(s) for codetables.
  name: Blackbaud Codetables API
  phrasing_intents:
  - id: CreateCodeTableEntry
    intent: Add an entry to a code table
    question: How do I add a new entry to a code table by its name?
  - id: EditCodeTableEntry
    intent: Edit an existing code table entry
    question: How do I change the description of an entry I already created in a code table?
  - id: ListCodeTables
    intent: List entries in a code table
    question: What entries are defined in a given code table?
  - id: DeleteCodeTableEntry
    intent: Delete an entry from a code table
    question: How do I remove an entry from a code table by its entry ID?
  - id: ListCodeTableEntries
    intent: List all entries of a named code table
    question: How do I get all the values of a code table like gift types?
  - id: GetCodeTableEntryId
    intent: Look up a code table entry ID by description
    question: How do I find the entry ID for a description in a code table?
  - id: GetCodeTableEntryDescription
    intent: Get a code table entry's description by ID
    question: How do I see the description behind a code table entry ID?
  - id: CreateCodeTable
    intent: Create a code table (preview)
    question: How do I create a new code table in the preview API?
  phrasing_ops: 17
  slug: blackbaud-codetables-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Codetablesortmethods API from Blackbaud — 1 operation(s) for codetablesortmethods.
  name: Blackbaud Codetablesortmethods API
  phrasing_intents:
  - id: GetCodeTableSortMethod
    intent: Get a code table's sort method
    question: What sort order is a code table currently using?
  phrasing_ops: 1
  slug: blackbaud-codetablesortmethods-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Communicationpreferences API from Blackbaud — 2 operation(s) for communicationpreferences.
  name: Blackbaud Communicationpreferences API
  phrasing_intents:
  - id: CreateConstituentCommunicationPreference
    intent: Set a communication preference for a constituent
    question: How do I stop a constituent from receiving mailings by setting a communication preference?
  - id: ListCommunicationPreferences
    intent: List communication preference types
    question: What communication preference types are available for constituents?
  - id: DeleteConstituentCommunicationPreference
    intent: Delete a communication preference
    question: How do I remove a communication preference from a constituent?
  - id: EditConstituentCommunicationPreference
    intent: Edit a communication preference
    question: Can I change the start date of an existing communication preference?
  phrasing_ops: 4
  slug: blackbaud-communicationpreferences-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Communitygroups API from Blackbaud — 1 operation(s) for communitygroups.
  name: Blackbaud Communitygroups API
  phrasing_intents:
  - id: V1CommunitygroupsRostersGet
    intent: List community group rosters
    question: Which students are on each community group roster for a school year?
  phrasing_ops: 1
  slug: blackbaud-communitygroups-api
- baseURL: https://api.sky.blackbaud.com/consent
  baseurl_source: contract
  description: The Configuration API from Blackbaud — 11 operation(s) for configuration.
  name: Blackbaud Configuration API
  phrasing_intents:
  - id: AddChannelCategory
    intent: Add consent configuration for a channel and category
    question: How do I set up a new consent category for a channel?
  - id: GetConsentChannelConfiguration
    intent: List consent channel settings
    question: Which channels have consent configuration set up?
  - id: EditConsentChannel
    intent: Activate or deactivate a consent channel
    question: How do I turn a consent channel on or off?
  - id: DeleteChannelCategoryConfiguration
    intent: Delete a channel category configuration
    question: How do I remove a consent category from a channel?
  - id: EditChannelSolicitCodeAssignments
    intent: Edit solicit code assignments for a channel
    question: How do I change the solicit codes assigned to a channel?
  - id: EditConsentDefaults
    intent: Edit default consent statement and privacy policy
    question: How do I change the default consent statement?
  - id: GetConsentDefaults
    intent: Get default consent statement and privacy policy
    question: What is the default consent statement and privacy policy?
  - id: ListClientNames
    intent: List client type names
    question: What client type names are available?
  phrasing_ops: 14
  slug: blackbaud-configuration-api
- baseURL: https://api.sky.blackbaud.com/commpref
  baseurl_source: contract
  description: The Consents API from Blackbaud — 1 operation(s) for consents.
  name: Blackbaud Consents API
  phrasing_intents:
  - id: DeleteConstituentConsent
    intent: Delete a constituent consent record
    question: How do I remove a constituent's consent record?
  phrasing_ops: 1
  slug: blackbaud-consents-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituentappealresponses API from Blackbaud — 2 operation(s) for constituentappealresponses.
  name: Blackbaud Constituentappealresponses API
  phrasing_intents:
  - id: CreateConstituentAppealResponse
    intent: Record a donor's response to an appeal
    question: How do I record that a donor responded to a fundraising appeal?
  - id: EditConstituentAppealResponse
    intent: Edit a donor's appeal response
    question: Can I change a donor's response to an appeal after logging it?
  - id: GetConstituentAppealResponse
    intent: Get a donor's response to an appeal
    question: What did a donor say in response to a particular appeal?
  phrasing_ops: 3
  slug: blackbaud-constituentappealresponses-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituentappeals API from Blackbaud — 3 operation(s) for constituentappeals.
  name: Blackbaud Constituentappeals API
  phrasing_intents:
  - id: CreateConstituentAppeal
    intent: Record that a constituent was sent an appeal
    question: How do I track that a donor received a fundraising appeal?
  - id: DeleteConstituentAppeal
    intent: Delete a constituent appeal record
    question: Can I remove a constituent appeal record?
  - id: EditConstituentAppeal
    intent: Edit a constituent appeal record
    question: Can I change the mailing a constituent appeal went out on?
  - id: GetConstituentAppeal
    intent: Get a constituent appeal record
    question: What appeal and mailing was a constituent sent?
  - id: ListConstituentAppeals
    intent: List appeals sent to a constituent
    question: Which appeals has a particular constituent received?
  phrasing_ops: 5
  slug: blackbaud-constituentappeals-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituentattributes API from Blackbaud — 2 operation(s) for constituentattributes.
  name: Blackbaud Constituentattributes API
  phrasing_intents:
  - id: CreateConstituentAttribute
    intent: Add an attribute to a constituent record
    question: How do I add a custom attribute to a donor's record?
  - id: DeleteConstituentAttribute
    intent: Delete a constituent attribute
    question: How do I remove a custom field I added to constituents?
  - id: EditConstituentAttribute
    intent: Edit a constituent attribute
    question: How do I change the value of an existing constituent attribute?
  - id: GetConstituentAttribute
    intent: Get a constituent attribute
    question: What value is stored on a particular constituent attribute?
  phrasing_ops: 4
  slug: blackbaud-constituentattributes-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Constituentcodes API from Blackbaud — 2 operation(s) for constituentcodes.
  name: Blackbaud Constituentcodes API
  phrasing_intents:
  - id: CreateConstituentCode
    intent: Add a code to a constituent
    question: How do I tag a donor with a code like major donor?
  - id: DeleteConstituentCode
    intent: Remove a constituent code
    question: How do I remove a code from a constituent?
  - id: EditConstituentCode
    intent: Change a constituent code
    question: How do I change the start date on an existing constituent code?
  phrasing_ops: 3
  slug: blackbaud-constituentcodes-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Constituentcodetypes API from Blackbaud — 1 operation(s) for constituentcodetypes.
  name: Blackbaud Constituentcodetypes API
  phrasing_intents:
  - id: ListConstituentCodeTypes
    intent: List constituent code types
    question: What code types are available for constituents?
  phrasing_ops: 1
  slug: blackbaud-constituentcodetypes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituentcorrespondencecodes API from Blackbaud — 3 operation(s) for constituentcorrespondencecodes.
  name: Blackbaud Constituentcorrespondencecodes API
  phrasing_intents:
  - id: CreateConstituentCorrespondenceCode
    intent: Record a correspondence code for a constituent
    question: How do I log that a constituent received a particular correspondence code?
  - id: DeleteConstituentCorrespondenceCode
    intent: Delete a constituent correspondence record
    question: How do I remove a correspondence record for a constituent?
  - id: EditConstituentCorrespondenceCode
    intent: Edit a constituent correspondence record
    question: Can I change the correspondence code on a record I already created?
  - id: GetConstituentCorrespondenceCode
    intent: Get a constituent correspondence record
    question: What correspondence code was recorded for a constituent?
  - id: EditConstituentCorrespondenceCodeResponse
    intent: Record a constituent's response to correspondence
    question: How do I record a constituent's reply to a correspondence code?
  - id: GetConstituentCorrespondenceCodeResponse
    intent: Get a constituent's response to correspondence
    question: What did a constituent reply to a correspondence code?
  phrasing_ops: 6
  slug: blackbaud-constituentcorrespondencecodes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituentinactivityreasoncodes API from Blackbaud — 1 operation(s) for constituentinactivityreasoncodes.
  name: Blackbaud Constituentinactivityreasoncodes API
  phrasing_intents:
  - id: ListConstituentInactivityReasonCodes
    intent: List inactivity reason codes
    question: What reason codes mark a constituent as inactive?
  phrasing_ops: 1
  slug: blackbaud-constituentinactivityreasoncodes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituentmergeconfiguration API from Blackbaud — 1 operation(s) for constituentmergeconfiguration.
  name: Blackbaud Constituentmergeconfiguration API
  phrasing_intents:
  - id: ListConstituentMergeConfigurations
    intent: List constituent merge configurations
    question: Which merge configurations can I use to merge constituents?
  phrasing_ops: 1
  slug: blackbaud-constituentmergeconfiguration-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituentnotes API from Blackbaud — 3 operation(s) for constituentnotes.
  name: Blackbaud Constituentnotes API
  phrasing_intents:
  - id: CreateConstituentNote
    intent: Add a note on a constituent
    question: How do I record a handwritten note about a donor in the CRM?
  - id: DeleteConstituentNote
    intent: Delete a constituent note
    question: How do I remove a note from a constituent's record?
  - id: EditConstituentNote
    intent: Edit a constituent note
    question: How do I change the text of a note on a constituent?
  - id: ViewConstituentNote
    intent: View a constituent note
    question: How do I read the text of a note on a constituent?
  phrasing_ops: 4
  slug: blackbaud-constituentnotes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Constituents API from Blackbaud — 89 operation(s) for constituents.
  name: Blackbaud Constituents API
  slug: blackbaud-constituents-api
- baseURL: https://api.sky.blackbaud.com/commpref
  baseurl_source: contract
  description: The Constituentsolicitcodes API from Blackbaud — 2 operation(s) for constituentsolicitcodes.
  name: Blackbaud Constituentsolicitcodes API
  phrasing_intents:
  - id: CreateConstituentSolicitCode
    intent: Set a communication solicit code for a constituent
    question: How do I stop a constituent from receiving a certain type of mail?
  - id: DeleteConstituentSolicitCode
    intent: Delete a constituent solicit code
    question: How do I remove a communication restriction from a constituent?
  - id: EditConstituentSolicitCode
    intent: Change an existing constituent solicit code
    question: Can I change the solicit code on a constituent that already has one?
  phrasing_ops: 3
  slug: blackbaud-constituentsolicitcodes-api
- baseURL: https://api.sky.blackbaud.com/grantmaking
  baseurl_source: contract
  description: The Contacts API from Blackbaud — 3 operation(s) for contacts.
  name: Blackbaud Contacts API
  phrasing_intents:
  - id: GetContactClassifications
    intent: List contact classifications
    question: What contact classifications exist for grantmaking contacts?
  - id: SearchContact
    intent: Search grantmaking contacts
    question: How do I find contacts who live in a certain city?
  - id: GetContact
    intent: Get a grantmaking contact
    question: How do I look up one contact by ID?
  phrasing_ops: 3
  slug: blackbaud-contacts-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Content API from Blackbaud — 7 operation(s) for content.
  name: Blackbaud Content API
  phrasing_intents:
  - id: V1ContentAnnouncementsGet
    intent: List announcements
    question: What school announcements are posted for my child?
  - id: V1ContentAnnouncementsCategoriesGet
    intent: List announcement categories
    question: What announcement categories exist?
  - id: V1ContentEventsGet
    intent: List events from the content feed
    question: What events are in the school content feed?
  - id: V1ContentEventsCategoriesGet
    intent: List event categories
    question: What event categories are available?
  - id: V1ContentNewsCategoriesGet
    intent: List news categories
    question: What news categories exist?
  - id: V1ContentNewsItemsGet
    intent: List news items
    question: What news items are posted for my child?
  - id: V1ContentResourcesGet
    intent: List resource board items
    question: What resources are posted on the resource board?
  phrasing_ops: 7
  slug: blackbaud-content-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Contentmanagement API from Blackbaud — 7 operation(s) for contentmanagement.
  name: Blackbaud Contentmanagement API
  phrasing_intents:
  - id: V1ContentmanagementAnnouncementsCategoriesGet
    intent: List announcement categories
    question: What announcement categories exist for posting school announcements?
  - id: V1ContentmanagementAnnouncementsListPost
    intent: List announcements
    question: How do I pull the school's latest announcements?
  - id: V1ContentmanagementNewsCategoriesGet
    intent: List news categories
    question: What news categories are available for school news?
  - id: V1ContentmanagementNewsListPost
    intent: List news items
    question: How do I get the school's latest news articles?
  - id: V1ContentmanagementPhotoalbumsCategoriesGet
    intent: List photo album categories
    question: What photo album categories exist for school photos?
  - id: V1ContentmanagementPhotoalbumsListPost
    intent: List photo albums
    question: How do I get the school's photo albums?
  - id: V1ContentmanagementPhotoalbumsByAlbum_idGet
    intent: List photos in a photo album
    question: How do I see the photos inside one photo album?
  phrasing_ops: 7
  slug: blackbaud-contentmanagement-api
- baseURL: https://api.sky.blackbaud.com/afe-edems
  baseurl_source: contract
  description: The Contracts API from Blackbaud — 3 operation(s) for contracts.
  name: Blackbaud Contracts API
  phrasing_intents:
  - id: V1ContractsByUser_idGet
    intent: List a student's contracts
    question: What contracts does a student have on file?
  - id: V1ContractsByUser_idByContract_idPatch
    intent: Update a student contract's insurance
    question: Can I record that a student has purchased tuition insurance on their contract?
  - id: V1ContractsByUser_idByContract_idGet
    intent: Get a student contract
    question: What are the details of one contract a student signed?
  - id: V1ContractsByUser_idByContract_idPaymentplansBySigner_idInsurancePatch
    intent: Update insurance on a student payment plan
    question: How do I record the policy number and amount paid for a student's insurance?
  phrasing_ops: 4
  slug: blackbaud-contracts-api
- baseURL: https://api.sky.blackbaud.com/alt-mktmg
  baseurl_source: contract
  description: The Correspondencecodes API from Blackbaud — 3 operation(s) for correspondencecodes.
  name: Blackbaud Correspondencecodes API
  phrasing_intents:
  - id: CreateCorrespondenceCode
    intent: Create a correspondence code
    question: How do I add a new correspondence code for tracking mailings?
  - id: ListCorrespondenceCodes
    intent: List correspondence codes
    question: Which correspondence codes are set up in the system?
  - id: DeleteCorrespondenceCode
    intent: Delete a correspondence code
    question: How do I remove a correspondence code we no longer use?
  - id: EditCorrespondenceCode
    intent: Edit a correspondence code
    question: Can I change the description of an existing correspondence code?
  - id: GetCorrespondenceCode
    intent: Get a correspondence code
    question: What category and description does a correspondence code have?
  phrasing_ops: 5
  slug: blackbaud-correspondencecodes-api
- baseURL: https://api.sky.blackbaud.com/lst-lists
  baseurl_source: contract
  description: The Count API from Blackbaud — 1 operation(s) for count.
  name: Blackbaud Count API
  phrasing_intents:
  - id: GetCount
    intent: Count records matching a filter
    question: How many records match a given filter?
  phrasing_ops: 1
  slug: blackbaud-count-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Countries API from Blackbaud — 1 operation(s) for countries.
  name: Blackbaud Countries API
  phrasing_intents:
  - id: ListCountries
    intent: List countries available for addresses
    question: Which countries can I select for a constituent's address?
  phrasing_ops: 1
  slug: blackbaud-countries-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Courses API from Blackbaud — 2 operation(s) for courses.
  name: Blackbaud Courses API
  phrasing_intents:
  - id: getAllCourses
    intent: List courses
    question: What courses are available in my OneRoster data?
  - id: getCourse
    intent: Get a course
    question: How do I look up one course by its ID?
  phrasing_ops: 2
  slug: blackbaud-courses-api
- baseURL: https://api.sky.blackbaud.com/list
  baseurl_source: contract
  description: The Createlistfromids API from Blackbaud — 1 operation(s) for createlistfromids.
  name: Blackbaud Createlistfromids API
  phrasing_intents:
  - id: CreateListFromIds
    intent: Create a list from a set of identifiers
    question: How do I build a new list from a batch of constituent, gift, action or opportunity IDs?
  phrasing_ops: 1
  slug: blackbaud-createlistfromids-api
- baseURL: https://api.sky.blackbaud.com/treasury/v1
  baseurl_source: contract
  description: The Creditcardaccounts API from Blackbaud — 2 operation(s) for creditcardaccounts.
  name: Blackbaud Creditcardaccounts API
  phrasing_intents:
  - id: ListCreditCardAccounts
    intent: List credit card accounts
    question: Which credit card accounts do we have on file?
  - id: ListCreditCardsSingleCreditCardAccount
    intent: List credit cards on a credit card account
    question: Which credit cards are attached to a particular credit card account?
  phrasing_ops: 2
  slug: blackbaud-creditcardaccounts-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Creditmemos API from Blackbaud — 3 operation(s) for creditmemos.
  name: Blackbaud Creditmemos API
  phrasing_intents:
  - id: CreateCreditMemo
    intent: Create a vendor credit memo
    question: How do I issue a credit to a vendor?
  - id: ListCreditMemos
    intent: List credit memos
    question: Which vendor credit memos were issued last month?
  - id: ListCreditMemoCustomFields
    intent: List custom fields for credit memos
    question: What custom fields can I set on a credit memo?
  - id: GetCreditMemo
    intent: Get a credit memo
    question: What are the details of one credit memo?
  - id: DeleteCreditMemo
    intent: Delete a credit memo
    question: Can I delete a credit memo I no longer need?
  - id: EditCreditMemo
    intent: Edit a credit memo
    question: Can I change the amount or vendor on an existing credit memo?
  phrasing_ops: 6
  slug: blackbaud-creditmemos-api
- baseURL: https://api.sky.blackbaud.com/receivables
  baseurl_source: contract
  description: The Credits API from Blackbaud — 2 operation(s) for credits.
  name: Blackbaud Credits API
  phrasing_intents:
  - id: ListCredits
    intent: List receivables credits
    question: Which credits have been issued against receivables?
  - id: GetCredits
    intent: Get one receivables credit
    question: What are the details of a specific credit?
  phrasing_ops: 2
  slug: blackbaud-credits-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Currencies API from Blackbaud — 2 operation(s) for currencies.
  name: Blackbaud Currencies API
  phrasing_intents:
  - id: ListCurrencies
    intent: List all currencies
    question: Which currencies are available in the system?
  - id: ViewCurrencyConfiguration
    intent: View a currency's formatting configuration
    question: How do I format a currency value, like dollars or euros?
  phrasing_ops: 2
  slug: blackbaud-currencies-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Currencyconfiguration API from Blackbaud — 1 operation(s) for currencyconfiguration.
  name: Blackbaud Currencyconfiguration API
  phrasing_intents:
  - id: GetCurrencyConfiguration
    intent: Get the default country's currency settings
    question: What base and default currencies does the tenant use?
  phrasing_ops: 1
  slug: blackbaud-currencyconfiguration-api
- baseURL: https://api.sky.blackbaud.com/customfield
  baseurl_source: contract
  description: The Customfieldcategories API from Blackbaud — 2 operation(s) for customfieldcategories.
  name: Blackbaud Customfieldcategories API
  phrasing_intents:
  - id: AddCustomFieldCategory
    intent: Add a custom field category
    question: How do I add a new custom field category to a record type?
  - id: GetCustomFieldCategories
    intent: List custom field categories
    question: What custom field categories exist for a record type?
  - id: DeleteCustomField
    intent: Delete a custom field category
    question: Can I delete a custom field category?
  - id: EditCustomFieldCategory
    intent: Edit a custom field category
    question: How do I rename or resequence an existing custom field category?
  - id: GetCustomFieldCategoryById
    intent: Get a custom field category
    question: How do I look up a custom field category by ID?
  phrasing_ops: 5
  slug: blackbaud-customfieldcategories-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Customfields API from Blackbaud — 1 operation(s) for customfields.
  name: Blackbaud Customfields API
  phrasing_intents:
  - id: V1CustomfieldsGet
    intent: List custom fields
    question: What custom fields are defined for my school?
  phrasing_ops: 1
  slug: blackbaud-customfields-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Dataforms API from Blackbaud — 3 operation(s) for dataforms.
  name: Blackbaud Dataforms API
  phrasing_intents:
  - id: GetDataFormDefaults
    intent: Get default values for a data form
    question: What default values does a new record on a data form start with?
  - id: CreateDataFormRecord
    intent: Create a record through a data form
    question: How do I save a new record through an add data form?
  - id: GetDataFormRecord
    intent: Get a record from a data form
    question: How do I read an existing record saved through a data form?
  - id: UpdateDataFormRecord
    intent: Update a record on a data form
    question: How do I edit an existing record saved through a data form?
  phrasing_ops: 4
  slug: blackbaud-dataforms-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Datalists API from Blackbaud — 1 operation(s) for datalists.
  name: Blackbaud Datalists API
  phrasing_intents:
  - id: LoadDataList
    intent: Load an Infinity data list
    question: How do I fetch an Infinity data list by its GUID?
  phrasing_ops: 1
  slug: blackbaud-datalists-api
- baseURL: https://api.sky.blackbaud.com/lst-lists
  baseurl_source: contract
  description: The Datamodels API from Blackbaud — 2 operation(s) for datamodels.
  name: Blackbaud Datamodels API
  phrasing_intents:
  - id: GetDataModels
    intent: List available data models
    question: Which data models are available in SKY?
  - id: GetDataModel
    intent: Get a data model
    question: What does a specific data model contain?
  phrasing_ops: 2
  slug: blackbaud-datamodels-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Defaultrecognitioncredits API from Blackbaud — 1 operation(s) for defaultrecognitioncredits.
  name: Blackbaud Defaultrecognitioncredits API
  phrasing_intents:
  - id: ListDefaultRecognitionCredits
    intent: List default recognition credits
    question: What default recognition credits are given to a constituent or acquisition list?
  phrasing_ops: 1
  slug: blackbaud-defaultrecognitioncredits-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Degrees API from Blackbaud — 1 operation(s) for degrees.
  name: Blackbaud Degrees API
  phrasing_intents:
  - id: V1DegreesStudentdegreesByStudent_idGet
    intent: List a student's degrees and majors
    question: What degrees and majors has a student earned?
  phrasing_ops: 1
  slug: blackbaud-degrees-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Demographics API from Blackbaud — 2 operation(s) for demographics.
  name: Blackbaud Demographics API
  phrasing_intents:
  - id: getAllDemographics
    intent: List demographic data for all users
    question: What demographic data is stored for every user?
  - id: getDemographics
    intent: Get one user's demographic data
    question: How do I look up a single student's demographic details?
  phrasing_ops: 2
  slug: blackbaud-demographics-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Departments API from Blackbaud — 1 operation(s) for departments.
  name: Blackbaud Departments API
  phrasing_intents:
  - id: ListAccountsPayableDepartments
    intent: List accounts payable departments
    question: Which departments are set up for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-departments-api
- baseURL: https://api.sky.blackbaud.com/treasury/v1
  baseurl_source: contract
  description: The Deposits API from Blackbaud — 2 operation(s) for deposits.
  name: Blackbaud Deposits API
  phrasing_intents:
  - id: GetDeposit
    intent: Get a deposit
    question: What is the amount and status of a deposit?
  - id: CreateCashReceipt
    intent: Add a cash receipt to a deposit
    question: How do I record a cash receipt against a deposit?
  - id: ListCashReceiptsSingleDeposit
    intent: List cash receipts on a deposit
    question: Which cash receipts make up a deposit?
  phrasing_ops: 3
  slug: blackbaud-deposits-api
- baseURL: https://api.sky.blackbaud.com/alt-fndmg
  baseurl_source: contract
  description: The Designations API from Blackbaud — 3 operation(s) for designations.
  name: Blackbaud Designations API
  phrasing_intents:
  - id: ListDesignationHierarchies
    intent: List designation hierarchies
    question: What hierarchy levels exist for designations?
  - id: ListDesignations
    intent: List donation designations
    question: What designations are set up for donor allocation?
  - id: SearchDesignations
    intent: Search designations
    question: How do I find a designation by its public name?
  phrasing_ops: 3
  slug: blackbaud-designations-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Directdebitaccounts API from Blackbaud — 1 operation(s) for directdebitaccounts.
  name: Blackbaud Directdebitaccounts API
  phrasing_intents:
  - id: GetDirectDebitAccount
    intent: Get a stored direct debit account
    question: What details are stored for a direct debit account?
  phrasing_ops: 1
  slug: blackbaud-directdebitaccounts-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Directdebitaccounttokens API from Blackbaud — 1 operation(s) for directdebitaccounttokens.
  name: Blackbaud Directdebitaccounttokens API
  phrasing_intents:
  - id: CreateDirectDebitAccountToken
    intent: Create a direct debit account token
    question: How do I tokenize a bank account for direct debit payments?
  phrasing_ops: 1
  slug: blackbaud-directdebitaccounttokens-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Directories API from Blackbaud — 2 operation(s) for directories.
  name: Blackbaud Directories API
  phrasing_intents:
  - id: V1DirectoriesGet
    intent: List school directories
    question: Which directories can I browse as a parent, faculty or student?
  - id: V1DirectoriesByDirectory_idGet
    intent: Search a directory
    question: How do I search a directory for a person by name?
  phrasing_ops: 2
  slug: blackbaud-directories-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Disbursements API from Blackbaud — 2 operation(s) for disbursements.
  name: Blackbaud Disbursements API
  phrasing_intents:
  - id: ListDisbursement
    intent: List disbursements
    question: Which disbursements have been processed for a payment configuration?
  - id: ListDisbursementTransactions
    intent: List transactions in a disbursement
    question: Which transactions made up a particular disbursement?
  phrasing_ops: 2
  slug: blackbaud-disbursements-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Distributionsets API from Blackbaud — 4 operation(s) for distributionsets.
  name: Blackbaud Distributionsets API
  phrasing_intents:
  - id: CreateCashManagementDistributionSet
    intent: Create a cash management distribution set
    question: How do I create a cash management distribution set with line items?
  - id: ListCashManagementDistributionSets
    intent: List cash management distribution sets
    question: Which cash management distribution sets are set up for my general ledger?
  - id: DeleteCashManagementDistributionSet
    intent: Delete a cash management distribution set
    question: How do I remove a cash management distribution set?
  - id: EditCashManagementDistributionSet
    intent: Edit a cash management distribution set
    question: Can I change the line items on an existing cash management set?
  - id: GetCashManagementDistributionSet
    intent: Get a cash management distribution set
    question: What are the details of one cash management distribution set?
  - id: CreateTransactionDistributionSet
    intent: Create a transaction distribution set
    question: How do I create a transaction distribution set for a journal entry?
  - id: ListTransactionDistributionSets
    intent: List transaction distribution sets
    question: Which transaction distribution sets exist for journal entries?
  - id: DeleteTransactionDistributionSet
    intent: Delete a transaction distribution set
    question: How do I remove a transaction distribution set?
  phrasing_ops: 10
  slug: blackbaud-distributionsets-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Documents API from Blackbaud — 1 operation(s) for documents.
  name: Blackbaud Documents API
  phrasing_intents:
  - id: CreateDocument
    intent: Create a document upload location
    question: How do I get a unique document identifier for a file attachment?
  phrasing_ops: 1
  slug: blackbaud-documents-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Dorms API from Blackbaud — 2 operation(s) for dorms.
  name: Blackbaud Dorms API
  phrasing_intents:
  - id: V1DormsAllGet
    intent: List dorms by school level
    question: Which dorms are available at a given school level?
  - id: V1DormsRostersGet
    intent: Get dorm rosters for a year
    question: Who lives in each dorm for a given school year?
  phrasing_ops: 2
  slug: blackbaud-dorms-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Educationalhistories API from Blackbaud — 3 operation(s) for educationalhistories.
  name: Blackbaud Educationalhistories API
  phrasing_intents:
  - id: CreateEducation
    intent: Add an education history record
    question: How do I record a person's education history for a donor?
  - id: SearchEducations
    intent: Search education history records
    question: Which alumni graduated from a particular school?
  - id: DeleteEducation
    intent: Delete an education history record
    question: How do I remove an education record from a constituent?
  - id: EditEducation
    intent: Edit a person's education record
    question: How do I mark a graduate's education as finished?
  - id: GetEducation
    intent: Get an education history record
    question: What program and degree are on a specific education record?
  phrasing_ops: 5
  slug: blackbaud-educationalhistories-api
- baseURL: https://api.sky.blackbaud.com/alt-fndmg
  baseurl_source: contract
  description: The Educationalhistory API from Blackbaud — 1 operation(s) for educationalhistory.
  name: Blackbaud Educationalhistory API
  phrasing_intents:
  - id: SearchEducationalHistories
    intent: Find a donor's educational history
    question: Can I find a donor's education history by school name?
  phrasing_ops: 1
  slug: blackbaud-educationalhistory-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Educations API from Blackbaud — 15 operation(s) for educations.
  name: Blackbaud Educations API
  phrasing_intents:
  - id: CreateConstituentEducation
    intent: Add an education record for a constituent
    question: How do I record a constituent's education at a school?
  - id: ListConstituentEducationsAllConstituents
    intent: List education records for all constituents
    question: How do I pull every education record across all constituents?
  - id: CreateEducationCustomField
    intent: Add a custom field to an education record
    question: How do I attach a custom field to a constituent's education record?
  - id: ListEducationCustomFieldCategoryDetails
    intent: List education custom field categories
    question: What custom field categories exist for education records?
  - id: ListEducationCustomFieldCategoryValues
    intent: List values for an education custom field category
    question: What values can I pick for a given education custom field category?
  - id: DeleteEducationCustomField
    intent: Delete an education custom field
    question: How do I remove a custom field from an education record?
  - id: EditEducationCustomField
    intent: Edit an education custom field
    question: How do I change the value of an education custom field?
  - id: ListEducationDegreeClasses
    intent: List UK degree classes
    question: What degree classes are available for UK databases?
  phrasing_ops: 18
  slug: blackbaud-educations-api
- baseURL: https://api.sky.blackbaud.com/statistical-unit
  baseurl_source: contract
  description: The Elements API from Blackbaud — 1 operation(s) for elements.
  name: Blackbaud Elements API
  phrasing_intents:
  - id: ListElements
    intent: List statistical elements
    question: What elements are available for tracking statistical units?
  phrasing_ops: 1
  slug: blackbaud-elements-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Emailaddresses API from Blackbaud — 2 operation(s) for emailaddresses.
  name: Blackbaud Emailaddresses API
  phrasing_intents:
  - id: CreateConstituentEmailAddress
    intent: Add an email address to a constituent
    question: How do I add a new email address for a donor?
  - id: ListConstituentEmailAddressesAllConstituents
    intent: List email addresses across all constituents
    question: How do I get every email address on every constituent?
  - id: DeleteConstituentEmailAddress
    intent: Delete an email address
    question: How do I remove an email address from a constituent?
  - id: EditConstituentEmailAddress
    intent: Edit an email address
    question: How do I change an existing email address?
  - id: GetConstituentEmailAddress
    intent: Get one email address
    question: What type and status does one email address have?
  phrasing_ops: 5
  slug: blackbaud-emailaddresses-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Emailaddresstypes API from Blackbaud — 1 operation(s) for emailaddresstypes.
  name: Blackbaud Emailaddresstypes API
  phrasing_intents:
  - id: ListEmailAddressTypes
    intent: List email address types
    question: What types of email addresses can I record for a constituent?
  phrasing_ops: 1
  slug: blackbaud-emailaddresstypes-api
- baseURL: https://api.sky.blackbaud.com/csr-connect
  baseurl_source: contract
  description: The Employees API from Blackbaud — 18 operation(s) for employees.
  name: Blackbaud Employees API
  phrasing_intents:
  - id: GetEmployeeDetailsByEmployeeId
    intent: Look up an employee profile by ID (special characters)
    question: How do I look up an employee when their ID has special characters?
  - id: GetEmployeeDetailsById
    intent: Look up an employee by affiliate employee ID
    question: How do I find an employee using the ID from our HR system?
  - id: GetEmployeeGiveCharityBucket
    intent: Get an employee's eligible giving charities
    question: Which charities can an employee donate to through CSRconnect?
  - id: GetEmployeeVolunteerCharityBucket
    intent: Get an employee's eligible volunteering charities
    question: Which charities can an employee volunteer for?
  - id: GetEmployeeCustomQuestions
    intent: Get an employee's custom question responses
    question: What did an employee answer on a custom question set?
  - id: GetEmployeeGiveCampaignMetricsById
    intent: Get an employee's giving campaign participation
    question: How has an employee participated in a specific giving campaign?
  - id: ListEmployeeGroups
    intent: List the groups an employee belongs to
    question: Which groups is an employee a member of?
  - id: GetEmployeeMetrics
    intent: Get an employee's giving and volunteering metrics
    question: What are an employee's total giving and volunteering participation numbers?
  phrasing_ops: 23
  slug: blackbaud-employees-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Enrollments API from Blackbaud — 2 operation(s) for enrollments.
  name: Blackbaud Enrollments API
  phrasing_intents:
  - id: getAllEnrollments
    intent: List student enrollments
    question: Which students are enrolled in a course?
  - id: getEnrollment
    intent: Get one enrollment
    question: How do I look up a single student enrollment?
  phrasing_ops: 2
  slug: blackbaud-enrollments-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventattachmenttags API from Blackbaud — 1 operation(s) for eventattachmenttags.
  name: Blackbaud Eventattachmenttags API
  phrasing_intents:
  - id: GetEventAttachmentTags
    intent: List event attachment tags
    question: What tags can I attach to event files?
  phrasing_ops: 1
  slug: blackbaud-eventattachmenttags-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventattachmentupload API from Blackbaud — 1 operation(s) for eventattachmentupload.
  name: Blackbaud Eventattachmentupload API
  phrasing_intents:
  - id: CreateEventAttachmentUpload
    intent: Create a document upload location for an event
    question: How do I get a URL to upload a physical file for an event attachment?
  phrasing_ops: 1
  slug: blackbaud-eventattachmentupload-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventcategories API from Blackbaud — 2 operation(s) for eventcategories.
  name: Blackbaud Eventcategories API
  phrasing_intents:
  - id: CreateEventCategory
    intent: Create an event category
    question: How do I add a new category for events?
  - id: GetEventCategories
    intent: List event categories
    question: What event categories are set up for events?
  - id: DeleteEventCategory
    intent: Delete an event category
    question: How do I remove an event category?
  - id: EditEventCategory
    intent: Edit an event category
    question: Can I rename an existing event category?
  phrasing_ops: 4
  slug: blackbaud-eventcategories-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventfees API from Blackbaud — 1 operation(s) for eventfees.
  name: Blackbaud Eventfees API
  phrasing_intents:
  - id: DeleteEventFee
    intent: Delete an event fee
    question: How do I remove a fee from an event?
  - id: EditEventFee
    intent: Edit an event fee
    question: How do I change the cost of an event fee?
  phrasing_ops: 2
  slug: blackbaud-eventfees-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventgroups API from Blackbaud — 1 operation(s) for eventgroups.
  name: Blackbaud Eventgroups API
  phrasing_intents:
  - id: GetEventGroups
    intent: List event groups
    question: What event groups are set up for events?
  phrasing_ops: 1
  slug: blackbaud-eventgroups-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventlist API from Blackbaud — 1 operation(s) for eventlist.
  name: Blackbaud Eventlist API
  phrasing_intents:
  - id: GetEventList
    intent: List events
    question: What events are scheduled for a given date range?
  phrasing_ops: 1
  slug: blackbaud-eventlist-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventparticipantbenefits API from Blackbaud — 6 operation(s) for eventparticipantbenefits.
  name: Blackbaud Eventparticipantbenefits API
  phrasing_intents:
  - id: AddParticipantBenefit
    intent: Give a participant a benefit
    question: How do I give a participant a benefit at an event?
  - id: EditParticipantBenefit
    intent: Change a participant benefit
    question: Can I change the quantity of a benefit already given to a participant?
  - id: EditEventParticipantBenefitNotes
    intent: Edit benefit notes for a participant
    question: Can I add notes to a participant's benefits?
  - id: DeleteParticipantBenefit
    intent: Delete a participant benefit
    question: How do I remove a benefit from a participant?
  - id: GetEventParticipantBenefit
    intent: Get one participant benefit
    question: What quantity and unit cost does a participant benefit have?
  - id: EditParticipantWaiveBenefits
    intent: Waive benefits for a participant
    question: Can I mark a participant as waiving benefits?
  - id: GetEventParticipantBenefitCollection
    intent: List a participant's benefits
    question: What benefits has a participant received?
  - id: GetParticipantWaiveBenefits
    intent: Check a participant's benefit waiver status
    question: Has a participant waived benefits?
  phrasing_ops: 8
  slug: blackbaud-eventparticipantbenefits-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Eventparticipantoptions API from Blackbaud — 1 operation(s) for eventparticipantoptions.
  name: Blackbaud Eventparticipantoptions API
  phrasing_intents:
  - id: DeleteEventParticipantOption
    intent: Delete an event participant option
    question: How do I remove a participant option from an event?
  - id: EditEventParticipantOption
    intent: Edit an event participant option
    question: How do I rename an event participant option?
  phrasing_ops: 2
  slug: blackbaud-eventparticipantoptions-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Eventprices API from Blackbaud — 1 operation(s) for eventprices.
  name: Blackbaud Eventprices API
  phrasing_intents:
  - id: ListEventPrices
    intent: List prices for an event
    question: What ticket prices are set for an event?
  phrasing_ops: 1
  slug: blackbaud-eventprices-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Events API from Blackbaud — 24 operation(s) for events.
  name: Blackbaud Events API
  phrasing_intents:
  - id: CreateEvent
    intent: Create an event record
    question: How do I add a new event record to the system?
  - id: SearchEvents
    intent: Search events
    question: How do I search events by name and location?
  - id: DeleteEvent
    intent: Delete an event record
    question: How do I remove an event record from the system?
  - id: EditEvent
    intent: Edit an event record
    question: How do I change the start date of an existing event record?
  - id: GetEvent
    intent: Get an event record
    question: How do I view the details of one event record?
  - id: ListEventAppeals
    intent: List appeals linked to an event
    question: Which fundraising appeals are linked to a given event?
  - id: ListEventRegistrants
    intent: List registrants for an event
    question: Who has registered for a particular event?
  - id: ViewEvent
    intent: View an event summary
    question: What summary information is available for an event?
  phrasing_ops: 37
  slug: blackbaud-events-api
- baseURL: https://api.sky.blackbaud.com/lst-lists
  baseurl_source: contract
  description: The Executeadvancedaggregation API from Blackbaud — 1 operation(s) for executeadvancedaggregation.
  name: Blackbaud Executeadvancedaggregation API
  phrasing_intents:
  - id: GetAdvancedAggregationResults
    intent: Run an advanced aggregation
    question: How do I run an advanced aggregation on a data model?
  phrasing_ops: 1
  slug: blackbaud-executeadvancedaggregation-api
- baseURL: https://api.sky.blackbaud.com/lst-lists
  baseurl_source: contract
  description: The Executeaggregation API from Blackbaud — 1 operation(s) for executeaggregation.
  name: Blackbaud Executeaggregation API
  phrasing_intents:
  - id: GetAggregationResults
    intent: Run an aggregation on a data model
    question: How do I run a SUM or COUNT aggregation on a data model?
  phrasing_ops: 1
  slug: blackbaud-executeaggregation-api
- baseURL: https://api.sky.blackbaud.com/lst-lists
  baseurl_source: contract
  description: The Executequery API from Blackbaud — 1 operation(s) for executequery.
  name: Blackbaud Executequery API
  phrasing_intents:
  - id: GetQueryResults
    intent: Run a query and return its records
    question: How do I run a query against a data model and get back the matching records?
  phrasing_ops: 1
  slug: blackbaud-executequery-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Expenses API from Blackbaud — 1 operation(s) for expenses.
  name: Blackbaud Expenses API
  phrasing_intents:
  - id: DeleteEventExpense
    intent: Delete an event expense
    question: Can I remove an event expense I recorded by mistake?
  - id: EditEventExpense
    intent: Edit an event expense
    question: How do I correct the amount or vendor on an event expense?
  - id: GetEventExpense
    intent: Get an event expense
    question: How do I look up one event expense by its ID?
  phrasing_ops: 3
  slug: blackbaud-expenses-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Expensetypes API from Blackbaud — 1 operation(s) for expensetypes.
  name: Blackbaud Expensetypes API
  phrasing_intents:
  - id: GetEventExpenseTypes
    intent: List event expense types
    question: What expense types can I charge attendees for an event?
  phrasing_ops: 1
  slug: blackbaud-expensetypes-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Fiscalyears API from Blackbaud — 1 operation(s) for fiscalyears.
  name: Blackbaud Fiscalyears API
  phrasing_intents:
  - id: ListFiscalYears
    intent: List fiscal years
    question: What fiscal years are set up in the general ledger?
  phrasing_ops: 1
  slug: blackbaud-fiscalyears-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Fobs API from Blackbaud — 1 operation(s) for fobs.
  name: Blackbaud Fobs API
  phrasing_intents:
  - id: ListFOBs
    intent: List freight on board options
    question: What freight on board terms are available for invoices?
  phrasing_ops: 1
  slug: blackbaud-fobs-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Formfields API from Blackbaud — 2 operation(s) for formfields.
  name: Blackbaud Formfields API
  phrasing_intents:
  - id: SearchFormFields
    intent: Search form fields
    question: How do I find the field key for a question on a grant application form?
  - id: GetApplicantResponseTranslationsAsync
    intent: Get applicant response translations for a form
    question: How do I get the translated responses applicants gave on a form?
  phrasing_ops: 2
  slug: blackbaud-formfields-api
- baseURL: https://api.sky.blackbaud.com/fms-rport
  baseurl_source: contract
  description: The Forms API from Blackbaud — 1 operation(s) for forms.
  name: Blackbaud Forms API
  phrasing_intents:
  - id: GetDonationForms
    intent: List donation forms
    question: Which donation forms exist in my account?
  phrasing_ops: 1
  slug: blackbaud-forms-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Fundingsources API from Blackbaud — 1 operation(s) for fundingsources.
  name: Blackbaud Fundingsources API
  phrasing_intents:
  - id: SearchFundingSources
    intent: Search funding sources
    question: How do I find funding sources that cover budget overages?
  phrasing_ops: 1
  slug: blackbaud-fundingsources-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Fundraisers API from Blackbaud — 11 operation(s) for fundraisers.
  name: Blackbaud Fundraisers API
  phrasing_intents:
  - id: CreateConstituentFundraiser
    intent: Add a fundraiser constituency to a constituent
    question: How do I add a fundraiser constituency to a constituent?
  - id: ListConstituentFundraisers
    intent: List a constituent's fundraisers
    question: Which fundraisers are set up for a particular constituent?
  - id: DeleteConstituentFundraiser
    intent: Delete a constituent fundraiser
    question: How do I remove a fundraiser constituency from a constituent?
  - id: EditConstituentFundraiser
    intent: Edit a constituent fundraiser
    question: Can I change the start date of a fundraiser constituency?
  - id: GetConstituentFundraiser
    intent: Get a constituent fundraiser
    question: What start and end dates does a constituent fundraiser have?
  - id: CreateFundraiserAssignment
    intent: Assign a fundraiser to a constituent
    question: How do I assign a fundraiser to a constituent?
  - id: DeleteFundraiserAssignment
    intent: Remove a fundraiser assignment
    question: How do I remove a fundraiser assignment from a constituent?
  - id: EditFundraiserAssignment
    intent: Edit a fundraiser assignment
    question: Can I change the amount on a fundraiser assignment?
  phrasing_ops: 15
  slug: blackbaud-fundraisers-api
- baseURL: https://api.sky.blackbaud.com/alt-fndmg
  baseurl_source: contract
  description: The Fundraisingpurposerecipients API from Blackbaud — 4 operation(s) for fundraisingpurposerecipients.
  name: Blackbaud Fundraisingpurposerecipients API
  phrasing_intents:
  - id: CreateFundraisingPurposeRecipient
    intent: Add a recipient to a fundraising purpose
    question: How do I add a student as a recipient of a scholarship or award?
  - id: DeleteFundraisingPurposeRecipient
    intent: Delete a fundraising purpose recipient
    question: How do I remove a recipient from a fundraising purpose?
  - id: EditFundraisingPurposeRecipient
    intent: Edit a fundraising purpose recipient
    question: Can I change the amount awarded to a fundraising purpose recipient?
  - id: GetFundraisingPurposeRecipient
    intent: Get a fundraising purpose recipient
    question: What amount and date are recorded for a fundraising purpose recipient?
  - id: SearchFundraisingPurposeRecipients
    intent: Search fundraising purpose recipients
    question: Which recipients have been awarded a fundraising purpose?
  phrasing_ops: 5
  slug: blackbaud-fundraisingpurposerecipients-api
- baseURL: https://api.sky.blackbaud.com/alt-fndmg
  baseurl_source: contract
  description: The Fundraisingpurposes API from Blackbaud — 3 operation(s) for fundraisingpurposes.
  name: Blackbaud Fundraisingpurposes API
  phrasing_intents:
  - id: CreateFundraisingPurpose
    intent: Create a fundraising purpose
    question: How do I add a new fundraising purpose for a campaign?
  - id: SearchFundraisingPurposes
    intent: Search fundraising purposes
    question: Which fundraising purposes exist for a particular category?
  - id: DeleteFundraisingPurpose
    intent: Delete a fundraising purpose
    question: How do I remove a fundraising purpose I no longer use?
  - id: EditFundraisingPurpose
    intent: Edit a fundraising purpose
    question: How do I change the statement wording on an existing fundraising purpose?
  phrasing_ops: 4
  slug: blackbaud-fundraisingpurposes-api
- baseURL: https://api.sky.blackbaud.com/alt-fndmg
  baseurl_source: contract
  description: The Fundraisingpurposetypes API from Blackbaud — 1 operation(s) for fundraisingpurposetypes.
  name: Blackbaud Fundraisingpurposetypes API
  phrasing_intents:
  - id: ListFundraisingPurposeTypes
    intent: List fundraising purpose types
    question: What kinds of fundraising purposes can I assign to a gift?
  phrasing_ops: 1
  slug: blackbaud-fundraisingpurposetypes-api
- baseURL: https://api.sky.blackbaud.com/fundraising/v1
  baseurl_source: contract
  description: The Funds API from Blackbaud — 11 operation(s) for funds.
  name: Blackbaud Funds API
  phrasing_intents:
  - id: ListFunds
    intent: List funds
    question: Which funds have been created since a certain date?
  - id: CreateFundAttachment
    intent: Attach a file or link to a fund
    question: How do I attach a PDF to a fund?
  - id: DeleteFundAttachment
    intent: Delete a fund attachment
    question: How do I remove an attachment from a fund?
  - id: EditFundAttachment
    intent: Edit a fund attachment
    question: Can I change the URL of a fund link attachment?
  - id: ListFundCategories
    intent: List fund categories
    question: What fund categories are available?
  - id: CreateFundCustomField
    intent: Add a custom field to a fund
    question: How do I add a custom field to a fund?
  - id: ListFundCustomFieldCategories
    intent: List fund custom field categories
    question: Which custom field categories can I use on funds?
  - id: ListFundCustomFieldCategoryValues
    intent: List values for a fund custom field category
    question: What values can I choose for a fund custom field category?
  phrasing_ops: 13
  slug: blackbaud-funds-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Genders API from Blackbaud — 1 operation(s) for genders.
  name: Blackbaud Genders API
  phrasing_intents:
  - id: ListGenders
    intent: List constituent gender options
    question: What gender options are available for constituents?
  phrasing_ops: 1
  slug: blackbaud-genders-api
- baseURL: https://api.sky.blackbaud.com/tms-bmapi
  baseurl_source: contract
  description: The Generalledger API from Blackbaud — 3 operation(s) for generalledger.
  name: Blackbaud Generalledger API
  phrasing_intents:
  - id: GetGeneralLedgerBatchList
    intent: List post-to-GL batches
    question: Which general ledger batches have been posted?
  - id: GetGeneralLedgerBatchDistributionList
    intent: List a post-to-GL batch's distributions
    question: What ledger distributions make up a posted general ledger batch?
  - id: EditGeneralLedgerBatchPostRunStatus
    intent: Report a post-to-GL batch's post run result
    question: How does the general ledger system report that a post-to-GL batch was posted?
  phrasing_ops: 3
  slug: blackbaud-generalledger-api
- baseURL: https://api.sky.blackbaud.com/gift/v1
  baseurl_source: contract
  description: The Giftacknowledgements API from Blackbaud — 1 operation(s) for giftacknowledgements.
  name: Blackbaud Giftacknowledgements API
  phrasing_intents:
  - id: EditGiftAcknowledgement
    intent: Edit a gift acknowledgement
    question: Can I change the date or letter on a gift acknowledgement?
  phrasing_ops: 1
  slug: blackbaud-giftacknowledgements-api
- baseURL: https://api.sky.blackbaud.com/gift/v1
  baseurl_source: contract
  description: The Giftbatches API from Blackbaud — 3 operation(s) for giftbatches.
  name: Blackbaud Giftbatches API
  phrasing_intents:
  - id: AddGiftsToBatch
    intent: Add gifts to a batch
    question: How do I add a batch of gifts to an existing gift batch?
  - id: CreateGiftBatch
    intent: Create a gift batch
    question: How do I create a batch of gifts to be processed later?
  - id: ListGiftBatches
    intent: List gift batches
    question: Which gift batches have exceptions?
  - id: DeleteBatch
    intent: Delete a gift batch
    question: How do I delete a gift batch?
  phrasing_ops: 4
  slug: blackbaud-giftbatches-api
- baseURL: https://api.sky.blackbaud.com/gift/v1
  baseurl_source: contract
  description: The Giftreceipts API from Blackbaud — 1 operation(s) for giftreceipts.
  name: Blackbaud Giftreceipts API
  phrasing_intents:
  - id: EditGiftReceipt
    intent: Edit a gift receipt
    question: Can I change the amount or date on a receipt I already sent?
  phrasing_ops: 1
  slug: blackbaud-giftreceipts-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Gifts API from Blackbaud — 36 operation(s) for gifts.
  name: Blackbaud Gifts API
  phrasing_intents:
  - id: ListGifts
    intent: List gifts
    question: How do I list gifts from a particular appeal?
  - id: CreateGift
    intent: Record a gift
    question: How do I record a donation from a constituent?
  - id: GetGiftTaxByGiftId
    intent: Get gift splits for a gift ID
    question: Which gift splits belong to a particular gift?
  - id: EditGiftTaxAsync
    intent: Update a gift's Gift Aid claim
    question: How do I claim Gift Aid on a gift?
  - id: EditGiftSplitsTaxAsync
    intent: Update Gift Aid on a gift's splits
    question: How do I claim Gift Aid on individual splits of a gift?
  - id: CreateGiftAttachment
    intent: Attach a file to a gift
    question: How do I attach a document to a gift?
  - id: DeleteGiftAttachment
    intent: Remove an attachment from a gift
    question: How do I remove an attachment from a gift?
  - id: EditGiftAttachment
    intent: Edit a gift attachment
    question: How do I rename an attachment on a gift?
  phrasing_ops: 58
  slug: blackbaud-gifts-api
- baseURL: https://api.sky.blackbaud.com/gift/v1
  baseurl_source: contract
  description: The Giftsubtypes API from Blackbaud — 1 operation(s) for giftsubtypes.
  name: Blackbaud Giftsubtypes API
  phrasing_intents:
  - id: ListGiftSubtypes
    intent: List gift subtypes
    question: What gift subtypes can I use when recording donations?
  phrasing_ops: 1
  slug: blackbaud-giftsubtypes-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Gradelevels API from Blackbaud — 1 operation(s) for gradelevels.
  name: Blackbaud Gradelevels API
  phrasing_intents:
  - id: v1gradelevelsget
    intent: List core grade levels
    question: What core grade levels does the school use?
  phrasing_ops: 1
  slug: blackbaud-gradelevels-api
- baseURL: https://api.sky.blackbaud.com/afe-edaca
  baseurl_source: declared
  description: The Grading API from Blackbaud — 1 operation(s) for grading.
  name: Blackbaud Grading API
  phrasing_intents:
  - id: V1GradingGradetranslationsGet
    intent: List grade translations
    question: What grade letter translations are available for a course offering?
  phrasing_ops: 1
  slug: blackbaud-grading-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The GradingPeriods API from Blackbaud — 2 operation(s) for gradingperiods.
  name: Blackbaud Grading Periods API
  phrasing_intents:
  - id: getAllGradingPeriods
    intent: List grading periods
    question: What grading periods are set up for a school year?
  - id: getGradingPeriod
    intent: Get one grading period
    question: How do I look up a single grading period by its ID?
  phrasing_ops: 2
  slug: blackbaud-gradingperiods-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Grants API from Blackbaud — 8 operation(s) for grants.
  name: Blackbaud Grants API
  phrasing_intents:
  - id: ListGrants
    intent: List grants
    question: Which grants have been awarded so far?
  - id: ListGrantCustomFields
    intent: List grant custom field options
    question: What custom fields can I set on a grant?
  - id: ListGrantStatuses
    intent: List grant statuses
    question: What statuses can a grant have?
  - id: ListGrantTypes
    intent: List grant types
    question: What types of grants are supported?
  - id: GetGrant
    intent: Get a grant
    question: How do I look up one grant by its ID?
  - id: ListContactsSingleGrant
    intent: List contacts on a grant
    question: Who are the contacts associated with a grant?
  - id: ListProjectsSingleGrant
    intent: List projects funded by a grant
    question: Which projects was a grant awarded to?
  - id: CreateGrant
    intent: Create a grant
    question: How do I record a new grant award?
  phrasing_ops: 8
  slug: blackbaud-grants-api
- baseURL: https://api.sky.blackbaud.com/csr-connect
  baseurl_source: contract
  description: The Groups API from Blackbaud — 5 operation(s) for groups.
  name: Blackbaud Groups API
  phrasing_intents:
  - id: ListGroupPrograms
    intent: List group programs
    question: Which group programs are configured for my organization?
  - id: SearchGroups
    intent: Search group pages in a program
    question: How do I find a group page by name within a group program?
  - id: GetGroupDetails
    intent: Get a group page's details
    question: What are the details of a specific group page?
  - id: AssignEmployeeToGroup
    intent: Add an employee to a group
    question: How do I assign an employee to a group page?
  - id: DeleteGroupMember
    intent: Remove an employee from a group
    question: How do I remove an employee from a group page?
  phrasing_ops: 5
  slug: blackbaud-groups-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Individuals API from Blackbaud — 4 operation(s) for individuals.
  name: Blackbaud Individuals API
  phrasing_intents:
  - id: CreateIndividual
    intent: Create an individual constituent
    question: How do I add a new donor as an individual constituent?
  - id: EditIndividual
    intent: Update a constituent's biographical details
    question: How do I change a donor's maiden name in the database?
  - id: GetIndividual
    intent: Get an individual constituent
    question: What biographical details are stored for a donor?
  - id: ViewIndividualRecentRevenue
    intent: View an individual's recent revenue
    question: What gifts has a donor given recently?
  - id: ViewIndividualRevenueSummary
    intent: View an individual's revenue summary
    question: What is the total giving history of a donor?
  phrasing_ops: 5
  slug: blackbaud-individuals-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Information API from Blackbaud — 1 operation(s) for information.
  name: Blackbaud Information API
  phrasing_intents:
  - id: GetVersionInformation
    intent: Get the product and SQL CLR versions
    question: Which version of the product and SQL CLR is running?
  phrasing_ops: 1
  slug: blackbaud-information-api
- baseURL: https://api.sky.blackbaud.com/afe-edems
  baseurl_source: contract
  description: The Inquiries API from Blackbaud — 2 operation(s) for inquiries.
  name: Blackbaud Inquiries API
  phrasing_intents:
  - id: V1InquiriesPost
    intent: Create an inquiry
    question: How do I record a new inquiry from a prospective student?
  - id: V1InquiriesGet
    intent: List inquiries
    question: Which inquiries have been submitted for a given entering year?
  - id: V1InquiriesByInquiry_idDelete
    intent: Delete an inquiry
    question: Can I delete an inquiry that was recorded by mistake?
  - id: V1InquiriesByInquiry_idGet
    intent: Get an inquiry
    question: What details are stored on a specific inquiry?
  phrasing_ops: 4
  slug: blackbaud-inquiries-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Interactions API from Blackbaud — 2 operation(s) for interactions.
  name: Blackbaud Interactions API
  phrasing_intents:
  - id: CreateConstituentInteraction
    intent: Log a constituent interaction
    question: How do I record a phone call or meeting with a donor?
  - id: DeleteConstituentInteraction
    intent: Delete a constituent interaction
    question: How do I remove a constituent interaction?
  - id: EditConstituentInteraction
    intent: Edit a constituent interaction
    question: Can I change the status of an existing constituent interaction?
  - id: GetConstituentInteraction
    intent: Get a constituent interaction
    question: What are the details of a constituent interaction?
  phrasing_ops: 4
  slug: blackbaud-interactions-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Interfundsets API from Blackbaud — 1 operation(s) for interfundsets.
  name: Blackbaud Interfundsets API
  phrasing_intents:
  - id: ListAccountsPayableInterfundSets
    intent: List accounts payable interfund sets
    question: Which interfund sets are set up for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-interfundsets-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Invoices API from Blackbaud — 17 operation(s) for invoices.
  name: Blackbaud Invoices API
  phrasing_intents:
  - id: CreateInvoice
    intent: Create an invoice (deprecated)
    question: Is the deprecated CreateInvoice still supported for new integrations?
  - id: ListInvoices
    intent: List invoices
    question: Can I list invoices issued to a particular vendor?
  - id: CreateInvoiceAttachment
    intent: Attach a file to an invoice
    question: Can I attach a scanned copy of an invoice to the record?
  - id: ListInvoiceCustomFields
    intent: List custom field options for invoices
    question: What custom fields can I set on an invoice?
  - id: CreateInvoiceImportJob
    intent: Start a bulk invoice import job
    question: How do I import many invoices at once?
  - id: UploadInvoiceImportBatch
    intent: Upload a batch of invoices to an import job
    question: How do I upload the invoices I batched for import?
  - id: GetInvoiceImportResults
    intent: Get results of a bulk invoice import
    question: Which invoices failed to import in my bulk job?
  - id: GetInvoiceImportStatus
    intent: Check progress of a bulk invoice import
    question: Is my bulk invoice import still processing?
  phrasing_ops: 21
  slug: blackbaud-invoices-api
- baseURL: https://api.sky.blackbaud.com/alt-volmg
  baseurl_source: contract
  description: The Jobs API from Blackbaud — 16 operation(s) for jobs.
  name: Blackbaud Jobs API
  phrasing_intents:
  - id: CreateJob
    intent: Create a volunteer job
    question: How do I add a new volunteer job with an estimated value?
  - id: GetJobs
    intent: List import jobs (preview)
    question: Which import jobs are still pending in the preview environment?
  - id: SearchJobs
    intent: Search volunteer jobs
    question: Which volunteer jobs are in a particular location?
  - id: DeleteJob
    intent: Delete a volunteer job
    question: How do I delete a volunteer job I no longer need?
  - id: EditJob
    intent: Edit a volunteer job
    question: How do I change the description of an existing volunteer job?
  - id: GetJob
    intent: Get a volunteer job (legacy)
    question: What are the details of a volunteer job using the older job endpoint?
  - id: ListJobs
    intent: List occurrences of a volunteer job
    question: What are all the occurrences of a volunteer job?
  - id: StartJob
    intent: Start a pending import job (preview)
    question: How do I kick off a pending import job once the file is uploaded?
  phrasing_ops: 19
  slug: blackbaud-jobs-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Journalcodes API from Blackbaud — 1 operation(s) for journalcodes.
  name: Blackbaud Journalcodes API
  phrasing_intents:
  - id: ListJournalCodes
    intent: List general ledger journal codes
    question: What journal codes are available for posting transactions?
  phrasing_ops: 1
  slug: blackbaud-journalcodes-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Journalentrybatches API from Blackbaud — 11 operation(s) for journalentrybatches.
  name: Blackbaud Journalentrybatches API
  phrasing_intents:
  - id: CreateJournalEntryBatch
    intent: Create a journal entry batch (deprecated)
    question: Can I still create a journal entry batch through the deprecated create endpoint?
  - id: ListJournalEntryBatches
    intent: List journal entry batches
    question: Which journal entry batches have been posted?
  - id: CreateJournalEntryBatchAttachment
    intent: Attach a file to a journal entry batch
    question: How do I attach a supporting document to a journal entry batch?
  - id: ListJournalEntryCustomFields
    intent: List custom field options for journal entries
    question: What custom field options can I set on a journal entry?
  - id: CreateJournalEntryBatchProcess
    intent: Create a journal entry batch via a process
    question: How do I create a journal entry batch through the process endpoint?
  - id: DeleteJournalEntryBatch
    intent: Delete a journal entry batch
    question: How do I remove a journal entry batch?
  - id: EditJournalEntryBatch
    intent: Edit a journal entry batch
    question: Can I change the status or description of a journal entry batch?
  - id: GetJournalEntryBatch
    intent: Get a journal entry batch (deprecated)
    question: Can I still fetch a journal entry batch by ID with the deprecated endpoint?
  phrasing_ops: 17
  slug: blackbaud-journalentrybatches-api
- baseURL: https://api.sky.blackbaud.com/import
  baseurl_source: contract
  description: The Jsonimportschema API from Blackbaud — 1 operation(s) for jsonimportschema.
  name: Blackbaud Jsonimportschema API
  phrasing_intents:
  - id: GetJsonImportSchema
    intent: Get the JSON import schema (preview)
    question: What does the JSON schema for JSONL import files look like?
  phrasing_ops: 1
  slug: blackbaud-jsonimportschema-api
- baseURL: https://api.sky.blackbaud.com/afe-edaca
  baseurl_source: declared
  description: The Learningprofiles API from Blackbaud — 4 operation(s) for learningprofiles.
  name: Blackbaud Learningprofiles API
  phrasing_intents:
  - id: V1LearningprofilesPost
    intent: Create a student learning profile
    question: How do I create a learning profile for a student?
  - id: V1LearningprofilesFormsGet
    intent: List learning profile forms
    question: What learning profile forms are available?
  - id: V1LearningprofilesByStudent_idGet
    intent: List a student's learning profiles
    question: What learning profiles does a student have?
  - id: V1LearningprofilesByStudent_idByLearning_profile_idPatch
    intent: Edit a student learning profile
    question: How do I change a student's learning profile status?
  phrasing_ops: 4
  slug: blackbaud-learningprofiles-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Levels API from Blackbaud — 1 operation(s) for levels.
  name: Blackbaud Levels API
  phrasing_intents:
  - id: v1levelsget
    intent: List core school levels
    question: What core grade levels does the school use?
  phrasing_ops: 1
  slug: blackbaud-levels-api
- baseURL: https://api.sky.blackbaud.com/afe-edcor
  baseurl_source: contract
  description: The Lists API from Blackbaud — 6 operation(s) for lists.
  name: Blackbaud Lists API
  phrasing_intents:
  - id: V1ListsGet
    intent: List saved lists
    question: Which saved lists do I have in Education Management?
  - id: V1ListsJobsPost
    intent: Run a list job
    question: How do I export a basic or advanced list to a file?
  - id: V1ListsJobsGet
    intent: List recent list execution jobs
    question: What list jobs have I run in the last week?
  - id: V1ListsJobsByJobIdGet
    intent: Get a list job's status and results
    question: Where do I download the results of a list job I ran?
  - id: GetLists
    intent: List lists of a type
    question: How do I get a list of all constituent lists?
  - id: CreateList
    intent: Create a saved list
    question: How do I save a new list of constituents or gifts?
  - id: DeleteList
    intent: Delete a saved list
    question: How do I delete a list I no longer need?
  - id: EditList
    intent: Edit a saved list
    question: How do I change the name or permissions of an existing list?
  phrasing_ops: 10
  slug: blackbaud-lists-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Locations API from Blackbaud — 4 operation(s) for locations.
  name: Blackbaud Locations API
  phrasing_intents:
  - id: LocationAdd
    intent: Add an event location
    question: How do I add a new venue where events can be held?
  - id: LocationLists
    intent: List event locations
    question: What event locations are set up in the system?
  - id: LocationSearch
    intent: Search event locations
    question: How do I find an event location by city or zip code?
  - id: EditEventLocation
    intent: Edit an event location
    question: How do I change the address or phone number of an event location?
  - id: GetEventLocation
    intent: Get an event location
    question: How do I view the details of one event location?
  - id: LocationDelete
    intent: Delete an event location
    question: How do I remove an event location from the system?
  phrasing_ops: 6
  slug: blackbaud-locations-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Maritalstatuses API from Blackbaud — 1 operation(s) for maritalstatuses.
  name: Blackbaud Maritalstatuses API
  phrasing_intents:
  - id: ListMaritalStatuses
    intent: List marital status types
    question: What marital status options are available for constituents?
  phrasing_ops: 1
  slug: blackbaud-maritalstatuses-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The MediaTypes API from Blackbaud — 1 operation(s) for mediatypes.
  name: Blackbaud Media Types API
  phrasing_intents:
  - id: ListAccountsPayableMediaTypes
    intent: List media type options for accounts payable
    question: What media type options are available for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-mediatypes-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Medical API from Blackbaud — 16 operation(s) for medical.
  name: Blackbaud Medical API
  phrasing_intents:
  - id: V1MedicalAllergiesPost
    intent: Record a student's allergy
    question: How do I record a student's food allergy in the medical system?
  - id: V1MedicalAllergiesByAllergy_idDelete
    intent: Remove a student's allergy
    question: How do I remove an allergy from a student's record?
  - id: V1MedicalAllergiesByAllergy_idPatch
    intent: Update a student's allergy
    question: How do I change the date an allergy started?
  - id: V1MedicalAllergiesconditionsPost
    intent: Record an allergy or condition (deprecated)
    question: Is the legacy allergies/conditions create endpoint still supported?
  - id: V1MedicalAthleticclearancePost
    intent: Update a student's athletic clearance
    question: How do I update a student's athletic clearance for a season?
  - id: V1MedicalConditionsPost
    intent: Record a student's medical condition
    question: How do I record a chronic condition for a student?
  - id: V1MedicalConditionsByCondition_idDelete
    intent: Remove a student's medical condition
    question: How do I remove a medical condition from a student?
  - id: V1MedicalConditionsByCondition_idPatch
    intent: Update a student's medical condition
    question: How do I change the date a student's condition started?
  phrasing_ops: 19
  slug: blackbaud-medical-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Memberships API from Blackbaud — 34 operation(s) for memberships.
  name: Blackbaud Memberships API
  phrasing_intents:
  - id: ListMemberships
    intent: List memberships
    question: Who are the members of my organization?
  - id: GetMembershipCategoriesAsync
    intent: List membership categories
    question: What membership categories and subcategories are set up?
  - id: GetMembershipDefaultBenefitsByMembershipCategoryIdAsync
    intent: List default benefits for a membership category
    question: What benefits come with a membership category by default?
  - id: GetRenewalNoticeInformationByMembershipCategoryIdAsync
    intent: Get renewal notice settings for a category
    question: When does a membership category send renewal notices?
  - id: GetMembershipSubCategoriesByCategoryIdAsync
    intent: List subcategories of a membership category
    question: Which subcategories belong to a membership category?
  - id: GetMembershipCustomFieldCategoryDetailsAsync
    intent: List membership custom field categories
    question: What custom field categories are defined for memberships?
  - id: GetMembershipCustomFieldCategoryValuesAsync
    intent: List values for a membership custom field category
    question: What values can I choose for a membership custom field category?
  - id: GetAvailableGiftAmount
    intent: Check the remaining amount on a membership gift
    question: How much of a membership gift is still available to apply?
  phrasing_ops: 40
  slug: blackbaud-memberships-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Mergetwoconstituents API from Blackbaud — 1 operation(s) for mergetwoconstituents.
  name: Blackbaud Mergetwoconstituents API
  phrasing_intents:
  - id: CreateMergeTwoConstituents
    intent: Merge two constituent records
    question: How do I combine two donor records into one?
  phrasing_ops: 1
  slug: blackbaud-mergetwoconstituents-api
- baseURL: https://api.sky.blackbaud.com/csr-connect
  baseurl_source: contract
  description: The Metrics API from Blackbaud — 8 operation(s) for metrics.
  name: Blackbaud Metrics API
  phrasing_intents:
  - id: GetCharityMetrics
    intent: List top charities supported by the affiliate
    question: Which charities are our employees giving to most?
  - id: GetCharityMetricsById
    intent: Get giving and volunteering totals for one charity
    question: How much has been given to a specific charity?
  - id: GetEngagementElementMetrics
    intent: List engagement elements tied to donations
    question: Which engagement elements drive donations for my affiliate?
  - id: GetEngagementElementMetricsById
    intent: Get donation totals for one engagement element
    question: How much has been donated to a specific engagement element?
  - id: GetGiveMetrics
    intent: Summarize giving totals by donation type
    question: What are my total giving totals by donation type?
  - id: GetGiveCampaignMetrics
    intent: List company giving campaign summaries
    question: Which company giving campaigns has my affiliate run?
  - id: GetGiveCampaignMetricsById
    intent: Get donation totals for one giving campaign
    question: How much has been donated to a specific giving campaign?
  - id: GetVolunteerMetrics
    intent: Summarize volunteering totals
    question: How many volunteer hours and events has my affiliate logged?
  phrasing_ops: 8
  slug: blackbaud-metrics-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Micrositeevents API from Blackbaud — 1 operation(s) for micrositeevents.
  name: Blackbaud Micrositeevents API
  phrasing_intents:
  - id: ViewMicrositeEvent
    intent: View a microsite event
    question: What details are shown on a microsite event page?
  phrasing_ops: 1
  slug: blackbaud-micrositeevents-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Nameformatconfigurations API from Blackbaud — 1 operation(s) for nameformatconfigurations.
  name: Blackbaud Nameformatconfigurations API
  phrasing_intents:
  - id: ListNameFormatConfigurations
    intent: List name format configurations
    question: What name formats are available for formatting constituent names?
  phrasing_ops: 1
  slug: blackbaud-nameformatconfigurations-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Nameformats API from Blackbaud — 2 operation(s) for nameformats.
  name: Blackbaud Nameformats API
  phrasing_intents:
  - id: CreateConstituentNameFormat
    intent: Create a constituent name format
    question: How do I set a custom name format for a donor?
  - id: DeleteConstituentNameFormat
    intent: Delete a constituent name format
    question: How do I remove a custom name format?
  - id: EditConstituentNameFormat
    intent: Edit a constituent name format
    question: Can I change an existing custom name format?
  phrasing_ops: 3
  slug: blackbaud-nameformats-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Nameformattypes API from Blackbaud — 1 operation(s) for nameformattypes.
  name: Blackbaud Nameformattypes API
  phrasing_intents:
  - id: ListNameFormatTypes
    intent: List name format types
    question: What name formats are available for formatting constituent names?
  phrasing_ops: 1
  slug: blackbaud-nameformattypes-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Notes API from Blackbaud — 2 operation(s) for notes.
  name: Blackbaud Notes API
  phrasing_intents:
  - id: CreateConstituentNote
    intent: Add a note to a constituent
    question: How do I record a note about a donor or constituent?
  - id: ListConstituentNotesAllConstituents
    intent: List notes across all constituents
    question: How do I pull notes from every constituent in one list?
  - id: DeleteConstituentNote
    intent: Delete a constituent note
    question: How do I remove a note from a constituent?
  - id: EditConstituentNote
    intent: Edit a constituent note
    question: Can I change the text or date of an existing note?
  - id: GetConstituentNote
    intent: Get one constituent note
    question: What does a specific note on a constituent say?
  phrasing_ops: 5
  slug: blackbaud-notes-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Notetypes API from Blackbaud — 1 operation(s) for notetypes.
  name: Blackbaud Notetypes API
  phrasing_intents:
  - id: ListNoteTypes
    intent: List note types
    question: What note types are available for constituents?
  phrasing_ops: 1
  slug: blackbaud-notetypes-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Notifications API from Blackbaud — 1 operation(s) for notifications.
  name: Blackbaud Notifications API
  phrasing_intents:
  - id: CreateNotification
    intent: Create a notification for users
    question: How do I send a notification to all users in Altru?
  phrasing_ops: 1
  slug: blackbaud-notifications-api
- baseURL: https://api.sky.blackbaud.com/alt-volmg
  baseurl_source: contract
  description: The Occurrences API from Blackbaud — 4 operation(s) for occurrences.
  name: Blackbaud Occurrences API
  phrasing_intents:
  - id: CreateJobOccurrence
    intent: Create a volunteer job occurrence
    question: How do I schedule a one-time volunteer shift for a job?
  - id: SearchJobOccurrences
    intent: Search volunteer job occurrences
    question: Which volunteer shifts are scheduled for a particular job?
  - id: DeleteJobOccurrence
    intent: Delete a volunteer job occurrence
    question: How do I cancel a volunteer shift that was scheduled by mistake?
  - id: EditJobOccurrence
    intent: Edit a volunteer job occurrence
    question: Can I change the date or time of an existing volunteer shift?
  - id: GetJobOccurrence
    intent: Get a volunteer job occurrence
    question: What are the details of a specific volunteer shift?
  - id: ViewJobOccurrence
    intent: View a job occurrence
    question: Can I see the details of a specific volunteer job occurrence?
  phrasing_ops: 6
  slug: blackbaud-occurrences-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Offeringtypes API from Blackbaud — 1 operation(s) for offeringtypes.
  name: Blackbaud Offeringtypes API
  phrasing_intents:
  - id: v1offeringtypesget
    intent: List core offering types
    question: What core offering types exist in a school?
  phrasing_ops: 1
  slug: blackbaud-offeringtypes-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Onlinepresences API from Blackbaud — 2 operation(s) for onlinepresences.
  name: Blackbaud Onlinepresences API
  phrasing_intents:
  - id: CreateConstituentOnlinePresence
    intent: Add an online presence for a constituent
    question: How do I add a website URL to a constituent's profile?
  - id: ListConstituentOnlinePresencesAllConstituents
    intent: List online presences for all constituents
    question: How do I get every online presence across all constituents?
  - id: DeleteConstituentOnlinePresence
    intent: Delete a constituent online presence
    question: How do I remove a constituent's social media profile from their record?
  - id: EditConstituentOnlinePresence
    intent: Edit an online presence
    question: How do I change the URL of an existing online presence?
  phrasing_ops: 4
  slug: blackbaud-onlinepresences-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Onlinepresencetypes API from Blackbaud — 1 operation(s) for onlinepresencetypes.
  name: Blackbaud Onlinepresencetypes API
  phrasing_intents:
  - id: ListOnlinePresenceTypes
    intent: List online presence types
    question: What kinds of online presence types are configured?
  phrasing_ops: 1
  slug: blackbaud-onlinepresencetypes-api
- baseURL: https://api.sky.blackbaud.com/opportunity/v1
  baseurl_source: contract
  description: The Opportunities API from Blackbaud — 13 operation(s) for opportunities.
  name: Blackbaud Opportunities API
  phrasing_intents:
  - id: CreateOpportunity
    intent: Create a fundraising opportunity
    question: How do I create a new fundraising opportunity?
  - id: ListOpportunities
    intent: List fundraising opportunities
    question: Which fundraising opportunities are on my list?
  - id: CreateOpportunityAttachment
    intent: Add an attachment to an opportunity
    question: How do I attach a document or link to an opportunity?
  - id: DeleteOpportunityAttachment
    intent: Remove an attachment from an opportunity
    question: How do I remove an attachment from an opportunity?
  - id: EditOpportunityAttachment
    intent: Edit an opportunity attachment
    question: How do I rename an attachment on an opportunity?
  - id: CreateOpportunityCustomField
    intent: Add a custom field to an opportunity
    question: How do I add a custom field to an opportunity?
  - id: ListOpportunityCustomFieldCategories
    intent: List custom field categories for opportunities
    question: What custom field categories can I use on opportunities?
  - id: ListOpportunityCustomFieldCategoryValues
    intent: List values for a custom field category
    question: What values can I choose for a custom field category?
  phrasing_ops: 20
  slug: blackbaud-opportunities-api
- baseURL: https://api.sky.blackbaud.com/opportunity/v1
  baseurl_source: contract
  description: The Opportunitypurposes API from Blackbaud — 1 operation(s) for opportunitypurposes.
  name: Blackbaud Opportunitypurposes API
  phrasing_intents:
  - id: ListOpportunityPurposes
    intent: List purposes for fundraising opportunities
    question: What purpose codes can I attach to a fundraising opportunity?
  phrasing_ops: 1
  slug: blackbaud-opportunitypurposes-api
- baseURL: https://api.sky.blackbaud.com/opportunity/v1
  baseurl_source: contract
  description: The Opportunitystatuses API from Blackbaud — 1 operation(s) for opportunitystatuses.
  name: Blackbaud Opportunitystatuses API
  phrasing_intents:
  - id: ListOpportunityStatuses
    intent: List opportunity statuses
    question: What opportunity statuses can I use for a fundraising opportunity?
  phrasing_ops: 1
  slug: blackbaud-opportunitystatuses-api
- baseURL: https://api.sky.blackbaud.com/alt-slsmg
  baseurl_source: contract
  description: The Orders API from Blackbaud — 3 operation(s) for orders.
  name: Blackbaud Orders API
  phrasing_intents:
  - id: CreateSalesOrderNote
    intent: Add a note to a sales order
    question: How do I add a note to a sales order in Altru?
  - id: EditOrderDeliveryInformation
    intent: Change an order's delivery information
    question: How do I change the shipping address on a sales order?
  - id: GetOrderDeliveryInformation
    intent: View an order's delivery information
    question: Who is a sales order shipped to and where?
  - id: ViewOrderPatron
    intent: View the patron linked to an order
    question: Which patron is a sales order linked to?
  phrasing_ops: 4
  slug: blackbaud-orders-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Orgaddresses API from Blackbaud — 1 operation(s) for orgaddresses.
  name: Blackbaud Orgaddresses API
  phrasing_intents:
  - id: ListOrgAddresses
    intent: List organization addresses
    question: Which addresses are on file for my organization?
  phrasing_ops: 1
  slug: blackbaud-orgaddresses-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Organizationcontacttypes API from Blackbaud — 1 operation(s) for organizationcontacttypes.
  name: Blackbaud Organizationcontacttypes API
  phrasing_intents:
  - id: ListOrganizationContactTypes
    intent: List organization contact types
    question: What contact types can I use for organizations?
  phrasing_ops: 1
  slug: blackbaud-organizationcontacttypes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Organizations API from Blackbaud — 7 operation(s) for organizations.
  name: Blackbaud Organizations API
  phrasing_intents:
  - id: CreateOrganization
    intent: Create an organization
    question: How do I add a nonprofit organization with its address and phone?
  - id: EditOrganization
    intent: Edit an organization's details
    question: How do I update an organization's address or phone?
  - id: GetOrganization
    intent: Get an organization's details
    question: What are the details of a specific organization?
  - id: V1OrganizationsGet
    intent: List organizations (preview)
    question: Can I list organizations and schools through the preview endpoint?
  - id: GetOrganizationClassifications
    intent: List organization classifications
    question: What classifications are available for organizations?
  - id: SearchOrganization
    intent: Search organizations
    question: How do I find organizations by name or tax status?
  - id: AssignOrganizationValues
    intent: Update an organization's tax ID or vendor number
    question: How do I set a tax ID on an organization?
  - id: getApiV1OrganizationsByOrganizationId
    intent: Get an organization (v1)
    question: How do I fetch one organization from the Grantmaking API v1?
  phrasing_ops: 8
  slug: blackbaud-organizations-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Orgs API from Blackbaud — 2 operation(s) for orgs.
  name: Blackbaud Orgs API
  phrasing_intents:
  - id: getAllOrgs
    intent: List organizations
    question: Which schools and districts are in my OneRoster roster?
  - id: getOrg
    intent: Get one organization
    question: How do I look up a single school by its source ID?
  phrasing_ops: 2
  slug: blackbaud-orgs-api
- baseURL: https://api.sky.blackbaud.com/fundraising/v1
  baseurl_source: contract
  description: The Packages API from Blackbaud — 2 operation(s) for packages.
  name: Blackbaud Packages API
  phrasing_intents:
  - id: ListPackages
    intent: List fundraising packages
    question: Which packages are set up for a particular appeal?
  - id: GetPackage
    intent: Get a fundraising package
    question: What are the details of one package?
  phrasing_ops: 2
  slug: blackbaud-packages-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Participantdonations API from Blackbaud — 1 operation(s) for participantdonations.
  name: Blackbaud Participantdonations API
  phrasing_intents:
  - id: DeleteParticipantDonation
    intent: Delete a participant donation
    question: Can I remove a donation a participant made to an event?
  phrasing_ops: 1
  slug: blackbaud-participantdonations-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Participantfeepayments API from Blackbaud — 1 operation(s) for participantfeepayments.
  name: Blackbaud Participantfeepayments API
  phrasing_intents:
  - id: DeleteParticipantFeePayment
    intent: Delete a participant's fee payment
    question: How do I remove a participant's fee payment?
  phrasing_ops: 1
  slug: blackbaud-participantfeepayments-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Participantfees API from Blackbaud — 1 operation(s) for participantfees.
  name: Blackbaud Participantfees API
  phrasing_intents:
  - id: DeleteParticipantFee
    intent: Delete a participant fee
    question: Can I remove a participant fee I added by mistake?
  phrasing_ops: 1
  slug: blackbaud-participantfees-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Participantoptions API from Blackbaud — 1 operation(s) for participantoptions.
  name: Blackbaud Participantoptions API
  phrasing_intents:
  - id: DeleteParticipantOption
    intent: Delete a participant option
    question: How do I remove a participant option from an event?
  - id: EditParticipantOption
    intent: Edit a participant option
    question: How do I change a participant's answer to an event option?
  phrasing_ops: 2
  slug: blackbaud-participantoptions-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Participants API from Blackbaud — 7 operation(s) for participants.
  name: Blackbaud Participants API
  phrasing_intents:
  - id: DeleteParticipant
    intent: Delete an event participant
    question: How do I remove a participant from an event?
  - id: EditParticipant
    intent: Update an event participant's details
    question: How do I change a participant's RSVP status or attendance?
  - id: GetParticipant
    intent: Get one event participant
    question: What are the details of a specific participant at an event?
  - id: CreateParticipantDonation
    intent: Record a donation for a participant
    question: How do I record a gift a participant made at an event?
  - id: GetParticipantDonations
    intent: List a participant's donations
    question: Which donations have been made by a participant?
  - id: CreateParticipantFeePayment
    intent: Record a fee payment for a participant
    question: How do I record a payment a participant made toward event fees?
  - id: GetParticipantFeePayments
    intent: List a participant's fee payments
    question: What fee payments has a participant made?
  - id: CreateParticipantFee
    intent: Add an event fee for a participant
    question: How do I charge a participant a fee for an event?
  phrasing_ops: 14
  slug: blackbaud-participants-api
- baseURL: https://api.sky.blackbaud.com/event
  baseurl_source: contract
  description: The Participationlevels API from Blackbaud — 2 operation(s) for participationlevels.
  name: Blackbaud Participationlevels API
  phrasing_intents:
  - id: CreateParticipationLevel
    intent: Create a participation level
    question: How do I add a new participation level for events?
  - id: GetParticipationLevels
    intent: List participation levels for events
    question: What participation levels can event participants have, like child or supporter?
  - id: DeleteParticipationLevel
    intent: Delete a participation level
    question: How do I remove a participation level from events?
  - id: EditParticipationLevel
    intent: Edit a participation level
    question: How do I rename an existing participation level?
  phrasing_ops: 4
  slug: blackbaud-participationlevels-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Paymentconfigurations API from Blackbaud — 2 operation(s) for paymentconfigurations.
  name: Blackbaud Paymentconfigurations API
  phrasing_intents:
  - id: ListPaymentConfiguration
    intent: List payment configurations
    question: Which payment configurations are set up for accepting donations?
  - id: GetPaymentConfiguration
    intent: Get a payment configuration
    question: What are the settings of one payment configuration?
  phrasing_ops: 2
  slug: blackbaud-paymentconfigurations-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Paymentterms API from Blackbaud — 1 operation(s) for paymentterms.
  name: Blackbaud Paymentterms API
  phrasing_intents:
  - id: ListPaymentTerms
    intent: List payment terms
    question: What payment terms are set up for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-paymentterms-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Periodsummary API from Blackbaud — 3 operation(s) for periodsummary.
  name: Blackbaud Periodsummary API
  phrasing_intents:
  - id: GetSummaryProcess
    intent: Check the period summarization process status
    question: Has the period summarization finished yet?
  - id: ListPeriodSummaries
    intent: List period summaries
    question: What summary data came back from summarization?
  - id: StartPeriodSummaryProcess
    intent: Start a period summarization process
    question: How do I kick off summarization for a fiscal period?
  phrasing_ops: 3
  slug: blackbaud-periodsummary-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Phones API from Blackbaud — 2 operation(s) for phones.
  name: Blackbaud Phones API
  phrasing_intents:
  - id: CreateConstituentPhone
    intent: Add a phone number for a constituent
    question: How do I add a phone number for a donor or constituent?
  - id: ListConstituentPhonesAllConstituents
    intent: List all constituent phone numbers
    question: How do I get every phone number on every constituent?
  - id: DeleteConstituentPhone
    intent: Delete a constituent phone number
    question: How do I remove a phone number from a constituent?
  - id: EditConstituentPhone
    intent: Edit a constituent phone number
    question: How do I change an existing phone number?
  - id: GetConstituentPhone
    intent: Get one constituent phone number
    question: What are the details of a specific phone number?
  phrasing_ops: 5
  slug: blackbaud-phones-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Phonescollection API from Blackbaud — 1 operation(s) for phonescollection.
  name: Blackbaud Phonescollection API
  phrasing_intents:
  - id: CreateConstituentPhoneCollection
    intent: Add a list of phones to a constituent
    question: How do I add several phone numbers to a constituent at once?
  phrasing_ops: 1
  slug: blackbaud-phonescollection-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Phonetypes API from Blackbaud — 1 operation(s) for phonetypes.
  name: Blackbaud Phonetypes API
  phrasing_intents:
  - id: ListPhoneTypes
    intent: List phone types
    question: What phone types can I record for a constituent?
  phrasing_ops: 1
  slug: blackbaud-phonetypes-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Picklist API from Blackbaud — 4 operation(s) for picklist.
  name: Blackbaud Picklist API
  phrasing_intents:
  - id: GetPicklists
    intent: List all picklists
    question: What picklists are available to build dependent picklists on?
  - id: EditPicklistOption
    intent: Edit a picklist option
    question: How do I change the value of an existing picklist option?
  - id: AddEditPicklistOptionsBulk
    intent: Bulk add or edit picklist options
    question: Can I add or edit many picklist options in one request?
  - id: AddPicklistOption
    intent: Add an option to a picklist
    question: How do I add a new option to an existing picklist?
  - id: GetPicklistOption
    intent: List a picklist's options
    question: What options are in a particular picklist?
  phrasing_ops: 5
  slug: blackbaud-picklist-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Primarynameformats API from Blackbaud — 2 operation(s) for primarynameformats.
  name: Blackbaud Primarynameformats API
  phrasing_intents:
  - id: CreateConstituentPrimaryNameFormat
    intent: Create a constituent's primary name format
    question: How do I set a salutation or addressee format for a donor?
  - id: DeleteConstituentPrimaryNameFormat
    intent: Delete a constituent name format
    question: How do I remove a custom primary name format for constituents?
  - id: EditConstituentPrimaryNameFormat
    intent: Edit a constituent name format
    question: How do I change how constituent names are displayed at the top of records?
  phrasing_ops: 3
  slug: blackbaud-primarynameformats-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Products API from Blackbaud — 1 operation(s) for products.
  name: Blackbaud Products API
  phrasing_intents:
  - id: ListAccountsPayableProducts
    intent: List accounts payable products
    question: What products are available for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-products-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Projects API from Blackbaud — 13 operation(s) for projects.
  name: Blackbaud Projects API
  phrasing_intents:
  - id: CreateProject
    intent: Create a project
    question: How do I set up a new project with a UI project ID and status?
  - id: SearchProjects
    intent: Search projects
    question: How do I find projects by name or description?
  - id: CreateProjectAttachment
    intent: Attach a file or link to a project
    question: How do I attach a file to a project?
  - id: ListProjectCustomFields
    intent: List custom field options for projects
    question: What custom field options are available for projects?
  - id: ListProjectDepartments
    intent: List project departments
    question: Which departments can I assign projects to?
  - id: ListProjectDivisions
    intent: List project divisions
    question: Which divisions are set up for projects?
  - id: ListProjectLocations
    intent: List project locations
    question: Which locations can I assign projects to?
  - id: ListProjectStatuses
    intent: List project statuses
    question: What statuses can a project have?
  phrasing_ops: 16
  slug: blackbaud-projects-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospectcontactreports API from Blackbaud — 3 operation(s) for prospectcontactreports.
  name: Blackbaud Prospectcontactreports API
  phrasing_intents:
  - id: CreateProspectContactReport
    intent: Log a contact report for a prospect
    question: How do I record a phone call or meeting with a donor prospect?
  - id: EditProspectContactReport
    intent: Edit a prospect contact report
    question: Can I change the objective on a contact report I already logged?
  - id: GetProspectContactReport
    intent: Get a prospect contact report
    question: What contact method and objective are recorded on a prospect contact report?
  - id: ListProspectContactReports
    intent: List opportunities for a contact report
    question: Which prospects are on the same plan as a contact report?
  phrasing_ops: 4
  slug: blackbaud-prospectcontactreports-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospectmanagers API from Blackbaud — 1 operation(s) for prospectmanagers.
  name: Blackbaud Prospectmanagers API
  phrasing_intents:
  - id: SearchProspectManagers
    intent: Find prospects with a prospect manager
    question: Which prospects have been assigned a prospect manager?
  phrasing_ops: 1
  slug: blackbaud-prospectmanagers-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospectopportunities API from Blackbaud — 4 operation(s) for prospectopportunities.
  name: Blackbaud Prospectopportunities API
  phrasing_intents:
  - id: CreateProspectOpportunity
    intent: Add an opportunity to a prospect plan
    question: How do I add a new fundraising opportunity to a prospect plan?
  - id: SearchProspectOpportunities
    intent: Search prospect opportunities
    question: Which prospects have a given ask amount or status in their plan?
  - id: EditProspectOpportunity
    intent: Update a prospect opportunity
    question: How do I change the status of an existing prospect opportunity?
  - id: GetProspectOpportunity
    intent: Get a prospect opportunity
    question: What status and ask amount does one prospect opportunity have?
  - id: ListProspectOpportunities
    intent: List opportunities in a prospect plan
    question: What opportunities are in a prospect plan, and what are their amounts?
  phrasing_ops: 5
  slug: blackbaud-prospectopportunities-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospectplans API from Blackbaud — 3 operation(s) for prospectplans.
  name: Blackbaud Prospectplans API
  phrasing_intents:
  - id: CreateProspectPlan
    intent: Create a prospect plan
    question: How do I create a stewardship or capital campaign plan for a donor?
  - id: DeleteProspectPlan
    intent: Delete a prospect plan
    question: How do I delete a prospect plan?
  - id: EditProspectPlan
    intent: Edit a prospect plan
    question: Can I change the steps on an existing prospect plan?
  - id: GetProspectPlan
    intent: Get a prospect plan
    question: What are the details of a prospect plan?
  - id: ViewProspectPlan
    intent: View a prospect plan
    question: Can I open a prospect plan in the data form?
  phrasing_ops: 5
  slug: blackbaud-prospectplans-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospects API from Blackbaud — 8 operation(s) for prospects.
  name: Blackbaud Prospects API
  phrasing_intents:
  - id: CreateProspect
    intent: Create a prospect record
    question: How do I add a new prospect to the CRM?
  - id: SearchProspects
    intent: Search prospects
    question: How do I find a prospect by name or address?
  - id: EditProspect
    intent: Edit a prospect's details
    question: How do I change a prospect's status or manager?
  - id: GetProspect
    intent: Get a prospect
    question: How do I look up one prospect's details?
  - id: ListProspectPlans
    intent: List a prospect's plans
    question: What plans are set up for a prospect?
  - id: ViewProspectStatus
    intent: View a prospect's status
    question: What is the current status of a prospect?
  - id: ViewProspect
    intent: View a prospect summary
    question: Can I get a summary view of a prospect?
  - id: DeleteProspectOpportunity
    intent: Delete a prospect opportunity
    question: How do I remove an opportunity from a prospect?
  phrasing_ops: 9
  slug: blackbaud-prospects-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospectsconstituency API from Blackbaud — 1 operation(s) for prospectsconstituency.
  name: Blackbaud Prospectsconstituency API
  phrasing_intents:
  - id: CreateProspectConstituency
    intent: Add a prospect constituency to a constituent
    question: How do I mark a constituent as a prospect?
  phrasing_ops: 1
  slug: blackbaud-prospectsconstituency-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospectsegmentations API from Blackbaud — 3 operation(s) for prospectsegmentations.
  name: Blackbaud Prospectsegmentations API
  phrasing_intents:
  - id: CreateProspectManager
    intent: Create a prospect segmentation
    question: How do I build a new prospect segmentation?
  - id: DeleteProspectManager
    intent: Delete a prospect segmentation
    question: How do I remove a prospect segmentation?
  - id: EditProspectManager
    intent: Edit a prospect segmentation
    question: Can I change the variables in an existing prospect segmentation?
  - id: GetProspectManager
    intent: Get a prospect segmentation
    question: What variables and sections make up a prospect segmentation?
  - id: ListProspectManagers
    intent: List cells in a prospect segmentation
    question: Which donors are in a given prospect segmentation?
  phrasing_ops: 5
  slug: blackbaud-prospectsegmentations-api
- baseURL: https://api.sky.blackbaud.com/prospect
  baseurl_source: contract
  description: The Prospectstatushistories API from Blackbaud — 1 operation(s) for prospectstatushistories.
  name: Blackbaud Prospectstatushistories API
  phrasing_intents:
  - id: DeleteProspectStatusHistory
    intent: Delete a prospect status history record
    question: Can I remove a prospect status history record?
  - id: EditProspectStatusHistory
    intent: Update a prospect status history record
    question: How do I change a prospect's status history?
  - id: GetProspectStatusHistory
    intent: Get a prospect status history record
    question: How do I see a donor's cultivation status history?
  phrasing_ops: 3
  slug: blackbaud-prospectstatushistories-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Prospectsteps API from Blackbaud — 4 operation(s) for prospectsteps.
  name: Blackbaud Prospectsteps API
  phrasing_intents:
  - id: CreateProspectSteps
    intent: Add a step to a prospect plan
    question: How do I add a planned meeting to a donor's prospect plan?
  - id: EditProspectSteps
    intent: Update a prospect plan step
    question: Can I mark a planned prospect plan step as completed?
  - id: ListProspectSteps
    intent: List planned and pending steps on a plan
    question: Which steps are planned or pending on a prospect plan?
  - id: DeleteProspectSteps
    intent: Delete a step from a prospect plan
    question: How do I remove a step from a prospect plan?
  phrasing_ops: 4
  slug: blackbaud-prospectsteps-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Purchaseorders API from Blackbaud — 5 operation(s) for purchaseorders.
  name: Blackbaud Purchaseorders API
  phrasing_intents:
  - id: CreatePurchaseOrder
    intent: Create a purchase order
    question: How do I create a new purchase order for a vendor?
  - id: ListPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been issued this quarter?
  - id: ListPurchaseOrderCustomFieldsOptions
    intent: List custom field options for purchase orders
    question: What custom fields can I set on a purchase order?
  - id: GetPurchaseOrder
    intent: Get a purchase order
    question: What are the details of one purchase order?
  - id: CreateLineItems
    intent: Add line items to a purchase order
    question: How do I add a line item to an existing purchase order?
  - id: ListLineItemsSinglePurchaseOrder
    intent: List line items on a purchase order
    question: Which line items are on a purchase order?
  - id: GetLineItem
    intent: Get a line item on a purchase order
    question: What does one line item on a purchase order contain?
  phrasing_ops: 7
  slug: blackbaud-purchaseorders-api
- baseURL: https://api.sky.blackbaud.com/query
  baseurl_source: contract
  description: The Queries API from Blackbaud — 6 operation(s) for queries.
  name: Blackbaud Queries API
  phrasing_intents:
  - id: AddQuery
    intent: Create a saved query
    question: How do I save a new query with a SQL select and filter?
  - id: GetQueryList
    intent: List saved queries
    question: Which saved queries exist in my Raiser's Edge or Financial Edge module?
  - id: StartQueryExecutionJob
    intent: Run an ad-hoc query now
    question: How do I run a query I write right away and get the results back?
  - id: StartQueryExecutionJobByID
    intent: Run a saved query by ID
    question: How do I run a saved query by its ID and get the file right away?
  - id: StartRefreshStaticQueryByID
    intent: Refresh a saved static query
    question: How do I force a static query to re-read its saved keys?
  - id: DeleteQuery
    intent: Delete a saved query
    question: How do I delete a saved query?
  - id: GetQueryById
    intent: Get a saved query
    question: What fields does a saved query contain?
  - id: EditQuery
    intent: Edit a saved query
    question: How do I change the SQL of a saved query?
  phrasing_ops: 9
  slug: blackbaud-queries-api
- baseURL: https://api.sky.blackbaud.com/query
  baseurl_source: contract
  description: The Queryfields API from Blackbaud — 1 operation(s) for queryfields.
  name: Blackbaud Queryfields API
  phrasing_intents:
  - id: GetLookupValues
    intent: List lookup values for a query field
    question: What values can I pick for a field in a query?
  phrasing_ops: 1
  slug: blackbaud-queryfields-api
- baseURL: https://api.sky.blackbaud.com/query
  baseurl_source: contract
  description: The Querytypes API from Blackbaud — 9 operation(s) for querytypes.
  name: Blackbaud Querytypes API
  phrasing_intents:
  - id: GetQueryTypes
    intent: List query types for a product
    question: Which query types can I use to build queries for a product?
  - id: GetRootNodesForQueryType
    intent: Get root nodes of a query type's field tree (legacy)
    question: How do I get the top-level field nodes for a query type with the older endpoint?
  - id: SearchAvailableFields
    intent: Search fields in a query type's field tree (legacy)
    question: How do I search fields in a query type's field tree with the older endpoint?
  - id: GetChildrenOfQueryNodes
    intent: Get child fields of a query type (legacy)
    question: How do I get the fields under the child nodes of a query type using the legacy endpoint?
  - id: GetChildrenOfQueryNode
    intent: Get child fields of one query node (legacy)
    question: Can I fetch the immediate children of a single node in a query type with the older endpoint?
  - id: GetRootNodesForQueryTypeV2
    intent: List root nodes of a query type (preview)
    question: Which v2 call gets the root nodes of a query type?
  - id: SearchAvailableFieldsV2
    intent: Search query fields by name (preview)
    question: Can I find query fields whose name contains a word using the preview search?
  - id: GetChildrenOfQueryNodesV2
    intent: Get children of several query nodes at once (v2)
    question: Can I fetch the children of several nodes in one v2 request?
  phrasing_ops: 9
  slug: blackbaud-querytypes-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Ratings API from Blackbaud — 5 operation(s) for ratings.
  name: Blackbaud Ratings API
  phrasing_intents:
  - id: CreateConstituentRating
    intent: Rate a constituent
    question: How do I give a constituent a rating in Blackbaud SKY?
  - id: ListRatingCategories
    intent: List rating categories
    question: What rating categories are available for constituents?
  - id: ListRatingCategoryValues
    intent: List values for a rating category
    question: What values can I pick for a code table rating category?
  - id: ListRatingSources
    intent: List rating sources
    question: Which sources can ratings be recorded from?
  - id: DeleteConstituentRating
    intent: Delete a constituent rating
    question: How do I remove a rating from a constituent?
  - id: EditConstituentRating
    intent: Edit a constituent rating
    question: Can I change the value of an existing constituent rating?
  phrasing_ops: 6
  slug: blackbaud-ratings-api
- baseURL: https://api.sky.blackbaud.com/nxt-data-integration
  baseurl_source: contract
  description: The Re API from Blackbaud — 54 operation(s) for re.
  name: Blackbaud Re API
  phrasing_intents:
  - id: CreateAppeal
    intent: Create an appeal
    question: How do I set up a new fundraising appeal?
  - id: GetAppealList
    intent: List appeals
    question: Which fundraising appeals are set up in RE?
  - id: DeleteAppeal
    intent: Delete an appeal
    question: How do I delete a fundraising appeal?
  - id: EditAppeal
    intent: Edit an appeal
    question: Can I change an appeal's goal or end date?
  - id: GetAppeal
    intent: Get an appeal
    question: What are the details of one appeal?
  - id: CreateCampaign
    intent: Create a campaign
    question: How do I set up a new fundraising campaign?
  - id: GetCampaignList
    intent: List campaigns
    question: Which campaigns are set up in RE?
  - id: DeleteCampaign
    intent: Delete a campaign
    question: How do I delete a fundraising campaign?
  phrasing_ops: 94
  slug: blackbaud-re-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Readers API from Blackbaud — 1 operation(s) for readers.
  name: Blackbaud Readers API
  phrasing_intents:
  - id: GetReaderList
    intent: List payment readers
    question: Which card readers are registered for a payment configuration?
  phrasing_ops: 1
  slug: blackbaud-readers-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Receipts API from Blackbaud — 2 operation(s) for receipts.
  name: Blackbaud Receipts API
  phrasing_intents:
  - id: ListReceipts
    intent: List accounts payable receipts
    question: Which vendor receipts have I received?
  - id: GetReceipt
    intent: Get an accounts payable receipt
    question: What's on file for a specific receipt?
  phrasing_ops: 2
  slug: blackbaud-receipts-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Recordoperations API from Blackbaud — 1 operation(s) for recordoperations.
  name: Blackbaud Recordoperations API
  phrasing_intents:
  - id: PerformRecordOperation
    intent: Run a record operation on one record
    question: How do I run a record operation on a single record?
  phrasing_ops: 1
  slug: blackbaud-recordoperations-api
- baseURL: https://api.sky.blackbaud.com/alt-fndmg
  baseurl_source: contract
  description: The Recurringgiftinstallmenthistories API from Blackbaud — 1 operation(s) for recurringgiftinstallmenthistories.
  name: Blackbaud Recurringgiftinstallmenthistories API
  phrasing_intents:
  - id: ListRecurringGiftInstallmentHistories
    intent: List a recurring gift's installment history
    question: How do I see every installment payment made on a recurring gift?
  phrasing_ops: 1
  slug: blackbaud-recurringgiftinstallmenthistories-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Recurringgifts API from Blackbaud — 6 operation(s) for recurringgifts.
  name: Blackbaud Recurringgifts API
  phrasing_intents:
  - id: CreateRecurringGift
    intent: Set up a recurring donation
    question: How do I set up a monthly recurring gift for a donor?
  - id: EditRecurringGift
    intent: Change a recurring gift
    question: Can I change the amount or frequency of an existing recurring gift?
  - id: GetRecurringGift
    intent: Get a recurring gift
    question: What are the details of a recurring gift?
  - id: CanBeConverted
    intent: Check if a recurring gift can be automated
    question: Can a manual recurring gift be converted to an automated one?
  - id: ConvertToAutomatic
    intent: Automate a recurring gift
    question: How do I convert a manual recurring gift to an automated one?
  - id: EditRecurringGiftStatus
    intent: Change a recurring gift's status
    question: How do I hold or terminate a recurring gift?
  - id: EditRecurringGiftPaymentInformation
    intent: Change a credit-card recurring gift's payment details
    question: Can I update the card on a recurring gift paid by credit card?
  phrasing_ops: 7
  slug: blackbaud-recurringgifts-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Recurringgiftstatus API from Blackbaud — 1 operation(s) for recurringgiftstatus.
  name: Blackbaud Recurringgiftstatus API
  phrasing_intents:
  - id: EditRecurringGiftStatus
    intent: Change a recurring gift template's status
    question: How do I hold a recurring gift template?
  phrasing_ops: 1
  slug: blackbaud-recurringgiftstatus-api
- baseURL: https://api.sky.blackbaud.com/receivables
  baseurl_source: contract
  description: The Recurringinvoices API from Blackbaud — 4 operation(s) for recurringinvoices.
  name: Blackbaud Recurringinvoices API
  phrasing_intents:
  - id: ListRecurringInvoices
    intent: List recurring invoices
    question: Which recurring invoices are set up for my organization?
  - id: GetRecurringInvoice
    intent: Get a recurring invoice
    question: What are the details of one recurring invoice?
  - id: GetRecurringInvoiceLineItems
    intent: List line items on a recurring invoice
    question: What line items make up a recurring invoice?
  - id: GetRecurringInvoiceLineItem
    intent: Get a recurring invoice line item
    question: What does one line item on a recurring invoice charge?
  phrasing_ops: 4
  slug: blackbaud-recurringinvoices-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Refunds API from Blackbaud — 2 operation(s) for refunds.
  name: Blackbaud Refunds API
  phrasing_intents:
  - id: CreateRefund
    intent: Refund a transaction
    question: How do I refund a customer's payment?
  - id: ListRefunds
    intent: List refunds
    question: Which refunds have been issued on a transaction?
  - id: GetRefund
    intent: Get a refund
    question: What is the status of a refund I issued?
  phrasing_ops: 3
  slug: blackbaud-refunds-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Registrantcheckin API from Blackbaud — 1 operation(s) for registrantcheckin.
  name: Blackbaud Registrantcheckin API
  phrasing_intents:
  - id: EditRegistrantAttendedStatus
    intent: Mark a registrant as attended
    question: How do I record that a registrant actually attended an event?
  phrasing_ops: 1
  slug: blackbaud-registrantcheckin-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Registrants API from Blackbaud — 3 operation(s) for registrants.
  name: Blackbaud Registrants API
  phrasing_intents:
  - id: CreateEventRegistrant
    intent: Register a person for an event
    question: How do I register a constituent for an event?
  - id: SearchEventRegistrants
    intent: Find event registrants
    question: Who has registered for an event?
  - id: DeleteEventRegistrant
    intent: Remove an event registrant
    question: How do I remove a registrant from an event?
  - id: EditEventRegistrant
    intent: Edit an event registrant
    question: Can I mark a registrant as attended?
  - id: GetEventRegistrant
    intent: Get an event registrant
    question: What are the details of a registrant?
  phrasing_ops: 5
  slug: blackbaud-registrants-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Registrationoptions API from Blackbaud — 2 operation(s) for registrationoptions.
  name: Blackbaud Registrationoptions API
  phrasing_intents:
  - id: CreateEventRegistrationOption
    intent: Add a registration option to an event
    question: How do I add a tiered registration option to an event?
  - id: DeleteEventRegistrationOption
    intent: Remove an event registration option
    question: How do I remove a registration option from an event?
  - id: EditEventRegistrationOption
    intent: Edit an event registration option
    question: Can I change the fee on an existing registration option?
  - id: GetEventRegistrationOption
    intent: Get an event registration option
    question: What fee and count does a registration option have?
  phrasing_ops: 4
  slug: blackbaud-registrationoptions-api
- baseURL: https://api.sky.blackbaud.com/alt-evtmg
  baseurl_source: contract
  description: The Registrationtypes API from Blackbaud — 3 operation(s) for registrationtypes.
  name: Blackbaud Registrationtypes API
  phrasing_intents:
  - id: CreateEventRegistrationType
    intent: Create an event registration type
    question: How do I add a new registration type for an event?
  - id: SearchEventRegistrationTypes
    intent: Search event registration types
    question: Which event registration types exist?
  - id: DeleteEventRegistrationType
    intent: Delete an event registration type
    question: How do I delete an event registration type?
  - id: EditEventRegistrationType
    intent: Edit an event registration type
    question: How do I change the registration count of an existing event registration type?
  - id: GetEventRegistrationType
    intent: Get an event registration type
    question: What is the registration count of a given event registration type?
  phrasing_ops: 5
  slug: blackbaud-registrationtypes-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Relationshipjobsinfo API from Blackbaud — 2 operation(s) for relationshipjobsinfo.
  name: Blackbaud Relationshipjobsinfo API
  phrasing_intents:
  - id: CreateRelationshipJobInfo
    intent: Add a job history entry for a relationship
    question: How do I record a past job for a constituent's relationship history?
  - id: DeleteRelationshipJobInfo
    intent: Delete a relationship job history entry
    question: How do I remove a job from a relationship's history?
  - id: EditRelationshipJobInfo
    intent: Update a relationship job history entry
    question: Can I change the job title on a relationship's job history?
  - id: GetRelationshipJobInfo
    intent: Get a relationship job history entry
    question: What job title and department are on a relationship's job history?
  phrasing_ops: 4
  slug: blackbaud-relationshipjobsinfo-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Relationships API from Blackbaud — 2 operation(s) for relationships.
  name: Blackbaud Relationships API
  phrasing_intents:
  - id: CreateConstituentRelationship
    intent: Create a relationship between constituents
    question: How do I link two constituents together?
  - id: ListConstituentRelationshipsAllConstituents
    intent: List all constituent relationships
    question: How do I list every relationship between constituents?
  - id: DeleteConstituentRelationship
    intent: Delete a constituent relationship
    question: How do I remove a relationship between two constituents?
  - id: EditConstituentRelationship
    intent: Edit a constituent relationship
    question: How do I change the type of an existing relationship?
  phrasing_ops: 4
  slug: blackbaud-relationships-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Relationshiptypes API from Blackbaud — 1 operation(s) for relationshiptypes.
  name: Blackbaud Relationshiptypes API
  phrasing_intents:
  - id: ListRelationshipTypes
    intent: List constituent relationship types
    question: What relationship types can I use to link constituents?
  phrasing_ops: 1
  slug: blackbaud-relationshiptypes-api
- baseURL: https://api.sky.blackbaud.com/rxr-mngmt
  baseurl_source: contract
  description: The Reports API from Blackbaud — 5 operation(s) for reports.
  name: Blackbaud Reports API
  phrasing_intents:
  - id: StartReportExecution
    intent: Start a report execution job
    question: How do I kick off a report run and get its job ID?
  - id: GetRecentReportJobs
    intent: List recent report jobs
    question: Which report jobs has my user account run in the last week?
  - id: GetReportJob
    intent: Get a report job
    question: Has my report job finished, and where are the results?
  - id: GetReportTypes
    intent: List supported report types
    question: What report types can I run?
  - id: GetReportInstances
    intent: List report instances of a type
    question: Which saved report instances exist for a given report type?
  phrasing_ops: 5
  slug: blackbaud-reports-api
- baseURL: https://api.sky.blackbaud.com/grantmaking
  baseurl_source: contract
  description: The Requests API from Blackbaud — 5 operation(s) for requests.
  name: Blackbaud Requests API
  phrasing_intents:
  - id: AssignRequestCustomProperties
    intent: Set custom properties on a grant request
    question: How do I add custom fields to a grant request?
  - id: GetRequestClassifications
    intent: List request classifications
    question: What request types and statuses can I search by?
  - id: GetRequestsById
    intent: Get several grant requests by ID
    question: Can I fetch multiple grant requests in one request?
  - id: SearchRequest
    intent: Search grant requests
    question: How do I find grant requests approved within a date range?
  - id: GetRequest
    intent: Get one grant request
    question: How do I look up a single grant request?
  phrasing_ops: 5
  slug: blackbaud-requests-api
- baseURL: https://api.sky.blackbaud.com/grantmaking
  baseurl_source: contract
  description: The Requirements API from Blackbaud — 3 operation(s) for requirements.
  name: Blackbaud Requirements API
  phrasing_intents:
  - id: GetRequirementClassifications
    intent: List requirement classifications
    question: What classification codes are used for grantmaking requirements?
  - id: SearchRequirement
    intent: Search grantmaking requirements
    question: How do I find requirements that are due by a certain date?
  - id: GetRequirement
    intent: Get a grantmaking requirement
    question: How do I look up one requirement by ID?
  phrasing_ops: 3
  slug: blackbaud-requirements-api
- baseURL: https://api.sky.blackbaud.com/alt-mktmg
  baseurl_source: contract
  description: The Responsecategories API from Blackbaud — 2 operation(s) for responsecategories.
  name: Blackbaud Responsecategories API
  phrasing_intents:
  - id: CreateResponseCategory
    intent: Create a response category
    question: How do I add a new response category for a campaign?
  - id: DeleteResponseCategory
    intent: Delete a response category
    question: How do I remove a response category?
  - id: EditResponseCategory
    intent: Edit a response category
    question: Can I deactivate a response category?
  - id: GetResponseCategory
    intent: Get a response category
    question: What sort method is a response category set to?
  phrasing_ops: 4
  slug: blackbaud-responsecategories-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Results API from Blackbaud — 2 operation(s) for results.
  name: Blackbaud Results API
  phrasing_intents:
  - id: getAllResults
    intent: List student results
    question: What grades have been recorded for my students?
  - id: getResult
    intent: Get a student result
    question: What grade did a student get on a particular assessment?
  - id: putResult
    intent: Create or update a student result
    question: How do I record a student's grade or result for an assessment?
  - id: deleteResult
    intent: Delete a student result
    question: Can I remove a student's grade?
  phrasing_ops: 4
  slug: blackbaud-results-api
- baseURL: https://api.sky.blackbaud.com/receivables
  baseurl_source: contract
  description: The Returns API from Blackbaud — 4 operation(s) for returns.
  name: Blackbaud Returns API
  phrasing_intents:
  - id: ListReturns
    intent: List receivable returns
    question: Which customer payments have been returned?
  - id: GetReturn
    intent: Get a return
    question: What is the status of a specific return?
  - id: GetReturnLineItems
    intent: List line items on a return
    question: Which line items make up a return?
  - id: GetReturnLineItem
    intent: Get one line item on a return
    question: Can I fetch a single refunded line item?
  phrasing_ops: 4
  slug: blackbaud-returns-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Revenue API from Blackbaud — 1 operation(s) for revenue.
  name: Blackbaud Revenue API
  phrasing_intents:
  - id: SearchRevenue
    intent: Search revenue records
    question: How do I find a donor's revenue record by lookup ID?
  phrasing_ops: 1
  slug: blackbaud-revenue-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Revenuelookupids API from Blackbaud — 1 operation(s) for revenuelookupids.
  name: Blackbaud Revenuelookupids API
  phrasing_intents:
  - id: EditRevenueLookupId
    intent: Change a revenue record's lookup ID
    question: How do I change the lookup ID on a revenue record?
  - id: GetRevenueLookupId
    intent: Get a revenue record's lookup ID
    question: What lookup ID is attached to a revenue record?
  phrasing_ops: 2
  slug: blackbaud-revenuelookupids-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Revenuenotes API from Blackbaud — 1 operation(s) for revenuenotes.
  name: Blackbaud Revenuenotes API
  phrasing_intents:
  - id: CreateRevenueNote
    intent: Add a note to a revenue record
    question: How do I add a note to a donation or revenue record?
  phrasing_ops: 1
  slug: blackbaud-revenuenotes-api
- baseURL: https://api.sky.blackbaud.com/alt-revmg
  baseurl_source: contract
  description: The Revenuetransactions API from Blackbaud — 1 operation(s) for revenuetransactions.
  name: Blackbaud Revenuetransactions API
  phrasing_intents:
  - id: SearchRevenueTransactions
    intent: Search revenue transactions
    question: Can I find everyone who paid a certain amount on a given date?
  phrasing_ops: 1
  slug: blackbaud-revenuetransactions-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Roles API from Blackbaud — 2 operation(s) for roles.
  name: Blackbaud Roles API
  phrasing_intents:
  - id: SearchRoles
    intent: Search roles by name or description
    question: How do I find a role by its name or description?
  - id: v1rolesget
    intent: List core school user roles
    question: What are the core user roles in a school system?
  phrasing_ops: 2
  slug: blackbaud-roles-api
- baseURL: https://api.sky.blackbaud.com/alt-slsmg
  baseurl_source: contract
  description: The Sales API from Blackbaud — 2 operation(s) for sales.
  name: Blackbaud Sales API
  phrasing_intents:
  - id: ListOrderTicketDetails
    intent: List tickets generated for an order
    question: How do I see the tickets that were generated for a sales order?
  - id: ListOrderTicketsWithoutRefunds
    intent: List tickets on an order, refunded or not
    question: Which tickets on an order were refunded, and which were not?
  phrasing_ops: 2
  slug: blackbaud-sales-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Salestaxitems API from Blackbaud — 1 operation(s) for salestaxitems.
  name: Blackbaud Salestaxitems API
  phrasing_intents:
  - id: ListSalesTaxItems
    intent: List sales tax items
    question: What sales tax items are set up for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-salestaxitems-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Schedules API from Blackbaud — 2 operation(s) for schedules.
  name: Blackbaud Schedules API
  phrasing_intents:
  - id: V1SchedulesMeetingsGet
    intent: List section meetings for a date range
    question: What meetings are scheduled for my sections this week?
  - id: V1SchedulesByStudent_idMeetingsGet
    intent: Get a student's meetings for a date range
    question: What classes is a particular student scheduled for this week?
  phrasing_ops: 2
  slug: blackbaud-schedules-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Schools API from Blackbaud — 9 operation(s) for schools.
  name: Blackbaud Schools API
  phrasing_intents:
  - id: getAllSchools
    intent: List schools in the district
    question: Which schools are in my district?
  - id: getSchool
    intent: Get a school by ID
    question: How do I look up one school by its ID?
  - id: getClassesForSchool
    intent: List classes taught at a school
    question: What classes are taught at a particular school?
  - id: getEnrollmentsForClassInSchool
    intent: List students enrolled in a class
    question: Which students are enrolled in a given class at a school?
  - id: getCoursesForSchool
    intent: List courses taught at a school
    question: What courses are offered at a school?
  - id: getEnrollmentsForSchool
    intent: List all enrollments at a school
    question: Who is enrolled in any class at a school?
  - id: getStudentsForSchool
    intent: List students at a school
    question: Which students attend a given school?
  - id: getTeachersForSchool
    intent: List teachers at a school
    question: Who are the teachers at a school?
  phrasing_ops: 9
  slug: blackbaud-schools-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Searchlists API from Blackbaud — 1 operation(s) for searchlists.
  name: Blackbaud Searchlists API
  phrasing_intents:
  - id: LoadSearchList
    intent: Load a search list
    question: How do I fetch the results of an Infinity search list by its GUID?
  phrasing_ops: 1
  slug: blackbaud-searchlists-api
- baseURL: https://api.sky.blackbaud.com/alt-mktmg
  baseurl_source: contract
  description: The Segments API from Blackbaud — 3 operation(s) for segments.
  name: Blackbaud Segments API
  phrasing_intents:
  - id: CreateMarketingSegment
    intent: Create a marketing segment
    question: How do I create a new segment for a record source?
  - id: ListMarketingSegments
    intent: List record sources for segments
    question: Which record sources can I use to build segments?
  - id: DeleteMarketingSegment
    intent: Delete a marketing segment
    question: How do I remove a segment I no longer use?
  - id: EditMarketingSegment
    intent: Edit a marketing segment
    question: How do I change the selections or groups of an existing segment?
  - id: GetMarketingSegment
    intent: Get a marketing segment
    question: How do I view the selections and groups of an existing segment?
  phrasing_ops: 5
  slug: blackbaud-segments-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Sessions API from Blackbaud — 1 operation(s) for sessions.
  name: Blackbaud Sessions API
  phrasing_intents:
  - id: V1SessionsGet
    intent: List academic sessions
    question: What academic sessions are scheduled for a school year?
  phrasing_ops: 1
  slug: blackbaud-sessions-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Shipvia API from Blackbaud — 1 operation(s) for shipvia.
  name: Blackbaud Shipvia API
  phrasing_intents:
  - id: ListShipVias
    intent: List shipping codes
    question: What shipping codes are available for accounts payable?
  phrasing_ops: 1
  slug: blackbaud-shipvia-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Simplelists API from Blackbaud — 2 operation(s) for simplelists.
  name: Blackbaud Simplelists API
  phrasing_intents:
  - id: SimpleListTranslation
    intent: Translate a simple list entry
    question: How do I get the translated text for a value in a simple list?
  - id: SimpleListLoad
    intent: Load a simple list's data
    question: How do I fetch the values of a simple list by its ID?
  phrasing_ops: 2
  slug: blackbaud-simplelists-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Sites API from Blackbaud — 1 operation(s) for sites.
  name: Blackbaud Sites API
  phrasing_intents:
  - id: SearchSites
    intent: Search sites by name or ID
    question: How do I find a site by its short name?
  phrasing_ops: 1
  slug: blackbaud-sites-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Solicitcodes API from Blackbaud — 5 operation(s) for solicitcodes.
  name: Blackbaud Solicitcodes API
  phrasing_intents:
  - id: CreateConstituentSolicitCode
    intent: Assign a solicit code to a constituent
    question: How do I assign a solicit code to a donor or constituent?
  - id: DeleteConstituentSolicitCode
    intent: Delete a constituent solicit code
    question: How do I remove a solicit code from a constituent?
  - id: EditConstituentSolicitCode
    intent: Edit a constituent solicit code
    question: Can I change the solicit code on a constituent?
  - id: GetConstituentSolicitCode
    intent: Get a constituent solicit code
    question: What solicit code is assigned to a particular constituent?
  - id: ListMarketingSolicitCodes
    intent: List marketing solicit codes
    question: Which solicit codes are available for marketing?
  - id: SearchMarketingSolicitCodes
    intent: Search marketing solicit codes
    question: How do I find a marketing solicit code by description?
  - id: ListSolicitCodes
    intent: List solicit code types
    question: What solicit code types are available?
  phrasing_ops: 7
  slug: blackbaud-solicitcodes-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Staff API from Blackbaud — 1 operation(s) for staff.
  name: Blackbaud Staff API
  phrasing_intents:
  - id: ListStaff
    intent: List staff members
    question: Who are the staff members in our organization?
  phrasing_ops: 1
  slug: blackbaud-staff-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The States API from Blackbaud — 1 operation(s) for states.
  name: Blackbaud States API
  phrasing_intents:
  - id: ListStates
    intent: List states in a country
    question: What states are available in a given country?
  phrasing_ops: 1
  slug: blackbaud-states-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The States1099 API from Blackbaud — 1 operation(s) for states1099.
  name: Blackbaud States1099 API
  phrasing_intents:
  - id: ListStates1099
    intent: List states for 1099 forms
    question: Which states have 1099 forms?
  phrasing_ops: 1
  slug: blackbaud-states1099-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Stewardshipplans API from Blackbaud — 3 operation(s) for stewardshipplans.
  name: Blackbaud Stewardshipplans API
  phrasing_intents:
  - id: CreateStewardshipPlan
    intent: Create a stewardship plan
    question: How do I create a stewardship plan for a constituent?
  - id: DeleteStewardshipPlan
    intent: Delete a stewardship plan
    question: Can I delete a stewardship plan from a prospect?
  - id: EditStewardshipPlan
    intent: Assign a steward to a stewardship plan
    question: Can I assign a new steward to a stewardship plan?
  - id: GetStewardshipPlan
    intent: Get a stewardship plan's steward
    question: Who is the steward on a stewardship plan?
  phrasing_ops: 4
  slug: blackbaud-stewardshipplans-api
- baseURL: https://api.sky.blackbaud.com/alt-prsmg
  baseurl_source: contract
  description: The Stewardshipplansteps API from Blackbaud — 4 operation(s) for stewardshipplansteps.
  name: Blackbaud Stewardshipplansteps API
  phrasing_intents:
  - id: CreateStewardshipPlanSteps
    intent: Add a stewardship plan step
    question: How do I add a stewardship step to a stewardship plan?
  - id: SearchStewardshipPlanSteps
    intent: Search stewardship plan steps
    question: Which stewardship plan steps are due for a particular contact?
  - id: ListStewardshipPlanSteps
    intent: List pending stewardship plan steps
    question: What stewardship steps are still pending on a stewardship plan?
  - id: DeleteStewardshipPlanSteps
    intent: Delete a stewardship plan step
    question: How do I remove a stewardship step from a stewardship plan?
  - id: EditStewardshipPlanSteps
    intent: Edit a stewardship plan step
    question: How do I change the target date of a stewardship plan step?
  - id: GetStewardshipPlanSteps
    intent: Get a stewardship plan step
    question: What are the details of one stewardship plan step?
  phrasing_ops: 6
  slug: blackbaud-stewardshipplansteps-api
- baseURL: https://api.sky.blackbaud.com/afe-edems
  baseurl_source: contract
  description: The Studentchecklists API from Blackbaud — 3 operation(s) for studentchecklists.
  name: Blackbaud Studentchecklists API
  phrasing_intents:
  - id: V1StudentchecklistsGet
    intent: List student checklists for a year
    question: Which student checklists are open for a given school year?
  - id: V1StudentchecklistsByStudent_idGet
    intent: Get a student's checklists
    question: What steps has a student completed on their checklist?
  - id: V1StudentchecklistsByStudent_idByStudent_checklist_idStepsByStep_idPatch
    intent: Mark a student checklist step
    question: How do I mark a student's checklist step as completed?
  phrasing_ops: 3
  slug: blackbaud-studentchecklists-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Students API from Blackbaud — 2 operation(s) for students.
  name: Blackbaud Students API
  phrasing_intents:
  - id: getAllStudents
    intent: List student users
    question: How do I get the student user data for a district?
  - id: getStudent
    intent: Get one student user
    question: How do I look up a single student by their sourcedId?
  phrasing_ops: 2
  slug: blackbaud-students-api
- baseURL: https://api.sky.blackbaud.com/webhook
  baseurl_source: contract
  description: The Subscriptions API from Blackbaud — 2 operation(s) for subscriptions.
  name: Blackbaud Subscriptions API
  phrasing_intents:
  - id: CreateSubscription
    intent: Subscribe a webhook to an event
    question: How do I get a webhook delivered to my server when a subscription is created?
  - id: GetSubscriptionList
    intent: List my webhook subscriptions
    question: Which webhook subscriptions has my application set up?
  - id: GetSubscription
    intent: Get a webhook subscription
    question: What URL and event type does a particular webhook subscription use?
  - id: DeleteSubscription
    intent: Remove a webhook subscription
    question: How do I stop a webhook from being delivered?
  phrasing_ops: 4
  slug: blackbaud-subscriptions-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Suffixes API from Blackbaud — 1 operation(s) for suffixes.
  name: Blackbaud Suffixes API
  phrasing_intents:
  - id: ListSuffixes
    intent: List constituent suffix types
    question: What suffix types can I attach to a constituent's name?
  phrasing_ops: 1
  slug: blackbaud-suffixes-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Summary API from Blackbaud — 1 operation(s) for summary.
  name: Blackbaud Summary API
  phrasing_intents:
  - id: ListLedgerSummaries
    intent: List general ledger summaries for a fiscal year
    question: Can I get the general ledger summary for a closed fiscal year?
  phrasing_ops: 1
  slug: blackbaud-summary-api
- baseURL: https://api.sky.blackbaud.com/query
  baseurl_source: contract
  description: The Summaryfields API from Blackbaud — 5 operation(s) for summaryfields.
  name: Blackbaud Summaryfields API
  phrasing_intents:
  - id: GetRootNodesForSummaryField
    intent: List root fields of a summary field (deprecated)
    question: Which root nodes are available for a summary field in the older v1 endpoint?
  - id: GetSummaryFieldDefaultFilters
    intent: Get default filters for a parameterized summary field
    question: What default filters does a parameterized summary field start with?
  - id: GetChildrenOfSummaryFieldNode
    intent: List children of a summary field node (deprecated)
    question: Which fields sit under a node of a summary field in the older v1 endpoint?
  - id: GetRootNodesForSummaryFieldV2
    intent: List root nodes of a summary field (v2 preview)
    question: What are the starting nodes of the available fields tree for a summary field in the v2 preview API?
  - id: GetChildrenOfSummaryFieldNodeV2
    intent: List children of a summary field node
    question: Which fields go under a particular node of a summary field?
  phrasing_ops: 5
  slug: blackbaud-summaryfields-api
- baseURL: https://api.sky.blackbaud.com/alt-adnmg
  baseurl_source: contract
  description: The Systemroles API from Blackbaud — 1 operation(s) for systemroles.
  name: Blackbaud Systemroles API
  phrasing_intents:
  - id: ListSystemRoles
    intent: List system roles
    question: What system roles exist in the CRM?
  phrasing_ops: 1
  slug: blackbaud-systemroles-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Tags API from Blackbaud — 1 operation(s) for tags.
  name: Blackbaud Tags API
  phrasing_intents:
  - id: SearchTags
    intent: Search system tags
    question: How do I find system tags by ID?
  phrasing_ops: 1
  slug: blackbaud-tags-api
- baseURL: https://api.sky.blackbaud.com/gar-gfacr
  baseurl_source: contract
  description: The Taxdeclarations API from Blackbaud — 2 operation(s) for taxdeclarations.
  name: Blackbaud Taxdeclarations API
  phrasing_intents:
  - id: CreateTaxDeclaration
    intent: Add a Gift Aid declaration for a constituent
    question: How do I record that a donor made a Gift Aid declaration?
  - id: GetTaxDeclarationListByConstituentId
    intent: List a constituent's Gift Aid declarations
    question: Which Gift Aid declarations have been made for a donor?
  - id: DeleteTaxDeclaration
    intent: Delete a Gift Aid declaration
    question: Can I remove a donor's Gift Aid declaration?
  - id: EditTaxDeclarationAsync
    intent: Update a Gift Aid declaration
    question: Can I change the dates or notes on an existing Gift Aid declaration?
  phrasing_ops: 4
  slug: blackbaud-taxdeclarations-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Taxentities API from Blackbaud — 1 operation(s) for taxentities.
  name: Blackbaud Taxentities API
  phrasing_intents:
  - id: ListTaxEntities
    intent: List tax entities
    question: Which tax entities are set up for tax reporting?
  phrasing_ops: 1
  slug: blackbaud-taxentities-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Teachers API from Blackbaud — 3 operation(s) for teachers.
  name: Blackbaud Teachers API
  phrasing_intents:
  - id: getAllTeachers
    intent: List teachers
    question: Which teachers are in my district?
  - id: getTeacher
    intent: Get a teacher
    question: How do I look up one teacher by ID?
  - id: getClassesForTeacher
    intent: List classes taught by a teacher
    question: Which classes does a particular teacher teach?
  phrasing_ops: 3
  slug: blackbaud-teachers-api
- baseURL: https://api.sky.blackbaud.com/payments
  baseurl_source: contract
  description: The Terminal API from Blackbaud — 1 operation(s) for terminal.
  name: Blackbaud Terminal API
  phrasing_intents:
  - id: CreateTerminalConnectionToken
    intent: Get a connection token for a terminal
    question: How do I connect a point-of-sale terminal to a payment configuration?
  phrasing_ops: 1
  slug: blackbaud-terminal-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Terms API from Blackbaud — 4 operation(s) for terms.
  name: Blackbaud Terms API
  phrasing_intents:
  - id: getAllTerms
    intent: List all terms
    question: What terms are defined in the school system?
  - id: getTerm
    intent: Get a term by id
    question: How do I look up one term by its id?
  - id: getGradingPeriodsForTerm
    intent: List grading periods for a term
    question: What grading periods belong to a given term?
  - id: v1termsget
    intent: List core school terms
    question: Which core school terms exist for a school year?
  phrasing_ops: 4
  slug: blackbaud-terms-api
- baseURL: https://api.sky.blackbaud.com/afe-edems
  baseurl_source: contract
  description: The Tests API from Blackbaud — 2 operation(s) for tests.
  name: Blackbaud Tests API
  phrasing_intents:
  - id: V1TestsGet
    intent: List candidate test scores
    question: What test scores have candidates taken?
  - id: V1TestsByCandidate_idPost
    intent: Add a test for a candidate
    question: How do I record a test a candidate took?
  phrasing_ops: 2
  slug: blackbaud-tests-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Testscores API from Blackbaud — 4 operation(s) for testscores.
  name: Blackbaud Testscores API
  phrasing_intents:
  - id: V1TestscoresGet
    intent: Get a student's test scores
    question: What standardized test scores does a student have?
  - id: V1TestscoresAllGet
    intent: List test scores across the school
    question: What test scores have been entered across the whole school?
  - id: V1TestscoresTesttypesGet
    intent: List test and subtest types
    question: What test types and subtypes does a school use?
  - id: V1TestscoresByUser_idPost
    intent: Record a test score for a student
    question: How do I enter a new test score for a student?
  phrasing_ops: 4
  slug: blackbaud-testscores-api
- baseURL: https://api.sky.blackbaud.com/alt-volmg
  baseurl_source: contract
  description: The Timesheets API from Blackbaud — 3 operation(s) for timesheets.
  name: Blackbaud Timesheets API
  phrasing_intents:
  - id: CreateTimesheet
    intent: Log a volunteer's hours worked
    question: How do I record a volunteer's hours for a job occurrence?
  - id: DeleteTimesheet
    intent: Delete a timesheet
    question: How do I remove a volunteer timesheet?
  - id: EditTimesheet
    intent: Edit a timesheet
    question: Can I change the hours on a volunteer timesheet?
  - id: GetTimesheet
    intent: View a timesheet
    question: What hours and dates are on a volunteer's timesheet?
  - id: ListTimesheets
    intent: List a volunteer's timesheets
    question: Which timesheets has a volunteer submitted?
  phrasing_ops: 5
  slug: blackbaud-timesheets-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Timezone API from Blackbaud — 1 operation(s) for timezone.
  name: Blackbaud Timezone API
  phrasing_intents:
  - id: V1TimezoneGet
    intent: Get the school's current time zone
    question: What time zone is set for the school right now?
  phrasing_ops: 1
  slug: blackbaud-timezone-api
- baseURL: https://api.sky.blackbaud.com/constituent/v1
  baseurl_source: contract
  description: The Titles API from Blackbaud — 1 operation(s) for titles.
  name: Blackbaud Titles API
  phrasing_intents:
  - id: ListTitles
    intent: List constituent title types
    question: What title types can I use for constituents?
  phrasing_ops: 1
  slug: blackbaud-titles-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Transactioncodes API from Blackbaud — 2 operation(s) for transactioncodes.
  name: Blackbaud Transactioncodes API
  phrasing_intents:
  - id: ListTransactionCodes
    intent: List transaction codes
    question: What transaction codes are available for posting entries?
  - id: ListTransactionCodeValuesSingleTransactionCode
    intent: List values for a transaction code
    question: What values can I pick for a given transaction code?
  phrasing_ops: 2
  slug: blackbaud-transactioncodes-api
- baseURL: https://api.sky.blackbaud.com/generalledger/v1
  baseurl_source: contract
  description: The Transactiondistributions API from Blackbaud — 1 operation(s) for transactiondistributions.
  name: Blackbaud Transactiondistributions API
  phrasing_intents:
  - id: ListTransactionDistributions
    intent: List general ledger transaction distributions
    question: How do I pull the ledger distributions posted to a particular account?
  phrasing_ops: 1
  slug: blackbaud-transactiondistributions-api
- baseURL: https://api.sky.blackbaud.com/fixedassets
  baseurl_source: contract
  description: The Transactions API from Blackbaud — 5 operation(s) for transactions.
  name: Blackbaud Transactions API
  phrasing_intents:
  - id: ListTransactions
    intent: List transactions
    question: Which transactions were posted in a certain date range?
  - id: CreateTransaction
    intent: Charge a donor's card
    question: How do I charge a donor's credit card through a payment configuration?
  - id: GetTransaction
    intent: Get a transaction
    question: What are the details of one transaction?
  - id: CreateTerminalTransaction
    intent: Record a terminal card payment
    question: How do I record a card payment taken on a point-of-sale terminal?
  - id: GetUncapturedTerminalTransactionList
    intent: List uncaptured terminal transactions
    question: Which terminal transactions haven't been captured yet?
  - id: CaptureTransaction
    intent: Capture an authorized transaction
    question: How do I capture an authorized card transaction?
  phrasing_ops: 6
  slug: blackbaud-transactions-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Tribute API from Blackbaud — 2 operation(s) for tribute.
  name: Blackbaud Tribute API
  phrasing_intents:
  - id: CreateTribute
    intent: Add a tribute to a revenue record
    question: How do I honor a donor by adding a tribute to a revenue record?
  - id: EditTribute
    intent: Edit a tribute on a revenue record
    question: How do I change the amount of a tribute on a revenue record?
  - id: GetTribute
    intent: Get a tribute on a revenue record
    question: What are the details of a tribute on a revenue record?
  phrasing_ops: 3
  slug: blackbaud-tribute-api
- baseURL: https://api.sky.blackbaud.com/alt-conmg
  baseurl_source: contract
  description: The Tributes API from Blackbaud — 2 operation(s) for tributes.
  name: Blackbaud Tributes API
  phrasing_intents:
  - id: SearchTributes
    intent: Search tribute records
    question: How do I find a tribute by the name of the person it was given to?
  - id: DeleteTribute
    intent: Delete a tribute record
    question: How do I remove a tribute record from the system?
  phrasing_ops: 2
  slug: blackbaud-tributes-api
- baseURL: https://api.sky.blackbaud.com/tms-bmapi
  baseurl_source: contract
  description: The Types API from Blackbaud — 14 operation(s) for types.
  name: Blackbaud Types API
  phrasing_intents:
  - id: GetFeeTypes
    intent: List fee types for batch imports
    question: Which fee types can I import into a batch?
  - id: V1TypesCandidatestatusesGet
    intent: List admission candidate statuses
    question: What admission statuses can I set on a candidate?
  - id: V1TypesChecklistTypesGet
    intent: List candidate checklist types
    question: What checklist types exist for applicants?
  - id: V1TypesChecklistTypesByChecklist_type_idGet
    intent: Get a candidate checklist type
    question: What steps are in a specific applicant checklist?
  - id: V1TypesCheckliststatusesGet
    intent: List candidate checklist statuses
    question: What checklist statuses can I set on an applicant's checklist?
  - id: V1TypesInteresttypesGet
    intent: List interest types
    question: What interest types are defined for use?
  - id: V1TypesStudentchecklisttypesGet
    intent: List student checklist types
    question: What student checklists are defined in the system?
  - id: V1TypesStudentchecklisttypesByStudent_checklist_type_idGet
    intent: Get a student checklist type
    question: What steps are in a specific student checklist?
  phrasing_ops: 15
  slug: blackbaud-types-api
- baseURL: https://api.sky.blackbaud.com/statistical-unit
  baseurl_source: contract
  description: The Units API from Blackbaud — 5 operation(s) for units.
  name: Blackbaud Units API
  phrasing_intents:
  - id: CreateUnit
    intent: Create a statistical unit
    question: How do I create a new statistical unit for tracking counts?
  - id: SearchUnit
    intent: Search statistical units
    question: How do I find non-financial statistical units by name?
  - id: DeleteUnit
    intent: Delete a statistical unit
    question: How do I delete a statistical unit?
  - id: EditUnit
    intent: Rename or deactivate a statistical unit
    question: How do I rename a statistical unit?
  - id: GetUnit
    intent: Get a statistical unit
    question: What are the details of one statistical unit?
  - id: CreateCount
    intent: Record a count for a statistical unit
    question: How do I record a new count against a statistical unit?
  - id: SearchCounts
    intent: Search counts for a statistical unit
    question: How do I see the counts recorded for a statistical unit?
  - id: DeleteCount
    intent: Delete a statistical unit count
    question: How do I remove a non-financial unit count?
  phrasing_ops: 11
  slug: blackbaud-units-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Unitsofmeasure API from Blackbaud — 1 operation(s) for unitsofmeasure.
  name: Blackbaud Unitsofmeasure API
  phrasing_intents:
  - id: ListUnitsOfMeasure
    intent: List units of measure
    question: What units of measure are available for invoicing?
  phrasing_ops: 1
  slug: blackbaud-unitsofmeasure-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Userroles API from Blackbaud — 1 operation(s) for userroles.
  name: Blackbaud Userroles API
  phrasing_intents:
  - id: SearchUserRoles
    intent: Find user roles by name, user or email
    question: How do I find the user role assigned to a staff member by name?
  phrasing_ops: 1
  slug: blackbaud-userroles-api
- baseURL: https://api.sky.blackbaud.com/afe-edcor
  baseurl_source: contract
  description: The Users API from Blackbaud — 42 operation(s) for users.
  name: Blackbaud Users API
  phrasing_intents:
  - id: V1UsersBbidConnectPatch
    intent: Connect users to BBID accounts
    question: How do I link a set of user records to BBID accounts?
  - id: V1UsersBbidDisconnectPatch
    intent: Disconnect users from BBID accounts
    question: How do I unlink user records from their BBID accounts?
  - id: V1UsersSearchPost
    intent: Search users by criteria
    question: How do I find a student by first name and birth date?
  - id: getAllUsers
    intent: List all users
    question: What does the full list of users look like?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up one user's record by ID?
  - id: V1UsersPost
    intent: Create a user record
    question: How do I create a new student or staff user?
  - id: V1UsersPatch
    intent: Update a user record
    question: How do I change an existing user's email or phone number?
  - id: v1usersget
    intent: List users with a role
    question: How do I list all users who have a particular role?
  phrasing_ops: 56
  slug: blackbaud-users-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Userworkflowlevels API from Blackbaud — 1 operation(s) for userworkflowlevels.
  name: Blackbaud Userworkflowlevels API
  phrasing_intents:
  - id: SearchUserWorkflowLevels
    intent: Search user workflow levels
    question: Which user workflow levels exist in GrantsConnect?
  phrasing_ops: 1
  slug: blackbaud-userworkflowlevels-api
- baseURL: https://api.sky.blackbaud.com/webhook
  baseurl_source: contract
  description: The Utilities API from Blackbaud — 1 operation(s) for utilities.
  name: Blackbaud Utilities API
  phrasing_intents:
  - id: SendTestPayloadToSubscription
    intent: Send a test event to a webhook subscription
    question: How do I check that my webhook subscription is receiving events?
  phrasing_ops: 1
  slug: blackbaud-utilities-api
- baseURL: https://api.sky.blackbaud.com/accountspayable/v1
  baseurl_source: contract
  description: The Vendors API from Blackbaud — 14 operation(s) for vendors.
  name: Blackbaud Vendors API
  phrasing_intents:
  - id: CreateVendor
    intent: Add a new vendor
    question: How do I add a new vendor with a tax ID?
  - id: ListVendors
    intent: List vendors
    question: Which vendors are on hold or pending approval?
  - id: CreateVendorAttachment
    intent: Attach a file to a vendor
    question: How do I upload a scanned invoice to a vendor record?
  - id: ListVendorCustomFields
    intent: List custom field options for vendors
    question: What custom fields can I set on a vendor?
  - id: EditVendor
    intent: Edit a vendor
    question: How do I change a vendor's name or customer number?
  - id: GetVendor
    intent: Get a vendor
    question: How do I look up a vendor's details by ID?
  - id: Get1099InfoSingleVendor
    intent: Get a vendor's 1099 form defaults
    question: Which 1099 box numbers does a vendor default to?
  - id: CreateVendorAddress
    intent: Add an address to a vendor
    question: How do I add a new billing address for a vendor?
  phrasing_ops: 20
  slug: blackbaud-vendors-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Venues API from Blackbaud — 1 operation(s) for venues.
  name: Blackbaud Venues API
  phrasing_intents:
  - id: V1VenuesBuildingsGet
    intent: List core buildings
    question: Which core buildings are set up for team schedules?
  phrasing_ops: 1
  slug: blackbaud-venues-api
- baseURL: https://api.sky.blackbaud.com/alt-volmg
  baseurl_source: contract
  description: The Volunteerassignments API from Blackbaud — 4 operation(s) for volunteerassignments.
  name: Blackbaud Volunteerassignments API
  phrasing_intents:
  - id: CreateAssignment
    intent: Assign a volunteer to a job on a day
    question: How do I assign a volunteer to a job occurrence on a specific date?
  - id: SearchAssignments
    intent: Find volunteers not assigned to a job on a date
    question: Which volunteers are not assigned to any job on a given date?
  - id: DeleteAssignment
    intent: Remove a volunteer from a job
    question: How do I take a volunteer off a job they were assigned to?
  - id: ListAssignments
    intent: List a volunteer's assignments for a day
    question: What jobs has a volunteer been assigned on a specific day?
  phrasing_ops: 4
  slug: blackbaud-volunteerassignments-api
- baseURL: https://api.sky.blackbaud.com/alt-volmg
  baseurl_source: contract
  description: The Volunteers API from Blackbaud — 8 operation(s) for volunteers.
  name: Blackbaud Volunteers API
  phrasing_intents:
  - id: CreateVolunteer
    intent: Add a volunteer
    question: How do I add a new volunteer to the database?
  - id: SearchVolunteers
    intent: Find volunteers by name or address
    question: Which volunteers live in a particular city or zip code?
  - id: DeleteVolunteer
    intent: Delete a volunteer record
    question: How do I delete a volunteer's record from the database?
  - id: EditVolunteer
    intent: Update a volunteer's record
    question: How do I change a volunteer's emergency contact or sponsor?
  - id: GetVolunteer
    intent: Get a volunteer's record
    question: What does a single volunteer record contain?
  - id: ViewVolunteer
    intent: View a volunteer's general information
    question: What general information is shown about a volunteer?
  - id: DeleteVolunteerInterest
    intent: Delete a volunteer interest (preview)
    question: How do I remove a volunteer interest entry in the preview API?
  - id: EditVolunteerInterest
    intent: Update a volunteer interest (preview)
    question: How do I change a volunteer's interest in the preview API?
  phrasing_ops: 12
  slug: blackbaud-volunteers-api
- baseURL: https://api.sky.blackbaud.com/alt-volmg
  baseurl_source: contract
  description: The Volunteerschedules API from Blackbaud — 2 operation(s) for volunteerschedules.
  name: Blackbaud Volunteerschedules API
  phrasing_intents:
  - id: CreateVolunteerSchedule
    intent: Assign volunteers to a job occurrence
    question: How do I assign volunteers to a job occurrence?
  - id: ListVolunteerSchedules
    intent: List volunteer schedules for an occurrence
    question: Which dates are still open for a job occurrence?
  phrasing_ops: 2
  slug: blackbaud-volunteerschedules-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Workflowmanagers API from Blackbaud — 1 operation(s) for workflowmanagers.
  name: Blackbaud Workflowmanagers API
  phrasing_intents:
  - id: SearchWorkflowManagers
    intent: Find workflow managers
    question: Who is assigned as a workflow manager?
  phrasing_ops: 1
  slug: blackbaud-workflowmanagers-api
- baseURL: https://api.sky.blackbaud.com/grants-connect
  baseurl_source: contract
  description: The Workflows API from Blackbaud — 2 operation(s) for workflows.
  name: Blackbaud Workflows API
  phrasing_intents:
  - id: SearchWorkflows
    intent: Search grant workflows
    question: How do I find grant workflows by name?
  - id: SearchWorkflowLevels
    intent: Search levels within a workflow
    question: What levels are in a grant workflow?
  phrasing_ops: 2
  slug: blackbaud-workflows-api
- baseURL: https://api.sky.blackbaud.com/school
  baseurl_source: contract
  description: The Years API from Blackbaud — 1 operation(s) for years.
  name: Blackbaud Years API
  phrasing_intents:
  - id: v1yearsget
    intent: List core school years
    question: What academic years are set up in our school system?
  phrasing_ops: 1
  slug: blackbaud-years-api
- baseURL: https://api.sky.blackbaud.com/afe-rostr/ims/oneroster
  baseurl_source: contract
  description: The Line Items API from Blackbaud — 2 operation(s) for line items.
  name: Blackbaud Line Items API
  phrasing_intents:
  - id: getAllLineItems
    intent: List line items
    question: What line items are in my roster?
  - id: getLineItem
    intent: Get a line item
    question: How do I look up one line item by its ID?
  - id: putLineItem
    intent: Create or update a line item
    question: How do I create a new line item?
  - id: deleteLineItem
    intent: Delete a line item (preview)
    question: Can I delete a line item by its ID?
  phrasing_ops: 4
  slug: blackbaud-line-items-api
artifact_total: 439
common:
- group: commercial
  href: https://artifacts.apis.io/blackbaud/plans/blackbaud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blackbaud-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/blackbaud/capabilities/blackbaud-capability-edges.yml
  title: Blackbaud Business Capability Map
  type: CapabilityMap
  url: capabilities/blackbaud-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/blackbaud/integrations/blackbaud-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/blackbaud-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/blackbaud/agentic-access/blackbaud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blackbaud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/blackbaud/rules/blackbaud-rules.yml
  title: ''
  type: Spectral
  url: rules/blackbaud-rules.yml
- group: design
  href: https://artifacts.apis.io/blackbaud/json-ld/blackbaud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blackbaud-context.jsonld
- group: design
  href: https://artifacts.apis.io/blackbaud/vocabulary/blackbaud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blackbaud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blackbaud/data-model/blackbaud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blackbaud-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.blackbaud.com/
- group: design
  href: https://artifacts.apis.io/blackbaud/errors/blackbaud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blackbaud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blackbaud/conformance/blackbaud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blackbaud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blackbaud/llms/blackbaud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blackbaud-llms.txt
- group: auth
  href: https://artifacts.apis.io/blackbaud/well-known/blackbaud-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blackbaud-status-security.txt
- group: agent
  href: https://artifacts.apis.io/blackbaud/well-known/blackbaud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blackbaud-well-known.yml
- group: other
  href: https://artifacts.apis.io/blackbaud/hosts/blackbaud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blackbaud-hosts.yml
- group: other
  href: https://artifacts.apis.io/blackbaud/vendors/blackbaud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blackbaud-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.blackbaud.com/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blackbaud.com/pricing
- group: start
  title: ''
  type: Login
  url: https://community.blackbaud.com/entry/signin
- group: auth
  href: https://artifacts.apis.io/blackbaud/authentication/blackbaud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blackbaud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blackbaud/security/blackbaud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blackbaud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blackbaud/security/blackbaud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blackbaud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blackbaud/security/blackbaud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blackbaud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blackbaud.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.blackbaud.com/skyapi/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sky.blackbaud.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.blackbaud.com/skyapi/docs/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://developer.blackbaud.com/skyapi/docs/authorization
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.blackbaud.com/skyapi/support/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blackbaud.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.blackbaud.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blackbaud.com/
- group: operate
  title: ''
  type: Support
  url: https://www.blackbaud.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.blackbaud.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blackbaud
- group: other
  title: ''
  type: Marketplace
  url: https://app.blackbaud.com/marketplace
- group: company
  title: ''
  type: Newsroom
  url: https://www.blackbaud.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blackbaud.com/company/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blackbaud.com/company/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/blackbaud/terms/blackbaud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blackbaud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blackbaud/privacy/blackbaud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blackbaud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blackbaud/compliance/blackbaud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/blackbaud-compliance.yml
- group: other
  href: https://artifacts.apis.io/blackbaud/eligibility/blackbaud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blackbaud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/blackbaud/ai-preferences/blackbaud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/blackbaud-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/blackbaud/data-license/blackbaud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blackbaud-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/blackbaud/skyux-skills
created: '2026-10-14'
description: 'Blackbaud is a cloud software company for the social impact sector: nonprofits, foundations, K-12 private schools, higher education, healthcare organizations and corporate social responsibility programs. Its products include Raiser''s Edge NXT (donor CRM), Financial Edge NXT (fund accounting), Blackbaud CRM, Altru (arts and cultural organizations), Education Management, Grantmaking, GrantsConnect, CSRconnect (YourCause) and Blackbaud Merchant Services. Developers build on the SKY API, a REST API platform behind Azure API Management at api.sky.blackbaud.com with 60 published APIs (constituents, gifts, fundraising, events, general ledger, payments, school, OneRoster, webhooks and more), authorized with Blackbaud ID OAuth 2.0 authorization-code flow plus a Bb-Api-Subscription-Key, and listed in the Blackbaud Marketplace.'
finops:
- has_sources: true
  method: derived
  name: Blackbaud Finops
  primary_unit: ''
  service_category: ''
  slug: blackbaud-finops
  template: true
image: https://www.blackbaud.com/favicon.ico
json_schemas:
- name: ActionRead
  property_count: 27
  slug: blackbaud-action-read
- name: AdHocQueryExecutionRequest
  property_count: 17
  slug: blackbaud-ad-hoc-query-execution-request
- name: AdHocQueryExecutionResponse
  property_count: 10
  slug: blackbaud-ad-hoc-query-execution-response
- name: AdHocQueryGetDefinitionResponse
  property_count: 12
  slug: blackbaud-ad-hoc-query-get-definition-response
- name: AddressAdd
  property_count: 20
  slug: blackbaud-address-add
- name: AddressReadExtended
  property_count: 25
  slug: blackbaud-address-read-extended
- name: ApiPayment
  property_count: 29
  slug: blackbaud-api-payment
- name: BatchTemplate
  property_count: 27
  slug: blackbaud-batch-template
- name: BusinessProcessView
  property_count: 23
  slug: blackbaud-business-process-view
- name: CodeTableCreate
  property_count: 2
  slug: blackbaud-code-table-create
- name: CodeTable
  property_count: 12
  slug: blackbaud-code-table
- name: ConsentCategoryCollection
  property_count: 2
  slug: blackbaud-consent-category-collection
- name: ConsentChannelCategoryCollection
  property_count: 2
  slug: blackbaud-consent-channel-category-collection
- name: ConsentChannelCategoryWrite
  property_count: 3
  slug: blackbaud-consent-channel-category-write
- name: ConsentChannelConfigurationReadCollection
  property_count: 5
  slug: blackbaud-consent-channel-configuration-read-collection
- name: ConsentListOptions
  property_count: 11
  slug: blackbaud-consent-list-options
- name: ConstituentAdd
  property_count: 46
  slug: blackbaud-constituent-add
- name: ConstituentAddress
  property_count: 50
  slug: blackbaud-constituent-address
- name: ConstituentConsentAdd
  property_count: 9
  slug: blackbaud-constituent-consent-add
- name: ConstituentConsentReadCollection
  property_count: 2
  slug: blackbaud-constituent-consent-read-collection
- name: ConstituentEdit
  property_count: 40
  slug: blackbaud-constituent-edit
- name: ConstituentRead
  property_count: 53
  slug: blackbaud-constituent-read
- name: ConstituentSolicitCodeAdd
  property_count: 4
  slug: blackbaud-constituent-solicit-code-add
- name: ConstituentSolicitCodeReadCollection
  property_count: 2
  slug: blackbaud-constituent-solicit-code-read-collection
- name: ConstituentSummaryProfileView
  property_count: 97
  slug: blackbaud-constituent-summary-profile-view
- name: CreateChargeImportBatchMessage
  property_count: 2
  slug: blackbaud-create-charge-import-batch-message
- name: CreateConstituentConsentsRequest
  property_count: 6
  slug: blackbaud-create-constituent-consents-request
- name: CreateCreditImportBatchMessage
  property_count: 2
  slug: blackbaud-create-credit-import-batch-message
- name: CreateEventRequest
  property_count: 37
  slug: blackbaud-create-event-request
- name: CreateInvoice
  property_count: 26
  slug: blackbaud-create-invoice
- name: CreatePayment
  property_count: 20
  slug: blackbaud-create-payment
- name: CreditMemoDetail
  property_count: 21
  slug: blackbaud-credit-memo-detail
- name: DeleteAdHocQueryExecutionResponse
  property_count: 1
  slug: blackbaud-delete-ad-hoc-query-execution-response
- name: EditBatchTemplate
  property_count: 27
  slug: blackbaud-edit-batch-template
- name: EditConstituentAddress
  property_count: 50
  slug: blackbaud-edit-constituent-address
- name: EditEvent
  property_count: 19
  slug: blackbaud-edit-event
- name: EditFundraisingPurposeRecipient
  property_count: 13
  slug: blackbaud-edit-fundraising-purpose-recipient
- name: EditFundraisingPurpose
  property_count: 23
  slug: blackbaud-edit-fundraising-purpose
- name: EditJobOccurrence
  property_count: 22
  slug: blackbaud-edit-job-occurrence
- name: EditMarketingAppeal
  property_count: 13
  slug: blackbaud-edit-marketing-appeal
- name: EditMarketingSegment
  property_count: 16
  slug: blackbaud-edit-marketing-segment
- name: EditOrderDeliveryInformation
  property_count: 7
  slug: blackbaud-edit-order-delivery-information
- name: EditPayment
  property_count: 16
  slug: blackbaud-edit-payment
- name: EditProspectManager
  property_count: 12
  slug: blackbaud-edit-prospect-manager
- name: EditProspectSteps
  property_count: 21
  slug: blackbaud-edit-prospect-steps
- name: EditRecurringGift
  property_count: 43
  slug: blackbaud-edit-recurring-gift
- name: EditRevenuePayment
  property_count: 75
  slug: blackbaud-edit-revenue-payment
- name: EditStewardshipPlanSteps
  property_count: 29
  slug: blackbaud-edit-stewardship-plan-steps
- name: EmployeeEventSignUpRequest
  property_count: 2
  slug: blackbaud-employee-event-sign-up-request
- name: EnrichmentRequest
  property_count: 1
  slug: blackbaud-enrichment-request
- name: EventRegistrationOptionListCollection
  property_count: 7
  slug: blackbaud-event-registration-option-list-collection
- name: Event
  property_count: 19
  slug: blackbaud-event
- name: EventSearchResponse
  property_count: 6
  slug: blackbaud-event-search-response
- name: EventSummaryResponse
  property_count: 43
  slug: blackbaud-event-summary-response
- name: EventView
  property_count: 43
  slug: blackbaud-event-view
- name: EventsSearchRequest
  property_count: 15
  slug: blackbaud-events-search-request
- name: FinancialDataTypeCollection
  property_count: 1
  slug: blackbaud-financial-data-type-collection
- name: FundraisingPurposeRecipient
  property_count: 13
  slug: blackbaud-fundraising-purpose-recipient
- name: IdentifierCollection
  property_count: 5
  slug: blackbaud-identifier-collection
- name: IdentityThreadDataEnrichmentResponse
  property_count: 2
  slug: blackbaud-identity-thread-data-enrichment-response
- name: InformationSourceCollection
  property_count: 1
  slug: blackbaud-information-source-collection
- name: InvoiceDetail
  property_count: 33
  slug: blackbaud-invoice-detail
- name: JobOccurrence
  property_count: 22
  slug: blackbaud-job-occurrence
- name: JobOccurrenceView
  property_count: 18
  slug: blackbaud-job-occurrence-view
- name: JournalEntryBatchDataPagedResult
  property_count: 3
  slug: blackbaud-journal-entry-batch-data-paged-result
- name: JournalEntryBatchDistributionDataPagedResult
  property_count: 3
  slug: blackbaud-journal-entry-batch-distribution-data-paged-result
- name: LineItemDetail
  property_count: 29
  slug: blackbaud-line-item-detail
- name: MarketingAppeal
  property_count: 13
  slug: blackbaud-marketing-appeal
- name: MarketingSegment
  property_count: 16
  slug: blackbaud-marketing-segment
- name: NewBatch
  property_count: 20
  slug: blackbaud-new-batch
- name: NewConstituentAddress
  property_count: 43
  slug: blackbaud-new-constituent-address
- name: NewConstituent
  property_count: 107
  slug: blackbaud-new-constituent
- name: NewEventRegistrant
  property_count: 21
  slug: blackbaud-new-event-registrant
- name: NewEventRegistrationOption
  property_count: 12
  slug: blackbaud-new-event-registration-option
- name: NewEvent
  property_count: 34
  slug: blackbaud-new-event
- name: NewFundraisingPurposeRecipient
  property_count: 12
  slug: blackbaud-new-fundraising-purpose-recipient
- name: NewFundraisingPurpose
  property_count: 22
  slug: blackbaud-new-fundraising-purpose
- name: NewIndividual
  property_count: 107
  slug: blackbaud-new-individual
- name: NewJobOccurrence
  property_count: 23
  slug: blackbaud-new-job-occurrence
- name: NewJob
  property_count: 8
  slug: blackbaud-new-job
- name: NewMarketingAppeal
  property_count: 13
  slug: blackbaud-new-marketing-appeal
- name: NewMarketingSegment
  property_count: 13
  slug: blackbaud-new-marketing-segment
- name: NewNotification
  property_count: 10
  slug: blackbaud-new-notification
- name: NewProspectContactReport
  property_count: 22
  slug: blackbaud-new-prospect-contact-report
- name: NewProspectPlan
  property_count: 17
  slug: blackbaud-new-prospect-plan
- name: NewProspectSteps
  property_count: 23
  slug: blackbaud-new-prospect-steps
- name: NewRecurringGift
  property_count: 48
  slug: blackbaud-new-recurring-gift
- name: NewRevenueBatchRow
  property_count: 197
  slug: blackbaud-new-revenue-batch-row
- name: NewRevenuePayment
  property_count: 62
  slug: blackbaud-new-revenue-payment
- name: NewSalesOrderNote
  property_count: 10
  slug: blackbaud-new-sales-order-note
- name: NewVolunteerSchedule
  property_count: 10
  slug: blackbaud-new-volunteer-schedule
- name: OrderDeliveryInformation
  property_count: 7
  slug: blackbaud-order-delivery-information
- name: OrderPatronView
  property_count: 60
  slug: blackbaud-order-patron-view
- name: OrderTicketListCollection
  property_count: 7
  slug: blackbaud-order-ticket-list-collection
- name: PostResponse
  property_count: 1
  slug: blackbaud-post-response
- name: PurchaseOrderDetail
  property_count: 24
  slug: blackbaud-purchase-order-detail
- name: RecurringGiftInstallmentHistoryListCollection
  property_count: 7
  slug: blackbaud-recurring-gift-installment-history-list-collection
- name: RecurringGift
  property_count: 43
  slug: blackbaud-recurring-gift
- name: RevenuePayment
  property_count: 75
  slug: blackbaud-revenue-payment
- name: SaveAdHocQueryRequest
  property_count: 21
  slug: blackbaud-save-ad-hoc-query-request
- name: SaveAdHocQueryResponse
  property_count: 11
  slug: blackbaud-save-ad-hoc-query-response
- name: SignupResult
  property_count: 7
  slug: blackbaud-signup-result
- name: StewardshipPlanListCollection
  property_count: 7
  slug: blackbaud-stewardship-plan-list-collection
- name: StudentLearningProfileAdd
  property_count: 8
  slug: blackbaud-student-learning-profile-add
- name: StudentLearningProfileEdit
  property_count: 3
  slug: blackbaud-student-learning-profile-edit
- name: TableEntryCollection
  property_count: 2
  slug: blackbaud-table-entry-collection
- name: TableEntryCreate
  property_count: 9
  slug: blackbaud-table-entry-create
- name: TableEntryEdit
  property_count: 8
  slug: blackbaud-table-entry-edit
- name: TableEntry
  property_count: 17
  slug: blackbaud-table-entry
- name: TransactionBatchImportSummary
  property_count: 4
  slug: blackbaud-transaction-batch-import-summary
- name: UpdateGeneralLedgerBatchPostRunStatusMessage
  property_count: 2
  slug: blackbaud-update-general-ledger-batch-post-run-status-message
- name: V1GradingGradetranslationsGet200ApplicationJsonResponse
  property_count: 0
  slug: blackbaud-v1-grading-gradetranslations-get200-application-json-response
- name: V1LearningprofilesFormsGet200ApplicationJsonResponse
  property_count: 0
  slug: blackbaud-v1-learningprofiles-forms-get200-application-json-response
- name: V1Learningprofiles-student_id-Get200ApplicationJsonResponse
  property_count: 0
  slug: blackbaud-v1-learningprofiles-student-id-get200-application-json-response
- name: V1Learningprofiles-student_id-learning_profile_id-Patch200ApplicationJsonResponse
  property_count: 0
  slug: blackbaud-v1-learningprofiles-student-id-learning-profile-id-patch200-application-json-response
- name: VendorDetail
  property_count: 22
  slug: blackbaud-vendor-detail
jsonld:
- class_count: 120
  name: Blackbaud Context
  property_count: 252
  slug: blackbaud-context
layout: provider
modified: '2026-10-14'
name: Blackbaud
nav: Providers
network: true
overview: 'Blackbaud publishes 52 API contracts, indexed on the [APIs.io](https://apis.io/) network as 313 APIs, including Academics API, Consent API, Constituent API, and 310 more. Tagged areas include Non-Profit, Fundraising, Donor Management, CRM, and Fund Accounting.


  The Blackbaud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blackbaud''s developer surface includes pricing, authentication, API reference, getting-started guide, changelog, documentation, engineering blog, and 39 more developer resources.'
plans:
- name: Blackbaud Plans Pricing
  plan_count: 0
  slug: blackbaud-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Blackbaud API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: blackbaud-rules
scopes:
- name: Blackbaud Scopes
  scope_count: 0
  slug: blackbaud-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 19.5
      score: 35.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.09
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 32.9
    developer_ergonomics: 62.1
    discoverability: 80.4
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 313
      marker_coverage: 100.0
      total: 313
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/blackbaud/blackbaud-2026-11-03T121827.png
security:
- kind: authentication
  name: Blackbaud Authentication
  slug: blackbaud-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Blackbaud Domain Security
  slug: blackbaud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blackbaud Vulnerability Disclosure
  slug: blackbaud-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Blackbaud Trust Center
  slug: blackbaud-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: blackbaud
tags:
- Non-Profit
- Fundraising
- Donor Management
- CRM
- Fund Accounting
- Education
- Grantmaking
- Payments
- Philanthropy
- Social Impact
website: https://www.blackbaud.com/
---
