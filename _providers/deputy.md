---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 878
  human_in_the_loop: 10
  name: Deputy Agentic Access
  operation_count: 1771
  slug: deputy-agentic-access
  summary_line: 1771 operations · 878 acting · 10 human-in-the-loop
api_count: 8
apis:
- description: REST API for managing employees, schedules, timesheets, locations, leave, tasks, and sales metrics in the Deputy workforce management platform. Authentication is handled via OAuth 2.0 or a permanent a
  name: Deputy Public API
  slug: public-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Access Management Employee API from Deputy — 1 operation(s) for access management employee.
  name: Deputy Access Management Employee API
  phrasing_intents:
  - id: AccessManagementV2Controller_ListEmployeeByRole
    intent: List team members with a role
    question: Which staff members hold a particular role?
  phrasing_ops: 1
  slug: deputy-access-management-employee-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Access Management Employee Role API from Deputy — 1 operation(s) for access management employee role.
  name: Deputy Access Management Employee Role API
  phrasing_intents:
  - id: AccessManagementV2Controller_GetEmployeeRole
    intent: Get an employee role
    question: What permissions does a given employee role grant?
  phrasing_ops: 1
  slug: deputy-access-management-employee-role-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Access Management Employee Role History API from Deputy — 1 operation(s) for access management employee role history.
  name: Deputy Access Management Employee Role History API
  phrasing_intents:
  - id: AccessManagementV2Controller_ListEmployeeRoleHistory
    intent: List the history of an employee role
    question: Who held a role over time?
  phrasing_ops: 1
  slug: deputy-access-management-employee-role-history-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Access Management Privilege Hierarchy API from Deputy — 1 operation(s) for access management privilege hierarchy.
  name: Deputy Access Management Privilege Hierarchy API
  phrasing_intents:
  - id: AccessManagementV2Controller_GetPrivilegeHierarchy
    intent: Get the privilege hierarchy
    question: What roles and privileges are defined in the access management hierarchy?
  phrasing_ops: 1
  slug: deputy-access-management-privilege-hierarchy-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Access Management Role API from Deputy — 2 operation(s) for access management role.
  name: Deputy Access Management Role API
  phrasing_intents:
  - id: AccessManagementV2Controller_ListRole
    intent: List roles
    question: What roles are available for assigning to people?
  - id: AccessManagementV2Controller_CreateRole
    intent: Create a role
    question: How do I create a new role with specific privileges?
  - id: AccessManagementV2Controller_DeleteRole
    intent: Delete a role
    question: How do I delete a role that is no longer used?
  - id: AccessManagementV2Controller_UpdateRole
    intent: Update a role
    question: How do I change the privileges of an existing role?
  phrasing_ops: 4
  slug: deputy-access-management-role-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Account Stats API from Deputy — 2 operation(s) for account stats.
  name: Deputy Account Stats API
  phrasing_intents:
  - id: AccountStatsV2Controller_getPayCalendarCoverage
    intent: Get pay calendar coverage stats
    question: What percentage of my pay calendar is covered by payroll entries?
  - id: AccountStatsV2Controller_getPayRateCoverage
    intent: Get pay rate coverage stats
    question: What percentage of my pay rates are set up?
  phrasing_ops: 2
  slug: deputy-account-stats-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Add Entitlement To Employees API from Deputy — 1 operation(s) for add entitlement to employees.
  name: Deputy Add Entitlement To Employees API
  phrasing_intents:
  - id: LeaveEntitlementsV2Controller_AddLeaveEntitlementToEmployees
    intent: Bulk assign a leave rule to employees
    question: How do I give a leave rule to many employees at once?
  phrasing_ops: 1
  slug: deputy-add-entitlement-to-employees-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Address resource
  name: Deputy Address API
  phrasing_intents:
  - id: listAddress
    intent: List address records
    question: Which address records can I see?
  - id: createAddress
    intent: Create an address record
    question: Can I create a new address record with a POST request?
  - id: createOrReplaceAddress
    intent: Create or replace an address record
    question: How do I create an address record with a PUT request?
  - id: bulkAddress
    intent: Create or update many address records
    question: Can I create or update several address records in one request?
  - id: infoAddress
    intent: Get address field metadata
    question: Which fields can I query on an address record?
  - id: predictAddress
    intent: Find an existing address for upserting
    question: Can I find an existing address before creating a duplicate?
  - id: searchAddress
    intent: Search address records
    question: How do I search addresses by postcode?
  - id: getAddressById
    intent: Get an address record
    question: What details are stored on one address record?
  phrasing_ops: 16
  slug: deputy-address-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Agreed Hour API from Deputy — 17 operation(s) for agreed hour.
  name: Deputy Agreed Hour API
  phrasing_intents:
  - id: AgreedHourServiceV2Controller_getCurrentAgreedHour
    intent: Get an employee's agreed hours for a date
    question: What are an employee's agreed hours for today?
  - id: AgreedHourServiceV2Controller_getAgreedHour
    intent: Get an employee's current agreed hours
    question: What are the agreed hours an employee currently has on file?
  - id: AgreedHourServiceV2Controller_createAgreedHour
    intent: Set an agreed hours schedule for an employee
    question: How do I set an employee's agreed hours?
  - id: AgreedHourServiceV2Controller_getAgreedHourVersion
    intent: Get an employee's agreed hours by version
    question: What did an employee's agreed hours look like in a past version?
  - id: AgreedHourServiceV2Controller_batchUpdateAgreedHour
    intent: Set agreed hours for many employees
    question: Can I set the same agreed hours for a whole team at once?
  - id: AgreedHourServiceV2Controller_getAreasByEmployees
    intent: Find common agreed hours areas for employees
    question: Which agreed hours areas are shared by a group of employees?
  - id: AgreedHourServiceV2Controller_getAgreedHoursByStatus
    intent: Search employees' agreed hours by status
    question: Which employees have agreed hours that are still waiting for approval?
  - id: AgreedHourServiceV2Controller_archiveAgreedHourVersionWithReason
    intent: Archive an agreed hours version with a reason
    question: How do I archive an old agreed hours version with a reason?
  phrasing_ops: 18
  slug: deputy-agreed-hour-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The AI Assistant API from Deputy — 1 operation(s) for ai assistant.
  name: Deputy AI Assistant API
  phrasing_intents:
  - id: AIAssistantV2Controller_getSettings
    intent: Get the AI assistant settings
    question: What settings does the AI assistant use?
  phrasing_ops: 1
  slug: deputy-ai-assistant-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Area Management API from Deputy — 1 operation(s) for area management.
  name: Deputy Area Management API
  phrasing_intents:
  - id: AreaManagementV2Controller_listByEmployeeId
    intent: List area management data for an employee
    question: Which areas is a given employee managed in?
  phrasing_ops: 1
  slug: deputy-area-management-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Area Profile API from Deputy — 4 operation(s) for area profile.
  name: Deputy Area Profile API
  phrasing_intents:
  - id: AreaProfileV2Controller_list
    intent: List areas
    question: Which areas exist in a location?
  - id: AreaProfileV2Controller_create
    intent: Create an area
    question: How do I add a new area for a location?
  - id: AreaProfileV2Controller_listEmployeeTrained
    intent: List areas an employee is trained in
    question: Which areas has a given employee been trained in?
  - id: AreaProfileV2Controller_listAreaInUse
    intent: List areas used in timesheets or roster
    question: Which areas are currently in use on timesheets or the roster?
  - id: AreaProfileV2Controller_get
    intent: Get an area
    question: What are the details of one area?
  - id: AreaProfileV2Controller_delete
    intent: Delete an area
    question: How do I delete an area?
  - id: AreaProfileV2Controller_update
    intent: Update an area
    question: How do I rename an existing area?
  phrasing_ops: 7
  slug: deputy-area-profile-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Area Rate API from Deputy — 2 operation(s) for area rate.
  name: Deputy Area Rate API
  phrasing_intents:
  - id: AreaRateV2Controller_get
    intent: Get an employee's area rate
    question: What area rate is an employee paid at?
  - id: AreaRateV2Controller_batchSave
    intent: Set area rates for several employees
    question: How do I set area rates for many employees at once?
  phrasing_ops: 2
  slug: deputy-area-rate-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Audit Pay Recalculation API from Deputy — 1 operation(s) for audit pay recalculation.
  name: Deputy Audit Pay Recalculation API
  phrasing_intents:
  - id: AuditPayRecalculationV2Controller_create
    intent: Recalculate audit pay returns
    question: How do I recalculate pay for an audit period?
  phrasing_ops: 1
  slug: deputy-audit-pay-recalculation-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Availability API from Deputy — 2 operation(s) for availability.
  name: Deputy Availability API
  phrasing_intents:
  - id: AvailabilityV2Controller_get
    intent: Get an availability record
    question: How do I read one availability record by id?
  - id: AvailabilityV2Controller_delete
    intent: Delete an availability record
    question: How do I delete an availability record?
  - id: AvailabilityV2Controller_list
    intent: List employee availability
    question: Which employees are available between two dates?
  phrasing_ops: 3
  slug: deputy-availability-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The BidApprove API from Deputy — 1 operation(s) for bidapprove.
  name: Deputy Bid Approve API
  phrasing_intents:
  - id: ShiftBidV2Controller_approve
    intent: Approve a shift bid
    question: How do I accept a staff member's bid on a shift?
  phrasing_ops: 1
  slug: deputy-bidapprove-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Business Details API from Deputy — 1 operation(s) for business details.
  name: Deputy Business Details API
  phrasing_intents:
  - id: BusinessV2Controller_GetDetails
    intent: Get the business general details
    question: What is my business's name and address?
  - id: BusinessV2Controller_UpdateDetails
    intent: Update the business general details
    question: How do I change my business name?
  phrasing_ops: 2
  slug: deputy-business-details-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Category resource
  name: Deputy Category API
  phrasing_intents:
  - id: listCategory
    intent: List staff categories
    question: What staff categories are set up in Deputy?
  - id: infoCategory
    intent: Get staff category field metadata
    question: Which fields and associations does the staff category resource have?
  - id: predictCategory
    intent: Find an existing staff category
    question: Can I find an existing staff category by name and group?
  - id: searchCategory
    intent: Search staff categories
    question: Can I search staff categories by name?
  - id: getCategoryById
    intent: Get a staff category
    question: What are the details of one staff category?
  - id: getCommentsCategory
    intent: List comments on a staff category
    question: What comments have been left on a staff category?
  - id: addCommentCategory
    intent: Comment on a staff category
    question: Can I add a comment to a staff category?
  - id: deleteCommentCategory
    intent: Delete a comment on a staff category
    question: Can I remove a comment from a staff category?
  phrasing_ops: 10
  slug: deputy-category-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/colleague/* endpoints
  name: Deputy Colleague API
  phrasing_intents:
  - id: my_colleague__get
    intent: Look up my colleague
    question: How do I find the colleague record for the person I'm supervising?
  - id: my_colleague__query_post
    intent: Query my colleagues
    question: Can I search my colleagues by name or role?
  - id: my_colleague__count_get
    intent: Count my colleagues
    question: How many colleagues do I supervise?
  phrasing_ops: 3
  slug: deputy-colleague-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Comment resource
  name: Deputy Comment API
  phrasing_intents:
  - id: listComment
    intent: List comments on a resource
    question: Which comments have been left on a resource record?
  - id: infoComment
    intent: Get comment field metadata
    question: What fields and associations does the Comment resource have?
  - id: predictComment
    intent: Find an existing comment by partial data
    question: Can I find an existing comment before creating a duplicate?
  - id: searchComment
    intent: Search comments
    question: How do I search comments on a resource?
  - id: getCommentById
    intent: Get a comment by id
    question: What does a single comment record contain?
  - id: getCommentsComment
    intent: List comments on a comment
    question: Which comments are on a given comment?
  - id: addCommentComment
    intent: Reply to a comment
    question: How do I reply to a comment?
  - id: deleteCommentComment
    intent: Delete a comment on a comment
    question: How do I remove a reply to a comment on a resource?
  phrasing_ops: 10
  slug: deputy-comment-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Communication API from Deputy — 1 operation(s) for communication.
  name: Deputy Communication API
  phrasing_intents:
  - id: ChatEmployeeShiftStatusV2Controller_getEmployeesShiftStatus
    intent: Get employees' shift status
    question: Which employees are on shift right now?
  phrasing_ops: 1
  slug: deputy-communication-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Company resource
  name: Deputy Company API
  phrasing_intents:
  - id: listCompany
    intent: List companies
    question: Which companies exist in our Deputy account?
  - id: infoCompany
    intent: Get company field metadata
    question: What fields and types does the company record have?
  - id: predictCompany
    intent: Find an existing company by name
    question: How do I find the existing company record for a new company name?
  - id: searchCompany
    intent: Search companies
    question: Can I search companies by name or code?
  - id: getCompanyById
    intent: Get a company
    question: What details are stored for one company?
  - id: getCommentsCompany
    intent: List comments on a company
    question: What comments have been left on a company?
  - id: addCommentCompany
    intent: Comment on a company
    question: How do I leave a comment on a company?
  - id: deleteCommentCompany
    intent: Delete a comment on a company
    question: How do I remove a comment from a company?
  phrasing_ops: 23
  slug: deputy-company-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the CompanyPeriod resource
  name: Deputy Company Period API
  phrasing_intents:
  - id: listCompanyPeriod
    intent: List company pay periods
    question: Which company pay periods exist in Deputy?
  - id: infoCompanyPeriod
    intent: Get the fields of company periods
    question: What fields and types does a company period record have?
  - id: predictCompanyPeriod
    intent: Find an existing company period
    question: Can I find the existing company period that matches a pay period start and end?
  - id: searchCompanyPeriod
    intent: Search company periods
    question: Can I search company periods by pay period?
  - id: getCompanyPeriodById
    intent: Get a company period
    question: How do I fetch one company period by id?
  - id: getCommentsCompanyPeriod
    intent: List comments on a company period
    question: What comments have been left on a company period?
  - id: addCommentCompanyPeriod
    intent: Comment on a company period
    question: How do I leave a comment on a company period?
  - id: deleteCommentCompanyPeriod
    intent: Delete a comment on a company period
    question: How do I remove a comment from a company period?
  phrasing_ops: 10
  slug: deputy-companyperiod-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Compliance API from Deputy — 21 operation(s) for compliance.
  name: Deputy Compliance API
  phrasing_intents:
  - id: ComplianceV2Controller_listAwards
    intent: List awards
    question: What awards are set up for compliance?
  - id: ComplianceV2Controller_getCalculationTypes
    intent: List calculation types
    question: What calculation types exist for a country?
  - id: ComplianceV2Controller_getContractList
    intent: List contracts
    question: Which contracts are set up for compliance?
  - id: ComplianceV2Controller_createContract
    intent: Create a contract
    question: How do I create a new contract?
  - id: ComplianceV2Controller_batchSaveContractConfigs
    intent: Save many contract configs at once
    question: Can I save several contract configurations in one call?
  - id: ComplianceV2Controller_saveContractPayRuleOrder
    intent: Save the pay rule order on a contract
    question: How do I change the order pay rules are applied on a contract?
  - id: ComplianceV2Controller_getContract
    intent: Get a contract
    question: What pay rules and standard hours does a contract have?
  - id: ComplianceV2Controller_updateContract
    intent: Update a contract
    question: How do I change a contract's employment type or base pay rule?
  phrasing_ops: 24
  slug: deputy-compliance-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Concurrent Leave Cap Config API from Deputy — 1 operation(s) for concurrent leave cap config.
  name: Deputy Concurrent Leave Cap Config API
  phrasing_intents:
  - id: ConcurrentLeaveCapConfigV2Controller_GetConcurrentLeaveCapConfig
    intent: Get the concurrent leave cap config
    question: What is the current concurrent leave cap setting?
  phrasing_ops: 1
  slug: deputy-concurrent-leave-cap-config-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /supervise/config/* endpoints
  name: Deputy Config API
  phrasing_intents:
  - id: supervise_config__get
    intent: Get the supervise config
    question: What supervise config is set for my company?
  - id: supervise_config__post
    intent: Set the supervise config
    question: How do I change the supervise config for my company?
  - id: supervise_config__companyid_get
    intent: Get the supervise config for a company
    question: What supervise config does a specific company have?
  - id: supervise_config__companyid_post
    intent: Set the supervise config for a company
    question: How do I change the supervise config for one company?
  phrasing_ops: 4
  slug: deputy-config-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Contact resource
  name: Deputy Contact API
  phrasing_intents:
  - id: listContact
    intent: List contact records
    question: Which contact records can I see in Deputy?
  - id: createContact
    intent: Create a contact record
    question: How do I add a new contact record?
  - id: createOrReplaceContact
    intent: Create a contact record
    question: How do I create a contact record with a known ID?
  - id: bulkContact
    intent: Create or update many contacts at once
    question: Can I create or update several contacts in one request?
  - id: infoContact
    intent: Get contact field metadata
    question: Which fields can I query on contact records?
  - id: predictContact
    intent: Find a matching contact for a partial record
    question: Can I find an existing contact before creating a duplicate?
  - id: searchContact
    intent: Search contact records
    question: How do I search contacts by name or phone number?
  - id: getContactById
    intent: Get a contact record
    question: How do I look up one contact by ID?
  phrasing_ops: 16
  slug: deputy-contact-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/contactaddress/* endpoints
  name: Deputy Contactaddress API
  phrasing_intents:
  - id: my_contactaddress__get
    intent: Get my contact address
    question: What is my own contact address on file?
  - id: my_contactaddress__post
    intent: Set or update my contact address
    question: How do I update my own contact address?
  - id: my_contactaddress__all_get
    intent: List all my contact addresses
    question: Which contact addresses are on file for me?
  - id: my_contactaddress__emergency_get
    intent: Get my emergency contact address
    question: What emergency contact address is on file?
  - id: my_contactaddress__emergency_post
    intent: Set my emergency contact address
    question: How do I set my emergency contact address?
  - id: my_contactaddress__subordinate_get
    intent: List contact addresses of my reports
    question: What addresses are on file for the people I supervise?
  - id: my_contactaddress__subordinate_intcompanyid_get
    intent: Get one report's contact address
    question: What address is on file for a specific report?
  phrasing_ops: 7
  slug: deputy-contactaddress-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /supervise/cost/* endpoints
  name: Deputy Cost API
  phrasing_intents:
  - id: supervise_cost__wages_post
    intent: Report wages for cost tracking
    question: How do I record wages for a worker for cost tracking?
  phrasing_ops: 1
  slug: deputy-cost-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Country resource
  name: Deputy Country API
  phrasing_intents:
  - id: listCountry
    intent: List countries
    question: Which countries are set up in Deputy?
  - id: infoCountry
    intent: Get country field metadata
    question: Which fields can I query on country records?
  - id: predictCountry
    intent: Find an existing country by partial details
    question: How do I find the existing country record that matches a country code?
  - id: searchCountry
    intent: Search countries
    question: How do I find a country by its code?
  - id: getCountryById
    intent: Get a country by id
    question: What are the details of a specific country?
  - id: getCommentsCountry
    intent: List comments on a country
    question: What comments have been left on a country record?
  - id: addCommentCountry
    intent: Comment on a country
    question: How do I annotate a country record with a note?
  - id: deleteCommentCountry
    intent: Delete a comment on a country
    question: How do I remove a comment from a country?
  phrasing_ops: 10
  slug: deputy-country-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Custom Fields API from Deputy — 2 operation(s) for custom fields.
  name: Deputy Custom Fields API
  phrasing_intents:
  - id: CustomFieldsV2Controller_get
    intent: List custom fields
    question: What custom fields are set up in Deputy?
  - id: CustomFieldsV2Controller_getCustomFieldsByRecordType
    intent: List custom fields for a record type
    question: What custom fields do employees have on staff records?
  phrasing_ops: 2
  slug: deputy-custom-fields-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the CustomAppData resource
  name: Deputy Custom App Data API
  phrasing_intents:
  - id: listCustomAppData
    intent: List custom app data records
    question: What custom app data records can my integration see?
  - id: infoCustomAppData
    intent: Get custom app data field metadata
    question: Which fields and types exist on custom app data records?
  - id: predictCustomAppData
    intent: Find an existing custom app data record
    question: Can I find an existing custom app data record from a partial payload before creating it?
  - id: searchCustomAppData
    intent: Search custom app data records
    question: How do I search custom app data records with filters and sorting?
  - id: getCustomAppDataById
    intent: Get a custom app data record
    question: What data is stored in a specific custom app data record?
  - id: getCommentsCustomAppData
    intent: List comments on custom app data
    question: What comments have been left on a custom app data record?
  - id: addCommentCustomAppData
    intent: Comment on a custom app data record
    question: How do I leave a comment on a custom app data record?
  - id: deleteCommentCustomAppData
    intent: Delete a comment on custom app data
    question: How do I delete a comment from a custom app data record?
  phrasing_ops: 10
  slug: deputy-customappdata-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the CustomFieldData resource
  name: Deputy Custom Field Data API
  phrasing_intents:
  - id: listCustomFieldData
    intent: List custom field records
    question: How do I see the custom field values for resources in my Deputy account?
  - id: createCustomFieldData
    intent: Create a custom field data record
    question: How do I add a new custom field data record?
  - id: createOrReplaceCustomFieldData
    intent: Replace a custom field data record
    question: How do I overwrite a custom field data record in full?
  - id: bulkCustomFieldData
    intent: Create or update many custom field data records
    question: Can I create or update many custom field data records at once?
  - id: infoCustomFieldData
    intent: Get custom field data field metadata
    question: Which fields and types are available on custom field data?
  - id: predictCustomFieldData
    intent: Find an existing custom field data record
    question: Can I find the existing custom field data record that matches a partial payload?
  - id: searchCustomFieldData
    intent: Search custom field data records
    question: How do I search custom field data records by a field value?
  - id: getCustomFieldDataById
    intent: Get a custom field data record
    question: What values does a specific custom field data record hold?
  phrasing_ops: 16
  slug: deputy-customfielddata-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/department/* endpoints
  name: Deputy Department API
  phrasing_intents:
  - id: my_department__intdeptid__get
    intent: Get my department
    question: What details are stored for the department I supervise?
  - id: my_department__intdeptid_weather_get
    intent: Get the weather for my department
    question: What weather is forecast for the location of the department I supervise?
  - id: my_department__intdeptid_weather_date_get
    intent: Get a department's weather for a specific date
    question: What was the weather at my department's site on a particular date?
  - id: supervise_department__put
    intent: Create a department
    question: How do I create a new department to supervise?
  - id: supervise_department__all_locationid_post
    intent: Create a department for all locations
    question: Can I create a department that covers every location at once?
  - id: supervise_department__check_id_get
    intent: Check a department ID
    question: How do I verify a department ID before creating a department?
  - id: supervise_department__create_put
    intent: Create a department with the create endpoint
    question: Is there a create endpoint for departments that takes a PUT?
  - id: supervise_department__location_id_get
    intent: Get a department by location ID
    question: How do I find the department that covers a given location?
  phrasing_ops: 10
  slug: deputy-department-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Deputy Reports API from Deputy — 4 operation(s) for deputy reports.
  name: Deputy Deputy Reports API
  phrasing_intents:
  - id: ReportV2Controller_exportScheduleTimesheetSales
    intent: Export schedule vs timesheet vs sales variance
    question: How do I compare scheduled hours against actual timesheets and sales?
  - id: ReportV2Controller_create
    intent: Create a schedule vs timesheet vs sales report
    question: Can I create a report that compares schedules, timesheets and sales?
  - id: ReportV2Controller_url
    intent: Get a URL for a report
    question: How do I get a link to a generated report?
  - id: ReportV2Controller_list
    intent: List reports of a type
    question: What reports of a given type are available?
  phrasing_ops: 4
  slug: deputy-deputy-reports-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Embedded Reports API from Deputy — 16 operation(s) for embedded reports.
  name: Deputy Embedded Reports API
  phrasing_intents:
  - id: EmbeddedReportsV2Controller_list
    intent: List embedded Sigma reports
    question: Which embedded Sigma reports can I embed in my app?
  - id: EmbeddedReportsV2Controller_listClassicReports
    intent: List classic embedded reports
    question: Can I still access the classic embedded reports?
  - id: EmbeddedReportsV2Controller_copyWorkbook
    intent: Copy an embedded workbook
    question: How do I duplicate an existing embedded workbook?
  - id: EmbeddedReportsV2Controller_createWorkbook
    intent: Create a new embedded workbook
    question: Can I create a brand-new embedded workbook?
  - id: EmbeddedReportsV2Controller_downgradeSigmaMemberLicenseBulk
    intent: Downgrade all Sigma licenses for a tenant
    question: Can I downgrade every Sigma team member license at once?
  - id: EmbeddedReportsV2Controller_generateEmbedUrlForWorkbook
    intent: Generate an embed URL for a workbook
    question: How do I get an embed URL for an embedded workbook?
  - id: EmbeddedReportsV2Controller_getUsersByPermission
    intent: Find users with a permission
    question: Who has a given permission in embedded reports?
  - id: EmbeddedReportsV2Controller_listHomeFolderWorkbooks
    intent: List workbooks in the embed user's home folder
    question: Which workbooks live in my embed user home folder?
  phrasing_ops: 16
  slug: deputy-embedded-reports-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Agreement API from Deputy — 2 operation(s) for employee agreement.
  name: Deputy Employee Agreement API
  phrasing_intents:
  - id: EmployeeAgreementV2Controller_list
    intent: List employee agreements
    question: Which employee agreements have been signed?
  - id: EmployeeAgreementV2Controller_create
    intent: Create an employee agreement
    question: How do I create an employee agreement?
  - id: EmployeeAgreementV2Controller_get
    intent: Get an employee agreement
    question: How do I view one employee agreement?
  - id: EmployeeAgreementV2Controller_delete
    intent: Delete an employee agreement
    question: How do I delete an employee agreement?
  - id: EmployeeAgreementV2Controller_update
    intent: Update an employee agreement
    question: Can I edit an existing employee agreement?
  phrasing_ops: 5
  slug: deputy-employee-agreement-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Employee resource
  name: Deputy Employee API
  phrasing_intents:
  - id: listEmployee
    intent: List employees
    question: Who are the employees in my company?
  - id: createEmployee
    intent: Add a new employee to the system
    question: How do I add a new staff member with their contact and role details?
  - id: createOrReplaceEmployee
    intent: Create an employee record
    question: How do I add a new employee to Deputy?
  - id: bulkEmployee
    intent: Create or update many employees at once
    question: How do I import a batch of employees?
  - id: infoEmployee
    intent: Get employee field metadata
    question: Which fields can I search on for employees?
  - id: predictEmployee
    intent: Find an existing employee by partial details
    question: How do I find an existing employee before creating one?
  - id: searchEmployee
    intent: Search employees
    question: How do I find employees by name or role?
  - id: getEmployeeById
    intent: Get an employee
    question: How do I look up one employee by id?
  phrasing_ops: 65
  slug: deputy-employee-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Data Fix API from Deputy — 4 operation(s) for employee data fix.
  name: Deputy Employee Data Fix API
  phrasing_intents:
  - id: EmployeeDataFixV2Controller_setEffectiveDate
    intent: Set the effective date of an agreement
    question: How do I set the effective date for an employee agreement?
  - id: EmployeeDataFixV2Controller_syncEmployeeAgreementCompany
    intent: Sync employee agreements to a company
    question: How do I sync employee agreements to a company?
  - id: EmployeeDataFixV2Controller_triggerWorkplaceAgreementSync
    intent: Trigger a workplace agreement sync
    question: How do I kick off a sync of workplace agreements?
  - id: EmployeeDataFixV2Controller_updateWorkplaceAgreement
    intent: Manually update workplace agreements
    question: How do I manually update the workplace agreement endpoint?
  phrasing_ops: 4
  slug: deputy-employee-data-fix-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Entitlements API from Deputy — 1 operation(s) for employee entitlements.
  name: Deputy Employee Entitlements API
  phrasing_intents:
  - id: LeaveEntitlementsV2Controller_GetEmployeeEntitlementsByEmployees
    intent: Get leave entitlements for employees
    question: How much leave do my employees have left?
  phrasing_ops: 1
  slug: deputy-employee-entitlements-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Onboarding API from Deputy — 4 operation(s) for employee onboarding.
  name: Deputy Employee Onboarding API
  phrasing_intents:
  - id: EmployeeOnboardingExportV2Controller_OnboardingExport
    intent: Export employee onboarding data
    question: Can I export all employee onboarding records at once?
  - id: EmployeeOnboardingExportV2Controller_ListEmployeesByDateRange
    intent: List employees with onboarding updated in a date range
    question: Which employees had onboarding updated between two dates?
  - id: EmployeeOnboardingV2Controller_listOnboardingStatus
    intent: List onboarding status for all employees
    question: What is the onboarding status of every employee?
  - id: EOCallbackV2Controller_StoreOnboardingIdForEmployee
    intent: Store an onboarding ID for an employee
    question: How do I record an onboarding ID for an employee?
  phrasing_ops: 4
  slug: deputy-employee-onboarding-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Onboarding Usage API from Deputy — 1 operation(s) for employee onboarding usage.
  name: Deputy Employee Onboarding Usage API
  phrasing_intents:
  - id: EmployeeOnboardingUsageV2Controller_getRemainingPromoUsages
    intent: Count remaining promo onboarding usages
    question: How many free employee onboarding promo credits do I have left?
  phrasing_ops: 1
  slug: deputy-employee-onboarding-usage-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Preferences API from Deputy — 1 operation(s) for employee preferences.
  name: Deputy Employee Preferences API
  phrasing_intents:
  - id: EmployeePreferencesV2Controller_list
    intent: List an employee's preferences
    question: What preferences are set for a particular employee?
  phrasing_ops: 1
  slug: deputy-employee-preferences-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Profile API from Deputy — 3 operation(s) for employee profile.
  name: Deputy Employee Profile API
  phrasing_intents:
  - id: EmployeeProfileV2Controller_get
    intent: Get one employee profile
    question: Can I fetch a single employee's profile by ID?
  - id: EmployeeProfileV2Controller_retrieveEmployeeProfileByIdsAndCustomFiltersRequest
    intent: Look up several employee profiles
    question: Can I fetch profiles for a list of employee IDs at once?
  - id: EmployeeProfileV2Controller_list
    intent: List employee profiles
    question: Which employees are on the roster right now?
  phrasing_ops: 3
  slug: deputy-employee-profile-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Profile History API from Deputy — 1 operation(s) for employee profile history.
  name: Deputy Employee Profile History API
  phrasing_intents:
  - id: EmployeeProfileHistoryV2Controller_get
    intent: Get an employee's profile history
    question: How do I see the profile history of an employee?
  phrasing_ops: 1
  slug: deputy-employee-profile-history-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Sentiment API from Deputy — 7 operation(s) for employee sentiment.
  name: Deputy Employee Sentiment API
  phrasing_intents:
  - id: EmployeeSentimentV2Controller_create
    intent: Record an employee pulse sentiment
    question: How do I record an employee's sentiment pulse?
  - id: EmployeeSentimentV2Controller_getSettings
    intent: Get pulse settings
    question: What pulse settings are configured?
  - id: EmployeeSentimentV2Controller_aggregate
    intent: Get aggregated employee sentiment
    question: What is the overall employee sentiment across all locations?
  - id: EmployeeSentimentV2Controller_aggregateLocation
    intent: Get aggregated sentiment by location
    question: How is sentiment trending at one location?
  - id: EmployeeSentimentV2Controller_getWeeklyAggregatedLocation
    intent: Get weekly aggregated employee sentiment by location
    question: What is the average employee sentiment at a location over a week?
  - id: EmployeeSentimentV2Controller_getWeeklyAggregated
    intent: Get weekly aggregated sentiment
    question: What is the weekly sentiment trend overall?
  - id: EmployeeSentimentV2Controller_check
    intent: Check sentiment eligibility
    question: Can an employee take a sentiment pulse?
  phrasing_ops: 7
  slug: deputy-employee-sentiment-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employee Standard Day API from Deputy — 1 operation(s) for employee standard day.
  name: Deputy Employee Standard Day API
  phrasing_intents:
  - id: EmployeeStandardDayHoursV2Controller_getEmployeeStandardDayHours
    intent: Get an employee's standard day hours
    question: What hours does a team member have set as their standard day?
  phrasing_ops: 1
  slug: deputy-employee-standard-day-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeAgreement resource
  name: Deputy Employee Agreement API
  phrasing_intents:
  - id: listEmployeeAgreement
    intent: List employee agreements
    question: Which employee agreements do I have access to?
  - id: createEmployeeAgreement
    intent: Create an employee agreement
    question: How do I create a new employee agreement record?
  - id: createOrReplaceEmployeeAgreement
    intent: Replace an employee agreement
    question: How do I overwrite an employee agreement record with a PUT request?
  - id: bulkEmployeeAgreement
    intent: Create or update many employee agreements
    question: Can I create or update several employee agreements in one request?
  - id: infoEmployeeAgreement
    intent: Get employee agreement field metadata
    question: Which fields can I query on employee agreements?
  - id: predictEmployeeAgreement
    intent: Find an existing employee agreement
    question: How do I find an existing employee agreement before creating one?
  - id: searchEmployeeAgreement
    intent: Search employee agreements
    question: How do I find employee agreements by employee or pay point?
  - id: getEmployeeAgreementById
    intent: Get an employee agreement
    question: How do I fetch one employee agreement by id?
  phrasing_ops: 16
  slug: deputy-employeeagreement-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeAgreementAreaRate resource
  name: Deputy Employee Agreement Area Rate API
  phrasing_intents:
  - id: listEmployeeAgreementAreaRate
    intent: List area rates on employee agreements
    question: Which area rates are set on an employee's agreement?
  - id: infoEmployeeAgreementAreaRate
    intent: Get field metadata for agreement area rates
    question: What fields and types does an agreement area rate record have?
  - id: predictEmployeeAgreementAreaRate
    intent: Find an existing agreement area rate
    question: Can I find an existing area rate record for an employee agreement?
  - id: searchEmployeeAgreementAreaRate
    intent: Search employee agreement area rates
    question: Can I search employee agreement area rates by contract?
  - id: getEmployeeAgreementAreaRateById
    intent: Get an agreement area rate
    question: What base rate is set on a specific agreement area rate?
  - id: getCommentsEmployeeAgreementAreaRate
    intent: List comments on an agreement area rate
    question: What comments have been left on an agreement area rate?
  - id: addCommentEmployeeAgreementAreaRate
    intent: Add a comment to an agreement area rate
    question: Can I add a note to an agreement area rate?
  - id: deleteCommentEmployeeAgreementAreaRate
    intent: Delete a comment from an agreement area rate
    question: Can I delete a comment on an agreement area rate?
  phrasing_ops: 10
  slug: deputy-employeeagreementarearate-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeAgreementHistory resource
  name: Deputy Employee Agreement History API
  phrasing_intents:
  - id: listEmployeeAgreementHistory
    intent: List employee agreement history records
    question: Which employee agreement history records have been recorded?
  - id: infoEmployeeAgreementHistory
    intent: Get employee agreement history field metadata
    question: Which fields can I query on employee agreement history?
  - id: predictEmployeeAgreementHistory
    intent: Find an existing employee agreement history record
    question: How do I find the existing agreement history record for a pay point and employee type?
  - id: searchEmployeeAgreementHistory
    intent: Search employee agreement history
    question: Can I search employee agreement history by pay point and employee type?
  - id: getEmployeeAgreementHistoryById
    intent: Get an employee agreement history record
    question: What does a single employee agreement history record contain?
  - id: getCommentsEmployeeAgreementHistory
    intent: List comments on employee agreement history
    question: Was there a comment on a specific employee agreement history record?
  - id: addCommentEmployeeAgreementHistory
    intent: Comment on an employee agreement history record
    question: How do I add a comment to an employee agreement history record?
  - id: deleteCommentEmployeeAgreementHistory
    intent: Delete a comment on an employee agreement history record
    question: How do I remove a comment from an employee agreement history record?
  phrasing_ops: 10
  slug: deputy-employeeagreementhistory-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeAppraisal resource
  name: Deputy Employee Appraisal API
  phrasing_intents:
  - id: listEmployeeAppraisal
    intent: List employee appraisal records
    question: How do I see all employee appraisals I can access?
  - id: createEmployeeAppraisal
    intent: Record an employee appraisal
    question: How do I record a new performance appraisal for an employee in Deputy?
  - id: createOrReplaceEmployeeAppraisal
    intent: Create or replace an employee appraisal
    question: Can I upsert an employee appraisal for a day by putting it to the collection endpoint?
  - id: bulkEmployeeAppraisal
    intent: Bulk create or update employee appraisals
    question: How do I create many employee appraisals in one request?
  - id: infoEmployeeAppraisal
    intent: Get field metadata for employee appraisals
    question: Which fields and types does an employee appraisal record have?
  - id: predictEmployeeAppraisal
    intent: Predict an existing employee appraisal
    question: Can I find the closest existing employee appraisal for a partial payload?
  - id: searchEmployeeAppraisal
    intent: Search employee appraisals
    question: How do I search employee appraisals by employee?
  - id: getEmployeeAppraisalById
    intent: Get an employee appraisal
    question: How do I fetch one employee appraisal by its id?
  phrasing_ops: 16
  slug: deputy-employeeappraisal-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeAvailability resource
  name: Deputy Employee Availability API
  phrasing_intents:
  - id: listEmployeeAvailability
    intent: List employee availability records
    question: Which days are my staff available to work?
  - id: createEmployeeAvailability
    intent: Create an availability record
    question: Can I add a single staff availability record for one day?
  - id: createOrReplaceEmployeeAvailability
    intent: Create or replace an availability record
    question: How do I create a new employee availability record?
  - id: bulkEmployeeAvailability
    intent: Create or update many availability records
    question: Can I create or update several staff availability records in one request?
  - id: infoEmployeeAvailability
    intent: Get availability field metadata
    question: Which fields can I search on for employee availability?
  - id: predictEmployeeAvailability
    intent: Find an existing availability record
    question: Can I find the closest existing availability record for a partial payload?
  - id: searchEmployeeAvailability
    intent: Search employee availability records
    question: Which staff are available on a given date?
  - id: getEmployeeAvailabilityById
    intent: Get an availability record
    question: What are the details of one staff availability record?
  phrasing_ops: 16
  slug: deputy-employeeavailability-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeContractedHours resource
  name: Deputy Employee Contracted Hours API
  phrasing_intents:
  - id: listEmployeeContractedHours
    intent: List contracted hours records
    question: Which employees have contracted hours set up?
  - id: createEmployeeContractedHours
    intent: Create contracted hours (legacy POST)
    question: Is there an older POST endpoint for creating contracted hours?
  - id: createOrReplaceEmployeeContractedHours
    intent: Create or replace contracted hours
    question: How do I set an employee's contracted hours for a date range?
  - id: bulkEmployeeContractedHours
    intent: Bulk create or update contracted hours
    question: Can I set contracted hours for many employees at once?
  - id: infoEmployeeContractedHours
    intent: Get the EmployeeContractedHours field schema
    question: Which fields and types does the EmployeeContractedHours resource expose?
  - id: predictEmployeeContractedHours
    intent: Predict an existing contracted hours record
    question: Can I find an existing contracted hours record before creating one?
  - id: searchEmployeeContractedHours
    intent: Search contracted hours
    question: How do I find an employee's contracted hours by date?
  - id: getEmployeeContractedHoursById
    intent: Get a contracted hours record
    question: What are the start and end dates of one contracted hours record?
  phrasing_ops: 16
  slug: deputy-employeecontractedhours-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeContractedHoursShift resource
  name: Deputy Employee Contracted Hours Shift API
  phrasing_intents:
  - id: listEmployeeContractedHoursShift
    intent: List contracted hours shifts
    question: Which contracted hours shifts are set up for a team member?
  - id: createEmployeeContractedHoursShift
    intent: Create a contracted hours shift
    question: How do I add a new contracted hours shift for an employee?
  - id: createOrReplaceEmployeeContractedHoursShift
    intent: Replace a contracted hours shift
    question: How do I overwrite an existing contracted hours shift for an employee?
  - id: bulkEmployeeContractedHoursShift
    intent: Bulk create or update contracted hours shifts
    question: Can I create many contracted hours shifts in one request?
  - id: infoEmployeeContractedHoursShift
    intent: Get contracted hours shift field metadata
    question: Which fields can I query on a contracted hours shift?
  - id: predictEmployeeContractedHoursShift
    intent: Find an existing contracted hours shift
    question: Is there already a contracted hours shift that matches this partial record?
  - id: searchEmployeeContractedHoursShift
    intent: Search contracted hours shifts
    question: How do I find contracted hours shifts that match a search?
  - id: getEmployeeContractedHoursShiftById
    intent: Get a contracted hours shift
    question: What are the details of one contracted hours shift?
  phrasing_ops: 16
  slug: deputy-employeecontractedhoursshift-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeHistory resource
  name: Deputy Employee History API
  phrasing_intents:
  - id: listEmployeeHistory
    intent: List employee history records
    question: Which employee history records can I see?
  - id: infoEmployeeHistory
    intent: Describe the employee history resource
    question: Which fields and associations does employee history have?
  - id: predictEmployeeHistory
    intent: Find an existing employee history record
    question: Can I find an existing employee history record from a name and role?
  - id: searchEmployeeHistory
    intent: Search employee history records
    question: Can I search employee history by name or role?
  - id: getEmployeeHistoryById
    intent: Get an employee history record
    question: Can I fetch one employee history record by id?
  - id: getCommentsEmployeeHistory
    intent: List comments on an employee history record
    question: What comments have been left on an employee history record?
  - id: addCommentEmployeeHistory
    intent: Comment on an employee history record
    question: Can I add a comment to an employee history record?
  - id: deleteCommentEmployeeHistory
    intent: Delete a comment on an employee history record
    question: Can I remove a comment from an employee history record?
  phrasing_ops: 10
  slug: deputy-employeehistory-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeePaycycle resource
  name: Deputy Employee Paycycle API
  phrasing_intents:
  - id: listEmployeePaycycle
    intent: List employee pay cycles
    question: Which pay cycles have been processed for my employees?
  - id: infoEmployeePaycycle
    intent: Get field metadata for employee pay cycles
    question: What fields and types does an employee pay cycle record have?
  - id: predictEmployeePaycycle
    intent: Find an existing employee pay cycle
    question: Can I find an employee pay cycle that matches a partial record?
  - id: searchEmployeePaycycle
    intent: Search employee pay cycles
    question: Can I search employee pay cycles by pay cycle rules?
  - id: getEmployeePaycycleById
    intent: Get an employee pay cycle
    question: What are the details of one employee pay cycle?
  - id: getCommentsEmployeePaycycle
    intent: List comments on an employee pay cycle
    question: What comments have been left on an employee pay cycle?
  - id: addCommentEmployeePaycycle
    intent: Comment on an employee pay cycle
    question: Can I add a comment to an employee pay cycle?
  - id: deleteCommentEmployeePaycycle
    intent: Delete a comment on an employee pay cycle
    question: Can I remove a comment from an employee pay cycle?
  phrasing_ops: 10
  slug: deputy-employeepaycycle-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeePaycycleReturn resource
  name: Deputy Employee Paycycle Return API
  phrasing_intents:
  - id: listEmployeePaycycleReturn
    intent: List pay cycle return records
    question: Which pay cycle return records have been recorded for a pay cycle?
  - id: createEmployeePaycycleReturn
    intent: Create a pay cycle return record
    question: How do I add a new pay cycle return record?
  - id: createOrReplaceEmployeePaycycleReturn
    intent: Replace a pay cycle return record
    question: How do I overwrite a pay cycle return record with a new value?
  - id: bulkEmployeePaycycleReturn
    intent: Create or update many pay cycle return records
    question: Can I create or update many pay cycle return records at once?
  - id: infoEmployeePaycycleReturn
    intent: Get pay cycle return field metadata
    question: Which fields and associations does a pay cycle return record have?
  - id: predictEmployeePaycycleReturn
    intent: Find an existing pay cycle return
    question: Can I find the existing pay cycle return record that matches a partial payload?
  - id: searchEmployeePaycycleReturn
    intent: Search pay cycle return records
    question: How do I find pay cycle return records matching a pay rule?
  - id: getEmployeePaycycleReturnById
    intent: Get a pay cycle return record
    question: What value and pay rule does a pay cycle return record have?
  phrasing_ops: 16
  slug: deputy-employeepaycyclereturn-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeRole resource
  name: Deputy Employee Role API
  phrasing_intents:
  - id: listEmployeeRole
    intent: List employee roles
    question: Which employee roles exist in Deputy?
  - id: infoEmployeeRole
    intent: Get employee role field metadata
    question: What fields and permissions does an employee role have?
  - id: predictEmployeeRole
    intent: Find an existing employee role
    question: How do I find an existing employee role before creating one?
  - id: searchEmployeeRole
    intent: Search employee roles
    question: Can I search employee roles by role name or ranking?
  - id: getEmployeeRoleById
    intent: Get an employee role
    question: What are the details of one employee role?
  - id: getCommentsEmployeeRole
    intent: List comments on an employee role
    question: What comments have been left on an employee role?
  - id: addCommentEmployeeRole
    intent: Comment on an employee role
    question: How do I leave a comment on an employee role?
  - id: deleteCommentEmployeeRole
    intent: Delete a comment on an employee role
    question: Can I remove a comment from an employee role?
  phrasing_ops: 10
  slug: deputy-employeerole-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employees API from Deputy — 14 operation(s) for employees.
  name: Deputy Employees API
  phrasing_intents:
  - id: Getdetailsforallemployees
    intent: List all employees
    question: How do I get a list of every employee in Deputy?
  - id: Addanemployee
    intent: Add an employee
    question: How do I add a new employee to a company?
  - id: Getdetailsforaemployeebyid
    intent: Get an employee's details
    question: What are the details of a specific employee?
  - id: Re-activateaterminatedemployee
    intent: Reactivate a terminated employee
    question: How do I bring back an employee who was terminated?
  - id: Addalocationagainstanemployee
    intent: Add a location to an employee
    question: How do I assign a location to an employee?
  - id: DeleteanemployeesaccountinDeputy
    intent: Delete an employee's account
    question: How do I permanently delete an employee's account?
  - id: InviteemployeetoDeputy
    intent: Invite an employee to join
    question: How do I invite an employee to join Deputy?
  - id: Setawardforemployee
    intent: Set an award for an employee
    question: How do I award an employee a prize from the awards library?
  phrasing_ops: 18
  slug: deputy-employees-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeSalaryOpunitCosting resource
  name: Deputy Employee Salary Opunit Costing API
  phrasing_intents:
  - id: listEmployeeSalaryOpunitCosting
    intent: List employee salary costings
    question: Which employees have their salary opunit costings set up?
  - id: createEmployeeSalaryOpunitCosting
    intent: Create opunit costing with a new ID
    question: Can I create opunit costing with a new ID rather than overwriting?
  - id: createOrReplaceEmployeeSalaryOpunitCosting
    intent: Create or replace opunit costing
    question: How do I set a cost for an employee opunit for a date?
  - id: bulkEmployeeSalaryOpunitCosting
    intent: Bulk create or update opunit costing
    question: Can I load many opunit costing records at once?
  - id: infoEmployeeSalaryOpunitCosting
    intent: Get opunit costing field metadata
    question: Which fields are queryable on opunit costing?
  - id: predictEmployeeSalaryOpunitCosting
    intent: Find an existing opunit costing record
    question: Can I find an existing opunit costing record before creating one?
  - id: searchEmployeeSalaryOpunitCosting
    intent: Search opunit costing records
    question: How do I search opunit costing records?
  - id: getEmployeeSalaryOpunitCostingById
    intent: Get an opunit costing record
    question: What cost is set for a specific opunit costing record?
  phrasing_ops: 16
  slug: deputy-employeesalaryopunitcosting-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmployeeWorkplace resource
  name: Deputy Employee Workplace API
  phrasing_intents:
  - id: listEmployeeWorkplace
    intent: List employee workplace records
    question: Which workplaces are assigned to my employees?
  - id: createEmployeeWorkplace
    intent: Create an employee workplace record
    question: Can I create a new employee workplace assignment?
  - id: createOrReplaceEmployeeWorkplace
    intent: Create or replace an employee workplace record
    question: How do I create a workplace assignment for an employee?
  - id: bulkEmployeeWorkplace
    intent: Bulk create or update employee workplaces
    question: Can I create many employee workplace records in one request?
  - id: infoEmployeeWorkplace
    intent: Get field metadata for employee workplaces
    question: Which fields can I query on employee workplace records?
  - id: predictEmployeeWorkplace
    intent: Find an existing employee workplace
    question: Can I find an existing workplace assignment before creating one?
  - id: searchEmployeeWorkplace
    intent: Search employee workplace records
    question: How do I find employee workplaces by company or sort order?
  - id: getEmployeeWorkplaceById
    intent: Get an employee workplace record
    question: What company and sort order does a specific employee workplace have?
  phrasing_ops: 16
  slug: deputy-employeeworkplace-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employment Condition API from Deputy — 2 operation(s) for employment condition.
  name: Deputy Employment Condition API
  phrasing_intents:
  - id: EmploymentConditionV2Controller_list
    intent: List employment conditions
    question: What employment conditions are configured for our business?
  - id: EmploymentConditionV2Controller_get
    intent: Get an employment condition
    question: How do I look up one employment condition by its ID?
  phrasing_ops: 2
  slug: deputy-employment-condition-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employment contract level API from Deputy — 4 operation(s) for employment contract level.
  name: Deputy Employment contract level API
  phrasing_intents:
  - id: EmploymentContractLevelV2Controller_create
    intent: Create an employment contract level
    question: How do I create a new contract level for employment contracts?
  - id: EmploymentContractLevelV2Controller_get
    intent: Get a contract level
    question: What base rate and export code does a contract level have?
  - id: EmploymentContractLevelV2Controller_update
    intent: Update a contract level
    question: How do I change the base rate of an existing contract level?
  - id: EmploymentContractLevelV2Controller_getEmployeesByLevelId
    intent: List employees on a contract level
    question: Which employees are on a given contract level?
  - id: EmploymentContractLevelV2Controller_batchSave
    intent: Save several contract levels at once
    question: Can I create or update many contract levels in one request?
  phrasing_ops: 5
  slug: deputy-employment-contract-level-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Employment Contracts API from Deputy — 2 operation(s) for employment contracts.
  name: Deputy Employment Contracts API
  phrasing_intents:
  - id: EmploymentContractsV2Controller_list
    intent: List employment contracts
    question: What employment contracts are set up in my Deputy account?
  - id: EmploymentContractsV2Controller_create
    intent: Create an employment contract
    question: How do I add a new contract for an employee?
  - id: EmploymentContractsV2Controller_get
    intent: Get an employment contract
    question: How do I view one employee contract by its ID?
  - id: EmploymentContractsV2Controller_delete
    intent: Delete an employment contract
    question: How do I remove an obsolete contract?
  - id: EmploymentContractsV2Controller_update
    intent: Update an employment contract
    question: Can I change an existing contract's end date?
  phrasing_ops: 5
  slug: deputy-employment-contracts-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmploymentCondition resource
  name: Deputy Employment Condition API
  phrasing_intents:
  - id: listEmploymentCondition
    intent: List employment conditions
    question: What employment conditions are set up for staff?
  - id: infoEmploymentCondition
    intent: Get employment condition field metadata
    question: Which fields can I search on when looking up an employment condition?
  - id: predictEmploymentCondition
    intent: Find an existing employment condition
    question: Can I find an existing employment condition by name and usual hours before creating one?
  - id: searchEmploymentCondition
    intent: Search employment conditions
    question: Can I search employment conditions by name or award level?
  - id: getEmploymentConditionById
    intent: Get an employment condition
    question: What are the details of one employment condition?
  - id: getCommentsEmploymentCondition
    intent: List comments on an employment condition
    question: What comments have been left on an employment condition?
  - id: addCommentEmploymentCondition
    intent: Comment on an employment condition
    question: Can I add a comment to an employment condition?
  - id: deleteCommentEmploymentCondition
    intent: Delete a comment on an employment condition
    question: Can I remove a comment from an employment condition?
  phrasing_ops: 10
  slug: deputy-employmentcondition-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmploymentContract resource
  name: Deputy Employment Contract API
  phrasing_intents:
  - id: listEmploymentContract
    intent: List employment contracts
    question: Which employment contracts do I have access to?
  - id: createEmploymentContract
    intent: Create an employment contract (POST)
    question: Can I POST a new employment contract record?
  - id: createOrReplaceEmploymentContract
    intent: Create an employment contract (PUT)
    question: How do I create an employment contract with a PUT request?
  - id: bulkEmploymentContract
    intent: Bulk create or update employment contracts
    question: How do I create many employment contracts in one request?
  - id: infoEmploymentContract
    intent: Get employment contract field metadata
    question: Which fields and types exist on an employment contract?
  - id: predictEmploymentContract
    intent: Predict an existing employment contract
    question: Can I find an existing employment contract before creating one?
  - id: searchEmploymentContract
    intent: Search employment contracts
    question: How do I find employment contracts matching a search?
  - id: getEmploymentContractById
    intent: Get an employment contract
    question: What are the details of one employment contract?
  phrasing_ops: 16
  slug: deputy-employmentcontract-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmploymentContractConfig resource
  name: Deputy Employment Contract Config API
  phrasing_intents:
  - id: listEmploymentContractConfig
    intent: List employment contract templates
    question: Which employment contract templates are available to me?
  - id: infoEmploymentContractConfig
    intent: Get field metadata for contract templates
    question: What fields and data types does an employment contract template record have?
  - id: predictEmploymentContractConfig
    intent: Find an existing contract template
    question: Can I find an existing employment contract template matching a contract id and category?
  - id: searchEmploymentContractConfig
    intent: Search employment contract templates
    question: Can I search employment contract templates by contract id?
  - id: getEmploymentContractConfigById
    intent: Get an employment contract template
    question: How do I look up one employment contract template by id?
  - id: getCommentsEmploymentContractConfig
    intent: List comments on a contract template
    question: What comments have been left on an employment contract template?
  - id: addCommentEmploymentContractConfig
    intent: Comment on an employment contract template
    question: Can I add a comment to an employment contract template?
  - id: deleteCommentEmploymentContractConfig
    intent: Delete a comment on a contract template
    question: Can I remove a comment from an employment contract template?
  phrasing_ops: 10
  slug: deputy-employmentcontractconfig-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the EmploymentContractLeaveRules resource
  name: Deputy Employment Contract Leave Rules API
  phrasing_intents:
  - id: listEmploymentContractLeaveRules
    intent: List leave rules for employment contracts
    question: Which leave rules apply to a given employment contract?
  - id: createEmploymentContractLeaveRules
    intent: Create an employment contract leave rule
    question: How do I add a leave rule to an employment contract?
  - id: createOrReplaceEmploymentContractLeaveRules
    intent: Create or replace an employment contract leave rule
    question: How do I set the leave rules for a contract in one call?
  - id: bulkEmploymentContractLeaveRules
    intent: Bulk create or update leave rules
    question: How do I set leave rules for many contracts in one request?
  - id: infoEmploymentContractLeaveRules
    intent: Get field metadata for leave rules
    question: Which fields and associations does an employment contract leave rule have?
  - id: predictEmploymentContractLeaveRules
    intent: Find an existing leave rule by partial match
    question: Can I find the existing leave rule record that matches a contract and leave rule?
  - id: searchEmploymentContractLeaveRules
    intent: Search employment contract leave rules
    question: How do I find leave rules for a contract?
  - id: getEmploymentContractLeaveRulesById
    intent: Get an employment contract leave rule
    question: What base and loading pay rules does a leave rule have?
  phrasing_ops: 16
  slug: deputy-employmentcontractleaverules-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /supervise/empshiftinfo/* endpoints
  name: Deputy Empshiftinfo API
  phrasing_intents:
  - id: supervise_empshiftinfo__intempid_blnallcompany__get
    intent: Get an employee's shift info across companies
    question: Can I pull one employee's shift info across all companies?
  phrasing_ops: 1
  slug: deputy-empshiftinfo-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Entitlement Remediation API from Deputy — 3 operation(s) for entitlement remediation.
  name: Deputy Entitlement Remediation API
  phrasing_intents:
  - id: LeaveEntitlementsRemediationV2Controller_getEntitlementRemediationFileDownloadLink
    intent: Download an entitlement remediation file
    question: How do I download a file from the leave entitlement remediation process?
  - id: LeaveEntitlementsRemediationV2Controller_setEntitlementRemediationActionType
    intent: Set the entitlement remediation action type
    question: How do I choose the action type for leave entitlement remediation?
  - id: LeaveEntitlementsRemediationV2Controller_getEntitlementRemediationStatus
    intent: Check the entitlement remediation status
    question: Is the leave entitlement remediation still running?
  phrasing_ops: 3
  slug: deputy-entitlement-remediation-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Event resource
  name: Deputy Event API
  phrasing_intents:
  - id: listEvent
    intent: List event records
    question: Which event records can I see in Deputy?
  - id: createEvent
    intent: Create an event record
    question: How do I create an event record with a schedule?
  - id: createOrReplaceEvent
    intent: Create an event record
    question: How do I create an event record with a known id?
  - id: bulkEvent
    intent: Create or update many events
    question: Can I create or update several events in one request?
  - id: infoEvent
    intent: Get event field metadata
    question: Which fields and types does an event record have?
  - id: predictEvent
    intent: Find an existing event for upserting
    question: How do I find an existing event before creating it?
  - id: searchEvent
    intent: Search event records
    question: How do I find events by schedule?
  - id: getEventById
    intent: Get an event record
    question: What schedule and colour does an event have?
  phrasing_ops: 16
  slug: deputy-event-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/feed/* endpoints
  name: Deputy Feed API
  phrasing_intents:
  - id: my_feed__range_start_to_end_get
    intent: Get my feed for a date range
    question: How do I pull my feed entries for a range of dates?
  - id: my_feed__single_date__get
    intent: Get my feed for one day
    question: What did I have on my feed for a single day?
  - id: my_feed__summary_start_to_end_get
    intent: Summarize my feed for a date range
    question: Can I get a summary of my feed entries for a date range?
  phrasing_ops: 3
  slug: deputy-feed-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The File API from Deputy — 1 operation(s) for file.
  name: Deputy File API
  phrasing_intents:
  - id: FileV2Controller_createFile
    intent: Upload a file
    question: How do I upload a document to Deputy for staff to view?
  phrasing_ops: 1
  slug: deputy-file-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Geo resource
  name: Deputy Geo API
  phrasing_intents:
  - id: listGeo
    intent: List geo records
    question: Which geo records are available to me?
  - id: infoGeo
    intent: Get field metadata for geo records
    question: What fields and types does a geo record have?
  - id: predictGeo
    intent: Find an existing geo record by coordinates
    question: Can I find an existing location record from its latitude and longitude?
  - id: searchGeo
    intent: Search geo records
    question: Can I search geo records by location name or address?
  - id: getGeoById
    intent: Get a geo record
    question: What details are stored on a single geo record?
  - id: getCommentsGeo
    intent: List comments on a geo record
    question: What comments have been left on a location record?
  - id: addCommentGeo
    intent: Comment on a geo record
    question: Can I add a comment to a location record?
  - id: deleteCommentGeo
    intent: Delete a comment on a geo record
    question: Can I remove a comment from a location record?
  phrasing_ops: 10
  slug: deputy-geo-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get a Flag Record API from Deputy — 1 operation(s) for get a flag record.
  name: Deputy Get a Flag Record API
  phrasing_intents:
  - id: FlagRecordV2Controller_get
    intent: Get a flag record
    question: How do I look up a flag record by its key?
  phrasing_ops: 1
  slug: deputy-get-a-flag-record-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get all visible employee roles API from Deputy — 1 operation(s) for get all visible employee roles.
  name: Deputy Get all visible employee roles API
  phrasing_intents:
  - id: BusinessSettingV2Controller_getAllVisibleEmployeeRoles
    intent: List employee roles visible to the user
    question: Which employee roles can the current user see?
  phrasing_ops: 1
  slug: deputy-get-all-visible-employee-roles-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get all visible employee roles include advisor API from Deputy — 1 operation(s) for get all visible employee roles include advisor.
  name: Deputy Get all visible employee roles include advisor API
  phrasing_intents:
  - id: BusinessSettingV2Controller_getAllVisibleEmployeeRolesIncludeAdvisor
    intent: List employee roles including advisors
    question: What roles can staff members have, including advisors?
  phrasing_ops: 1
  slug: deputy-get-all-visible-employee-roles-include-advisor-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get Business Setting API from Deputy — 1 operation(s) for get business setting.
  name: Deputy Get Business Setting API
  phrasing_intents:
  - id: BusinessSettingV2Controller_getSetting
    intent: Get a business setting
    question: How do I read a single business setting value?
  phrasing_ops: 1
  slug: deputy-get-business-setting-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get Business Setting Template API from Deputy — 1 operation(s) for get business setting template.
  name: Deputy Get Business Setting Template API
  phrasing_intents:
  - id: BusinessSettingV2Controller_getTemplate
    intent: Get a business setting template
    question: What does a setting template for a group look like?
  phrasing_ops: 1
  slug: deputy-get-business-setting-template-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get Employee Role Ids For Privilege Names API from Deputy — 1 operation(s) for get employee role ids for privilege names.
  name: Deputy Get Employee Role Ids For Privilege Names API
  phrasing_intents:
  - id: BusinessSettingV2Controller_getEmployeeRoleIdsForPrivilegeNames
    intent: Get role IDs for privilege names
    question: Which employee role IDs are tied to a given set of privilege names?
  phrasing_ops: 1
  slug: deputy-get-employee-role-ids-for-privilege-names-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get Employee Role Ids with 2FA Enforced API from Deputy — 1 operation(s) for get employee role ids with 2fa enforced.
  name: Deputy Get Employee Role Ids with 2FA Enforced API
  phrasing_intents:
  - id: BusinessSettingV2Controller_getEmployeeRoleIDsWithTwoFAEnforced
    intent: List roles where two-factor auth is enforced
    question: Which employee roles require two-factor authentication?
  phrasing_ops: 1
  slug: deputy-get-employee-role-ids-with-2fa-enforced-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Get Employees Entitled To Leave rule API from Deputy — 1 operation(s) for get employees entitled to leave rule.
  name: Deputy Get Employees Entitled To Leave rule API
  phrasing_intents:
  - id: LeaveEntitlementsV2Controller_GetEntitledEmployeesByLeaveRule
    intent: List employees entitled to a leave rule
    question: Which employees are entitled to a given leave rule?
  phrasing_ops: 1
  slug: deputy-get-employees-entitled-to-leave-rule-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /supervise/get-roster-timesheet/* endpoints
  name: Deputy Get Roster Timesheet API
  phrasing_intents:
  - id: supervise_get_roster_timesheet__post
    intent: Create or update a roster timesheet
    question: How do I create a roster timesheet for a team?
  phrasing_ops: 1
  slug: deputy-get-roster-timesheet-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/getrecommendation/* endpoints
  name: Deputy Getrecommendation API
  phrasing_intents:
  - id: my_getrecommendation__introsterid_get
    intent: Get skill recommendations by roster
    question: Can I get skill recommendations for one roster?
  - id: supervise_getrecommendation__introsterid_get
    intent: Get a roster recommendation for a roster
    question: What does the roster recommendation look like for a roster I supervise?
  - id: supervise_getrecommendation__introsterid_post
    intent: Send a roster recommendation for a roster
    question: How do I send a roster recommendation for a roster I supervise?
  - id: supervise_getrecommendation__introsterid_notify_post
    intent: Notify a roster of its recommendation
    question: How do I notify a roster that its recommendation is ready?
  - id: supervise_getrecommendation__introsterid_notifyallrecommended_post
    intent: Notify all rostered staff of their recommendation
    question: How do I notify every rostered staff member of their recommendation?
  - id: supervise_getrecommendation__introsterid_reset_post
    intent: Reset a roster recommendation
    question: How do I reset a roster recommendation so it can be recomputed?
  - id: supervise_getrecommendation__introsterid_status_get
    intent: Check a roster recommendation status
    question: Is the recommendation for a roster still pending or has it been sent?
  phrasing_ops: 7
  slug: deputy-getrecommendation-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Hr API from Deputy — 4 operation(s) for hr.
  name: Deputy Hr API
  phrasing_intents:
  - id: HrOnboardingActionV2Controller_perform
    intent: Perform an HR onboarding action
    question: How do I complete an onboarding task for an employee?
  - id: HrExportV2Controller_exportHrData
    intent: Export an employee's HR onboarding data
    question: Can I download the HR onboarding data for an employee?
  - id: HrExportV2Controller_exportHrPayDetailsData
    intent: Export an employee's pay details
    question: Can I export an employee's pay details for payroll?
  - id: HrExportV2Controller_exportHrBulkData
    intent: Export HR onboarding data in bulk
    question: Can I export HR onboarding data for many employees at once?
  phrasing_ops: 4
  slug: deputy-hr-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Internal - Do not use API from Deputy — 2 operation(s) for internal - do not use.
  name: Deputy Internal - Do not use API
  phrasing_intents:
  - id: ScheduleShiftV2Controller_toggleMicroScheduling
    intent: Turn micro scheduling on or off
    question: How do I switch micro scheduling on for my business?
  - id: FlagRecordV2Controller_toggleByTag
    intent: Toggle a flag record
    question: How do I flip a flag record on or off?
  phrasing_ops: 2
  slug: deputy-internal-do-not-use-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Journal resource
  name: Deputy Journal API
  phrasing_intents:
  - id: listJournal
    intent: List journal entries
    question: What journal entries have been logged in Deputy?
  - id: createJournal
    intent: Create a journal entry (POST)
    question: Can I post a new journal entry for an employee?
  - id: createOrReplaceJournal
    intent: Create a journal entry (PUT)
    question: How do I create a journal entry with a PUT request?
  - id: bulkJournal
    intent: Bulk create or update journal entries
    question: Can I create many journal entries in one request?
  - id: infoJournal
    intent: Get journal field metadata
    question: Which fields can I query on journal entries?
  - id: predictJournal
    intent: Predict-match a journal entry
    question: Can I find an existing journal entry before creating one?
  - id: searchJournal
    intent: Search journal entries
    question: Can I search journal entries by comment?
  - id: getJournalById
    intent: Get a journal entry
    question: How do I read one journal entry by id?
  phrasing_ops: 18
  slug: deputy-journal-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Kiosk resource
  name: Deputy Kiosk API
  phrasing_intents:
  - id: listKiosk
    intent: List kiosk records
    question: Which kiosks are set up in my company?
  - id: infoKiosk
    intent: Get kiosk field metadata
    question: What fields and types does a kiosk record have?
  - id: predictKiosk
    intent: Find an existing kiosk by partial details
    question: How do I find the existing kiosk record that matches a partial payload?
  - id: searchKiosk
    intent: Search kiosk records
    question: How do I find kiosks by a field value?
  - id: getKioskById
    intent: Get a kiosk record
    question: What are the details of one kiosk?
  - id: getCommentsKiosk
    intent: List comments on a kiosk
    question: What comments have been left on a kiosk?
  - id: addCommentKiosk
    intent: Add a comment to a kiosk
    question: How do I add a comment to a kiosk?
  - id: deleteCommentKiosk
    intent: Delete a comment on a kiosk
    question: How do I remove a comment from a kiosk?
  phrasing_ops: 10
  slug: deputy-kiosk-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Labor Model Rule API from Deputy — 6 operation(s) for labor model rule.
  name: Deputy Labor Model Rule API
  phrasing_intents:
  - id: LaborModelV2Controller_getLaborModelPendingJobs
    intent: List pending labor model runs
    question: Which labor model runs are still pending for a location?
  - id: LaborModelV2Controller_getLaborModelRule
    intent: List labor model rules
    question: What labor model rules are set up for a location?
  - id: LaborModelV2Controller_createLaborModelRule
    intent: Create a labor model rule
    question: How do I add a new labor model rule to a location?
  - id: LaborModelV2Controller_deleteLaborModelRule
    intent: Delete a labor model rule
    question: How do I delete one labor model rule?
  - id: LaborModelV2Controller_editLaborModelRule
    intent: Edit a labor model rule
    question: How do I change an existing labor model rule?
  - id: LaborModelV2Controller_deleteLaborModelRules
    intent: Bulk delete labor model rules
    question: Can I delete several labor model rules at once?
  - id: LaborModelV2Controller_copyLaborModelRules
    intent: Copy labor model rules to other locations
    question: How do I copy labor model rules from one location to several others?
  - id: LaborModelV2Controller_runLaborModel
    intent: Run the labor model for a period
    question: How do I run the labor model for a date range?
  phrasing_ops: 8
  slug: deputy-labor-model-rule-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Absence API from Deputy — 1 operation(s) for leave absence.
  name: Deputy Leave Absence API
  phrasing_intents:
  - id: LeaveAbsenceV2Controller_validateLeaveAbsence
    intent: Validate leave absences for an employee
    question: Can I check whether a set of leave absences for an employee would be valid before submitting them?
  phrasing_ops: 1
  slug: deputy-leave-absence-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Accrual API from Deputy — 2 operation(s) for leave accrual.
  name: Deputy Leave Accrual API
  phrasing_intents:
  - id: LeaveAccrualV2Controller_agreedHoursRecalculationPreview
    intent: Preview agreed hours leave accrual
    question: How would leave accrual change if I recalculate agreed hours for certain employees?
  - id: LeaveAccrualV2Controller_releaseForHireDate
    intent: Release leave accrual for hire dates
    question: How do I release leave accruals once employees have been hired?
  phrasing_ops: 2
  slug: deputy-leave-accrual-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/leave/* endpoints
  name: Deputy Leave API
  phrasing_intents:
  - id: my_leave__post
    intent: Create or update leave as the logged-in user
    question: Can I create or update leave through the my/leave endpoint?
  - id: my_leave__put
    intent: Submit leave as the logged-in user
    question: How does the employee submit their own leave request?
  - id: my_leave__strsetup__get
    intent: Get leave for the logged-in user
    question: What leave have I already submitted?
  - id: listLeave
    intent: List leave records
    question: Which leave records can I see?
  - id: createLeave
    intent: Add a leave record
    question: How do I record a vacation or sick leave for an employee?
  - id: createOrReplaceLeave
    intent: Create a leave record
    question: How do I create a leave record for an employee?
  - id: bulkLeave
    intent: Create or update leave records in bulk
    question: Can I create many leave records at once?
  - id: infoLeave
    intent: Get leave field metadata
    question: Which leave fields can I query or sort on?
  phrasing_ops: 23
  slug: deputy-leave-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Audit Log API from Deputy — 1 operation(s) for leave audit log.
  name: Deputy Leave Audit Log API
  phrasing_intents:
  - id: LeaveAuditLogV2Controller_listLogs
    intent: List leave audit logs for an employee
    question: What changes were made to an employee's leave balance?
  phrasing_ops: 1
  slug: deputy-leave-audit-log-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Balance API from Deputy — 3 operation(s) for leave balance.
  name: Deputy Leave Balance API
  phrasing_intents:
  - id: LeaveBalanceV2Controller_CreateLeaveBalance
    intent: Create a leave balance
    question: How do I set a new leave balance for an employee?
  - id: LeaveBalanceV2Controller_ListLeaveBalancesForEmployee
    intent: List an employee's leave balances
    question: What leave balances does an employee have?
  - id: LeaveBalanceV2Controller_GetLeaveBalances
    intent: Get an employee's leave balance for a rule
    question: How much leave does an employee have under a specific leave rule?
  phrasing_ops: 3
  slug: deputy-leave-balance-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Config API from Deputy — 1 operation(s) for leave config.
  name: Deputy Leave Config API
  phrasing_intents:
  - id: LeaveConfigV2Controller_GetLeaveConfig
    intent: Get the leave configuration
    question: What leave settings are configured for my business?
  - id: LeaveConfigV2Controller_SetLeaveConfig
    intent: Update the leave configuration
    question: How do I change the leave settings?
  phrasing_ops: 2
  slug: deputy-leave-config-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Entitlements API from Deputy — 4 operation(s) for leave entitlements.
  name: Deputy Leave Entitlements API
  phrasing_intents:
  - id: LeaveEntitlementsV2Controller_GetEmployeeLeaveEntitlements
    intent: Get an employee's leave entitlements
    question: How much leave does an employee have left?
  - id: LeaveEntitlementsV2Controller_AddLeaveEntitlementsToEmployees
    intent: Add leave entitlements to employees
    question: How do I top up leave entitlements for several employees?
  - id: LeaveEntitlementsV2Controller_RemoveLeaveEntitlementsFromEmployees
    intent: Remove leave entitlements from employees
    question: How do I take leave entitlements away from employees?
  - id: LeaveEntitlementsV2Controller_SetLeaveEntitlementsByEmployees
    intent: Set leave entitlements for employees
    question: How do I set exactly how much leave each employee has?
  phrasing_ops: 4
  slug: deputy-leave-entitlements-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Extension API from Deputy — 1 operation(s) for leave extension.
  name: Deputy Leave Extension API
  phrasing_intents:
  - id: LeaveExtensionV2Controller_softDeleteLeaveExtensions
    intent: Mark leave extensions as deleted
    question: How do I remove leave extensions without deleting them permanently?
  phrasing_ops: 1
  slug: deputy-leave-extension-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Feature Set API from Deputy — 3 operation(s) for leave feature set.
  name: Deputy Leave Feature Set API
  phrasing_intents:
  - id: LeaveFeatureSetV2Controller_GetAdoptionStatus
    intent: Check leave feature adoption status
    question: Has our organisation adopted the new leave feature set?
  - id: LeaveFeatureSetV2Controller_SetAdoptionStatus
    intent: Adopt or unadopt the leave feature set
    question: How do I turn the new leave feature set on for our organisation?
  - id: LeaveFeatureSetV2Controller_GetLeaveFeatureSetStatus
    intent: Check the leave feature set status
    question: Is the leave feature set currently active?
  - id: LeaveFeatureSetV2Controller_SetSuggestionStatus
    intent: Set a leave suggestion status
    question: How do I mark a leave suggestion as accepted or declined?
  phrasing_ops: 4
  slug: deputy-leave-feature-set-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Location Settings API from Deputy — 1 operation(s) for leave location settings.
  name: Deputy Leave Location Settings API
  phrasing_intents:
  - id: LeaveLocationSettingsV2Controller_GetLeaveLocationSettings
    intent: Get a location's leave settings
    question: What leave settings are configured for a location?
  phrasing_ops: 1
  slug: deputy-leave-location-settings-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Migration API from Deputy — 6 operation(s) for leave migration.
  name: Deputy Leave Migration API
  phrasing_intents:
  - id: LeaveMigrationV2Controller_overrideBalanceToMigration
    intent: Override migration leave balances
    question: How do I force a migration to use a specific leave balance?
  - id: LeaveMigrationV2Controller_exportLeaveBalances
    intent: Export leave balance data for migration
    question: Can I export leave balances before starting a migration?
  - id: LeaveMigrationV2Controller_getSoftDeletedLeaveExtensions
    intent: Get soft-deleted leave extensions
    question: Can I see leave extensions that were deleted during migration?
  - id: LeaveMigrationV2Controller_exportLeaveRules
    intent: Export leave rules for migration
    question: Can I export the leave rules used in a migration?
  - id: LeaveMigrationV2Controller_start
    intent: Start a leave migration
    question: How do I kick off a leave migration?
  - id: LeaveMigrationV2Controller_getStatus
    intent: Check a leave migration's status
    question: Is my leave migration finished?
  - id: LeaveMigrationV2Controller_setStatus
    intent: Set a leave migration's status (internal)
    question: Can an internal system set a leave migration's status?
  phrasing_ops: 7
  slug: deputy-leave-migration-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Non Working Days API from Deputy — 1 operation(s) for leave non working days.
  name: Deputy Leave Non Working Days API
  phrasing_intents:
  - id: LeaveNonWorkingDaysV2Controller_getLeaveNonWorkingDays
    intent: List non-working days for a date range
    question: Which days are non-working for a location over a date range?
  phrasing_ops: 1
  slug: deputy-leave-non-working-days-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Pay Rules API from Deputy — 1 operation(s) for leave pay rules.
  name: Deputy Leave Pay Rules API
  phrasing_intents:
  - id: LeavePayRulesV2Controller_countOvertimePayRulesByLeaveRuleId
    intent: Count overtime pay rules for a leave rule
    question: How many overtime pay rules apply to a given leave rule?
  phrasing_ops: 1
  slug: deputy-leave-pay-rules-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Reference Period API from Deputy — 1 operation(s) for leave reference period.
  name: Deputy Leave Reference Period API
  phrasing_intents:
  - id: LeaveReferencePeriodV2Controller_calculateAverageDayHours
    intent: Calculate average day hours for a reference period
    question: How many hours per day does an employee average across a leave reference period?
  phrasing_ops: 1
  slug: deputy-leave-reference-period-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Request API from Deputy — 5 operation(s) for leave request.
  name: Deputy Leave Request API
  phrasing_intents:
  - id: LeaveRequestV2Controller_list
    intent: List leave requests
    question: Which leave requests have been submitted across the company?
  - id: LeaveRequestV2Controller_create
    intent: Submit a leave request
    question: How do I submit a leave request for an employee?
  - id: LeaveRequestV2Controller_validateLeaveRequestForApproval
    intent: Validate a leave request for approval
    question: Can I check whether a leave request would be valid before approving it?
  - id: LeaveRequestV2Controller_getUpcomingLeaveForEmployee
    intent: List an employee's upcoming leave
    question: What leave is an employee scheduled for in the coming weeks?
  - id: LeaveRequestV2Controller_get
    intent: Retrieve a leave request
    question: How do I look up one leave request by its ID?
  - id: LeaveRequestV2Controller_delete
    intent: Delete a leave request
    question: How do I cancel a leave request that hasn't been approved yet?
  - id: LeaveRequestV2Controller_update
    intent: Update a leave request
    question: Can I change the dates or status of an existing leave request?
  - id: LeaveRequestV2Controller_updateExternalId
    intent: Update a leave request's external ID
    question: Can I change the external ID on a leave request?
  phrasing_ops: 8
  slug: deputy-leave-request-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Leave Rules API from Deputy — 1 operation(s) for leave rules.
  name: Deputy Leave Rules API
  phrasing_intents:
  - id: LeaveRuleV2Controller_ListToilLeaveRules
    intent: List toil leave rules
    question: What toil leave rules are configured for my organisation?
  phrasing_ops: 1
  slug: deputy-leave-rules-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the LeaveAccrual resource
  name: Deputy Leave Accrual API
  phrasing_intents:
  - id: listLeaveAccrual
    intent: List leave accrual records
    question: Which leave accrual records have been posted for employees?
  - id: createLeaveAccrual
    intent: Enter a leave accrual for an employee
    question: How do I record an employee's leave accrual from a leave rule?
  - id: createOrReplaceLeaveAccrual
    intent: Create a leave accrual record
    question: How do I post a leave accrual for an employee?
  - id: bulkLeaveAccrual
    intent: Bulk create or update leave accruals
    question: Can I import many leave accruals in one request?
  - id: infoLeaveAccrual
    intent: Get leave accrual field metadata
    question: Which fields and associations does a leave accrual record have?
  - id: predictLeaveAccrual
    intent: Predict a matching leave accrual
    question: Can I find an existing leave accrual before creating one?
  - id: searchLeaveAccrual
    intent: Search leave accrual records
    question: Can I search leave accruals by employee or date?
  - id: getLeaveAccrualById
    intent: Get a leave accrual record
    question: Can I fetch one leave accrual by its ID?
  phrasing_ops: 16
  slug: deputy-leaveaccrual-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the LeavePayLine resource
  name: Deputy Leave Pay Line API
  phrasing_intents:
  - id: listLeavePayLine
    intent: List leave pay lines
    question: Which leave pay lines have been recorded for employees?
  - id: createLeavePayLine
    intent: Create a leave pay line
    question: Can I add a leave pay line for a single absence day?
  - id: createOrReplaceLeavePayLine
    intent: Create or replace a leave pay line
    question: How do I create a leave pay line for an employee's absence?
  - id: bulkLeavePayLine
    intent: Create or update many leave pay lines
    question: Can I import a batch of leave pay lines at once?
  - id: infoLeavePayLine
    intent: Get leave pay line field metadata
    question: Which fields can I search or sort on for leave pay lines?
  - id: predictLeavePayLine
    intent: Predict a matching leave pay line
    question: Can I find the existing leave pay line that matches a partial absence record?
  - id: searchLeavePayLine
    intent: Search leave pay lines
    question: Can I search leave pay lines by leave or date?
  - id: getLeavePayLineById
    intent: Get a leave pay line
    question: What leave pay line record exists for a given id?
  phrasing_ops: 16
  slug: deputy-leavepayline-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the LeaveRules resource
  name: Deputy Leave Rules API
  phrasing_intents:
  - id: listLeaveRules
    intent: List leave rules
    question: What leave rules are set up for our leave policies?
  - id: createLeaveRules
    intent: Create a leave rule with a POST
    question: Can I create a leave rule with a POST to the legacy endpoint?
  - id: createOrReplaceLeaveRules
    intent: Create a leave rule with a PUT
    question: How do I create a leave rule using the legacy PUT endpoint?
  - id: bulkLeaveRules
    intent: Bulk create or update leave rules
    question: How do I create many leave rules in one request?
  - id: infoLeaveRules
    intent: Get leave rule field metadata
    question: Which fields and types does a leave rule record have?
  - id: predictLeaveRules
    intent: Predict-match a leave rule
    question: Can I find an existing leave rule before creating one?
  - id: searchLeaveRules
    intent: Search leave rules
    question: How do I find leave rules that grant a certain entitlement?
  - id: getLeaveRulesById
    intent: Get a leave rule
    question: What entitlement does a specific leave rule grant?
  phrasing_ops: 16
  slug: deputy-leaverules-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The List Flag Records API from Deputy — 1 operation(s) for list flag records.
  name: Deputy List Flag Records API
  phrasing_intents:
  - id: FlagRecordV2Controller_list
    intent: List flag records
    question: What flag records have been raised in Deputy?
  phrasing_ops: 1
  slug: deputy-list-flag-records-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/location/* endpoints
  name: Deputy Location API
  phrasing_intents:
  - id: my_location__all_get
    intent: List all my locations
    question: Which locations can I supervise as a supervisor?
  - id: my_location__geo_latitude_longitude_get
    intent: Find my location by coordinates
    question: How do I find the location I'm at using my latitude and longitude?
  - id: my_location__geo_latitude_longitude_flag_flag_get
    intent: Check a location flag at coordinates
    question: Can I check whether a flag is set on the location at a given latitude and longitude?
  - id: my_location__pending_approval_query_post
    intent: Query pending location approvals
    question: Which locations are waiting for my approval?
  - id: my_location__intcompanyid__get
    intent: Get a location
    question: How do I look up one location by its ID?
  - id: my_location__intcompanyid_allowed_kiosk_auth_modes_get
    intent: List kiosk auth modes for a location
    question: Which kiosk authentication modes are allowed at a location?
  - id: my_location__intcompanyid_weather_get
    intent: Get the weather at a location
    question: What is the weather like at a location?
  - id: my_location__intcompanyid_weather_date_get
    intent: Get weather at a location on a date
    question: What was the weather at a location on a past date?
  phrasing_ops: 8
  slug: deputy-location-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Location Profile API from Deputy — 5 operation(s) for location profile.
  name: Deputy Location Profile API
  phrasing_intents:
  - id: LocationProfileV2Controller_list
    intent: List locations
    question: Which locations exist in Deputy?
  - id: LocationProfileV2Controller_get
    intent: Get a location
    question: How do I look up one location profile by ID?
  - id: LocationProfileV2Controller_unarchive
    intent: Unarchive a location
    question: How do I bring a soft-deleted location back?
  - id: LocationProfileV2Controller_updateAddress
    intent: Update a location's address
    question: How do I change the address on a location?
  - id: LocationProfileV2Controller_updateBusinessNumber
    intent: Update a location's business number
    question: How do I change a location's ABN or business number?
  phrasing_ops: 5
  slug: deputy-location-profile-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Location Setting API from Deputy — 2 operation(s) for location setting.
  name: Deputy Location Setting API
  phrasing_intents:
  - id: LocationSettingV2Controller_fetch
    intent: Get location settings by ID or key
    question: How do I read the settings for several locations at once?
  - id: LocationSettingV2Controller_fetchKeyValue
    intent: Get several location settings
    question: Can I fetch several location setting values at once by key?
  phrasing_ops: 2
  slug: deputy-location-setting-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Me Tab API from Deputy — 1 operation(s) for me tab.
  name: Deputy Me Tab API
  phrasing_intents:
  - id: MeV2Controller_getAlsoWorking
    intent: List colleagues who are also working
    question: Which of my colleagues are working right now?
  phrasing_ops: 1
  slug: deputy-me-tab-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/memo/* endpoints
  name: Deputy Memo API
  phrasing_intents:
  - id: my_memo__get
    intent: List or get my memos
    question: What memos have I been sent?
  - id: my_memo__post
    intent: Create or update my memos
    question: How do I create a memo for myself?
  - id: my_memo__company_id_get
    intent: Get a memo for a company
    question: What memo is stored for a company?
  - id: my_memo__company_id_post
    intent: Create or update a memo for a company
    question: How do I store a memo for a company?
  - id: my_memo__reactions_orm_recid_get
    intent: Get a memo by ORM and record ID
    question: Can I fetch a memo using its ORM and record ID?
  - id: my_memo__read_get
    intent: List read memos
    question: Which memos have I already read?
  - id: my_memo__summary_get
    intent: Get a summary of my memos
    question: What is a summary of my memos?
  - id: my_memo__summary_post
    intent: Summarize my memos
    question: How do I get a summary of my memos?
  phrasing_ops: 38
  slug: deputy-memo-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /supervise/metric/* endpoints
  name: Deputy Metric API
  phrasing_intents:
  - id: supervise_metric__put
    intent: Create a metric
    question: How do I create a new metric for supervisors?
  - id: supervise_metric__post
    intent: Create or update a metric
    question: Can I create a metric or update it in one call?
  - id: supervise_metric__query_post
    intent: Query metrics
    question: Can I query metrics with a POST body?
  - id: supervise_metric__config_get
    intent: Get metric configuration
    question: What metric configuration is currently set?
  - id: supervise_metric__config_upsert_post
    intent: Upsert metric configuration
    question: Can I create or update metric configuration?
  - id: supervise_metric__data_list_post
    intent: List metric data
    question: How do I list the data behind a metric?
  - id: supervise_metric__delete_post
    intent: Delete a metric
    question: How do I delete a metric?
  - id: supervise_metric__fetch_post
    intent: Fetch a metric
    question: Can I fetch one metric by its ID?
  phrasing_ops: 13
  slug: deputy-metric-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Metrics API from Deputy — 4 operation(s) for metrics.
  name: Deputy Metrics API
  phrasing_intents:
  - id: MetricsV2Controller_checkBudgetStatus
    intent: Check budget status for areas
    question: How do I check budget status for certain areas?
  - id: MetricsV2Controller_delete
    intent: Delete metrics
    question: How do I delete metrics for certain areas?
  - id: MetricsV2Controller_download
    intent: Download metrics
    question: How do I download metrics for certain areas?
  - id: MetricsV2Controller_upsertBulk
    intent: Upsert metrics in bulk
    question: How do I upsert metrics in bulk?
  phrasing_ops: 4
  slug: deputy-metrics-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The NEW - Shift Suggestions API from Deputy — 1 operation(s) for new - shift suggestions.
  name: Deputy NEW - Shift Suggestions API
  phrasing_intents:
  - id: ShiftSuggestionV2Controller_suggestEmployees
    intent: Suggest staff for a shift
    question: Which staff are recommended for a shift?
  phrasing_ops: 1
  slug: deputy-new-shift-suggestions-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/notification/* endpoints
  name: Deputy Notification API
  phrasing_intents:
  - id: my_notification__get
    intent: List my notifications
    question: What notifications are waiting for me?
  phrasing_ops: 1
  slug: deputy-notification-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/nps/* endpoints
  name: Deputy Nps API
  phrasing_intents:
  - id: my_nps__post
    intent: Create or update an employee's NPS
    question: Can I update an existing NPS for an employee?
  - id: my_nps__put
    intent: Create an employee's NPS
    question: How do I record an employee's Net Promoter Score?
  - id: my_nps__cannps_get
    intent: Get an employee's NPS
    question: What NPS has an employee been given?
  - id: my_nps__later_post
    intent: Schedule an NPS for later
    question: Can I schedule an NPS to be recorded later?
  phrasing_ops: 4
  slug: deputy-nps-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Onboarding Dashboard API from Deputy — 2 operation(s) for onboarding dashboard.
  name: Deputy Onboarding Dashboard API
  phrasing_intents:
  - id: OnboardingDashboardV2Controller_GetOnboardingDashboard
    intent: Get the onboarding dashboard
    question: What tasks are on my onboarding dashboard?
  - id: OnboardingDashboardV2Controller_UpdateOnboardingDashboard
    intent: Mark an onboarding task as done
    question: How do I mark an onboarding task as complete?
  phrasing_ops: 2
  slug: deputy-onboarding-dashboard-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Onboarding Embed API from Deputy — 2 operation(s) for onboarding embed.
  name: Deputy Onboarding Embed API
  phrasing_intents:
  - id: OnboardingDashboardV2Controller_GetEmbedOnboardingStatus
    intent: Get the embed onboarding status
    question: What tasks are left in the embed onboarding flow?
  - id: OnboardingDashboardV2Controller_PerformEmbedOnboardingAction
    intent: Complete an embed onboarding task
    question: How do I mark an onboarding task as done from the embed?
  phrasing_ops: 2
  slug: deputy-onboarding-embed-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Onboarding Gamification API from Deputy — 2 operation(s) for onboarding gamification.
  name: Deputy Onboarding Gamification API
  phrasing_intents:
  - id: OnboardingGamificationV2Controller_GetGamificationStatus
    intent: Get onboarding gamification tasks
    question: What gamification tasks are left for a new user to complete?
  - id: OnboardingGamificationV2Controller_CompleteGamificationTask
    intent: Complete an onboarding gamification task
    question: How do I mark an onboarding gamification task as completed?
  phrasing_ops: 2
  slug: deputy-onboarding-gamification-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Onboarding Route API from Deputy — 1 operation(s) for onboarding route.
  name: Deputy Onboarding Route API
  phrasing_intents:
  - id: OnboardingDashboardV2Controller_UpdateOnboardingRoute
    intent: Update an onboarding route
    question: How do I change the onboarding route for a role?
  phrasing_ops: 1
  slug: deputy-onboarding-route-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the OperationalUnit resource
  name: Deputy Operational Unit API
  phrasing_intents:
  - id: listOperationalUnit
    intent: List operational units
    question: Which operational units exist in my company?
  - id: createOperationalUnit
    intent: Create an operational unit
    question: How do I create a new operational unit?
  - id: createOrReplaceOperationalUnit
    intent: Create an operational unit (legacy PUT)
    question: How do I create an operational unit with the older PUT endpoint?
  - id: bulkOperationalUnit
    intent: Create or update operational units in bulk
    question: Can I create many operational units in one request?
  - id: infoOperationalUnit
    intent: Get operational unit field metadata
    question: Which fields can I query on operational units?
  - id: predictOperationalUnit
    intent: Find an existing operational unit by name
    question: How do I find an operational unit that already exists before creating one?
  - id: searchOperationalUnit
    intent: Search operational units
    question: Can I search operational units by name?
  - id: getOperationalUnitById
    intent: Get an operational unit
    question: What are the details of one operational unit?
  phrasing_ops: 16
  slug: deputy-operationalunit-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Partner Employees API from Deputy — 2 operation(s) for partner employees.
  name: Deputy Partner Employees API
  phrasing_intents:
  - id: PartnerEmployeesV2Controller_filterByExternalLinkIds
    intent: Find employees by external ID
    question: How do I look up staff members when I only have their external ID?
  - id: PartnerEmployeesV2Controller_hasImportedEmployees
    intent: Check if partner employees were imported
    question: Did my partner's employees get imported into Deputy?
  phrasing_ops: 2
  slug: deputy-partner-employees-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Pay Calendars API from Deputy — 7 operation(s) for pay calendars.
  name: Deputy Pay Calendars API
  phrasing_intents:
  - id: PayCalendarV2Controller_list
    intent: List pay calendars
    question: Which pay calendars exist in my business?
  - id: PayCalendarV2Controller_create
    intent: Create a pay calendar
    question: How do I set up a new pay calendar?
  - id: PayCalendarV2Controller_get
    intent: Get a pay calendar
    question: What are the settings of one pay calendar?
  - id: PayCalendarV2Controller_update
    intent: Update a pay calendar
    question: Can I change the pay frequency of an existing calendar?
  - id: PayCalendarV2Controller_listAssignedEmployees
    intent: List employees on a pay calendar
    question: Which employees are assigned to a pay calendar?
  - id: PayCalendarV2Controller_listPayPeriods
    intent: List pay periods of a calendar
    question: What pay periods are in a pay calendar?
  - id: PayCalendarV2Controller_assignEmployees
    intent: Assign employees to a pay calendar
    question: How do I assign employees to a pay calendar?
  - id: PayCalendarV2Controller_deactivate
    intent: Deactivate a pay calendar
    question: How do I stop a pay calendar from being used?
  phrasing_ops: 9
  slug: deputy-pay-calendars-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Pay Comparison API from Deputy — 7 operation(s) for pay comparison.
  name: Deputy Pay Comparison API
  phrasing_intents:
  - id: PayComparisonController_cancelReports
    intent: Cancel pending pay comparison reports
    question: How do I stop pay comparison reports that are still pending?
  - id: PayComparisonController_deleteReports
    intent: Delete pay comparison reports
    question: How do I permanently delete pay comparison reports?
  - id: PayComparisonController_downloadReport
    intent: Download pay comparison reports
    question: How do I download the Excel spreadsheet for a pay comparison report?
  - id: PayComparisonController_getEmployees
    intent: Find employees for pay comparison
    question: Which employees can I include in a pay comparison report?
  - id: PayComparisonController_findReports
    intent: Find pay comparison reports
    question: What pay comparison reports have been run?
  - id: PayComparisonController_resubmitReports
    intent: Resubmit pay comparison reports
    question: How do I re-run a pay comparison report with a different date range?
  - id: PayComparisonController_submitReport
    intent: Submit a pay comparison report
    question: How do I compare pay rates against an award for a group of employees?
  phrasing_ops: 7
  slug: deputy-pay-comparison-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the PayPeriod resource
  name: Deputy Pay Period API
  phrasing_intents:
  - id: listPayPeriod
    intent: List pay periods
    question: Which pay periods exist in Deputy?
  - id: infoPayPeriod
    intent: Describe the PayPeriod resource
    question: What fields and associations does a pay period have?
  - id: predictPayPeriod
    intent: Find an existing pay period by its details
    question: Can I find the existing pay period that matches a name and start date?
  - id: searchPayPeriod
    intent: Search pay periods
    question: How do I find pay periods by name or cycle?
  - id: getPayPeriodById
    intent: Get a pay period
    question: What are the details of one pay period?
  - id: getCommentsPayPeriod
    intent: List comments on a pay period
    question: What comments have been left on a pay period?
  - id: addCommentPayPeriod
    intent: Comment on a pay period
    question: Can I add a comment to a pay period?
  - id: deleteCommentPayPeriod
    intent: Delete a comment on a pay period
    question: Can I remove a comment from a pay period?
  phrasing_ops: 10
  slug: deputy-payperiod-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Payroll Export Template API from Deputy — 2 operation(s) for payroll export template.
  name: Deputy Payroll Export Template API
  phrasing_intents:
  - id: PayrollExportTemplatesV2Controller_list
    intent: List payroll export templates
    question: Which payroll export templates are available?
  - id: PayrollExportTemplatesV2Controller_create
    intent: Create a payroll export template
    question: How do I create a new payroll export template?
  - id: PayrollExportTemplatesV2Controller_get
    intent: Get a payroll export template
    question: How do I fetch a saved template for employee timesheet exports?
  - id: PayrollExportTemplatesV2Controller_delete
    intent: Delete a payroll export template
    question: Can I delete a payroll export template I no longer use?
  - id: PayrollExportTemplatesV2Controller_update
    intent: Update a payroll export template
    question: How do I change an existing payroll export template?
  phrasing_ops: 5
  slug: deputy-payroll-export-template-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Payroll Mobile API from Deputy — 1 operation(s) for payroll mobile.
  name: Deputy Payroll Mobile API
  phrasing_intents:
  - id: PayrollMobileV2Controller_getRecentPayslipsWidget
    intent: Get recent payslips widget data
    question: What payslips are showing on the mobile payslips widget?
  phrasing_ops: 1
  slug: deputy-payroll-mobile-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Payroll User Authorization Code API from Deputy — 1 operation(s) for payroll user authorization code.
  name: Deputy Payroll User Authorization Code API
  phrasing_intents:
  - id: PayrollPartnerAuthorizationCodeV2Controller_generateAuthorizationCodeForPayrollUser
    intent: Generate an authorization code for a payroll user
    question: How do I get an authorization code for a payroll user?
  phrasing_ops: 1
  slug: deputy-payroll-user-authorization-code-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the PayRules resource
  name: Deputy Pay Rules API
  phrasing_intents:
  - id: listPayRules
    intent: List pay rules
    question: What pay rules apply to my staff?
  - id: createPayRules
    intent: Create a pay rule
    question: Can I add a new pay rule for a specific pay title?
  - id: createOrReplacePayRules
    intent: Create or replace a pay rule
    question: How do I create a pay rule that pays an hourly rate?
  - id: bulkPayRules
    intent: Create or update many pay rules
    question: Can I create several pay rules in one request?
  - id: infoPayRules
    intent: Get pay rule field metadata
    question: Which fields can I search on when looking up pay rules?
  - id: predictPayRules
    intent: Find an existing pay rule
    question: Can I find the existing pay rule that matches a partial pay rule?
  - id: searchPayRules
    intent: Search pay rules
    question: Can I search pay rules by pay title or remuneration type?
  - id: getPayRulesById
    intent: Get a pay rule
    question: What are the settings of one pay rule?
  phrasing_ops: 16
  slug: deputy-payrules-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The People API from Deputy — 2 operation(s) for people.
  name: Deputy People API
  phrasing_intents:
  - id: PeopleV2Controller_listCompanies
    intent: List companies
    question: Which companies are set up in my account?
  - id: PeopleV2Controller_listContracts
    intent: List contracts used in a company
    question: What contract types are available for employees in my company?
  phrasing_ops: 2
  slug: deputy-people-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Permission API from Deputy — 3 operation(s) for permission.
  name: Deputy Permission API
  phrasing_intents:
  - id: PermissionV2Controller_getPermissions
    intent: List all permissions
    question: What permissions does the system support?
  - id: PermissionV2Controller_getEmployeeIdsWithPrivilege
    intent: List employee IDs with a privilege
    question: Which employees hold a given permission?
  - id: PermissionV2Controller_getUserIdsWithPrivilege
    intent: List user IDs with a privilege
    question: Which users hold a given permission?
  phrasing_ops: 3
  slug: deputy-permission-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/photo/* endpoints
  name: Deputy Photo API
  phrasing_intents:
  - id: my_photo__get
    intent: Get my profile photo
    question: What does my profile photo look like?
  - id: my_photo__name_post
    intent: Upload a photo
    question: How do I upload a new photo for my profile?
  phrasing_ops: 2
  slug: deputy-photo-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Plan Downgrade Job API from Deputy — 1 operation(s) for plan downgrade job.
  name: Deputy Plan Downgrade Job API
  phrasing_intents:
  - id: ProductSubscriptionDowngradeJobV2Controller_PlanDowngradeJob
    intent: Start a plan downgrade job
    question: How do I kick off a downgrade from a higher plan to a lower one?
  phrasing_ops: 1
  slug: deputy-plan-downgrade-job-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/pref/* endpoints
  name: Deputy Pref API
  phrasing_intents:
  - id: my_pref__update_support_access_post
    intent: Update my support access preference
    question: How do I change my support access setting?
  - id: my_pref__prefkey_get
    intent: Get a my pref setting
    question: What value is stored for one of my preferences?
  - id: my_pref__prefkey_put
    intent: Replace a my pref setting
    question: How do I overwrite a my pref setting?
  - id: my_pref__prefkey_post
    intent: Create a my pref setting
    question: How do I create a my pref setting?
  - id: my_pref__prefkey_delete
    intent: Delete a my pref setting
    question: How do I delete a my pref setting?
  phrasing_ops: 5
  slug: deputy-pref-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Product Subscription API from Deputy — 1 operation(s) for product subscription.
  name: Deputy Product Subscription API
  phrasing_intents:
  - id: ProductSubscriptionV2Controller_GetProductSubscription
    intent: Get my product subscription
    question: Which product subscription is my account on?
  phrasing_ops: 1
  slug: deputy-product-subscription-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The ProductAddOns API from Deputy — 1 operation(s) for productaddons.
  name: Deputy Product Add Ons API
  phrasing_intents:
  - id: ProductAddOnsV2Controller_GetAddOnProducts
    intent: List add-on products
    question: What add-on products are available to sell?
  - id: ProductAddOnsV2Controller_update
    intent: Update an add-on product
    question: Can I change the trial status of an add-on product?
  phrasing_ops: 2
  slug: deputy-productaddons-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the PublicHoliday resource
  name: Deputy Public Holiday API
  phrasing_intents:
  - id: listPublicHoliday
    intent: List public holidays
    question: Which public holidays are recorded in Deputy?
  - id: createPublicHoliday
    intent: Create a public holiday
    question: How do I add a public holiday for all staff?
  - id: createOrReplacePublicHoliday
    intent: Create a public holiday record
    question: How do I add a public holiday to the roster?
  - id: bulkPublicHoliday
    intent: Create or update public holidays in bulk
    question: Can I add many public holidays in one request?
  - id: infoPublicHoliday
    intent: Get public holiday field metadata
    question: What fields and types does a public holiday record have?
  - id: predictPublicHoliday
    intent: Find an existing public holiday
    question: Can I find an existing public holiday before creating one?
  - id: searchPublicHoliday
    intent: Search public holidays
    question: How do I find public holidays by title?
  - id: getPublicHolidayById
    intent: Get a public holiday
    question: What schedule does a given public holiday have?
  phrasing_ops: 16
  slug: deputy-publicholiday-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The PublishShifts API from Deputy — 3 operation(s) for publishshifts.
  name: Deputy Publish Shifts API
  phrasing_intents:
  - id: PublishShiftV2Controller_resume
    intent: Resume a shift publishing job
    question: How do I resume a shift publishing job that was paused?
  - id: PublishShiftV2Controller_status
    intent: Check a shift publishing job's status
    question: Has my shift publishing job finished?
  - id: PublishShiftV2Controller_preview
    intent: Preview shifts to be published
    question: Which shifts will be published to staff for a date range?
  phrasing_ops: 3
  slug: deputy-publishshifts-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Reaction API from Deputy — 2 operation(s) for reaction.
  name: Deputy Reaction API
  phrasing_intents:
  - id: ReactionV2Controller_create
    intent: Add a reaction to a record
    question: How do I add a reaction to a record in Deputy?
  - id: ReactionV2Controller_delete
    intent: Delete a reaction
    question: How do I remove a reaction from a record?
  phrasing_ops: 2
  slug: deputy-reaction-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Remediation API from Deputy — 1 operation(s) for remediation.
  name: Deputy Remediation API
  phrasing_intents:
  - id: RemediationV2Controller_startRemediation
    intent: Start a compliance remediation process
    question: How do I kick off a compliance remediation process?
  phrasing_ops: 1
  slug: deputy-remediation-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Resource API API from Deputy — 56 operation(s) for resource api.
  name: Deputy Resource API
  phrasing_intents:
  - id: Example-Searchforemployeesfromalocation
    intent: Get an employee by ID
    question: How do I look up one employee's details by their employee ID?
  - id: GetAddresses
    intent: List address records
    question: What address records exist in the company?
  - id: GetAddressObjectInfo
    intent: Get address object metadata
    question: What fields does the address object have?
  - id: Searchforaddress
    intent: Search address records
    question: How do I find an address record matching a search?
  - id: GetCategories
    intent: List category records
    question: What category records exist in the company?
  - id: GetCategoryObjectInfo
    intent: Get category object metadata
    question: What fields does the category object have?
  - id: SearchforCategory
    intent: Search category records
    question: How do I find a category record matching a search?
  - id: GetComments
    intent: List comment records
    question: What comment records exist in the company?
  phrasing_ops: 61
  slug: deputy-resource-api-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/roster/* endpoints
  name: Deputy Roster API
  phrasing_intents:
  - id: my_roster__bids_get
    intent: List my roster bids
    question: Which roster bids have I made?
  - id: my_roster__bids_request_post
    intent: Request a roster bid
    question: How do I request a roster bid for a shift?
  - id: my_roster__bids_withdraw_post
    intent: Withdraw a roster bid
    question: Can I withdraw a roster bid I placed by mistake?
  - id: my_roster__confirm_post
    intent: Confirm a roster bid
    question: How do I confirm a roster bid I've accepted?
  - id: my_roster__open_get
    intent: List open roster shifts
    question: Which roster shifts are still open for me to bid on?
  - id: my_roster__open_post
    intent: Bid on an open roster shift
    question: How do I bid on an open roster shift?
  - id: my_roster__open_startdate_enddate_maxwaittime__get
    intent: Find open roster shifts within a wait time
    question: Can I find open roster shifts that I'd have to wait at most a given time for?
  - id: my_roster__publish_allow_numofrosterstopublish__get
    intent: Check how many rosters I can publish
    question: How many rosters can I publish in one go?
  phrasing_ops: 68
  slug: deputy-roster-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the RosterOpen resource
  name: Deputy Roster Open API
  phrasing_intents:
  - id: listRosterOpen
    intent: List open roster records
    question: Which roster open records can I see?
  - id: infoRosterOpen
    intent: Get field metadata for open roster
    question: Which fields and associations does the RosterOpen resource have?
  - id: predictRosterOpen
    intent: Predict an existing open roster record
    question: Can I find an existing open roster record from a partial payload before creating?
  - id: searchRosterOpen
    intent: Search open roster records
    question: Can I search open roster records with sorting and joins?
  - id: getRosterOpenById
    intent: Get an open roster record
    question: What are the details of one open roster record?
  - id: getCommentsRosterOpen
    intent: List comments on an open roster record
    question: What comments have been left on an open roster record?
  - id: addCommentRosterOpen
    intent: Add a comment to an open roster record
    question: Can I add a comment to an open roster record?
  - id: deleteCommentRosterOpen
    intent: Delete a comment from an open roster record
    question: Can I delete a comment on an open roster record?
  phrasing_ops: 10
  slug: deputy-rosteropen-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the RosterSwap resource
  name: Deputy Roster Swap API
  phrasing_intents:
  - id: listRosterSwap
    intent: List roster swap requests
    question: Which roster swap requests have been raised?
  - id: infoRosterSwap
    intent: Get roster swap field metadata
    question: Which fields can I search roster swap records on?
  - id: predictRosterSwap
    intent: Find an existing roster swap
    question: Can I find an existing roster swap before creating a duplicate?
  - id: searchRosterSwap
    intent: Search roster swap records
    question: Can I find roster swaps raised by a particular employee?
  - id: getRosterSwapById
    intent: Get a roster swap
    question: What are the details of one roster swap?
  - id: getCommentsRosterSwap
    intent: List comments on a roster swap
    question: What comments have been left on a roster swap?
  - id: addCommentRosterSwap
    intent: Comment on a roster swap
    question: Can I add a comment to a roster swap?
  - id: deleteCommentRosterSwap
    intent: Delete a comment on a roster swap
    question: Can I remove a comment from a roster swap?
  phrasing_ops: 10
  slug: deputy-rosterswap-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the RosterTemplate resource
  name: Deputy Roster Template API
  phrasing_intents:
  - id: listRosterTemplate
    intent: List roster templates
    question: What roster templates exist in my company?
  - id: createRosterTemplate
    intent: Create a roster template
    question: How do I build a recurring roster from a set of shifts?
  - id: createOrReplaceRosterTemplate
    intent: Create a roster template
    question: How do I create a roster template with its shifts and dates?
  - id: bulkRosterTemplate
    intent: Create or update roster templates in bulk
    question: Can I create many roster templates in one request?
  - id: infoRosterTemplate
    intent: Get roster template field metadata
    question: Which fields can I search roster templates by?
  - id: predictRosterTemplate
    intent: Find an existing roster template
    question: Can I find the closest existing roster template for a partial payload?
  - id: searchRosterTemplate
    intent: Search roster templates
    question: Can I search roster templates by name or shifts?
  - id: getRosterTemplateById
    intent: Get a roster template
    question: What shifts and dates does a roster template cover?
  phrasing_ops: 16
  slug: deputy-rostertemplate-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the SalesData resource
  name: Deputy Sales Data API
  phrasing_intents:
  - id: listSalesData
    intent: List sales data records
    question: What sales data has been recorded in Deputy?
  - id: createSalesData
    intent: Create a sales data record
    question: How do I add a new sales record?
  - id: createOrReplaceSalesData
    intent: Create or replace a sales data record
    question: How do I upsert a sales record by its ID?
  - id: bulkSalesData
    intent: Create or update many sales data records
    question: Can I import a batch of sales data at once?
  - id: infoSalesData
    intent: Get sales data field metadata
    question: Which fields can I query on sales data?
  - id: predictSalesData
    intent: Find an existing sales record by partial match
    question: Can I find the closest existing sales record for a partial payload?
  - id: searchSalesData
    intent: Search sales data
    question: How do I find sales records by reference?
  - id: getSalesDataById
    intent: Get a sales data record
    question: What does a specific sales data record contain?
  phrasing_ops: 16
  slug: deputy-salesdata-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Save Business Setting Config API from Deputy — 1 operation(s) for save business setting config.
  name: Deputy Save Business Setting Config API
  phrasing_intents:
  - id: BusinessSettingV2Controller_saveConfig
    intent: Save a business setting config
    question: How do I save a business setting configuration?
  phrasing_ops: 1
  slug: deputy-save-business-setting-config-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Schedule Agent API from Deputy — 2 operation(s) for schedule agent.
  name: Deputy Schedule Agent API
  phrasing_intents:
  - id: ScheduleAgentV2Controller_getLate
    intent: List employees who are late
    question: Which staff members are running late today?
  - id: ScheduleAgentV2Controller_upsertShifts
    intent: Create or update shifts in bulk
    question: How do I create or update many shifts at once?
  phrasing_ops: 2
  slug: deputy-schedule-agent-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Schedule resource
  name: Deputy Schedule API
  phrasing_intents:
  - id: listSchedule
    intent: List schedule records
    question: Which recurring shift schedules exist in Deputy?
  - id: createSchedule
    intent: Create a recurring roster shift
    question: How do I add a recurring roster shift for a worker on the roster?
  - id: createOrReplaceSchedule
    intent: Create a schedule record
    question: How do I create a new recurring shift schedule?
  - id: bulkSchedule
    intent: Create or update many schedules at once
    question: Can I create or update several schedules in one request?
  - id: infoSchedule
    intent: Get schedule field metadata
    question: Which fields and associations does the Schedule resource have?
  - id: predictSchedule
    intent: Find an existing schedule for upserting
    question: How do I find an existing schedule before creating it?
  - id: searchSchedule
    intent: Search schedule records
    question: Can I search schedules by name or date?
  - id: getScheduleById
    intent: Get a schedule record
    question: What are the details of one schedule?
  phrasing_ops: 16
  slug: deputy-schedule-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The ScheduleConsent API from Deputy — 1 operation(s) for scheduleconsent.
  name: Deputy Schedule Consent API
  phrasing_intents:
  - id: ScheduleConsentV2Controller_createBulkConsents
    intent: Create consent for a roster schedule
    question: How do I give staff consent to a roster schedule?
  phrasing_ops: 1
  slug: deputy-scheduleconsent-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The ScheduleFilters API from Deputy — 1 operation(s) for schedulefilters.
  name: Deputy Schedule Filters API
  phrasing_intents:
  - id: ScheduleFiltersV2Controller_getScheduleFilters
    intent: List schedule filters for areas and locations
    question: Which schedule filters are available for a location or area?
  phrasing_ops: 1
  slug: deputy-schedulefilters-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The ScheduleTemplate API from Deputy — 3 operation(s) for scheduletemplate.
  name: Deputy Schedule Template API
  phrasing_intents:
  - id: ScheduleTemplateV2Controller_createTemplate
    intent: Save a schedule template
    question: How do I save a recurring shift template for a location?
  - id: ScheduleTemplateV2Controller_bulkDeleteTemplate
    intent: Delete schedule templates
    question: How do I delete several schedule templates at once?
  - id: ScheduleTemplateV2Controller_loadTemplate
    intent: Load a schedule template
    question: How do I load a saved schedule template for a date?
  phrasing_ops: 3
  slug: deputy-scheduletemplate-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /supervise/sendpushermessage/* endpoints
  name: Deputy Sendpushermessage API
  phrasing_intents:
  - id: supervise_sendpushermessage__post
    intent: Create or update a SendPusher message
    question: How do I create or update a SendPusher message for an employee?
  phrasing_ops: 1
  slug: deputy-sendpushermessage-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /supervise/sendsms/* endpoints
  name: Deputy Sendsms API
  phrasing_intents:
  - id: supervise_sendsms__post
    intent: Create or update a Sendsms record
    question: How do I create a Sendsms record for a supervisor?
  phrasing_ops: 1
  slug: deputy-sendsms-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Session resource
  name: Deputy Session API
  phrasing_intents:
  - id: listSession
    intent: List login sessions
    question: Which user sessions have been recorded in Deputy?
  - id: infoSession
    intent: Get session field metadata
    question: What fields and types does a session record have?
  - id: predictSession
    intent: Find an existing session by partial data
    question: Can I find an existing login session from a user id and IP?
  - id: searchSession
    intent: Search login sessions
    question: Can I find sessions by user id or IP?
  - id: getSessionById
    intent: Get a login session
    question: What are the details of one login session?
  - id: getCommentsSession
    intent: List comments on a session
    question: What comments have been left on a login session?
  - id: addCommentSession
    intent: Comment on a session
    question: Can I add a comment to a login session?
  - id: deleteCommentSession
    intent: Delete a comment on a session
    question: Can I remove a comment from a login session?
  phrasing_ops: 10
  slug: deputy-session-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Session History API from Deputy — 1 operation(s) for session history.
  name: Deputy Session History API
  phrasing_intents:
  - id: SessionHistoryV2Controller_list
    intent: List user session history
    question: Which users logged in and out of Deputy in a time window?
  phrasing_ops: 1
  slug: deputy-session-history-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/setup/* endpoints
  name: Deputy Setup API
  phrasing_intents:
  - id: my_setup__get
    intent: Get my setup
    question: What setup does the current user have?
  - id: my_setup__addnewworkplace_post
    intent: Add a new workplace
    question: How do I add a new workplace to my setup?
  - id: my_setup__apps_get
    intent: List my user setup apps
    question: Which setup apps are available to me?
  - id: my_setup__gamingfy_action_get
    intent: Run a gamingfy action
    question: Can I trigger a gamingfy action through the API?
  - id: my_setup__gamingfy_action_post
    intent: Submit a gamingfy action
    question: How do I submit a gamingfy action?
  - id: my_setup__getaddresstimezonefromgeo_post
    intent: Get timezone from coordinates
    question: How do I find the timezone for a latitude and longitude?
  - id: my_setup__getgeotimezonefromaddress_post
    intent: Get timezone from an address
    question: What timezone does an address fall in?
  - id: my_setup__getstatecountrylist_get
    intent: List states and countries
    question: Which states and countries are available for setup?
  phrasing_ops: 12
  slug: deputy-setup-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Shift Offers API from Deputy — 3 operation(s) for shift offers.
  name: Deputy Shift Offers API
  phrasing_intents:
  - id: ShiftOffersV2Controller_cancel
    intent: Cancel a shift offer
    question: How do I cancel a shift offer that hasn't been accepted yet?
  - id: ShiftOffersV2Controller_notify
    intent: Send a shift offer to staff
    question: How do I send a shift offer to a staff member?
  - id: MeV2Controller_getIncomingShiftOffer
    intent: View an incoming shift offer
    question: What does the incoming shift offer look like for a shift I've been offered?
  phrasing_ops: 3
  slug: deputy-shift-offers-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Shifts API from Deputy — 34 operation(s) for shifts.
  name: Deputy Shifts API
  phrasing_intents:
  - id: ScheduleShiftV2Controller_list
    intent: List shifts for an employee
    question: How do I see all shifts assigned to one employee?
  - id: ScheduleShiftV2Controller_create
    intent: Create a shift
    question: How do I add a new shift for an employee?
  - id: ScheduleShiftV2Controller_declineShift
    intent: Decline a shift bid
    question: How do I decline a shift I was invited to?
  - id: ScheduleShiftV2Controller_getCopyStatus
    intent: Check a shift copy job
    question: Has my batch of copied shifts finished?
  - id: ScheduleShiftV2Controller_getPendingApprovalOpenShifts
    intent: List open shifts pending approval
    question: Which open shifts are waiting for my approval?
  - id: ScheduleShiftV2Controller_get
    intent: Get a shift
    question: What are the start and end times of a shift?
  - id: ScheduleShiftV2Controller_delete
    intent: Delete a shift
    question: How do I remove a shift from the schedule?
  - id: ScheduleShiftV2Controller_update
    intent: Update a shift
    question: How do I change the start time of an existing shift?
  phrasing_ops: 37
  slug: deputy-shifts-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Shifts consent check API from Deputy — 1 operation(s) for shifts consent check.
  name: Deputy Shifts consent check API
  phrasing_intents:
  - id: ScheduleShiftV2Controller_checkConsent
    intent: Check consent for shifts
    question: Can I check whether staff have consented to a list of shifts?
  phrasing_ops: 1
  slug: deputy-shifts-consent-check-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the ShiftTemplate resource
  name: Deputy Shift Template API
  phrasing_intents:
  - id: listShiftTemplate
    intent: List shift templates
    question: Which shift templates exist in my Deputy account?
  - id: createShiftTemplate
    intent: Create a shift template
    question: How do I define a recurring shift template for a schedule?
  - id: createOrReplaceShiftTemplate
    intent: Create a shift template
    question: How do I create a shift template with a schedule?
  - id: bulkShiftTemplate
    intent: Create or update many shift templates
    question: Can I create or update several shift templates in one call?
  - id: infoShiftTemplate
    intent: Get shift template field metadata
    question: Which fields and types does a shift template have?
  - id: predictShiftTemplate
    intent: Find a matching shift template
    question: Can I find an existing shift template that matches a partial payload?
  - id: searchShiftTemplate
    intent: Search shift templates
    question: How do I find shift templates by schedule?
  - id: getShiftTemplateById
    intent: Get a shift template
    question: What schedule and slots does a shift template have?
  phrasing_ops: 16
  slug: deputy-shifttemplate-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the SmsLog resource
  name: Deputy Sms Log API
  phrasing_intents:
  - id: listSmsLog
    intent: List SMS log records
    question: Which text messages have been sent through Deputy?
  - id: infoSmsLog
    intent: Describe the SMS log fields
    question: Which fields can I search or sort on in the SMS log?
  - id: predictSmsLog
    intent: Find an existing SMS log record
    question: Can I find an existing text message log by phone number and message?
  - id: searchSmsLog
    intent: Search the SMS log
    question: Can I find SMS log records that match a phone number and message?
  - id: getSmsLogById
    intent: Get one SMS log record
    question: What does a single text message log record contain?
  - id: getCommentsSmsLog
    intent: List comments on an SMS log
    question: What comments have been left on a text message log?
  - id: addCommentSmsLog
    intent: Comment on an SMS log
    question: Can I add a note to a text message log?
  - id: deleteCommentSmsLog
    intent: Delete a comment on an SMS log
    question: Can I remove a comment from a text message log?
  phrasing_ops: 10
  slug: deputy-smslog-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the State resource
  name: Deputy State API
  phrasing_intents:
  - id: listState
    intent: List states
    question: Which states exist in Deputy?
  - id: infoState
    intent: Describe the State resource
    question: What fields does the State resource have?
  - id: predictState
    intent: Find an existing state record
    question: Can I find an existing state before creating it?
  - id: searchState
    intent: Search states
    question: Can I search states by code?
  - id: getStateById
    intent: Get a state
    question: What are the details of one state?
  - id: getCommentsState
    intent: List comments on a state
    question: What comments have been left on a state?
  - id: addCommentState
    intent: Comment on a state
    question: Can I leave a comment on a state?
  - id: deleteCommentState
    intent: Delete a comment on a state
    question: Can I delete a comment on a state?
  phrasing_ops: 10
  slug: deputy-state-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the StressProfile resource
  name: Deputy Stress Profile API
  phrasing_intents:
  - id: listStressProfile
    intent: List stress profiles
    question: Which stress profiles are set up for my roster?
  - id: createStressProfile
    intent: Create a stress profile (legacy POST)
    question: Is there an older POST endpoint for creating stress profiles?
  - id: createOrReplaceStressProfile
    intent: Create a stress profile
    question: How do I create a stress profile with a maximum shift length?
  - id: bulkStressProfile
    intent: Bulk create or update stress profiles
    question: Can I create many stress profiles in one request?
  - id: infoStressProfile
    intent: Get stress profile field metadata
    question: Which fields can I query on stress profiles?
  - id: predictStressProfile
    intent: Find an existing stress profile
    question: Can I find the closest existing stress profile for a partial payload?
  - id: searchStressProfile
    intent: Search stress profiles
    question: How do I find stress profiles matching a search?
  - id: getStressProfileById
    intent: Get a stress profile
    question: What are the settings of one stress profile?
  phrasing_ops: 16
  slug: deputy-stressprofile-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Swaps API from Deputy — 6 operation(s) for swaps.
  name: Deputy Swaps API
  phrasing_intents:
  - id: ShiftSwapV2Controller_getPendingApproval
    intent: List shift swaps pending approval
    question: Which shift swaps are waiting for my approval?
  - id: ShiftSwapV2Controller_confirm
    intent: Confirm and execute shift swaps
    question: How do I swap two employees between shifts?
  - id: ShiftSwapV2Controller_decline
    intent: Decline pending shift swaps
    question: How do I turn down a shift swap request?
  - id: ShiftSwapV2Controller_recommend
    intent: Get shift swap recommendations
    question: Who could swap shifts with a given employee?
  - id: ShiftSwapV2Controller_getPendingDetails
    intent: Get pending swap requests for a shift
    question: What swap requests are pending for one shift?
  - id: MeV2Controller_getPendingSwapShifts
    intent: List my pending shift swaps
    question: Which shift swaps am I waiting on?
  phrasing_ops: 6
  slug: deputy-swaps-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the SystemUsageBalance resource
  name: Deputy System Usage Balance API
  phrasing_intents:
  - id: listSystemUsageBalance
    intent: List system usage balance records
    question: What system usage balance records do I have access to?
  - id: infoSystemUsageBalance
    intent: Get system usage balance field metadata
    question: Which fields can I query on system usage balance?
  - id: predictSystemUsageBalance
    intent: Find an existing system usage balance record
    question: How do I find the existing system usage balance record for a partial entry?
  - id: searchSystemUsageBalance
    intent: Search system usage balance records
    question: Can I search system usage balance by a field value?
  - id: getSystemUsageBalanceById
    intent: Get a system usage balance record
    question: What are the details of one system usage balance record?
  - id: getCommentsSystemUsageBalance
    intent: List comments on a system usage balance record
    question: What comments have been left on a system usage balance record?
  - id: addCommentSystemUsageBalance
    intent: Comment on a system usage balance record
    question: How do I add a comment to a system usage balance record?
  - id: deleteCommentSystemUsageBalance
    intent: Delete a comment on a system usage balance record
    question: Can I remove a comment from a system usage balance record?
  phrasing_ops: 10
  slug: deputy-systemusagebalance-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the SystemUsageTracking resource
  name: Deputy System Usage Tracking API
  phrasing_intents:
  - id: listSystemUsageTracking
    intent: List system usage tracking records
    question: Which system usage tracking records can I see?
  - id: infoSystemUsageTracking
    intent: Get field metadata for usage tracking
    question: Which fields and types does system usage tracking have?
  - id: predictSystemUsageTracking
    intent: Predict a matching usage tracking record
    question: Can I find an existing usage tracking record from a partial payload?
  - id: searchSystemUsageTracking
    intent: Search system usage tracking records
    question: Can I search usage tracking records by date or employee?
  - id: getSystemUsageTrackingById
    intent: Get a usage tracking record
    question: Can I fetch one system usage tracking record by id?
  - id: getCommentsSystemUsageTracking
    intent: List comments on a usage tracking record
    question: What comments have been left on a usage tracking record?
  - id: addCommentSystemUsageTracking
    intent: Comment on a usage tracking record
    question: Can I add a comment to a usage tracking record?
  - id: deleteCommentSystemUsageTracking
    intent: Delete a comment on a usage tracking record
    question: Can I delete a comment from a usage tracking record?
  phrasing_ops: 10
  slug: deputy-systemusagetracking-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/task/* endpoints
  name: Deputy Task API
  phrasing_intents:
  - id: my_task__get
    intent: List or get my tasks
    question: What tasks have I been assigned?
  - id: my_task__post
    intent: Create or update my tasks
    question: How do I create a new task for myself?
  - id: my_task__completed_get
    intent: List my completed tasks
    question: Which of my tasks have I finished?
  - id: my_task__completed_post
    intent: Mark one of my tasks as completed
    question: How do I tick off the task I just finished?
  - id: my_task__department_get
    intent: List tasks by department
    question: What tasks are assigned to a department?
  - id: my_task__department_post
    intent: Assign tasks to a department
    question: How do I assign a task to a department?
  - id: my_task__department_date_get
    intent: List department tasks for a date
    question: What tasks are assigned to a department on a given day?
  - id: my_task__department_date_post
    intent: Assign department tasks for a date
    question: How do I assign tasks to a department for a specific day?
  phrasing_ops: 69
  slug: deputy-task-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TaskGroup resource
  name: Deputy Task Group API
  phrasing_intents:
  - id: listTaskGroup
    intent: List task groups
    question: What task groups exist in my Deputy account?
  - id: createTaskGroup
    intent: Create a task group (POST)
    question: How do I create a task group with a POST request?
  - id: createOrReplaceTaskGroup
    intent: Create a task group (PUT)
    question: How do I create a task group with a PUT request?
  - id: bulkTaskGroup
    intent: Create or update many task groups at once
    question: Can I create or update several task groups in one request?
  - id: infoTaskGroup
    intent: Get task group field metadata
    question: Which fields are queryable on task groups?
  - id: predictTaskGroup
    intent: Find an existing task group by partial data
    question: How do I find the existing task group that matches a partial record?
  - id: searchTaskGroup
    intent: Search task groups
    question: Can I search task groups by a field and sort the results?
  - id: getTaskGroupById
    intent: Get a task group by id
    question: What are the details of one task group?
  phrasing_ops: 16
  slug: deputy-taskgroup-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TaskGroupSetup resource
  name: Deputy Task Group Setup API
  phrasing_intents:
  - id: listTaskGroupSetup
    intent: List task group setup records
    question: Which task group setups are configured in my Deputy account?
  - id: createTaskGroupSetup
    intent: Create a task group setup
    question: How do I define a recurring task group setup for my workforce?
  - id: createOrReplaceTaskGroupSetup
    intent: Create or replace a task group setup
    question: How do I create a task group setup that tracks a recurring checklist?
  - id: bulkTaskGroupSetup
    intent: Create or update task group setups in bulk
    question: Can I create many task group setups at once?
  - id: infoTaskGroupSetup
    intent: Get task group setup field metadata
    question: Which fields can I query on task group setups?
  - id: predictTaskGroupSetup
    intent: Find an existing task group setup by partial data
    question: Can I find the existing task group setup that matches a partial payload?
  - id: searchTaskGroupSetup
    intent: Search task group setups
    question: How do I find task group setups by name or key?
  - id: getTaskGroupSetupById
    intent: Get a task group setup
    question: What are the details of one task group setup?
  phrasing_ops: 16
  slug: deputy-taskgroupsetup-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TaskOpunitConfig resource
  name: Deputy Task Opunit Config API
  phrasing_intents:
  - id: listTaskOpunitConfig
    intent: List task opunit configurations
    question: Which task opunit configurations exist in Deputy?
  - id: infoTaskOpunitConfig
    intent: Get field metadata for task opunit configs
    question: What fields and types does a task opunit config record have?
  - id: predictTaskOpunitConfig
    intent: Find an existing task opunit config
    question: Can I find an existing task opunit config before creating one?
  - id: searchTaskOpunitConfig
    intent: Search task opunit configurations
    question: How do I search task opunit configurations by setup or schedule?
  - id: getTaskOpunitConfigById
    intent: Get a task opunit configuration
    question: What setup, group and schedule does a task opunit config use?
  - id: getCommentsTaskOpunitConfig
    intent: List comments on a task opunit config
    question: What comments have been left on a task opunit config?
  - id: addCommentTaskOpunitConfig
    intent: Comment on a task opunit config
    question: Can I add a comment to a task opunit config?
  - id: deleteCommentTaskOpunitConfig
    intent: Delete a comment on a task opunit config
    question: Can I delete a comment from a task opunit config?
  phrasing_ops: 10
  slug: deputy-taskopunitconfig-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TaskSetup resource
  name: Deputy Task Setup API
  phrasing_intents:
  - id: listTaskSetup
    intent: List task setup records
    question: What task setup records do I have access to?
  - id: createTaskSetup
    intent: Create a task setup record
    question: How do I add a new task setup record to a group?
  - id: createOrReplaceTaskSetup
    intent: Create a task setup record
    question: How do I create a task setup record with a given question and yes/no actions?
  - id: bulkTaskSetup
    intent: Create or update many task setup records
    question: Can I create or update several task setup records in one request?
  - id: infoTaskSetup
    intent: Get task setup field metadata
    question: Which fields and types exist on task setup records?
  - id: predictTaskSetup
    intent: Find an existing task setup record
    question: Can I find an existing task setup record before creating a new one?
  - id: searchTaskSetup
    intent: Search task setup records
    question: How do I search task setup records by question or group?
  - id: getTaskSetupById
    intent: Get a task setup record
    question: What question and yes/no actions does a task setup record have?
  phrasing_ops: 16
  slug: deputy-tasksetup-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Team resource
  name: Deputy Team API
  phrasing_intents:
  - id: listTeam
    intent: List teams
    question: Which teams can I see in Deputy?
  - id: createTeam
    intent: Create a team with a POST
    question: Can I create a team with a POST request?
  - id: createOrReplaceTeam
    intent: Create a team with a PUT
    question: How do I create a team with a full PUT body?
  - id: bulkTeam
    intent: Create or update many teams at once
    question: Can I create or update several teams in one request?
  - id: infoTeam
    intent: Get team field metadata
    question: Which fields and associations exist on the team resource?
  - id: predictTeam
    intent: Find an existing team by partial data
    question: How do I find an existing team before creating one?
  - id: searchTeam
    intent: Search teams
    question: How do I find teams by name or leader?
  - id: getTeamById
    intent: Get a team by id
    question: How do I look up one team by its id?
  phrasing_ops: 16
  slug: deputy-team-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Tenant User Referral API API from Deputy — 1 operation(s) for tenant user referral api.
  name: Deputy Tenant User Referral API
  phrasing_intents:
  - id: ReferralV2Controller_getReferralUrls
    intent: Get user referral URLs
    question: What referral links can I share with new users?
  phrasing_ops: 1
  slug: deputy-tenant-user-referral-api-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/timesheet/* endpoints
  name: Deputy Timesheet API
  phrasing_intents:
  - id: my_timesheet__approve_allow_numoftimesheetstoapprove__get
    intent: Approve a batch of timesheets
    question: How do I approve a set of timesheets in one go?
  - id: my_timesheet__setup_post
    intent: Set up a timesheet for an employee
    question: How do I set up a timesheet for an employee?
  - id: my_timesheet__starttimestamp_starttimestamp_get
    intent: Get timesheets from a start timestamp
    question: How do I see timesheets that start on or after a given timestamp?
  - id: my_timesheet__starttimestamp_starttimestamp_reverse_reverse_limit_limit_get
    intent: Get timesheets from a start timestamp
    question: How do I get timesheets from a start timestamp in reverse order?
  - id: my_timesheet__id_details_get
    intent: Get a timesheet's details
    question: How do I see the full details of one timesheet?
  - id: my_timesheet__id_history_get
    intent: Get a timesheet's history
    question: How do I see the history of changes made to a timesheet?
  - id: my_timesheet__id_setup_get
    intent: Get a timesheet's setup
    question: How do I see the setup configuration of a timesheet?
  - id: my_timesheet__startorend_post
    intent: Record a timesheet start or end
    question: How do I record a timesheet start or end?
  phrasing_ops: 32
  slug: deputy-timesheet-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheet Approval API from Deputy — 31 operation(s) for timesheet approval.
  name: Deputy Timesheet Approval API
  phrasing_intents:
  - id: TsaConfigAndPermissionV2Controller_getConfigAndPermission
    intent: Check my timesheet permissions
    question: Which timesheet permissions and config do I have?
  - id: TsaV2Controller_getEmployeesForStatusGrouping
    intent: List employees by timesheet status
    question: Which employees have pending timesheets to review?
  - id: TsaV2Controller_createTimesheet
    intent: Create a timesheet
    question: How do I create a timesheet for a roster?
  - id: TsaV2Controller_getApplicableRangeSummary
    intent: Summarize timesheets for a date range
    question: What hours and pay apply to a timesheet over a date range?
  - id: TsaV2Controller_approveTimesheet
    intent: Approve a timesheet (pay and time)
    question: How do I approve a timesheet and override its pay returns?
  - id: TsaV2Controller_approveRoster
    intent: Approve a roster (async)
    question: Can I approve a roster asynchronously?
  - id: TsaV2Controller_approveRosterSync
    intent: Approve a roster (sync)
    question: Can I approve a roster and wait for it to finish?
  - id: TsaV2Controller_approveTimesheetSync
    intent: Approve a timesheet (sync)
    question: Can I approve a timesheet and wait for it to finish?
  phrasing_ops: 31
  slug: deputy-timesheet-approval-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheet Attestation API from Deputy — 4 operation(s) for timesheet attestation.
  name: Deputy Timesheet Attestation API
  phrasing_intents:
  - id: TsaV2Controller_cancelDisputeAttestation
    intent: Cancel a dispute on a timesheet
    question: How do I withdraw a dispute on a timesheet?
  - id: TsaV2Controller_confirmAttestation
    intent: Confirm a timesheet attestation
    question: How do I confirm a timesheet has been checked?
  - id: TsaV2Controller_disputeAttestation
    intent: Dispute a timesheet attestation
    question: How do I dispute a timesheet I don't agree with?
  - id: TsaV2Controller_resolveDisputedAttestation
    intent: Resolve a disputed timesheet
    question: How do I resolve a disputed timesheet?
  phrasing_ops: 4
  slug: deputy-timesheet-attestation-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheet Batch Forecast API from Deputy — 1 operation(s) for timesheet batch forecast.
  name: Deputy Timesheet Batch Forecast API
  phrasing_intents:
  - id: TsaV2Controller_batchForecastTimesheet
    intent: Forecast time for several timesheets
    question: Can I trigger a forecast for many timesheets at once?
  phrasing_ops: 1
  slug: deputy-timesheet-batch-forecast-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheet Export API from Deputy — 4 operation(s) for timesheet export.
  name: Deputy Timesheet Export API
  phrasing_intents:
  - id: TsaV2Controller_markAsPaid
    intent: Mark a timesheet as paid
    question: Can I mark a timesheet as paid?
  - id: TsaV2Controller_markAsUnpaid
    intent: Mark a timesheet as unpaid
    question: How do I mark a timesheet as unpaid?
  - id: TsaV2Controller_batchMarkAsPaid
    intent: Mark several timesheets as paid
    question: How do I mark a batch of timesheets as paid?
  - id: TsaV2Controller_batchMarkAsUnpaid
    intent: Mark several timesheets as unpaid
    question: How do I mark a batch of timesheets as unpaid?
  phrasing_ops: 4
  slug: deputy-timesheet-export-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheet Export List Timesheets API from Deputy — 1 operation(s) for timesheet export list timesheets.
  name: Deputy Timesheet Export List Timesheets API
  phrasing_intents:
  - id: TimesheetsV2Controller_listByExportId
    intent: List timesheets in a timesheet export
    question: Which timesheets were included in a particular timesheet export?
  phrasing_ops: 1
  slug: deputy-timesheet-export-list-timesheets-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheet Get Pay Return Rates API from Deputy — 1 operation(s) for timesheet get pay return rates.
  name: Deputy Timesheet Get Pay Return Rates API
  phrasing_intents:
  - id: TsaV2Controller_getPayReturnRates
    intent: Get pay return rates for a timesheet
    question: What are the pay return rates for a timesheet?
  phrasing_ops: 1
  slug: deputy-timesheet-get-pay-return-rates-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheet Get Pay Suggestion API from Deputy — 1 operation(s) for timesheet get pay suggestion.
  name: Deputy Timesheet Get Pay Suggestion API
  phrasing_intents:
  - id: TsaV2Controller_getPaySuggestion
    intent: Get a pay suggestion for a timesheet
    question: What is the suggested pay amount for a timesheet?
  phrasing_ops: 1
  slug: deputy-timesheet-get-pay-suggestion-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TimesheetExport resource
  name: Deputy Timesheet Export API
  phrasing_intents:
  - id: listTimesheetExport
    intent: List timesheet export records
    question: Which timesheet export records can I see?
  - id: infoTimesheetExport
    intent: Get field metadata for timesheet exports
    question: Which fields can I search on when exporting timesheets?
  - id: predictTimesheetExport
    intent: Predict a matching timesheet export
    question: Can I find an existing timesheet export before creating one?
  - id: searchTimesheetExport
    intent: Search timesheet export records
    question: How do I find timesheet exports for a pay period?
  - id: getTimesheetExportById
    intent: Get a timesheet export record
    question: What does one timesheet export record contain?
  - id: getCommentsTimesheetExport
    intent: List comments on a timesheet export
    question: What comments have been left on a timesheet export?
  - id: addCommentTimesheetExport
    intent: Comment on a timesheet export
    question: Can I add a comment to a timesheet export?
  - id: deleteCommentTimesheetExport
    intent: Delete a comment on a timesheet export
    question: Can I remove a comment from a timesheet export?
  phrasing_ops: 16
  slug: deputy-timesheetexport-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TimesheetPayForecast resource
  name: Deputy Timesheet Pay Forecast API
  phrasing_intents:
  - id: listTimesheetPayForecast
    intent: List pay forecasts for timesheets
    question: Which pay forecasts are set up for a given timesheet?
  - id: createTimesheetPayForecast
    intent: Create a timesheet pay forecast
    question: Can I add a new pay forecast for a timesheet?
  - id: createOrReplaceTimesheetPayForecast
    intent: Create or replace a timesheet pay forecast
    question: How do I create a pay forecast for a timesheet and pay rule?
  - id: bulkTimesheetPayForecast
    intent: Create or update many timesheet pay forecasts
    question: Can I create or update several timesheet pay forecasts in one request?
  - id: infoTimesheetPayForecast
    intent: Get field metadata for pay forecasts
    question: Which fields and associations does the timesheet pay forecast resource have?
  - id: predictTimesheetPayForecast
    intent: Find an existing pay forecast
    question: Can I find the existing pay forecast for a timesheet and pay rule before creating one?
  - id: searchTimesheetPayForecast
    intent: Search timesheet pay forecasts
    question: Can I search pay forecasts by timesheet or pay rule?
  - id: getTimesheetPayForecastById
    intent: Get a timesheet pay forecast
    question: What value and cost does a specific timesheet pay forecast have?
  phrasing_ops: 16
  slug: deputy-timesheetpayforecast-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TimesheetPayReturn resource
  name: Deputy Timesheet Pay Return API
  phrasing_intents:
  - id: listTimesheetPayReturn
    intent: List timesheet pay return records
    question: Which pay return records have been posted for a timesheet?
  - id: createTimesheetPayReturn
    intent: Record a pay return on a timesheet
    question: Can I record that a worker was paid back hours on their timesheet?
  - id: createOrReplaceTimesheetPayReturn
    intent: Create or replace a timesheet pay return
    question: How do I create a pay return record for a timesheet?
  - id: bulkTimesheetPayReturn
    intent: Create or update many timesheet pay returns
    question: Can I create or update several timesheet pay return records at once?
  - id: infoTimesheetPayReturn
    intent: Get field metadata for timesheet pay returns
    question: Which fields and associations does the timesheet pay return resource have?
  - id: predictTimesheetPayReturn
    intent: Find an existing timesheet pay return
    question: Can I find the existing pay return record that matches a timesheet and pay rule?
  - id: searchTimesheetPayReturn
    intent: Search timesheet pay return records
    question: Can I search pay return records by timesheet or pay rule?
  - id: getTimesheetPayReturnById
    intent: Get a timesheet pay return
    question: What pay rule and value does a specific pay return record have?
  phrasing_ops: 16
  slug: deputy-timesheetpayreturn-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TimesheetPayReturnDetail resource
  name: Deputy Timesheet Pay Return Detail API
  phrasing_intents:
  - id: listTimesheetPayReturnDetail
    intent: List timesheet pay return details
    question: How do I see pay return details for timesheets I'm allowed to see?
  - id: infoTimesheetPayReturnDetail
    intent: Describe pay return detail fields
    question: What fields and types does pay return detail have?
  - id: predictTimesheetPayReturnDetail
    intent: Find an existing pay return detail line
    question: Can I find an existing pay return detail line before creating one?
  - id: searchTimesheetPayReturnDetail
    intent: Search pay return detail lines
    question: How do I search pay return detail lines?
  - id: getTimesheetPayReturnDetailById
    intent: Get a pay return detail line
    question: What pay rate and level does a pay return detail line have?
  - id: getCommentsTimesheetPayReturnDetail
    intent: List comments on a pay return detail line
    question: What comments have been left on a pay return detail line?
  - id: addCommentTimesheetPayReturnDetail
    intent: Comment on a pay return detail line
    question: Can I add a comment to a pay return detail line?
  - id: deleteCommentTimesheetPayReturnDetail
    intent: Delete a comment on a pay return detail line
    question: Can I delete a comment on a pay return detail line?
  phrasing_ops: 10
  slug: deputy-timesheetpayreturndetail-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The TimesheetQuestionRemediation API from Deputy — 3 operation(s) for timesheetquestionremediation.
  name: Deputy Timesheet Question Remediation API
  phrasing_intents:
  - id: TimesheetQuestionRemediationV2Controller_getDataPack
    intent: Get the CSV of timesheet question remediation data
    question: Where is the CSV file with timesheet questions that need remediation?
  - id: TimesheetQuestionRemediationV2Controller_TriggerTimesheetQuestionRemediationPayRecalculation
    intent: Recalculate pay for remediated timesheet questions
    question: How do I recalculate pay for shifts with remediation questions?
  - id: TimesheetQuestionRemediationV2Controller_GetTimesheetQuestionRemediationStatus
    intent: Check the timesheet question remediation status
    question: Has the timesheet question remediation run finished?
  phrasing_ops: 3
  slug: deputy-timesheetquestionremediation-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheets API from Deputy — 12 operation(s) for timesheets.
  name: Deputy Timesheets API
  phrasing_intents:
  - id: Stopanemployeestimesheet(ClockOff)
    intent: Clock an employee off their timesheet
    question: How do I clock an employee off their timesheet and record their meal break?
  - id: Pauseorunpauseemployeestimesheet(takeabreak/finishbreak)
    intent: Pause or resume an employee's timesheet break
    question: Can I pause an employee's timesheet while they take a break?
  - id: Startanemployeestimesheet(ClockOn)
    intent: Clock an employee on their timesheet
    question: How do I clock an employee in for a shift?
  - id: Viewatimesheetbyid
    intent: View a timesheet by ID
    question: What hours and breaks are on a specific timesheet?
  - id: TimesheetsV2Controller_list
    intent: List timesheets
    question: Which timesheets have been clocked in for an employee?
  - id: TimesheetsV2Controller_create
    intent: Create a timesheet
    question: How do I create a timesheet for an employee?
  - id: TimesheetsV2Controller_get
    intent: Get a timesheet
    question: What are the hours and comments on a specific timesheet?
  - id: TimesheetsV2Controller_delete
    intent: Delete a timesheet
    question: Can I delete a timesheet I created by mistake?
  phrasing_ops: 15
  slug: deputy-timesheets-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Timesheets Export API from Deputy — 1 operation(s) for timesheets export.
  name: Deputy Timesheets Export API
  phrasing_intents:
  - id: TimesheetsV2Controller_export
    intent: Export timesheets
    question: Can I export timesheets for a date range?
  phrasing_ops: 1
  slug: deputy-timesheets-export-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/todo/* endpoints
  name: Deputy Todo API
  phrasing_intents:
  - id: my_todo__get
    intent: List my todo items
    question: What todo items have I been assigned?
  - id: my_todo__post
    intent: Create or update my todo items
    question: How do I mark a todo item as done?
  - id: my_todo__todoid_delete
    intent: Delete a todo item
    question: How do I remove a todo item from my list?
  phrasing_ops: 3
  slug: deputy-todo-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/token/* endpoints
  name: Deputy Token API
  phrasing_intents:
  - id: my_token__get
    intent: List or get my API token
    question: What API token is my employee account currently using?
  - id: my_token__stridortoken_delete
    intent: Revoke my API token
    question: How do I revoke the API token my employee account uses?
  phrasing_ops: 2
  slug: deputy-token-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/training/* endpoints
  name: Deputy Training API
  phrasing_intents:
  - id: my_training__get
    intent: List my training
    question: What training do I have assigned?
  phrasing_ops: 1
  slug: deputy-training-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TrainingModule resource
  name: Deputy Training Module API
  phrasing_intents:
  - id: listTrainingModule
    intent: List training modules
    question: What training modules are available to me?
  - id: createTrainingModule
    intent: Create a training module
    question: How do I add a new training module for staff?
  - id: createOrReplaceTrainingModule
    intent: Create or replace a training module
    question: How do I create a training module record?
  - id: bulkTrainingModule
    intent: Create or update many training modules
    question: Can I create or update several training modules in one call?
  - id: infoTrainingModule
    intent: Get training module field metadata
    question: Which fields can I query on training modules?
  - id: predictTrainingModule
    intent: Find an existing training module
    question: Can I find an existing training module before creating one?
  - id: searchTrainingModule
    intent: Search training modules
    question: How do I search training modules by title?
  - id: getTrainingModuleById
    intent: Get a training module
    question: How do I look up one training module by id?
  phrasing_ops: 16
  slug: deputy-trainingmodule-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the TrainingRecord resource
  name: Deputy Training Record API
  phrasing_intents:
  - id: listTrainingRecord
    intent: List training records
    question: Which training records have employees completed?
  - id: createTrainingRecord
    intent: Record an employee's training
    question: How do I record that an employee completed a training module?
  - id: createOrReplaceTrainingRecord
    intent: Create or replace a training record
    question: How do I add a training record for an employee?
  - id: bulkTrainingRecord
    intent: Bulk create or update training records
    question: Can I import many training records at once?
  - id: infoTrainingRecord
    intent: Get training record field metadata
    question: Which fields can I search on for training records?
  - id: predictTrainingRecord
    intent: Find an existing training record
    question: Can I find the training record that matches an employee and module?
  - id: searchTrainingRecord
    intent: Search training records
    question: Which employees have completed a given training module?
  - id: getTrainingRecordById
    intent: Get a training record
    question: What module and date are on a specific training record?
  phrasing_ops: 16
  slug: deputy-trainingrecord-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/unavail/* endpoints
  name: Deputy Unavail API
  phrasing_intents:
  - id: my_unavail__post
    intent: Record my own unavailability
    question: How do I record a time off block on my own availability?
  - id: my_unavail__startdate_enddate__get
    intent: Get my unavailability for a period
    question: What time off have I recorded for a given week?
  - id: my_unavail__unavailid_put
    intent: Update my own unavailability
    question: How do I edit an unavailability block I created?
  - id: my_unavail__unavailid_delete
    intent: Delete my own unavailability
    question: How do I remove a time off block I recorded?
  - id: supervise_unavail__post
    intent: Record an employee's unavailability
    question: How do I record a staff member's time off?
  - id: supervise_unavail__intemployeeid__get
    intent: Get an employee's unavailability
    question: What time off has a staff member recorded?
  - id: supervise_unavail__unavailid_put
    intent: Edit an unavailability record
    question: Where can I edit an existing staff unavailability record?
  - id: supervise_unavail__unavailid_delete
    intent: Delete an unavailability record
    question: How do I delete a staff unavailability record?
  phrasing_ops: 8
  slug: deputy-unavail-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Update a Flag Record API from Deputy — 1 operation(s) for update a flag record.
  name: Deputy Update a Flag Record API
  phrasing_intents:
  - id: FlagRecordV2Controller_put
    intent: Update a flag record
    question: How do I change the details of an existing flag record?
  phrasing_ops: 1
  slug: deputy-update-a-flag-record-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The User API from Deputy — 1 operation(s) for user.
  name: Deputy User API
  phrasing_intents:
  - id: UserV2Controller_EmailLoginLink
    intent: Email a login link to a user
    question: How do I send a magic login link to a staff member by email?
  phrasing_ops: 1
  slug: deputy-user-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The User info API from Deputy — 1 operation(s) for user info.
  name: Deputy User info API
  phrasing_intents:
  - id: UserInfoV2Controller_get
    intent: Get the current user's info
    question: Which user is my access token signed in as?
  phrasing_ops: 1
  slug: deputy-user-info-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The User SSO Link API from Deputy — 1 operation(s) for user sso link.
  name: Deputy User SSO Link API
  phrasing_intents:
  - id: UserSSOTokenWithPKCEV2Controller_get
    intent: Generate a PKCE SSO token
    question: How do I get a single-use SSO token protected by PKCE for my user?
  phrasing_ops: 1
  slug: deputy-user-sso-link-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Weather API from Deputy — 1 operation(s) for weather.
  name: Deputy Weather API
  phrasing_intents:
  - id: WeatherV2Controller_getLocationDailyAggregated
    intent: Get daily weather for a location
    question: What was the daily weather like for a location over a date range?
  phrasing_ops: 1
  slug: deputy-weather-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the Webhook resource
  name: Deputy Webhook API
  phrasing_intents:
  - id: listWebhook
    intent: List webhook subscriptions
    question: Which webhooks are subscribed to a given topic?
  - id: createWebhook
    intent: Create a webhook for resource events
    question: How do I send resource change events to my server by webhook?
  - id: createOrReplaceWebhook
    intent: Create or replace a webhook subscription
    question: How do I create a webhook that posts to a URL when a record changes?
  - id: bulkWebhook
    intent: Create or update many webhooks at once
    question: Can I create or update several webhooks in a single request?
  - id: infoWebhook
    intent: Get webhook field metadata
    question: Which fields can I query on webhook subscriptions?
  - id: predictWebhook
    intent: Find an existing webhook for a payload
    question: Can I find the existing webhook subscription that matches a partial payload?
  - id: searchWebhook
    intent: Search webhook subscriptions
    question: Can I search webhook subscriptions by topic or address?
  - id: getWebhookById
    intent: Get a webhook subscription
    question: What topic and address does a specific webhook subscription have?
  phrasing_ops: 16
  slug: deputy-webhook-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: The Webhook Triggers API from Deputy — 2 operation(s) for webhook triggers.
  name: Deputy Webhook Triggers API
  phrasing_intents:
  - id: WebhookTriggerV2Controller_trigger
    intent: Trigger a webhook for an entity
    question: How do I fire a webhook for a single employee or location?
  - id: WebhookTriggerV2Controller_triggerBulk
    intent: Trigger many webhooks at once
    question: Can I send several webhook requests in one call?
  phrasing_ops: 2
  slug: deputy-webhook-triggers-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: V1 /my/widget/* endpoints
  name: Deputy Widget API
  phrasing_intents:
  - id: my_widget__info_get
    intent: Get my widget info
    question: What does my widget currently report about itself?
  - id: my_widget__run_get
    intent: Run my widget
    question: How do I run my widget?
  - id: my_widget__run_widgetid_get
    intent: Run a widget
    question: How do I run a widget by its ID?
  phrasing_ops: 3
  slug: deputy-widget-api
- baseURL: https://{install}.{geo}.deputy.com/api/v1
  baseurl_source: declared
  description: Operations on the CustomField resource
  name: Deputy Custom Field API
  phrasing_intents:
  - id: listCustomField
    intent: List custom fields
    question: Which custom fields are defined on a resource?
  - id: createCustomField
    intent: Create a custom field
    question: How do I add a new custom field to a resource?
  - id: createOrReplaceCustomField
    intent: Create or replace a custom field
    question: How do I create a custom field on a resource?
  - id: bulkCustomField
    intent: Create or update many custom fields at once
    question: Can I create or update several custom fields in one request?
  - id: infoCustomField
    intent: Get custom field metadata
    question: What field types and associations exist for a resource's custom fields?
  - id: predictCustomField
    intent: Find an existing custom field by partial details
    question: Can I find an existing custom field before creating a duplicate?
  - id: searchCustomField
    intent: Search custom fields
    question: How do I find custom fields whose name contains a word?
  - id: getCustomFieldById
    intent: Get a custom field
    question: What type and API name does a custom field have?
  phrasing_ops: 16
  slug: deputy-custom-field-api
artifact_total: 547
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deputy.com/terms
- group: commercial
  href: https://artifacts.apis.io/deputy/finops/deputy-finops.yml
  title: ''
  type: FinOps
  url: finops/deputy-finops.yml
- group: agent
  href: https://artifacts.apis.io/deputy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deputy/conventions/deputy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deputy-conventions.yml
- group: other
  href: https://artifacts.apis.io/deputy/overlays/deputy-access-management-employee-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deputy-access-management-employee-api-phrasing-overlay.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.deputy.com/
- group: commercial
  href: https://artifacts.apis.io/deputy/plans/deputy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deputy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/deputy/capabilities/deputy-capability-edges.yml
  title: Deputy Business Capability Map
  type: CapabilityMap
  url: capabilities/deputy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/deputy/agentic-access/deputy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deputy-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/deputy/rules/deputy-rules.yml
  title: ''
  type: Spectral
  url: rules/deputy-rules.yml
- group: design
  href: https://artifacts.apis.io/deputy/json-ld/deputy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deputy-context.jsonld
- group: design
  href: https://artifacts.apis.io/deputy/vocabulary/deputy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deputy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deputy/data-model/deputy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deputy-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.deputy.com/
- group: design
  href: https://artifacts.apis.io/deputy/errors/deputy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deputy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deputy/conformance/deputy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deputy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deputy/llms/deputy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deputy-llms.txt
- group: auth
  href: https://artifacts.apis.io/deputy/well-known/deputy-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deputy-status-security.txt
- group: auth
  href: https://artifacts.apis.io/deputy/well-known/deputy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deputy-security.txt
- group: agent
  href: https://artifacts.apis.io/deputy/well-known/deputy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deputy-well-known.yml
- group: other
  href: https://artifacts.apis.io/deputy/hosts/deputy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deputy-hosts.yml
- group: build
  href: https://artifacts.apis.io/deputy/integrations/deputy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deputy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deputy/vendors/deputy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deputy-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.deputy.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.deputy.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.deputy.com/about/leadership
- group: auth
  href: https://artifacts.apis.io/deputy/scopes/deputy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/deputy-scopes.yml
- group: auth
  href: https://artifacts.apis.io/deputy/authentication/deputy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deputy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deputy/security/deputy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deputy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deputy/security/deputy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deputy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deputy/security/deputy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deputy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deputy.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.deputy.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.deputy.com/docs/getting-started-with-the-deputy-api
- group: auth
  title: ''
  type: Authentication
  url: https://developer.deputy.com/docs/using-oauth-20
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deputy.com/pricing
- group: start
  title: ''
  type: Login
  url: https://once.deputy.com/login/
- group: operate
  title: ''
  type: Support
  url: https://help.deputy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.deputy.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deputy.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deputy.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deputydev
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/deputyapp
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.deputy.com/llms.txt
created: '2026-05-11'
description: Deputy is an API-first workforce management platform that handles employee scheduling, time and attendance tracking, timesheets, leave management, task delegation, and team communications for businesses with hourly workers. The platform integrates with payroll, HR, and point of sale systems and exposes most of its product surface area via a public REST API. The Deputy API uses OAuth 2.0 or permanent token authentication and provides JSON endpoints for employees, schedules, timesheets, locations, sales metrics, and more.
finops:
- has_sources: true
  method: derived
  name: Deputy Finops
  primary_unit: user
  service_category: ''
  slug: deputy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deputy.png
json_schemas:
- name: Request to create a new role
  property_count: 5
  slug: deputy-access-management-create-role-request
- name: Response for creating a role
  property_count: 3
  slug: deputy-access-management-create-role-response
- name: Response for deleting an employee role
  property_count: 1
  slug: deputy-access-management-delete-role-response
- name: Response to get an employee role
  property_count: 2
  slug: deputy-access-management-get-employee-role-response
- name: Response to get the privilege hierarchy
  property_count: 2
  slug: deputy-access-management-get-privilege-hierarchy-response
- name: Response for getting employees by role
  property_count: 3
  slug: deputy-access-management-list-employee-by-role-response
- name: Response to list the history of an employee role
  property_count: 2
  slug: deputy-access-management-list-employee-role-history-response
- name: Response to list all available roles
  property_count: 2
  slug: deputy-access-management-list-role-response
- name: AccountStatsGetPayCalendarCoverageResponse
  property_count: 2
  slug: deputy-account-stats-get-pay-calendar-coverage-response
- name: AccountStatsGetPayRateCoverageResponse
  property_count: 2
  slug: deputy-account-stats-get-pay-rate-coverage-response
- name: AddNewWorkplaceRequest
  property_count: 11
  slug: deputy-add-new-workplace-request
- name: AddanemployeeRequest
  property_count: 10
  slug: deputy-addanemployee-request
- name: AddleaveforaemployeeRequest
  property_count: 6
  slug: deputy-addleaveforaemployee-request
- name: Address
  property_count: 20
  slug: deputy-address
- name: AgreedHourAuditResponse
  property_count: 2
  slug: deputy-agreed-hour-audit-response
- name: AgreedHourBatchUpdateRequest
  property_count: 2
  slug: deputy-agreed-hour-batch-update-request
- name: AgreedHourBatchUpdateResponse
  property_count: 3
  slug: deputy-agreed-hour-batch-update-response
- name: AgreedHourDiffResponse
  property_count: 3
  slug: deputy-agreed-hour-diff-response
- name: AgreedHourPostResponse
  property_count: 3
  slug: deputy-agreed-hour-post-response
- name: AgreedHourSearchResponse
  property_count: 3
  slug: deputy-agreed-hour-search-response
- name: Get Area management by employee response
  property_count: 2
  slug: deputy-area-management-list-by-employee-id-response
- name: Batch Save Area Rate request
  property_count: 1
  slug: deputy-area-rate-batch-save-request
- name: Batch Save Area Rate response
  property_count: 2
  slug: deputy-area-rate-batch-save-response
- name: Get Area Rate response
  property_count: 3
  slug: deputy-area-rate-get-response
- name: Audit pay recalculation request
  property_count: 1
  slug: deputy-audit-pay-recalculation-pay-recalculation-request
- name: Audit pay recalculation response
  property_count: 2
  slug: deputy-audit-pay-recalculation-pay-recalculation-response
- name: AuthorizationCodeGenerateAuthorizationCodeForPartnerUserResponse
  property_count: 2
  slug: deputy-authorization-code-generate-authorization-code-for-partner-user-response
- name: AvailabilityDeleteResponse
  property_count: 1
  slug: deputy-availability-delete-response
- name: AvailabilityGetResponse
  property_count: 2
  slug: deputy-availability-get-response
- name: AvailabilityListRequestData
  property_count: 3
  slug: deputy-availability-list-request-data
- name: AvailabilityListResponse
  property_count: 2
  slug: deputy-availability-list-response
- name: BusinessDetailsGetBusinessDetailsResponse
  property_count: 2
  slug: deputy-business-details-get-business-details-response
- name: BusinessDetailsUpdateBusinessDetailsResponse
  property_count: 2
  slug: deputy-business-details-update-business-details-response
- name: BusinessSettingGetAllVisibleEmployeeRolesIncludeAdvisorResponse
  property_count: 2
  slug: deputy-business-setting-get-all-visible-employee-roles-include-advisor-response
- name: BusinessSettingGetAllVisibleEmployeeRolesResponse
  property_count: 2
  slug: deputy-business-setting-get-all-visible-employee-roles-response
- name: BusinessSettingGetEmployeeRoleIdsForPrivilegeNameResponse
  property_count: 2
  slug: deputy-business-setting-get-employee-role-ids-for-privilege-name-response
- name: BusinessSettingGetEmployeeRoleIDsWithTwoFAEnforcedResponse
  property_count: 2
  slug: deputy-business-setting-get-employee-role-ids-with-two-faenforced-response
- name: BusinessSettingGetSettingResponse
  property_count: 2
  slug: deputy-business-setting-get-setting-response
- name: BusinessSettingSaveSettingResponse
  property_count: 1
  slug: deputy-business-setting-save-setting-response
- name: BusinessSettingTemplateResponse
  property_count: 2
  slug: deputy-business-setting-template-response
- name: Category
  property_count: 9
  slug: deputy-category
- name: Comment
  property_count: 11
  slug: deputy-comment
- name: CompanyPeriod
  property_count: 12
  slug: deputy-company-period
- name: Company
  property_count: 20
  slug: deputy-company
- name: Get concurrent leave cap config response
  property_count: 2
  slug: deputy-concurrent-leave-cap-config-get-concurrent-leave-cap-config-response
- name: Contact
  property_count: 24
  slug: deputy-contact
- name: ContractListGetContractListResponse
  property_count: 4
  slug: deputy-contract-list-get-contract-list-response
- name: ContractPayRuleOrderingRequest
  property_count: 3
  slug: deputy-contract-pay-rule-ordering-request
- name: ContractUpdateDetail
  property_count: 6
  slug: deputy-contract-update-detail
- name: CopyRequestCopyRequestData
  property_count: 7
  slug: deputy-copy-request-copy-request-data
- name: Country
  property_count: 12
  slug: deputy-country
- name: CreateFileRequestCreateFileRequestBody
  property_count: 5
  slug: deputy-create-file-request-create-file-request-body
- name: CreateFileResponse
  property_count: 2
  slug: deputy-create-file-response
- name: CreateaDepartmentRequest
  property_count: 7
  slug: deputy-createa-department-request
- name: CreateamemoRequest
  property_count: 5
  slug: deputy-createamemo-request
- name: CustomAppData
  property_count: 13
  slug: deputy-custom-app-data
- name: CustomFieldData
  property_count: 133
  slug: deputy-custom-field-data
- name: CustomFieldsGetResponse
  property_count: 2
  slug: deputy-custom-fields-get-response
- name: EmbeddedReportsGetUsersByPermissionResponse
  property_count: 2
  slug: deputy-embedded-reports-get-users-by-permission-response
- name: EmbeddedReportsListHomeFolderWorkbooksResponse
  property_count: 2
  slug: deputy-embedded-reports-list-home-folder-workbooks-response
- name: EmbeddedReportsListSharedWithMeWorkbooksResponse
  property_count: 2
  slug: deputy-embedded-reports-list-shared-with-me-workbooks-response
- name: EmbeddedReportsRemoveSharedWorkbookAccessRequest
  property_count: 2
  slug: deputy-embedded-reports-remove-shared-workbook-access-request
- name: EmbeddedReportsUpdateTenantDataOnSigmaResponse
  property_count: 2
  slug: deputy-embedded-reports-update-tenant-data-on-sigma-response
- name: EmployeeAgreementAreaRate
  property_count: 11
  slug: deputy-employee-agreement-area-rate
- name: Create an employee agreement response
  property_count: 2
  slug: deputy-employee-agreement-create-response
- name: Delete an employee agreement response
  property_count: 1
  slug: deputy-employee-agreement-delete-response
- name: Get an employee agreement response
  property_count: 2
  slug: deputy-employee-agreement-get-response
- name: EmployeeAgreementHistory
  property_count: 20
  slug: deputy-employee-agreement-history
- name: Get list of employee agreement response
  property_count: 3
  slug: deputy-employee-agreement-list-response
- name: EmployeeAgreement
  property_count: 32
  slug: deputy-employee-agreement
- name: Update an employee agreement response
  property_count: 2
  slug: deputy-employee-agreement-update-response
- name: EmployeeAppraisal
  property_count: 13
  slug: deputy-employee-appraisal
- name: EmployeeAvailability
  property_count: 14
  slug: deputy-employee-availability
- name: EmployeeContractedHours
  property_count: 12
  slug: deputy-employee-contracted-hours
- name: EmployeeContractedHoursShift
  property_count: 16
  slug: deputy-employee-contracted-hours-shift
- name: EmployeeDataFixDataSetEffectiveDateRequest
  property_count: 1
  slug: deputy-employee-data-fix-data-set-effective-date-request
- name: EmployeeDataFixDataSetEffectiveDateResponse
  property_count: 1
  slug: deputy-employee-data-fix-data-set-effective-date-response
- name: EmployeeDataFixDataSyncEmployeeAgreementCompanyRequest
  property_count: 1
  slug: deputy-employee-data-fix-data-sync-employee-agreement-company-request
- name: input/output messages for workplace agreement sync
  property_count: 1
  slug: deputy-employee-data-fix-data-sync-workplace-agreement-request
- name: EmployeeDataFixDataUpdateWorkplaceAgreementRequest
  property_count: 1
  slug: deputy-employee-data-fix-data-update-workplace-agreement-request
- name: EmployeeDataFixDataUpdateWorkplaceAgreementResponse
  property_count: 2
  slug: deputy-employee-data-fix-data-update-workplace-agreement-response
- name: EmployeeHistory
  property_count: 24
  slug: deputy-employee-history
- name: EmployeeOnboardingCallbackStoreOnboardingIdRequestData
  property_count: 1
  slug: deputy-employee-onboarding-callback-store-onboarding-id-request-data
- name: EmployeeOnboardingCallbackStoreOnboardingIdResponse
  property_count: 2
  slug: deputy-employee-onboarding-callback-store-onboarding-id-response
- name: EmployeeOnboardingExportListEmployeesByDateRangeRequestData
  property_count: 3
  slug: deputy-employee-onboarding-export-list-employees-by-date-range-request-data
- name: EmployeeOnboardingExportListEmployeesByDateRangeResponse
  property_count: 2
  slug: deputy-employee-onboarding-export-list-employees-by-date-range-response
- name: EmployeeOnboardingExportOnboardingExportResponse
  property_count: 3
  slug: deputy-employee-onboarding-export-onboarding-export-response
- name: EmployeeOnboardingListOnboardingStatusResponse
  property_count: 2
  slug: deputy-employee-onboarding-list-onboarding-status-response
- name: EmployeeOnboardingUsageGetCountRemainingPromoUsagesResponse
  property_count: 2
  slug: deputy-employee-onboarding-usage-get-count-remaining-promo-usages-response
- name: EmployeePaycycleReturn
  property_count: 13
  slug: deputy-employee-paycycle-return
- name: EmployeePaycycle
  property_count: 22
  slug: deputy-employee-paycycle
- name: Get list of employee preferences response
  property_count: 3
  slug: deputy-employee-preferences-list-response
- name: Get employee profile response
  property_count: 2
  slug: deputy-employee-profile-get-response
- name: EmployeeProfileHistoryGetResponse
  property_count: 4
  slug: deputy-employee-profile-history-get-response
- name: Get list of employee profile response
  property_count: 3
  slug: deputy-employee-profile-list-response
- name: EmployeeProfileRetrieveEmployeeProfileByIdsAndCustomFiltersRequest
  property_count: 7
  slug: deputy-employee-profile-retrieve-employee-profile-by-ids-and-custom-filters-request
- name: EmployeeProfileRetrieveEmployeeProfileByIdsAndCustomFiltersResponse
  property_count: 3
  slug: deputy-employee-profile-retrieve-employee-profile-by-ids-and-custom-filters-response
- name: EmployeeRateGetEmployeeRateByContractResponse
  property_count: 3
  slug: deputy-employee-rate-get-employee-rate-by-contract-response
- name: EmployeeRole
  property_count: 10
  slug: deputy-employee-role
- name: EmployeeSalaryOpunitCosting
  property_count: 15
  slug: deputy-employee-salary-opunit-costing
- name: Employee
  property_count: 49
  slug: deputy-employee
- name: AggregateResponse
  property_count: 2
  slug: deputy-employee-sentiment-aggregate-response
- name: CheckResponse
  property_count: 2
  slug: deputy-employee-sentiment-check-response
- name: Create an employee sentiment response
  property_count: 2
  slug: deputy-employee-sentiment-create-response
- name: GetSettingsResponse is the response for getting shift pulse settings
  property_count: 2
  slug: deputy-employee-sentiment-get-settings-response
- name: Get weekly employee sentiment aggregated response
  property_count: 2
  slug: deputy-employee-sentiment-get-weekly-aggregated-response
- name: Get an employee standard day hours response
  property_count: 2
  slug: deputy-employee-standard-day-get-response
- name: EmployeeWorkplace
  property_count: 15
  slug: deputy-employee-workplace
- name: List of employee IDs to get shift statuses for
  property_count: 1
  slug: deputy-employees-shift-status-get-statuses-request-data
- name: Represents the response object displayed to the client
  property_count: 2
  slug: deputy-employees-shift-status-get-statuses-response
- name: Get employment condition response
  property_count: 2
  slug: deputy-employment-condition-get-response
- name: Get list of employment conditions response
  property_count: 2
  slug: deputy-employment-condition-list-response
- name: EmploymentCondition
  property_count: 19
  slug: deputy-employment-condition
- name: EmploymentContractConfig
  property_count: 10
  slug: deputy-employment-contract-config
- name: EmploymentContractLeaveRules
  property_count: 16
  slug: deputy-employment-contract-leave-rules
- name: EmploymentContract
  property_count: 26
  slug: deputy-employment-contract
- name: Event
  property_count: 11
  slug: deputy-event
- name: FlagRecordGetResponse
  property_count: 2
  slug: deputy-flag-record-get-response
- name: FlagRecordListResponse
  property_count: 2
  slug: deputy-flag-record-list-response
- name: FlagRecordToggleByTagResponse
  property_count: 2
  slug: deputy-flag-record-toggle-by-tag-response
- name: GenericReportCreateRequestData
  property_count: 5
  slug: deputy-generic-report-create-request-data
- name: GenericReportCreateResponse
  property_count: 1
  slug: deputy-generic-report-create-response
- name: GenericReportListResponse
  property_count: 3
  slug: deputy-generic-report-list-response
- name: GenericReportUrlResponse
  property_count: 2
  slug: deputy-generic-report-url-response
- name: Geo
  property_count: 16
  slug: deputy-geo
- name: GetEmployeeIdsWithPrivilegeResponse
  property_count: 2
  slug: deputy-get-employee-ids-with-privilege-response
- name: GetPermissionResponse
  property_count: 2
  slug: deputy-get-permission-response
- name: GetProductSubscriptionResponse
  property_count: 3
  slug: deputy-get-product-subscription-response
- name: GetUserIdsWithPrivilegeResponse
  property_count: 2
  slug: deputy-get-user-ids-with-privilege-response
- name: HrExportExportHrBulkDataResponse
  property_count: 3
  slug: deputy-hr-export-export-hr-bulk-data-response
- name: HrExportExportHrDataResponse
  property_count: 2
  slug: deputy-hr-export-export-hr-data-response
- name: HrExportExportHrPayDetailsDataResponse
  property_count: 2
  slug: deputy-hr-export-export-hr-pay-details-data-response
- name: Journal
  property_count: 9
  slug: deputy-journal
- name: Kiosk
  property_count: 15
  slug: deputy-kiosk
- name: LaborModelRuleBulkDeleteRequest
  property_count: 2
  slug: deputy-labor-model-rule-bulk-delete-request
- name: LaborModelRuleCopyToLocationsRequest
  property_count: 4
  slug: deputy-labor-model-rule-copy-to-locations-request
- name: LaborModelRuleCreateRequest
  property_count: 2
  slug: deputy-labor-model-rule-create-request
- name: LaborModelRuleCreateResponse
  property_count: 2
  slug: deputy-labor-model-rule-create-response
- name: LaborModelRuleEditRequest
  property_count: 3
  slug: deputy-labor-model-rule-edit-request
- name: LaborModelRunRequest
  property_count: 3
  slug: deputy-labor-model-run-request
- name: LeaveAbsenceValidateLeaveAbsenceRequest
  property_count: 2
  slug: deputy-leave-absence-validate-leave-absence-request
- name: LeaveAbsenceValidateLeaveAbsenceResponse
  property_count: 2
  slug: deputy-leave-absence-validate-leave-absence-response
- name: LeaveAccrualAgreedHoursRecalculationPreviewRequest
  property_count: 1
  slug: deputy-leave-accrual-agreed-hours-recalculation-preview-request
- name: LeaveAccrualAgreedHoursRecalculationPreviewResponse
  property_count: 2
  slug: deputy-leave-accrual-agreed-hours-recalculation-preview-response
- name: ReleaseForHireDate response
  property_count: 1
  slug: deputy-leave-accrual-release-for-hire-date-response
- name: LeaveAccrual
  property_count: 16
  slug: deputy-leave-accrual
- name: LeaveAuditLogListAuditLogsResponse
  property_count: 3
  slug: deputy-leave-audit-log-list-audit-logs-response
- name: LeaveBalanceCreateLeaveBalanceRequest
  property_count: 1
  slug: deputy-leave-balance-create-leave-balance-request
- name: LeaveBalanceCreateLeaveBalanceResponse
  property_count: 1
  slug: deputy-leave-balance-create-leave-balance-response
- name: LeaveBalanceGetLeaveBalancesResponse
  property_count: 11
  slug: deputy-leave-balance-get-leave-balances-response
- name: LeaveBalanceListLeaveBalancesForEmployeeResponse
  property_count: 1
  slug: deputy-leave-balance-list-leave-balances-for-employee-response
- name: Get leaveConfig response
  property_count: 2
  slug: deputy-leave-config-get-leave-config-response
- name: Set leave config request
  property_count: 2
  slug: deputy-leave-config-set-leave-config-request
- name: Set leave config response
  property_count: 2
  slug: deputy-leave-config-set-leave-config-response
- name: Bulk assigning leave rule to employees response
  property_count: 1
  slug: deputy-leave-entitlements-add-leave-entitlement-to-employees-response
- name: Get employee entitlements by employeeIDs response
  property_count: 2
  slug: deputy-leave-entitlements-get-employee-entitlements-by-employees-response
- name: Get employee leave entitlements response
  property_count: 2
  slug: deputy-leave-entitlements-get-employee-leave-entitlements-response
- name: LeaveEntitlementsGetEntitledEmployeesByLeaveRuleResponse
  property_count: 2
  slug: deputy-leave-entitlements-get-entitled-employees-by-leave-rule-response
- name: LeaveEntitlementsLeaveEntitlementsBulkActionResponse
  property_count: 2
  slug: deputy-leave-entitlements-leave-entitlements-bulk-action-response
- name: LeaveEntitlementsRemediationEntitlementRemediationAction
  property_count: 1
  slug: deputy-leave-entitlements-remediation-entitlement-remediation-action
- name: LeaveEntitlementsRemediationGetEntitlementRemediationFileDownloadLinkResponse
  property_count: 2
  slug: deputy-leave-entitlements-remediation-get-entitlement-remediation-file-download-link-response
- name: LeaveEntitlementsRemediationGetEntitlementRemediationStatusResponse
  property_count: 2
  slug: deputy-leave-entitlements-remediation-get-entitlement-remediation-status-response
- name: LeaveEntitlementsRemediationSetEntitlementRemediationActionTypeResponse
  property_count: 1
  slug: deputy-leave-entitlements-remediation-set-entitlement-remediation-action-type-response
- name: SoftDeletedLeaveExtension response
  property_count: 2
  slug: deputy-leave-extension-soft-deleted-leave-extensions-response
- name: Get Adoption Status response
  property_count: 2
  slug: deputy-leave-feature-set-get-adoption-status-response
- name: Get leave feature set status response
  property_count: 2
  slug: deputy-leave-feature-set-get-leave-feature-set-status-response
- name: Set Adoption Status request
  property_count: 1
  slug: deputy-leave-feature-set-set-leave-adoption-status-request
- name: Set Adoption Status response
  property_count: 1
  slug: deputy-leave-feature-set-set-leave-adoption-status-response
- name: Set leave feature set suggestion status request
  property_count: 2
  slug: deputy-leave-feature-set-set-suggestion-status-request
- name: Set leave feature set suggestion status response
  property_count: 2
  slug: deputy-leave-feature-set-set-suggestion-status-response
- name: Get LeaveLocationSettings response
  property_count: 3
  slug: deputy-leave-location-settings-get-leave-location-settings-response
- name: ExportLeaveBalances response
  property_count: 2
  slug: deputy-leave-migration-export-leave-balances-response
- name: ExportLeaveRules response
  property_count: 2
  slug: deputy-leave-migration-export-leave-rules-response
- name: GetSoftDeletedLeaveExtension response
  property_count: 2
  slug: deputy-leave-migration-get-soft-deleted-leave-extensions-response
- name: GetStatus response
  property_count: 2
  slug: deputy-leave-migration-get-status-response
- name: SetStatus response
  property_count: 1
  slug: deputy-leave-migration-set-status-response
- name: Start response
  property_count: 1
  slug: deputy-leave-migration-start-response
- name: GetLeaveNonWorkingDays response
  property_count: 3
  slug: deputy-leave-non-working-days-get-leave-non-working-days-response
- name: LeavePayLine
  property_count: 19
  slug: deputy-leave-pay-line
- name: LeavePayRuleCountPayRulesByLeaveRuleIdResponse
  property_count: 2
  slug: deputy-leave-pay-rule-count-pay-rules-by-leave-rule-id-response
- name: LeaveReferencePeriodLeaveReferencePeriodResponse
  property_count: 5
  slug: deputy-leave-reference-period-leave-reference-period-response
- name: LeaveRulesListToilLeaveRulesResponse
  property_count: 2
  slug: deputy-leave-rules-list-toil-leave-rules-response
- name: LeaveRules
  property_count: 33
  slug: deputy-leave-rules
- name: Leave
  property_count: 25
  slug: deputy-leave
- name: Endpoint responsible for updating a list of Levels, including creating/editing/deleting levels
  property_count: 3
  slug: deputy-level-batch-save-request
- name: LevelBatchSaveResponse
  property_count: 2
  slug: deputy-level-batch-save-response
- name: LevelCreateResponse
  property_count: 2
  slug: deputy-level-create-response
- name: LevelGetByIdResponse
  property_count: 2
  slug: deputy-level-get-by-id-response
- name: LevelGetEmployeesByLevelIdResponse
  property_count: 2
  slug: deputy-level-get-employees-by-level-id-response
- name: LevelUpdateDetail
  property_count: 4
  slug: deputy-level-update-detail
- name: Get location profile response
  property_count: 2
  slug: deputy-location-profile-get-response
- name: Get list of location profile response
  property_count: 3
  slug: deputy-location-profile-list-response
- name: Unarchive location request
  property_count: 1
  slug: deputy-location-profile-unarchive-request
- name: Unarchive location response
  property_count: 2
  slug: deputy-location-profile-unarchive-response
- name: Update business number of location profile response
  property_count: 2
  slug: deputy-location-profile-update-address-response
- name: Update business number of location profile response
  property_count: 2
  slug: deputy-location-profile-update-business-number-response
- name: LocationSettingFetchRequestData
  property_count: 3
  slug: deputy-location-setting-fetch-request-data
- name: Get list of location setting response
  property_count: 2
  slug: deputy-location-setting-fetch-response
- name: LocationSettingKeyValueFetchRequestData
  property_count: 2
  slug: deputy-location-setting-key-value-fetch-request-data
- name: Get list of location setting response
  property_count: 2
  slug: deputy-location-setting-key-value-fetch-response
- name: Memo
  property_count: 16
  slug: deputy-memo
- name: MetricsBudgetStatusRequest
  property_count: 3
  slug: deputy-metrics-budget-status-request
- name: MetricsBudgetStatusResponse
  property_count: 3
  slug: deputy-metrics-budget-status-response
- name: MetricsDeleteRequest
  property_count: 4
  slug: deputy-metrics-delete-request
- name: MetricsDownloadResponse
  property_count: 2
  slug: deputy-metrics-download-response
- name: MetricsUpsertRequest
  property_count: 1
  slug: deputy-metrics-upsert-request
- name: MetricsUpsertResponse
  property_count: 2
  slug: deputy-metrics-upsert-response
- name: modelLoadTemplatePayload
  property_count: 6
  slug: deputy-model-load-template-payload
- name: modelPublishingStatus
  property_count: 8
  slug: deputy-model-publishing-status
- name: modelSigmaTenantData
  property_count: 2
  slug: deputy-model-sigma-tenant-data
- name: OnboardingDashboardGetEmbedOnboardingStatusResponse
  property_count: 2
  slug: deputy-onboarding-dashboard-get-embed-onboarding-status-response
- name: OnboardingDashboardGetOnboardingDashboardResponse
  property_count: 3
  slug: deputy-onboarding-dashboard-get-onboarding-dashboard-response
- name: OnboardingDashboardPerformEmbedOnboardingActionResponse
  property_count: 2
  slug: deputy-onboarding-dashboard-perform-embed-onboarding-action-response
- name: OnboardingDashboardUpdateOnboardingDashboardResponse
  property_count: 2
  slug: deputy-onboarding-dashboard-update-onboarding-dashboard-response
- name: OnboardingDashboardUpdateOnboardingRouteResponse
  property_count: 2
  slug: deputy-onboarding-dashboard-update-onboarding-route-response
- name: OnboardingGamificationCompleteGamificationTaskResponse
  property_count: 2
  slug: deputy-onboarding-gamification-complete-gamification-task-response
- name: OnboardingGamificationGetGamificationStatusResponse
  property_count: 2
  slug: deputy-onboarding-gamification-get-gamification-status-response
- name: OperationalUnit
  property_count: 23
  slug: deputy-operational-unit
- name: PartnerEmployeesImportTrackerResponse
  property_count: 2
  slug: deputy-partner-employees-import-tracker-response
- name: PartnerEmployeesListResponse
  property_count: 3
  slug: deputy-partner-employees-list-response
- name: PayCalendarsAssignEmployeesRequest
  property_count: 4
  slug: deputy-pay-calendars-assign-employees-request
- name: PayCalendarsListAssignedEmployeesResponse
  property_count: 4
  slug: deputy-pay-calendars-list-assigned-employees-response
- name: PayCalendarsListPayPeriodsResponse
  property_count: 2
  slug: deputy-pay-calendars-list-pay-periods-response
- name: PayCalendarsListResponse
  property_count: 3
  slug: deputy-pay-calendars-list-response
- name: PayCalendarsSearchAssignedEmployeesResponse
  property_count: 3
  slug: deputy-pay-calendars-search-assigned-employees-response
- name: PayComparisonSubmitReportRequest
  property_count: 14
  slug: deputy-pay-comparison-submit-report-request
- name: PayPeriod
  property_count: 8
  slug: deputy-pay-period
- name: Get latest active version of pay policy response
  property_count: 2
  slug: deputy-pay-policy-latest-version-get-latest-version-response
- name: PayRuleBatchSaveRequest
  property_count: 3
  slug: deputy-pay-rule-batch-save-request
- name: PayRules
  property_count: 38
  slug: deputy-pay-rules
- name: Create Template response
  property_count: 2
  slug: deputy-payroll-export-templates-create-response
- name: Delete Template response
  property_count: 1
  slug: deputy-payroll-export-templates-delete-response
- name: Get Template response
  property_count: 2
  slug: deputy-payroll-export-templates-get-response
- name: Get all Templates response
  property_count: 3
  slug: deputy-payroll-export-templates-list-response
- name: Update Template response
  property_count: 2
  slug: deputy-payroll-export-templates-update-response
- name: PeopleListCompaniesResponse
  property_count: 1
  slug: deputy-people-list-companies-response
- name: PeopleListContractsResponse
  property_count: 1
  slug: deputy-people-list-contracts-response
- name: GetAddOnProductsResponse
  property_count: 3
  slug: deputy-product-add-ons-get-add-on-products-response
- name: ProductAddOnsSubscribeAddOnProductRequestData
  property_count: 3
  slug: deputy-product-add-ons-subscribe-add-on-product-request-data
- name: SubscribeAddOnProduct response
  property_count: 1
  slug: deputy-product-add-ons-subscribe-add-on-product-response
- name: ProductSubscriptionDowngradeJobRequest
  property_count: 1
  slug: deputy-product-subscription-downgrade-job-request
- name: PublicHoliday
  property_count: 7
  slug: deputy-public-holiday
- name: PublishPreviewPreviewRequest
  property_count: 5
  slug: deputy-publish-preview-preview-request
- name: PublishPreviewPublishPreviewResponse
  property_count: 2
  slug: deputy-publish-preview-publish-preview-response
- name: QueryRequest
  property_count: 5
  slug: deputy-query-request
- name: Create Reaction response
  property_count: 2
  slug: deputy-reaction-create-response
- name: ReactionDeleteResponse
  property_count: 1
  slug: deputy-reaction-delete-response
- name: Get widget data response
  property_count: 2
  slug: deputy-recent-payslips-widget-get-recent-payslip-widget-response
- name: ReferralGetResponse
  property_count: 2
  slug: deputy-referral-get-response
- name: RemediationRemediationResponse
  property_count: 1
  slug: deputy-remediation-remediation-response
- name: Export ScheduleTimesheetSales report request
  property_count: 4
  slug: deputy-report-export-schedule-timesheet-sales-request
- name: Export ScheduleTimesheetSales report response
  property_count: 2
  slug: deputy-report-export-schedule-timesheet-sales-response
- name: RosterOpen
  property_count: 13
  slug: deputy-roster-open
- name: Roster
  property_count: 39
  slug: deputy-roster
- name: RosterSwap
  property_count: 13
  slug: deputy-roster-swap
- name: RosterTemplate
  property_count: 12
  slug: deputy-roster-template
- name: SalesData
  property_count: 15
  slug: deputy-sales-data
- name: Response for getLate endpoint
  property_count: 3
  slug: deputy-schedule-agent-get-late-response
- name: ScheduleAgentUpsertShiftsRequestUpsertData
  property_count: 2
  slug: deputy-schedule-agent-upsert-shifts-request-upsert-data
- name: ScheduleAgentUpsertShiftsResponse
  property_count: 3
  slug: deputy-schedule-agent-upsert-shifts-response
- name: ScheduleConsentCreateBulkConsentsRequestData
  property_count: 1
  slug: deputy-schedule-consent-create-bulk-consents-request-data
- name: ScheduleConsentCreateBulkConsentsResponse
  property_count: 2
  slug: deputy-schedule-consent-create-bulk-consents-response
- name: ScheduleFiltersRequest
  property_count: 2
  slug: deputy-schedule-filters-request
- name: ScheduleFiltersResponse
  property_count: 2
  slug: deputy-schedule-filters-response
- name: Schedule
  property_count: 18
  slug: deputy-schedule
- name: ScheduleShiftCheckConsentRequestData
  property_count: 2
  slug: deputy-schedule-shift-check-consent-request-data
- name: ScheduleShiftCheckConsentResponse
  property_count: 2
  slug: deputy-schedule-shift-check-consent-response
- name: ScheduleShiftToggleMicroSchedulingRequestData
  property_count: 1
  slug: deputy-schedule-shift-toggle-micro-scheduling-request-data
- name: ScheduleShiftToggleMicroSchedulingResponse
  property_count: 1
  slug: deputy-schedule-shift-toggle-micro-scheduling-response
- name: ScheduleTemplateBulkDeleteTemplateRequestData
  property_count: 1
  slug: deputy-schedule-template-bulk-delete-template-request-data
- name: ScheduleTemplateBulkDeleteTemplateResponse
  property_count: 2
  slug: deputy-schedule-template-bulk-delete-template-response
- name: ScheduleTemplateCreateTemplateRequestData
  property_count: 10
  slug: deputy-schedule-template-create-template-request-data
- name: ScheduleTemplateCreateTemplateResponse
  property_count: 1
  slug: deputy-schedule-template-create-template-response
- name: ScheduleTemplateLoadTemplateResponse
  property_count: 2
  slug: deputy-schedule-template-load-template-response
- name: SearchforEmploymentContractLeaveRulesRequest
  property_count: 1
  slug: deputy-searchfor-employment-contract-leave-rules-request
- name: SearchforacustomfielddataentryRequest
  property_count: 1
  slug: deputy-searchforacustomfielddataentry-request
- name: SearchforanEmployeeAgreementHistoryRequest
  property_count: 1
  slug: deputy-searchforan-employee-agreement-history-request
- name: SearchforanEmployeeAvailabilityRequest
  property_count: 1
  slug: deputy-searchforan-employee-availability-request
- name: SearchforanEmploymentConditionRequest
  property_count: 1
  slug: deputy-searchforan-employment-condition-request
- name: SearchforanEmploymentContractRequest
  property_count: 1
  slug: deputy-searchforan-employment-contract-request
- name: List session history a.k.a system log response
  property_count: 3
  slug: deputy-session-history-list-response
- name: Session
  property_count: 10
  slug: deputy-session
- name: SetawardforemployeeRequest
  property_count: 3
  slug: deputy-setawardforemployee-request
- name: SettingsGetSettingsResponse
  property_count: 2
  slug: deputy-settings-get-settings-response
- name: ShiftBidBidApproveRequestData
  property_count: 3
  slug: deputy-shift-bid-bid-approve-request-data
- name: ShiftBidBidApproveResponse
  property_count: 2
  slug: deputy-shift-bid-bid-approve-response
- name: ShiftOffersResetOfferRequestData
  property_count: 3
  slug: deputy-shift-offers-reset-offer-request-data
- name: ShiftOffersResetOfferResponse
  property_count: 2
  slug: deputy-shift-offers-reset-offer-response
- name: ShiftOffersSendOfferRequestData
  property_count: 5
  slug: deputy-shift-offers-send-offer-request-data
- name: ShiftOffersSendOfferResponse
  property_count: 3
  slug: deputy-shift-offers-send-offer-response
- name: ShiftSuggestionRequestData
  property_count: 9
  slug: deputy-shift-suggestion-request-data
- name: ShiftSuggestionResponse
  property_count: 3
  slug: deputy-shift-suggestion-response
- name: ShiftSwapSwapConfirmRequestData
  property_count: 5
  slug: deputy-shift-swap-swap-confirm-request-data
- name: ShiftSwapSwapDeclineRequestData
  property_count: 4
  slug: deputy-shift-swap-swap-decline-request-data
- name: ShiftSwapSwapPendingApprovalRequestData
  property_count: 4
  slug: deputy-shift-swap-swap-pending-approval-request-data
- name: ShiftSwapSwapPendingResponse
  property_count: 3
  slug: deputy-shift-swap-swap-pending-response
- name: ShiftSwapSwapRecommendationRequestData
  property_count: 5
  slug: deputy-shift-swap-swap-recommendation-request-data
- name: ShiftSwapSwapRecommendationResponse
  property_count: 3
  slug: deputy-shift-swap-swap-recommendation-response
- name: ShiftTemplate
  property_count: 16
  slug: deputy-shift-template
- name: SmsLog
  property_count: 9
  slug: deputy-sms-log
- name: State
  property_count: 10
  slug: deputy-state
- name: StressProfile
  property_count: 11
  slug: deputy-stress-profile
- name: SystemUsageBalance
  property_count: 8
  slug: deputy-system-usage-balance
- name: SystemUsageTracking
  property_count: 14
  slug: deputy-system-usage-tracking
- name: TaskGroup
  property_count: 17
  slug: deputy-task-group
- name: TaskGroupSetup
  property_count: 15
  slug: deputy-task-group-setup
- name: TaskOpunitConfig
  property_count: 16
  slug: deputy-task-opunit-config
- name: Task
  property_count: 29
  slug: deputy-task
- name: TaskSetup
  property_count: 28
  slug: deputy-task-setup
- name: Team
  property_count: 7
  slug: deputy-team
- name: Timesheet model
  property_count: 50
  slug: deputy-tenanttimesheetv2model-timesheet
- name: Timesheet
  property_count: 63
  slug: deputy-timesheet
- name: UserInfoGetResponse
  property_count: 2
  slug: deputy-user-info-get-response
- name: Request to update an employee role
  property_count: 6
  slug: deputy-v2-access-management-update-role-request
- name: Response for updating an employee role
  property_count: 3
  slug: deputy-v2-access-management-update-role-response
- name: v2AlsoWorkingResponse
  property_count: 2
  slug: deputy-v2-also-working-response
- name: v2GetIncommingOfferResponse
  property_count: 2
  slug: deputy-v2-get-incomming-offer-response
- name: Area profile
  property_count: 18
  slug: deputy-v2model-area-profile
- name: v2modelBusinessDetails
  property_count: 1
  slug: deputy-v2model-business-details
- name: Employment Contracts
  property_count: 16
  slug: deputy-v2model-employment-contracts
- name: Leave Request
  property_count: 19
  slug: deputy-v2model-leave-request
- name: v2modelPayCalendar
  property_count: 14
  slug: deputy-v2model-pay-calendar
- name: Payroll Export Templates
  property_count: 8
  slug: deputy-v2model-payroll-export-templates
- name: Reaction
  property_count: 7
  slug: deputy-v2model-reaction
jsonld:
- class_count: 120
  name: Deputy Context
  property_count: 670
  slug: deputy-context
layout: provider
modified: '2026-05-11'
name: Deputy
nav: Providers
network: true
overview: 'Deputy publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 208 APIs, including Access Management Employee API, Access Management Employee Role API, Access Management Employee Role History API, and 205 more. Tagged areas include Workforce Management, Employee Scheduling, Time and Attendance, Timesheets, and Human Resources.


  The Deputy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Deputy''s developer surface includes documentation, authentication, getting-started guide, pricing, support, engineering blog, and 38 more developer resources.'
plans:
- name: Deputy Plans Pricing
  plan_count: 8
  slug: deputy-plans-pricing
- name: Deputy Price Estimates
  plan_count: 0
  slug: deputy-price-estimates
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Deputy API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 11
  slug: deputy-rules
scopes:
- name: Deputy Scopes
  scope_count: 1
  slug: deputy-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.67
      facet: regulatory
      mean: 18.8
      score: 43.3
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 56.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.94
  coverage:
    artifact_dirs: 35
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 45.8
    discoverability: 92.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.1
      total: 207
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 43.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 100.0
screenshot: https://apis.io/screenshots/deputy/deputy-2026-06-20T180004.png
security:
- kind: authentication
  name: Deputy Authentication
  slug: deputy-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Deputy Domain Security
  slug: deputy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deputy Vulnerability Disclosure
  slug: deputy-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Deputy Trust Center
  slug: deputy-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: deputy-create-and-get-webhook
  slug: deputy-create-and-get-webhook
  url: https://artifacts.apis.io/deputy/skills/deputy-create-and-get-webhook.md
- name: deputy-create-and-retrieve-employee
  slug: deputy-create-and-retrieve-employee
  url: https://artifacts.apis.io/deputy/skills/deputy-create-and-retrieve-employee.md
- name: deputy-create-contact-with-comment
  slug: deputy-create-contact-with-comment
  url: https://artifacts.apis.io/deputy/skills/deputy-create-contact-with-comment.md
- name: deputy-start-pause-stop-timesheet
  slug: deputy-start-pause-stop-timesheet
  url: https://artifacts.apis.io/deputy/skills/deputy-start-pause-stop-timesheet.md
slug: deputy
tags:
- Workforce Management
- Employee Scheduling
- Time and Attendance
- Timesheets
- Human Resources
- Shift Planning
- Australia
- Scheduling
website: https://www.deputy.com
---
