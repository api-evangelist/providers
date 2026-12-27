---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: UKG Agentic Access
  operation_count: 18
  slug: ukg-agentic-access
  summary_line: 18 operations · 2 acting
api_count: 9
apis:
- description: 'The UKG HR Service Delivery API (formerly People Doc) provides access to employee request management, knowledge portal content, process automation, document storage, and compliance workflows. Enables '
  name: UKG HR Service Delivery API
  slug: ukg-hr-service-delivery-api
- baseURL: https://api.ultipro.com/workforce/v1
  baseurl_source: contract
  description: Accrual balances and transactions
  name: UKG Accruals API
  phrasing_intents:
  - id: getEmployeeAccruals
    intent: Get an employee's vacation, sick and PTO balances
    question: How much vacation, sick and PTO time does an employee have?
  phrasing_ops: 1
  slug: ukg-accruals-api
- baseURL: https://service.ultipro.com
  baseurl_source: declared
  description: Benefits enrollment and plan information
  name: UKG Benefits API
  phrasing_intents:
  - id: getEmployeeBenefitsElections
    intent: Get an employee's active benefits elections
    question: What benefits elections are currently active for an employee?
  phrasing_ops: 1
  slug: ukg-benefits-api
- baseURL: https://service.ultipro.com
  baseurl_source: declared
  description: Departments, locations, and cost centers
  name: UKG Organization API
  phrasing_intents:
  - id: listDepartments
    intent: List departments
    question: What departments exist in our organization?
  - id: listLocations
    intent: List work locations
    question: Which work locations are set up in our organization?
  phrasing_ops: 2
  slug: ukg-organization-api
- baseURL: https://service.ultipro.com
  baseurl_source: declared
  description: Payroll data and check history
  name: UKG Payroll API
  phrasing_intents:
  - id: getEmployeePayRates
    intent: Get an employee's pay rates
    question: What hourly and salaried pay rates does an employee currently have?
  - id: getEmployeeDirectDeposits
    intent: Get an employee's direct deposit details
    question: Which bank account is an employee set up for direct deposit?
  - id: listPayStatements
    intent: List pay statements
    question: What pay statements have been issued to an employee?
  phrasing_ops: 3
  slug: ukg-payroll-api
- baseURL: https://service.ultipro.com
  baseurl_source: declared
  description: Job changes, status changes, and employment actions
  name: UKG Personnel Actions API
  phrasing_intents:
  - id: createPersonnelChangeRequest
    intent: Request a personnel change
    question: How do I submit a job change or pay increase for an employee?
  phrasing_ops: 1
  slug: ukg-personnel-actions-api
- baseURL: https://api.ultipro.com/workforce/v1
  baseurl_source: contract
  description: Shifts, schedules, and schedule management
  name: UKG Scheduling API
  phrasing_intents:
  - id: listSchedules
    intent: Get employee schedules for a date range
    question: What shifts are scheduled for a location over a date range?
  - id: getEmployeeShifts
    intent: Get one employee's scheduled shifts
    question: What shifts is a specific employee scheduled for?
  phrasing_ops: 2
  slug: ukg-scheduling-api
- baseURL: https://api.ultipro.com/workforce/v1
  baseurl_source: contract
  description: Punches, time entries, and timecards
  name: UKG Timekeeping API
  phrasing_intents:
  - id: getEmployeeTimecards
    intent: Get an employee's timecards for a period
    question: How do I pull an employee's timecard hours for a pay period?
  - id: getEmployeePunches
    intent: Get an employee's clock punches
    question: How do I see when an employee clocked in and out?
  - id: createPunch
    intent: Clock an employee in or out
    question: How do I record a clock-in for an employee?
  phrasing_ops: 3
  slug: ukg-timekeeping-api
- baseURL: https://service.ultipro.com
  baseurl_source: declared
  description: Employee records and demographic data
  name: UKG Employees API
  phrasing_intents:
  - id: listEmployeeIds
    intent: List employee identifiers
    question: Which employee IDs can my service account see?
  - id: listEmployees
    intent: List employees with demographic data
    question: What demographic and employment details are available for each employee?
  - id: getEmployee
    intent: Retrieve a single employee's HCM record
    question: How do I pull the full HCM profile for one employee using their employee ID?
  - id: getEmployeeJobs
    intent: Get an employee's job history
    question: What jobs has an employee held over time?
  - id: listWfmEmployees
    intent: List workforce management employees
    question: Which employees are tracked in the workforce management system?
  phrasing_ops: 5
  slug: ukg-employees-api
arazzos:
- description: Locate an employee and audit their active benefits elections.
  name: UKG Pro HCM Benefits Enrollment Audit
  slug: ukg-benefits-enrollment-audit-workflow
- description: Resolve a WFM employee, submit a clock punch, and verify it landed.
  name: UKG Pro WFM Clock In and Verify
  slug: ukg-clock-in-and-verify-workflow
- description: Match an HCM employee record against the WFM roster for the same person.
  name: UKG Cross-System Employee Reconcile
  slug: ukg-cross-system-employee-reconcile-workflow
- description: Compare a day's scheduled shifts to actual punches for an employee.
  name: UKG Pro WFM Daily Attendance Reconcile
  slug: ukg-daily-attendance-reconcile-workflow
- description: Resolve an employee from the directory and assemble their core HCM profile.
  name: UKG Pro HCM Employee 360 Profile
  slug: ukg-employee-360-profile-workflow
- description: Page the employee ID list, then hydrate one employee into a full record.
  name: UKG Pro HCM Employee Roster Bootstrap
  slug: ukg-employee-roster-bootstrap-workflow
- description: Validate org references then submit a department transfer for an employee.
  name: UKG Pro HCM New Hire Org Placement
  slug: ukg-new-hire-org-placement-workflow
- description: Assemble an employee's pay rate, statement history, and deposit accounts.
  name: UKG Pro HCM Payroll Statement Review
  slug: ukg-payroll-statement-review-workflow
- description: Read an employee's accrual balances and branch on available PTO.
  name: UKG Pro WFM PTO Balance and Schedule Check
  slug: ukg-pto-balance-and-schedule-workflow
- description: Pull a location schedule, drill into one employee, and check their accruals.
  name: UKG Pro WFM Schedule Coverage Check
  slug: ukg-schedule-coverage-check-workflow
- description: Validate an employee, submit a personnel action, and branch on its status.
  name: UKG Pro HCM Submit Personnel Change
  slug: ukg-submit-personnel-change-workflow
- description: Resolve an employee, pull their timecards, and branch on approval status.
  name: UKG Pro WFM Timecard Period Review
  slug: ukg-timecard-period-review-workflow
artifact_total: 126
asyncapis:
- description: ''
  name: Ukg Webhooks
  slug: ukg-webhooks
collections:
- collection_type: postman
  name: UKG Pro HCM API
  slug: postman-ukg-pro-hcm
- collection_type: postman
  name: UKG Pro Workforce Management API
  slug: postman-ukg-pro-wfm
- collection_type: open
  name: UKG Pro HCM Accruals API
  slug: open-ukg-accruals-api
- collection_type: open
  name: UKG Pro HCM Accruals Benefits API
  slug: open-ukg-benefits-api
- collection_type: open
  name: UKG Pro HCM Accruals Employees API
  slug: open-ukg-employees-api
- collection_type: open
  name: UKG Pro HCM Accruals Organization API
  slug: open-ukg-organization-api
- collection_type: open
  name: UKG Pro HCM Accruals Payroll API
  slug: open-ukg-payroll-api
- collection_type: open
  name: UKG Pro HCM Accruals Personnel Actions API
  slug: open-ukg-personnel-actions-api
- collection_type: open
  name: UKG Pro HCM API
  slug: open-ukg-pro-hcm
- collection_type: open
  name: UKG Pro Workforce Management API
  slug: open-ukg-pro-wfm
- collection_type: open
  name: UKG Pro HCM Accruals Scheduling API
  slug: open-ukg-scheduling-api
- collection_type: open
  name: UKG Pro HCM Accruals Timekeeping API
  slug: open-ukg-timekeeping-api
common:
- group: operate
  href: https://artifacts.apis.io/ukg/changelog/ukg-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ukg-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ukg.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ukg.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ukg.com/products/ukg-ready/plans
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ukg.com/talk/docs/quick-start
- group: design
  href: https://artifacts.apis.io/ukg/rules/ukg-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ukg-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ukg/rules/ukg-rules.yml
  title: ''
  type: Spectral
  url: rules/ukg-rules.yml
- group: design
  href: https://artifacts.apis.io/ukg/rules/ukg-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ukg-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ukg/json-ld/ukg-pro-wfm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ukg-pro-wfm-context.jsonld
- group: design
  href: https://artifacts.apis.io/ukg/json-ld/ukg-pro-hcm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ukg-pro-hcm-context.jsonld
- group: design
  href: https://artifacts.apis.io/ukg/json-ld/ukg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ukg-context.jsonld
- group: design
  href: https://artifacts.apis.io/ukg/vocabulary/ukg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ukg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ukg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ukg/asyncapi/ukg-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ukg-webhooks.yml
- group: design
  href: https://artifacts.apis.io/ukg/data-model/ukg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ukg-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/ukg_vdp
- group: operate
  href: https://artifacts.apis.io/ukg/lifecycle/ukg-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ukg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ukg/lifecycle/ukg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ukg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ukg/errors/ukg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ukg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ukg/conformance/ukg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ukg-conformance.yml
- group: other
  href: https://artifacts.apis.io/ukg/overlays/ukg-accruals-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ukg-accruals-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ukg/llms/ukg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ukg-llms.txt
- group: auth
  href: https://artifacts.apis.io/ukg/well-known/ukg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ukg-security.txt
- group: agent
  href: https://artifacts.apis.io/ukg/well-known/ukg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ukg-well-known.yml
- group: other
  href: https://artifacts.apis.io/ukg/hosts/ukg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ukg-hosts.yml
- group: build
  href: https://artifacts.apis.io/ukg/integrations/ukg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ukg-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ukg/vendors/ukg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ukg-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://aspire.ukg.com/event/Aspire2027/register
- group: company
  title: ''
  type: Newsroom
  url: https://www.ukg.com/company/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.ukg.com/general/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ukg.com/talk/reference/welcome-to-the-ukg-talk-api
- group: auth
  href: https://artifacts.apis.io/ukg/security/ukg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ukg-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/ukg/capabilities/ukg-capability-edges.yml
  title: UKG Business Capability Map
  type: CapabilityMap
  url: capabilities/ukg-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ukg/plans/ukg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ukg-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ukg/rate-limits/ukg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ukg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ukg/finops/ukg-finops.yml
  title: ''
  type: FinOps
  url: finops/ukg-finops.yml
- group: agent
  href: https://artifacts.apis.io/ukg/agentic-access/ukg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ukg-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ukg/security/ukg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ukg/authentication/ukg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ukg-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ukg/overview
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-benefits-enrollment-audit-workflow.yml
  title: UKG Pro HCM Benefits Enrollment Audit
  type: Arazzo
  url: arazzo/ukg-benefits-enrollment-audit-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-clock-in-and-verify-workflow.yml
  title: UKG Pro WFM Clock In and Verify
  type: Arazzo
  url: arazzo/ukg-clock-in-and-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-cross-system-employee-reconcile-workflow.yml
  title: UKG Cross-System Employee Reconcile
  type: Arazzo
  url: arazzo/ukg-cross-system-employee-reconcile-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-daily-attendance-reconcile-workflow.yml
  title: UKG Pro WFM Daily Attendance Reconcile
  type: Arazzo
  url: arazzo/ukg-daily-attendance-reconcile-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-employee-360-profile-workflow.yml
  title: UKG Pro HCM Employee 360 Profile
  type: Arazzo
  url: arazzo/ukg-employee-360-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-employee-roster-bootstrap-workflow.yml
  title: UKG Pro HCM Employee Roster Bootstrap
  type: Arazzo
  url: arazzo/ukg-employee-roster-bootstrap-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-new-hire-org-placement-workflow.yml
  title: UKG Pro HCM New Hire Org Placement
  type: Arazzo
  url: arazzo/ukg-new-hire-org-placement-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-payroll-statement-review-workflow.yml
  title: UKG Pro HCM Payroll Statement Review
  type: Arazzo
  url: arazzo/ukg-payroll-statement-review-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-pto-balance-and-schedule-workflow.yml
  title: UKG Pro WFM PTO Balance and Schedule Check
  type: Arazzo
  url: arazzo/ukg-pto-balance-and-schedule-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-schedule-coverage-check-workflow.yml
  title: UKG Pro WFM Schedule Coverage Check
  type: Arazzo
  url: arazzo/ukg-schedule-coverage-check-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-submit-personnel-change-workflow.yml
  title: UKG Pro HCM Submit Personnel Change
  type: Arazzo
  url: arazzo/ukg-submit-personnel-change-workflow.yml
- group: design
  href: https://artifacts.apis.io/ukg/arazzo/ukg-timecard-period-review-workflow.yml
  title: UKG Pro WFM Timecard Period Review
  type: Arazzo
  url: arazzo/ukg-timecard-period-review-workflow.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ultimatesoftware
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ukg
- group: company
  title: ''
  type: Website
  url: https://www.ukg.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ukg.com
- group: start
  title: ''
  type: Portal
  url: https://developer.ukg.com
- group: company
  title: ''
  type: Blog
  url: https://www.ukg.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.ukg.com
- group: auth
  title: ''
  type: Authentication
  url: https://developer.ukg.com/hcm/docs/authentication
- group: design
  href: https://artifacts.apis.io/ukg/rules/ukg-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/ukg-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ukg/vocabulary/ukg-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/ukg-vocabulary.yaml
coverage:
  checked: '2026-12-11'
  detail: Developer hub pages are HTML only and no OpenAPI/GraphQL spec is publicly accessible.
  evidence:
  - status: 200
    url: https://developer.ukg.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2025-02-08'
description: UKG (Ultimate Kronos Group) is an enterprise human capital management (HCM) and workforce management platform serving over 80,000 organizations worldwide. The UKG Pro suite includes HCM APIs for employee data, payroll, benefits, and personnel actions, plus WFM APIs for time and labor management, scheduling, accruals, and attendance. The UKG Developer Hub provides REST APIs, webhook subscriptions, and People Fabric APIs for building HR integrations, payroll connectors, and workforce analytics applications.
examples:
- key_count: 8
  name: Pro Hcm Benefits Election Example
  slug: pro-hcm-benefits-election-example
- key_count: 5
  name: Pro Hcm Department Example
  slug: pro-hcm-department-example
- key_count: 6
  name: Pro Hcm Direct Deposit Example
  slug: pro-hcm-direct-deposit-example
- key_count: 10
  name: Pro Hcm Employee Example
  slug: pro-hcm-employee-example
- key_count: 3
  name: Pro Hcm Employee Id List Example
  slug: pro-hcm-employee-id-list-example
- key_count: 8
  name: Pro Hcm Employee Job Example
  slug: pro-hcm-employee-job-example
- key_count: 3
  name: Pro Hcm Employee List Example
  slug: pro-hcm-employee-list-example
- key_count: 7
  name: Pro Hcm Location Example
  slug: pro-hcm-location-example
- key_count: 6
  name: Pro Hcm Pay Rate Example
  slug: pro-hcm-pay-rate-example
- key_count: 12
  name: Pro Hcm Pay Statement Example
  slug: pro-hcm-pay-statement-example
- key_count: 7
  name: Pro Hcm Personnel Change Request Example
  slug: pro-hcm-personnel-change-request-example
- key_count: 3
  name: Pro Hcm Personnel Change Response Example
  slug: pro-hcm-personnel-change-response-example
- key_count: 6
  name: Pro Wfm Accrual Balance Example
  slug: pro-wfm-accrual-balance-example
- key_count: 6
  name: Pro Wfm Punch Example
  slug: pro-wfm-punch-example
- key_count: 4
  name: Pro Wfm Punch Request Example
  slug: pro-wfm-punch-request-example
- key_count: 9
  name: Pro Wfm Shift Example
  slug: pro-wfm-shift-example
- key_count: 8
  name: Pro Wfm Timecard Example
  slug: pro-wfm-timecard-example
- key_count: 8
  name: Pro Wfm Wfm Employee Example
  slug: pro-wfm-wfm-employee-example
features:
- description: Comprehensive HCM covering employee records, org management, talent, and compliance for enterprise organizations.
  name: Human Capital Management
- description: Full-service payroll with tax compliance, direct deposit, pay statements, and multi-state support.
  name: Payroll Processing
- description: Benefits enrollment, plan management, life event processing, and ACA compliance tracking.
  name: Benefits Administration
- description: Automated timekeeping with punch clocks, mobile entry, approval workflows, and FLSA compliance.
  name: Time and Attendance
- description: AI-powered scheduling with demand forecasting, shift management, and coverage optimization.
  name: Workforce Scheduling
- description: Configurable vacation, sick, and PTO accrual policies with automated balance tracking.
  name: Accrual Management
- description: Employee case management, knowledge portal, HR document management, and process automation.
  name: HR Service Delivery
- description: Unified data platform connecting HCM and WFM data across all UKG products via modern APIs.
  name: People Fabric
finops:
- has_sources: true
  method: generated
  name: UKG Finops
  primary_unit: ''
  service_category: HCM / Workforce Management
  slug: ukg-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ukg.png
integrations:
- description: Sync employee data between UKG and Salesforce for HR-CRM alignment.
  name: Salesforce
- description: Integrate with SAP ERP for GL posting, cost center management, and financial reconciliation.
  name: SAP
- description: Single sign-on and user provisioning integration with Microsoft Entra ID.
  name: Microsoft Azure AD
- description: Employee data exchange for organizations using both platforms during migration or hybrid scenarios.
  name: Workday
- description: Payroll data exchange with ADP for organizations using both HCM and payroll platforms.
  name: ADP
- description: Applicant tracking system integration for recruiting and onboarding handoff.
  name: Greenhouse
json_schemas:
- name: BenefitsElection
  property_count: 8
  slug: pro-hcm-benefits-election
- name: Department
  property_count: 5
  slug: pro-hcm-department
- name: DirectDeposit
  property_count: 6
  slug: pro-hcm-direct-deposit
- name: EmployeeIdList
  property_count: 3
  slug: pro-hcm-employee-id-list
- name: EmployeeJob
  property_count: 8
  slug: pro-hcm-employee-job
- name: EmployeeList
  property_count: 3
  slug: pro-hcm-employee-list
- name: Employee
  property_count: 10
  slug: pro-hcm-employee
- name: Location
  property_count: 7
  slug: pro-hcm-location
- name: PayRate
  property_count: 6
  slug: pro-hcm-pay-rate
- name: PayStatement
  property_count: 12
  slug: pro-hcm-pay-statement
- name: PersonnelChangeRequest
  property_count: 7
  slug: pro-hcm-personnel-change-request
- name: PersonnelChangeResponse
  property_count: 3
  slug: pro-hcm-personnel-change-response
- name: AccrualBalance
  property_count: 6
  slug: pro-wfm-accrual-balance
- name: PunchRequest
  property_count: 4
  slug: pro-wfm-punch-request
- name: Punch
  property_count: 6
  slug: pro-wfm-punch
- name: Shift
  property_count: 9
  slug: pro-wfm-shift
- name: Timecard
  property_count: 8
  slug: pro-wfm-timecard
- name: WfmEmployee
  property_count: 8
  slug: pro-wfm-wfm-employee
json_structures:
- name: Pro Hcm Benefits Election Structure
  property_count: 8
  slug: pro-hcm-benefits-election-structure
- name: Pro Hcm Department Structure
  property_count: 5
  slug: pro-hcm-department-structure
- name: Pro Hcm Direct Deposit Structure
  property_count: 6
  slug: pro-hcm-direct-deposit-structure
- name: Pro Hcm Employee Id List Structure
  property_count: 3
  slug: pro-hcm-employee-id-list-structure
- name: Pro Hcm Employee Job Structure
  property_count: 8
  slug: pro-hcm-employee-job-structure
- name: Pro Hcm Employee List Structure
  property_count: 3
  slug: pro-hcm-employee-list-structure
- name: Pro Hcm Employee Structure
  property_count: 10
  slug: pro-hcm-employee-structure
- name: Pro Hcm Location Structure
  property_count: 7
  slug: pro-hcm-location-structure
- name: Pro Hcm Pay Rate Structure
  property_count: 6
  slug: pro-hcm-pay-rate-structure
- name: Pro Hcm Pay Statement Structure
  property_count: 12
  slug: pro-hcm-pay-statement-structure
- name: Pro Hcm Personnel Change Request Structure
  property_count: 7
  slug: pro-hcm-personnel-change-request-structure
- name: Pro Hcm Personnel Change Response Structure
  property_count: 3
  slug: pro-hcm-personnel-change-response-structure
- name: Pro Wfm Accrual Balance Structure
  property_count: 6
  slug: pro-wfm-accrual-balance-structure
- name: Pro Wfm Punch Request Structure
  property_count: 4
  slug: pro-wfm-punch-request-structure
- name: Pro Wfm Punch Structure
  property_count: 6
  slug: pro-wfm-punch-structure
- name: Pro Wfm Shift Structure
  property_count: 9
  slug: pro-wfm-shift-structure
- name: Pro Wfm Timecard Structure
  property_count: 8
  slug: pro-wfm-timecard-structure
- name: Pro Wfm Wfm Employee Structure
  property_count: 8
  slug: pro-wfm-wfm-employee-structure
jsonld:
- class_count: 18
  name: Ukg Context
  property_count: 85
  slug: ukg-context
- class_count: 13
  name: Ukg Pro Hcm Context
  property_count: 62
  slug: ukg-pro-hcm-context
- class_count: 6
  name: Ukg Pro Wfm Context
  property_count: 28
  slug: ukg-pro-wfm-context
layout: provider
modified: '2026-05-19'
name: UKG
nav: Providers
network: true
overview: 'UKG is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Accruals API, Benefits API, Organization API, and 6 more. Tagged areas include HCM, Workforce Management, Human Resources, Payroll, and Time and Attendance.


  The UKG catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 3 Spectral governance rulesets.


  UKG''s developer surface includes changelog, pricing, getting-started guide, signup flow, API reference, authentication, documentation, and 55 more developer resources.'
plans:
- name: UKG Plans Pricing
  plan_count: 1
  slug: ukg-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: UKG Rate Limits
  slug: ukg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: UKG — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ukg-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: UKG API Rules
  rule_count: 73
  severity_counts:
    error: 68
    hint: 0
    info: 2
    warn: 3
  slug: ukg-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: UKG API Rules
  rule_count: 34
  severity_counts:
    error: 14
    hint: 0
    info: 5
    warn: 15
  slug: ukg-spectral-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 18.8
      score: 25.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.39
  coverage:
    artifact_dirs: 38
    catalog_earned: 73.0
    catalog_earned_first_party: 0.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 39.5
    developer_ergonomics: 50.6
    discoverability: 91.1
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 10
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ukg/ukg-2026-06-20T200004.png
security:
- kind: authentication
  name: UKG Authentication
  slug: ukg-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: UKG Domain Security
  slug: ukg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UKG Vulnerability Disclosure
  slug: ukg-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 1
skills:
- name: ukg-timekeeping-fetch-and-punch
  slug: ukg-timekeeping-fetch-and-punch
  url: https://artifacts.apis.io/ukg/skills/ukg-timekeeping-fetch-and-punch.md
slug: ukg
solutions:
- description: Enterprise HCM platform for mid-market and enterprise organizations with full HR, payroll, and talent capabilities.
  name: UKG Pro
- description: Workforce management platform for hourly and complex workforce scheduling, timekeeping, and compliance.
  name: UKG Pro WFM
- description: Simplified HCM solution for small and medium businesses with combined HR, payroll, and time management.
  name: UKG Ready
- description: Employee experience platform for HR case management, knowledge delivery, and document compliance.
  name: UKG HR Service Delivery
tags:
- HCM
- Workforce Management
- Human Resources
- Payroll
- Time and Attendance
- Benefits
- Scheduling
- Employee Benefits
use_cases:
- description: Sync employee pay data, deductions, and tax information with third-party payroll processors and ERP systems.
  name: Payroll Integration
- description: Exchange enrollment data and eligibility with benefits carriers, insurance providers, and benefits administration systems.
  name: Benefits Connector
- description: Import punch data, approved timecards, and schedule information into payroll and workforce analytics platforms.
  name: Time and Labor Integration
- description: Keep employee demographic, job, and organizational data synchronized between UKG and downstream business systems.
  name: HRIS Data Sync
- description: Export workforce data to business intelligence tools and data warehouses for advanced analytics and reporting.
  name: Analytics and Reporting
- description: Automate new hire provisioning by triggering downstream system access and equipment setup from UKG hire events.
  name: Onboarding Automation
website: https://www.ukg.com
---
