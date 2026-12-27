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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: StackOne Agentic Access
  operation_count: 78
  slug: stackone-agentic-access
  summary_line: 78 operations · 23 acting
api_count: 1
apis:
- description: 'Legacy (no longer in active development; existing functionality remains supported). StackOne Unified HRIS API provides a single, standardized interface to interact with multiple HR information system '
  name: StackOne Unified HRIS API (Legacy)
  slug: hris-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified ATS API standardizes recruitment workflows across applicant tracking system providers, providing co
  name: StackOne Unified ATS API (Legacy)
  slug: ats-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified CRM API provides a standardized interface for managing customer contacts, accounts, and opportuniti
  name: StackOne Unified CRM API (Legacy)
  slug: crm-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified LMS API standardizes learning management across platforms, streamlining course delivery, user progr
  name: StackOne Unified LMS API (Legacy)
  slug: lms-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified IAM API provides a standardized interface for identity and access management across providers, with
  name: StackOne Unified IAM API (Legacy)
  slug: iam-api
- description: 'Legacy (no longer in active development; existing functionality remains supported). StackOne Unified Documents API provides a standardized interface for file and knowledge management across platforms '
  name: StackOne Unified Documents API (Legacy)
  slug: documents-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified Marketing API standardizes campaign management across platforms, streamlining messages (SMS, Email,
  name: StackOne Unified Marketing API (Legacy)
  slug: marketing-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified Ticketing API standardizes support workflows across helpdesk platforms, with consistent data models
  name: StackOne Unified Ticketing API (Legacy)
  slug: ticketing-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified Messaging API standardizes communication workflows across platforms, with consistent data models fo
  name: StackOne Unified Messaging API (Legacy)
  slug: messaging-api
- description: Legacy (no longer in active development; existing functionality remains supported). StackOne Unified Screening API standardizes candidate verification across platforms, streamlining background checks,
  name: StackOne Unified Screening API (Legacy)
  slug: screening-api
- description: StackOne Platform API serves as the control plane for managing accounts, executing actions, controlling integrations, discovering connectors, monitoring and debugging via logs, and proxy requests acro
  name: StackOne Platform API
  slug: platform-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Accounts API from StackOne — 5 operation(s) for accounts.
  name: StackOne Accounts API
  phrasing_intents:
  - id: stackone_get_account_meta_info
    intent: Get meta information for an account
    question: Can I get metadata about a marketing account?
  - id: stackone_get_account
    intent: Get a marketing account
    question: How do I look up a marketing account by ID?
  - id: stackone_delete_account
    intent: Delete a marketing account
    question: How do I delete a marketing account?
  - id: stackone_list_linked_accounts
    intent: List linked marketing accounts
    question: Which marketing accounts are linked to my account?
  - id: crm_list_accounts
    intent: List CRM accounts
    question: How do I list accounts from the CRM?
  - id: crm_get_account
    intent: Get a CRM account
    question: How do I fetch one CRM account?
  phrasing_ops: 6
  slug: stackone-accounts-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Applications API from StackOne — 4 operation(s) for applications.
  name: StackOne Applications API
  phrasing_intents:
  - id: ats_get_application
    intent: Get an application
    question: How do I look up one application in the ATS?
  - id: ats_update_application
    intent: Update an application
    question: How do I change an application's status or questionnaire?
  - id: ats_get_application_offer
    intent: Get one offer for an application
    question: What offer did a candidate receive for an application?
  - id: ats_list_applications_offers
    intent: List offers for an application
    question: Which offers have been made for a given application?
  - id: ats_list_applications
    intent: List applications
    question: How do I list all applications in the ATS?
  - id: ats_create_application
    intent: Submit a new application
    question: How do I submit a candidate's application to a job?
  phrasing_ops: 6
  slug: stackone-applications-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Campaigns API from StackOne — 2 operation(s) for campaigns.
  name: StackOne Campaigns API
  phrasing_intents:
  - id: marketing_get_campaign
    intent: Get a marketing campaign
    question: How do I look up one marketing campaign by id?
  - id: marketing_list_campaigns
    intent: List marketing campaigns
    question: Which marketing campaigns exist in my account?
  phrasing_ops: 2
  slug: stackone-campaigns-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Candidates API from StackOne — 4 operation(s) for candidates.
  name: StackOne Candidates API
  phrasing_intents:
  - id: ats_list_candidates
    intent: List candidates in the ATS
    question: How do I pull a list of candidates from the applicant tracking system?
  - id: ats_create_candidate
    intent: Add a candidate to the ATS
    question: How do I add a new candidate to the applicant tracking system?
  - id: ats_get_candidate
    intent: Get one candidate
    question: How do I look up a single candidate by ID?
  - id: ats_update_candidate
    intent: Update a candidate
    question: How do I change a candidate's title or company?
  - id: ats_list_candidate_notes
    intent: List a candidate's notes
    question: What notes have been added to a candidate?
  - id: ats_create_candidate_note
    intent: Add a note to a candidate
    question: How do I add a private note to a candidate?
  - id: ats_get_candidate_note
    intent: Get one candidate note
    question: How do I read a single note on a candidate?
  phrasing_ops: 7
  slug: stackone-candidates-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Companies API from StackOne — 2 operation(s) for companies.
  name: StackOne Companies API
  phrasing_intents:
  - id: hris_list_companies
    intent: List companies in the HR system
    question: Which companies are in our HR system?
  - id: hris_get_company
    intent: Get one company
    question: What details are stored for one company?
  phrasing_ops: 2
  slug: stackone-companies-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Connect Sessions API from StackOne — 2 operation(s) for connect sessions.
  name: StackOne Connect Sessions API
  phrasing_intents:
  - id: stackone_authenticate_connect_session
    intent: Authenticate a connect session
    question: How do I authenticate a connect session with a token?
  - id: stackone_create_connect_session
    intent: Create a connect session
    question: How do I create a connect session for a provider?
  phrasing_ops: 2
  slug: stackone-connect-sessions-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Contacts API from StackOne — 2 operation(s) for contacts.
  name: StackOne Contacts API
  phrasing_intents:
  - id: crm_get_contact
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: crm_update_contact
    intent: Update a contact
    question: How do I change a contact's phone number or email?
  - id: crm_list_contacts
    intent: List contacts
    question: How do I list all contacts in my account?
  - id: crm_create_contact
    intent: Create a contact
    question: How do I add a new person to my CRM?
  phrasing_ops: 4
  slug: stackone-contacts-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Departments API from StackOne — 2 operation(s) for departments.
  name: StackOne Departments API
  phrasing_intents:
  - id: ats_list_departments
    intent: List recruitment departments
    question: Which departments are set up in the recruitment system?
  - id: ats_get_department
    intent: Get a recruitment department
    question: What are the details of one recruitment department?
  phrasing_ops: 2
  slug: stackone-departments-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Employees API from StackOne — 4 operation(s) for employees.
  name: StackOne Employees API
  phrasing_intents:
  - id: hris_list_employee_time_off_requests
    intent: List one employee's time off requests
    question: How do I see the vacation requests on file for a single employee?
  - id: hris_create_employee_time_off_request
    intent: Submit a time off request for an employee
    question: How do I submit a vacation request on behalf of an employee?
  - id: hris_get_employees_time_off_request
    intent: Get one employee time off request
    question: How do I look up a single vacation request for an employee?
  - id: hris_get_employee
    intent: Get an employee's profile
    question: How do I pull up one employee's profile and job details?
  - id: hris_update_employee
    intent: Update an employee's profile
    question: How do I change an employee's job title or work email?
  - id: hris_list_employees
    intent: List employees
    question: How do I get a list of all employees in my account?
  - id: hris_create_employee
    intent: Add an employee
    question: How do I add a new employee to the HR system?
  phrasing_ops: 7
  slug: stackone-employees-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Employments API from StackOne — 2 operation(s) for employments.
  name: StackOne Employments API
  phrasing_intents:
  - id: hris_get_employment
    intent: Get one employment record
    question: How do I look up a single employee's employment record?
  - id: hris_list_employments
    intent: List employment records
    question: Which employees have employment records in the HR system?
  phrasing_ops: 2
  slug: stackone-employments-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Interview Stages API from StackOne — 2 operation(s) for interview stages.
  name: StackOne Interview Stages API
  phrasing_intents:
  - id: ats_get_interview_stage
    intent: Get one interview stage
    question: What are the details of a single interview stage?
  - id: ats_list_interview_stages
    intent: List interview stages
    question: Which interview stages exist in my ATS?
  phrasing_ops: 2
  slug: stackone-interview-stages-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Interviews API from StackOne — 2 operation(s) for interviews.
  name: StackOne Interviews API
  phrasing_intents:
  - id: ats_get_interview
    intent: Get one interview
    question: How do I look up a single interview by ID?
  - id: ats_list_interviews
    intent: List interviews
    question: Which interviews have been scheduled?
  phrasing_ops: 2
  slug: stackone-interviews-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Job Postings API from StackOne — 2 operation(s) for job postings.
  name: StackOne Job Postings API
  phrasing_intents:
  - id: ats_get_job_posting
    intent: Get one job posting
    question: How do I fetch a single job posting by ID?
  - id: ats_list_job_postings
    intent: List job postings
    question: Which job postings are open in my account?
  phrasing_ops: 2
  slug: stackone-job-postings-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Jobs API from StackOne — 2 operation(s) for jobs.
  name: StackOne Jobs API
  phrasing_intents:
  - id: ats_list_jobs
    intent: List jobs in the unified ATS
    question: Which jobs are listed in the unified applicant tracking system?
  - id: ats_get_job
    intent: Get a job in the unified ATS
    question: What details are stored for one job in the unified ATS?
  phrasing_ops: 2
  slug: stackone-jobs-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Lists API from StackOne — 2 operation(s) for lists.
  name: StackOne Lists API
  phrasing_intents:
  - id: crm_list_lists
    intent: List CRM contact lists
    question: Which contact lists exist in my CRM account?
  - id: crm_get_list
    intent: Get a contact list
    question: What are the details of one contact list?
  phrasing_ops: 2
  slug: stackone-lists-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Locations API from StackOne — 4 operation(s) for locations.
  name: StackOne Locations API
  phrasing_intents:
  - id: hris_list_locations
    intent: List HR locations
    question: Which HR locations are configured for my account?
  - id: ats_get_location
    intent: Get an ATS location
    question: What are the details of one location in the applicant tracking system?
  - id: hris_get_location
    intent: Get an HR location
    question: What are the details of one HR location?
  - id: ats_list_locations
    intent: List ATS locations
    question: Which locations are set up in the applicant tracking system?
  phrasing_ops: 4
  slug: stackone-locations-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Offers API from StackOne — 2 operation(s) for offers.
  name: StackOne Offers API
  phrasing_intents:
  - id: ats_get_offer
    intent: Get an offer
    question: What are the details of a specific offer?
  - id: ats_list_offers
    intent: List offers
    question: Which offers exist for an account?
  - id: ats_create_offer
    intent: Create an offer
    question: How do I create a new job offer?
  phrasing_ops: 3
  slug: stackone-offers-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Proxy API from StackOne — 1 operation(s) for proxy.
  name: StackOne Proxy API
  phrasing_intents:
  - id: stackone_proxy_request
    intent: Proxy a request to another service
    question: How do I call an external API through the unified proxy?
  phrasing_ops: 1
  slug: stackone-proxy-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Rejected Reasons API from StackOne — 2 operation(s) for rejected reasons.
  name: StackOne Rejected Reasons API
  phrasing_intents:
  - id: ats_get_rejected_reason
    intent: Get one rejected reason
    question: What is the reason a candidate was rejected?
  - id: ats_list_rejected_reasons
    intent: List rejected reasons
    question: Which reasons can I give for rejecting a candidate?
  phrasing_ops: 2
  slug: stackone-rejected-reasons-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Templates API from StackOne — 6 operation(s) for templates.
  name: StackOne Templates API
  phrasing_intents:
  - id: marketing_get_omni_channel_template
    intent: Get an omni-channel template
    question: How do I view the messages in an omni-channel template?
  - id: marketing_update_omni_channel_template
    intent: Update an omni-channel template
    question: How do I change the messages in an omni-channel template?
  - id: marketing_get_push_template
    intent: Get a push template
    question: What does a push template contain?
  - id: marketing_update_push_template
    intent: Update a push template
    question: How do I edit the messages in a push template?
  - id: marketing_list_push_templates
    intent: List push templates
    question: Which push templates exist in my account?
  - id: marketing_create_push_template
    intent: Create a push template
    question: How do I create a new push template?
  - id: marketing_list_email_templates
    intent: List email templates
    question: What email templates are available?
  - id: marketing_create_email_template
    intent: Create an email template
    question: How do I create an email template?
  phrasing_ops: 12
  slug: stackone-templates-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Time Off API from StackOne — 2 operation(s) for time off.
  name: StackOne Time Off API
  phrasing_intents:
  - id: hris_get_time_off_request
    intent: Get a time off request
    question: How do I look up one time off request by ID?
  - id: hris_update_time_off_request
    intent: Update a time off request
    question: How do I approve or reject a leave request?
  - id: hris_list_time_off_requests
    intent: List time off requests
    question: Which employees have taken time off this year?
  - id: hris_create_time_off_request
    intent: Request time off
    question: How do I submit a vacation request?
  phrasing_ops: 4
  slug: stackone-time-off-api
- baseURL: https://api.stackone.com
  baseurl_source: spec
  description: The Users API from StackOne — 2 operation(s) for users.
  name: StackOne Users API
  phrasing_intents:
  - id: ats_get_user
    intent: Get one ATS user
    question: How do I look up one talent sourcing user by ID?
  - id: ats_list_users
    intent: List ATS users
    question: Which talent sourcing users are in my ATS?
  phrasing_ops: 2
  slug: stackone-users-api
artifact_total: 595
collections:
- collection_type: postman
  name: Marketing Accounts API
  slug: postman-stackone-accounts-api
- collection_type: postman
  name: Marketing Accounts Applications API
  slug: postman-stackone-applications-api
- collection_type: postman
  name: Marketing Accounts Campaigns API
  slug: postman-stackone-campaigns-api
- collection_type: postman
  name: Marketing Accounts Candidates API
  slug: postman-stackone-candidates-api
- collection_type: postman
  name: Marketing Accounts Companies API
  slug: postman-stackone-companies-api
- collection_type: postman
  name: Marketing Accounts Connect Sessions API
  slug: postman-stackone-connect-sessions-api
- collection_type: postman
  name: Marketing Accounts Contacts API
  slug: postman-stackone-contacts-api
- collection_type: postman
  name: Marketing Accounts Departments API
  slug: postman-stackone-departments-api
- collection_type: postman
  name: Marketing Accounts Employees API
  slug: postman-stackone-employees-api
- collection_type: postman
  name: Marketing Accounts Employments API
  slug: postman-stackone-employments-api
- collection_type: postman
  name: Marketing Accounts Interview Stages API
  slug: postman-stackone-interview-stages-api
- collection_type: postman
  name: Marketing Accounts Interviews API
  slug: postman-stackone-interviews-api
- collection_type: postman
  name: Marketing Accounts Job Postings API
  slug: postman-stackone-job-postings-api
- collection_type: postman
  name: Marketing Accounts Jobs API
  slug: postman-stackone-jobs-api
- collection_type: postman
  name: Marketing Accounts Lists API
  slug: postman-stackone-lists-api
- collection_type: postman
  name: Marketing Accounts Locations API
  slug: postman-stackone-locations-api
- collection_type: postman
  name: Marketing Accounts Offers API
  slug: postman-stackone-offers-api
- collection_type: postman
  name: Marketing Accounts Proxy API
  slug: postman-stackone-proxy-api
- collection_type: postman
  name: Marketing Accounts Rejected Reasons API
  slug: postman-stackone-rejected-reasons-api
- collection_type: postman
  name: Marketing Accounts Templates API
  slug: postman-stackone-templates-api
- collection_type: postman
  name: Marketing Accounts Time Off API
  slug: postman-stackone-time-off-api
- collection_type: postman
  name: Marketing Accounts Users API
  slug: postman-stackone-users-api
- collection_type: open
  name: Marketing Accounts API
  slug: open-stackone-accounts-api
- collection_type: open
  name: Marketing Accounts Applications API
  slug: open-stackone-applications-api
- collection_type: open
  name: Marketing Accounts Campaigns API
  slug: open-stackone-campaigns-api
- collection_type: open
  name: Marketing Accounts Candidates API
  slug: open-stackone-candidates-api
- collection_type: open
  name: Marketing Accounts Companies API
  slug: open-stackone-companies-api
- collection_type: open
  name: Marketing Accounts Connect Sessions API
  slug: open-stackone-connect-sessions-api
- collection_type: open
  name: Marketing Accounts Contacts API
  slug: open-stackone-contacts-api
- collection_type: open
  name: Marketing Accounts Departments API
  slug: open-stackone-departments-api
- collection_type: open
  name: Marketing Accounts Employees API
  slug: open-stackone-employees-api
- collection_type: open
  name: Marketing Accounts Employments API
  slug: open-stackone-employments-api
- collection_type: open
  name: Marketing Accounts Interview Stages API
  slug: open-stackone-interview-stages-api
- collection_type: open
  name: Marketing Accounts Interviews API
  slug: open-stackone-interviews-api
- collection_type: open
  name: Marketing Accounts Job Postings API
  slug: open-stackone-job-postings-api
- collection_type: open
  name: Marketing Accounts Jobs API
  slug: open-stackone-jobs-api
- collection_type: open
  name: Marketing Accounts Lists API
  slug: open-stackone-lists-api
- collection_type: open
  name: Marketing Accounts Locations API
  slug: open-stackone-locations-api
- collection_type: open
  name: Marketing Accounts Offers API
  slug: open-stackone-offers-api
- collection_type: open
  name: Marketing Accounts Proxy API
  slug: open-stackone-proxy-api
- collection_type: open
  name: Marketing Accounts Rejected Reasons API
  slug: open-stackone-rejected-reasons-api
- collection_type: open
  name: Marketing Accounts Templates API
  slug: open-stackone-templates-api
- collection_type: open
  name: Marketing Accounts Time Off API
  slug: open-stackone-time-off-api
- collection_type: open
  name: Marketing Accounts Users API
  slug: open-stackone-users-api
- collection_type: open
  name: Marketing
  slug: open-stackone
common:
- group: commercial
  href: https://artifacts.apis.io/stackone/plans/stackone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stackone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stackone/rate-limits/stackone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stackone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stackone/finops/stackone-finops.yml
  title: ''
  type: FinOps
  url: finops/stackone-finops.yml
- group: other
  href: https://artifacts.apis.io/stackone/capabilities/stackone-capability-edges.yml
  title: StackOne Business Capability Map
  type: CapabilityMap
  url: capabilities/stackone-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/stackone/overview
- group: agent
  href: https://artifacts.apis.io/stackone/agentic-access/stackone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stackone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stackone/security/stackone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stackone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stackone/security/stackone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stackone/authentication/stackone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stackone-authentication.yml
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/StackOneHQ
- group: company
  title: AI Agent Integration Infrastructure | StackOne
  type: Website
  url: https://www.stackone.com/
- group: other
  title: Case Studies - Why Product Teams Build with Us | StackOne
  type: CaseStudies
  url: https://www.stackone.com/case-studies
- group: company
  title: AI Agent Integration Blog | StackOne
  type: Blog
  url: https://www.stackone.com/blog
- group: operate
  title: Changelog | StackOne
  type: ChangeLog
  url: https://www.stackone.com/changelog
- group: other
  title: Events — Meet the StackOne Team | StackOne
  type: Events
  url: https://www.stackone.com/events
- group: docs
  title: StackOne Basics - Stackone
  type: Documentation
  url: https://docs.stackone.com/guides/stackone-basics
- group: start
  title: Getting Started - Stackone
  type: GettingStarted
  url: https://docs.stackone.com/agents/guides/getting-started
- group: company
  title: About Us | Integration Infrastructure for AI Agents | StackOne
  type: About
  url: https://www.stackone.com/company
- group: commercial
  title: Pricing & Plans
  type: Pricing
  url: https://www.stackone.com/pricing/
- group: operate
  title: StackOne Status
  type: StatusPage
  url: https://status.stackone.com/
- group: start
  title: StackOne Dashboard
  type: Login
  url: https://app.stackone.com/
- group: company
  title: Technology Partnerships for AI Agents | StackOne
  type: Partners
  url: https://www.stackone.com/partners
- group: build
  title: 550+ AI agent Connectors & Integrations | StackOne
  type: Integrations
  url: https://www.stackone.com/connectors/
- group: company
  title: StackOne on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/stackonehq/
- group: other
  title: StackOne on X
  type: X
  url: https://x.com/StackOneHQ
- group: build
  title: StackOne API SDKs
  type: SDKs
  url: https://docs.stackone.com/guides/stackone-api-sdks
- group: build
  title: StackOne TypeScript SDK
  type: SDKTypeScript
  url: https://github.com/StackOneHQ/stackone-client-typescript
- group: build
  title: StackOne Python AI SDK
  type: SDKPython
  url: https://github.com/StackOneHQ/stackone-ai-python
- group: build
  title: StackOne Node.js AI SDK
  type: SDKNode
  url: https://github.com/StackOneHQ/stackone-ai-node
- group: build
  title: StackOne Ruby SDK
  type: SDKRuby
  url: https://github.com/StackOneHQ/stackone-client-ruby
- group: build
  title: StackOne Java SDK
  type: SDKJava
  url: https://github.com/StackOneHQ/stackone-client-java
- group: build
  title: StackOne PHP SDK
  type: SDKPHP
  url: https://github.com/stackoneHQ/stackone-client-php
- group: build
  title: StackOne C# SDK
  type: SDKCSharp
  url: https://github.com/StackOneHQ/stackone-client-csharp
- group: build
  title: StackOne TypeScript SDK on npm
  type: SDKPackage
  url: https://www.npmjs.com/package/@stackone/stackone-client-ts
- group: build
  title: StackOne Ruby SDK on RubyGems
  type: SDKPackage
  url: https://rubygems.org/gems/stackone_client
- group: build
  title: StackOne PHP SDK on Packagist
  type: SDKPackage
  url: https://packagist.org/packages/stackone/client-sdk
- group: build
  title: StackOne Postman Collection
  type: PostmanCollection
  url: https://github.com/StackOneHQ/stackone-client-postman
- group: agent
  title: StackOne MCP Server Quickstart
  type: MCPServer
  url: https://docs.stackone.com/mcp/quickstart
- group: agent
  title: 'Tool Gateway MCP: the enterprise MCP gateway | StackOne'
  type: MCPGateway
  url: https://www.stackone.com/platform/mcp/
- group: other
  title: StackOne A2A Protocol
  type: A2AProtocol
  url: https://docs.stackone.com/a2a/introduction
- group: build
  title: StackOne TypeScript Toolset for AI Agents
  type: AIToolset
  url: https://docs.stackone.com/agents/typescript/introduction
- group: docs
  title: StackOne OpenAPI Tools
  type: OpenAPI
  url: https://docs.stackone.com/agents/guides/openapi-tools
- group: build
  title: StackOne Integration Hub
  type: IntegrationHub
  url: https://hub.stackone.com/about
- group: agent
  title: StackOne llms.txt
  type: LlmsText
  url: https://docs.stackone.com/llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://www.stackone.com/connectors/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackonehq/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackonehq/powerful-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackonehq/agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackonehq/stackone-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/stackonehq/mcp-clients-scorecard
created: '2025-06-05'
description: 'StackOne is a Tool Gateway that connects AI agents to business applications, exposed through an MCP gateway, A2A agents and a Platform API, with agent authentication, tool discovery, tool policies, prompt-injection defense (StackOne Defender), an agent execution engine, observability and an AI integration builder. Its earlier Unified APIs (HRIS, ATS, CRM, LMS, IAM, Documents, Marketing, Ticketing, Messaging, Screening) are legacy: no longer in active development, with existing functionality still supported.'
examples:
- key_count: 4
  name: StackOne List Employees Example
  slug: stackone-list-employees-example
features:
- name: MCP Gateway
- name: Tool Discovery
- name: Agent Auth
- name: Policies
- name: StackOne Defender (prompt-injection defense)
- name: Agent Execution Engine
- name: Observability
- name: AI Integration Builder
- name: Platform APIs
- name: API Keys
- name: Request Logs
- name: Webhooks
- name: Manage Integrations
- name: Manage Projects
- name: Manage Organizations
- name: Liberaries
- name: SDKs
- name: Advanced Parameters
- name: Pagination
- name: StackOne Identifiers
- name: Rate Limiting
- name: OpenAPI Tools
- name: Tool Filtering
- name: Artificial Intelligence
- name: RAG
- name: SLA Guaranteed Integrations
- name: Native Webhooks
- name: Synthetic Webhooks
- name: Authentication UI
- name: Multi-Region
- name: Hybrid Deployment
- name: MCP Server
- name: A2A Protocol
- name: Actions API
- name: Connector Builder
- name: Proxy Requests
- name: Sandbox Environments
- name: Unified APIs
- name: Custom Unified Fields
- name: Integration Hub
- name: Authentication Links
finops:
- has_sources: true
  method: derived
  name: StackOne Finops
  primary_unit: seat
  service_category: ''
  slug: stackone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stackone.png
integrations:
- name: 15five
- name: IAM
- name: 1Password
- name: 360 Learning
- name: Learning
- name: ADP Workforce Now
- name: HRIS
- name: Aircall
- name: Airship
- name: Marketing
- name: Ansible
- name: Anthropic
- name: Articulate
- name: Asana
- name: Ticketing
- name: Ashby
- name: ATS
- name: Attio
- name: CRM
- name: Autodesk
- name: Avature
- name: BambooHR
- name: Bitwarden
- name: Box
- name: Braze
- name: Breathe
- name: Breezy
- name: Bullhorn
- name: Canva
- name: Cezanne HR
- name: CharlieHR
- name: CheckMK
- name: ClearCompany Learning (fka Brainier)
- name: Cloudways
- name: Confluence
- name: Documents
- name: Contentful
- name: Cornerstone
- name: Coursera
- name: DATEV
- name: Databricks
- name: Deel
- name: Dialpad
- name: Dixa
- name: Docebo
- name: Domo
- name: Dropbox
- name: Dropbox Sign
- name: Duo
- name: EasyLlama
- name: Egnyte
- name: Elastic
- name: Employment Hero
- name: Envoy
- name: Eploy
- name: Factorial
- name: Fivetran
- name: Freshsales
- name: Freshteam
- name: GitHub
- name: Go1
- name: Gong
- name: Google Drive
- name: Google Workspace
- name: Greenhouse
- name: Gusto
- name: HR Cloud
- name: HaileyHR
- name: Harvest
- name: Hibob
- name: Hubspot CRM
- name: Humaans
- name: IRIS Cascade HR
- name: Intercom
- name: Ironclad
- name: Iterable
- name: JazzHR
- name: JetBrains
- name: Jira
- name: Kameleoon
- name: Klaviyo
- name: Lacework
- name: LastPass
- name: Lattice
- name: Leapsome
- name: Lever
- name: LinkedIn Learning
- name: LogicMelon
- name: Make
- name: Matillion
- name: MeisterTask
- name: Mercury
- name: Microsoft Dynamics 365
- name: Mixpanel
- name: MoEngage
- name: NetSuite
- name: Netlify
- name: Notion
- name: Okta
- name: OneDrive
- name: OneLogin
- name: Oneflow
- name: OpenAI
- name: OpenVPN
- name: Oracle Fusion
- name: Oracle HCM
- name: Oyster
- name: Payfit
- name: Personio
- name: Pinpoint
- name: Pipedrive
- name: Planday
- name: Qlik
- name: Recruitee
- name: Recruiterflow
- name: Remote
- name: Render
- name: Retool
- name: RingCentral
- name: Rollbar
- name: SAP SuccessFactors
- name: Sage HR
- name: Salesforce
- name: Salesforce Marketing Cloud
- name: Salesloft
- name: Scaleway
- name: Scoro
- name: SendGrid
- name: SharePoint
- name: Slack
- name: Messaging
- name: SmartRecruiters
- name: Smartsheet
- name: SonarCloud
- name: Sophos
- name: Spendesk
- name: SpotDraft
- name: Staffology HR
- name: Tableau
- name: TalentLMS
- name: TeamTailor
- name: TeamViewer
- name: Teamwork
- name: Terraform
- name: Thrive
- name: Toggl
- name: Twilio
- name: UKG Pro
- name: UKG Ready
- name: Udemy
- name: Vincere
- name: WebEx
- name: Webflow
- name: Workable
- name: Workday
- name: Workday RAAS
- name: Zelt
- name: Azure DevOps
- name: Early Access
- name: GitHub Issues
- name: Gmail
- name: Google Calendar
- name: HubSpot Ticketing
- name: Teams
- name: Trello
- name: Zendesk
- name: AFAS Software
- name: Coming Soon
- name: Abacus
- name: Absorb
- name: Accelo
- name: Act
- name: ActiveCampaign
- name: Adobe
- name: Adobe Marketo Engage
- name: Affinity
- name: Agile CRM
- name: Amazon Redshift
- name: DB
- name: Apollo
- name: Attensi
- name: Attentive
- name: Avada
- name: Beekeeper
- name: Blackbaud CRM
- name: Bloomreach
- name: Brevo
- name: BrightHR
- name: CATS
- name: Capsule
- name: ChartHop
- name: CircleCI
- name: Cisco Meraki
- name: CleverTap
- name: ClickUp
- name: Clockwork Recruiting
- name: Close
- name: Collage
- name: Comeet
- name: Copper
- name: Darwinbox
- name: Datadog
- name: Dayforce
- name: Dotdigital
- name: Drip
- name: Elasticsearch
- name: Emarsys
- name: Encharge
- name: EngageATS
- name: EngageBay
- name: Foundry Intent
- name: Fountain
- name: Gem
- name: GetResponse
- name: HR Duo
- name: HR Partner
- name: Hireology
- name: Homerun
- name: HubSpot Marketing
- name: Humanforce
- name: IFS
- name: Infobip
- name: Insider
- name: Insightly
- name: Insperity
- name: Invision Community
- name: JobAdder
- name: JobDiva
- name: JobDone
- name: JobScore
- name: Jobsoid
- name: Jobvite
- name: JustGiving
- name: Justworks
- name: Kallidus
- name: Keap
- name: Keka
- name: LMS365
- name: Linear
- name: Listrak
- name: Lucca
- name: MHR
- name: Mailchimp
- name: Microsoft Dynamics 365
- name: Accounting
- name: Monday.com
- name: MongoDB
- name: MySQL
- name: Namely
- name: NeonCRM
- name: Nimble
- name: Nmbrs
- name: Nutshell
- name: Officient
- name: Omnisend
- name: OneSignal
- name: Optimizely
- name: Oracle Taleo
- name: Outlook
- name: Paychex
- name: Paycom
- name: Paycor
- name: Paylocity
- name: PeopleHR
- name: Pinecone
- name: Pipeliner
- name: Polymer
- name: PostgreSQL
- name: Productboard
- name: Proliant
- name: Quickbooks Online
- name: Recruitive
- name: Rippling
- name: Rydoo
- name: SD Worx
- name: Sage Intacct
- name: Sales Impact Academy
- name: Salesflare
- name: Screenloop
- name: Seismic
- name: Sendinblue
- name: ServiceNow
- name: Sesame
- name: SharpSpring
- name: Shopify
- name: Simployer
- name: Skilljar
- name: Snowflake
- name: Splunk
- name: Square Payroll
- name: Stripe
- name: SugarCRM
- name: Supermetrics
- name: SurveyMonkey
- name: TalentLyft
- name: Teamleader
- name: Thryv
- name: Travis CI
- name: TriNet
- name: Vendasta
- name: Vibes
- name: Vtiger
- name: WebEngage
- name: WhatsApp
- name: Xero
- name: Zendesk Sell
- name: Zenefits
- name: Zoho CRM
- name: Zoho People
- name: edrone
- name: iCIMS
- name: turbopuffer
json_schemas:
- name: Account
  property_count: 11
  slug: stackone-account
- name: AccountAddress
  property_count: 7
  slug: stackone-accountaddress
- name: AccountResult
  property_count: 2
  slug: stackone-accountresult
- name: AccountsPaginated
  property_count: 3
  slug: stackone-accountspaginated
- name: Answer
  property_count: 3
  slug: stackone-answer
- name: AnswerEnum
  property_count: 2
  slug: stackone-answerenum
- name: Application
  property_count: 16
  slug: stackone-application
- name: ApplicationAttachment
  property_count: 4
  slug: stackone-applicationattachment
- name: ApplicationCandidate
  property_count: 3
  slug: stackone-applicationcandidate
- name: ApplicationResult
  property_count: 2
  slug: stackone-applicationresult
- name: ApplicationsPaginated
  property_count: 3
  slug: stackone-applicationspaginated
- name: ApplicationStatusEnum
  property_count: 2
  slug: stackone-applicationstatusenum
- name: AtsCreateApplicationRequestDto
  property_count: 7
  slug: stackone-atscreateapplicationrequestdto
- name: AtsCreateCandidateRequestDto
  property_count: 8
  slug: stackone-atscreatecandidaterequestdto
- name: AtsCreateNotesRequestDto
  property_count: 2
  slug: stackone-atscreatenotesrequestdto
- name: AtsCreateOfferRequestDto
  property_count: 6
  slug: stackone-atscreateofferrequestdto
- name: ATSLocation
  property_count: 2
  slug: stackone-atslocation
- name: ATSLocationResult
  property_count: 2
  slug: stackone-atslocationresult
- name: ATSLocationsPaginated
  property_count: 3
  slug: stackone-atslocationspaginated
- name: AtsUpdateApplicationRequestDto
  property_count: 7
  slug: stackone-atsupdateapplicationrequestdto
- name: AtsUpdateCandidatesRequestDto
  property_count: 8
  slug: stackone-atsupdatecandidatesrequestdto
- name: AttachmentType
  property_count: 2
  slug: stackone-attachmenttype
- name: Campaign
  property_count: 12
  slug: stackone-campaign
- name: CampaignResult
  property_count: 2
  slug: stackone-campaignresult
- name: CampaignsPaginated
  property_count: 3
  slug: stackone-campaignspaginated
- name: StackOne Candidate
  property_count: 10
  slug: stackone-candidate
- name: CandidateEmail
  property_count: 2
  slug: stackone-candidateemail
- name: CandidateResult
  property_count: 2
  slug: stackone-candidateresult
- name: CandidatesPaginated
  property_count: 3
  slug: stackone-candidatespaginated
- name: CompaniesPaginated
  property_count: 3
  slug: stackone-companiespaginated
- name: Company
  property_count: 5
  slug: stackone-company
- name: CompanyResult
  property_count: 2
  slug: stackone-companyresult
- name: Compensation
  property_count: 8
  slug: stackone-compensation
- name: ConnectSession
  property_count: 9
  slug: stackone-connectsession
- name: ConnectSessionAuthenticate
  property_count: 1
  slug: stackone-connectsessionauthenticate
- name: ConnectSessionCreate
  property_count: 7
  slug: stackone-connectsessioncreate
- name: ConnectSessionToken
  property_count: 10
  slug: stackone-connectsessiontoken
- name: Contact
  property_count: 10
  slug: stackone-contact
- name: ContactResult
  property_count: 2
  slug: stackone-contactresult
- name: ContactsPaginated
  property_count: 3
  slug: stackone-contactspaginated
- name: Content
  property_count: 2
  slug: stackone-content
- name: CountryCodeEnum
  property_count: 2
  slug: stackone-countrycodeenum
- name: CreateCandidateNoteResult
  property_count: 3
  slug: stackone-createcandidatenoteresult
- name: CreateEmployeeResult
  property_count: 3
  slug: stackone-createemployeeresult
- name: CreateOfferResult
  property_count: 3
  slug: stackone-createofferresult
- name: CreateResult
  property_count: 3
  slug: stackone-createresult
- name: CreateTemplateResult
  property_count: 3
  slug: stackone-createtemplateresult
- name: CreateTimeOffResult
  property_count: 3
  slug: stackone-createtimeoffresult
- name: CrmCreateContactRequestDto
  property_count: 7
  slug: stackone-crmcreatecontactrequestdto
- name: Department
  property_count: 2
  slug: stackone-department
- name: DepartmentResult
  property_count: 2
  slug: stackone-departmentresult
- name: DepartmentsPaginated
  property_count: 3
  slug: stackone-departmentspaginated
- name: EmailMessageContents
  property_count: 5
  slug: stackone-emailmessagecontents
- name: EmailMessages
  property_count: 4
  slug: stackone-emailmessages
- name: StackOne Employee
  property_count: 13
  slug: stackone-employee
- name: EmployeeCustomFields
  property_count: 7
  slug: stackone-employeecustomfields
- name: EmployeeCustomFieldTypeEnum
  property_count: 2
  slug: stackone-employeecustomfieldtypeenum
- name: EmployeeResult
  property_count: 2
  slug: stackone-employeeresult
- name: EmployeesPaginated
  property_count: 3
  slug: stackone-employeespaginated
- name: Employment
  property_count: 12
  slug: stackone-employment
- name: EmploymentResult
  property_count: 2
  slug: stackone-employmentresult
- name: EmploymentScheduleTypeEnum
  property_count: 2
  slug: stackone-employmentscheduletypeenum
- name: EmploymentsPaginated
  property_count: 3
  slug: stackone-employmentspaginated
- name: EmploymentStatusEnum
  property_count: 2
  slug: stackone-employmentstatusenum
- name: EmploymentTypeEnum
  property_count: 2
  slug: stackone-employmenttypeenum
- name: EthnicityEnum
  property_count: 2
  slug: stackone-ethnicityenum
- name: GenderEnum
  property_count: 2
  slug: stackone-genderenum
- name: HiringTeam
  property_count: 5
  slug: stackone-hiringteam
- name: HrisCreateEmployeeRequestDto
  property_count: 31
  slug: stackone-hriscreateemployeerequestdto
- name: HrisCreateTimeOffRequestDto
  property_count: 6
  slug: stackone-hriscreatetimeoffrequestdto
- name: HRISLocation
  property_count: 13
  slug: stackone-hrislocation
- name: HRISLocationResult
  property_count: 2
  slug: stackone-hrislocationresult
- name: HrisLocationsCreateRequestDto
  property_count: 8
  slug: stackone-hrislocationscreaterequestdto
- name: HRISLocationsPaginated
  property_count: 3
  slug: stackone-hrislocationspaginated
- name: Image
  property_count: 2
  slug: stackone-image
- name: Interview
  property_count: 13
  slug: stackone-interview
- name: Interviewer
  property_count: 5
  slug: stackone-interviewer
- name: InterviewPart
  property_count: 6
  slug: stackone-interviewpart
- name: InterviewsPaginated
  property_count: 3
  slug: stackone-interviewspaginated
- name: InterviewsResult
  property_count: 2
  slug: stackone-interviewsresult
- name: InterviewStage
  property_count: 5
  slug: stackone-interviewstage
- name: InterviewStageResult
  property_count: 2
  slug: stackone-interviewstageresult
- name: InterviewStagesPaginated
  property_count: 3
  slug: stackone-interviewstagespaginated
- name: InterviewStatusEnum
  property_count: 2
  slug: stackone-interviewstatusenum
- name: ISO3166_2SubDivisionEnum
  property_count: 2
  slug: stackone-iso3166-2subdivisionenum
- name: Job
  property_count: 11
  slug: stackone-job
- name: JobPosting
  property_count: 15
  slug: stackone-jobposting
- name: JobPostingResult
  property_count: 2
  slug: stackone-jobpostingresult
- name: JobPostingsPaginated
  property_count: 3
  slug: stackone-jobpostingspaginated
- name: JobResult
  property_count: 2
  slug: stackone-jobresult
- name: JobsPaginated
  property_count: 3
  slug: stackone-jobspaginated
- name: JobStatusEnum
  property_count: 2
  slug: stackone-jobstatusenum
- name: LinkedAccount
  property_count: 9
  slug: stackone-linkedaccount
- name: LinkedAccountMeta
  property_count: 3
  slug: stackone-linkedaccountmeta
- name: List
  property_count: 6
  slug: stackone-list
- name: ListResult
  property_count: 2
  slug: stackone-listresult
- name: ListsPaginated
  property_count: 3
  slug: stackone-listspaginated
- name: ListTypeEnum
  property_count: 2
  slug: stackone-listtypeenum
- name: Location
  property_count: 2
  slug: stackone-location
- name: LocationTypeEnum
  property_count: 2
  slug: stackone-locationtypeenum
- name: MaritalStatusEnum
  property_count: 2
  slug: stackone-maritalstatusenum
- name: MarketingCreateEmailTemplateRequestDto
  property_count: 4
  slug: stackone-marketingcreateemailtemplaterequestdto
- name: MarketingCreatePushTemplateRequestDto
  property_count: 4
  slug: stackone-marketingcreatepushtemplaterequestdto
- name: MarketingCreateTemplateRequestDto
  property_count: 4
  slug: stackone-marketingcreatetemplaterequestdto
- name: Message
  property_count: 4
  slug: stackone-message
- name: MessageTypeEnum
  property_count: 2
  slug: stackone-messagetypeenum
- name: Note
  property_count: 6
  slug: stackone-note
- name: NoteResult
  property_count: 2
  slug: stackone-noteresult
- name: NotesPaginated
  property_count: 3
  slug: stackone-notespaginated
- name: NotesVisibilityEnum
  property_count: 2
  slug: stackone-notesvisibilityenum
- name: Offer
  property_count: 9
  slug: stackone-offer
- name: OfferHistory
  property_count: 5
  slug: stackone-offerhistory
- name: OffersPaginated
  property_count: 3
  slug: stackone-offerspaginated
- name: OffersResult
  property_count: 2
  slug: stackone-offersresult
- name: OfferStatusEnum
  property_count: 2
  slug: stackone-offerstatusenum
- name: PayFrequencyEnum
  property_count: 2
  slug: stackone-payfrequencyenum
- name: PayPeriodEnum
  property_count: 2
  slug: stackone-payperiodenum
- name: ProxyRequestBody
  property_count: 5
  slug: stackone-proxyrequestbody
- name: PushMessageContents
  property_count: 1
  slug: stackone-pushmessagecontents
- name: PushMessages
  property_count: 4
  slug: stackone-pushmessages
- name: Questionnaire
  property_count: 2
  slug: stackone-questionnaire
- name: RejectedReason
  property_count: 3
  slug: stackone-rejectedreason
- name: RejectedReasonResult
  property_count: 2
  slug: stackone-rejectedreasonresult
- name: RejectedReasonsPaginated
  property_count: 3
  slug: stackone-rejectedreasonspaginated
- name: RejectedReasonTypeEnum
  property_count: 2
  slug: stackone-rejectedreasontypeenum
- name: SmsMessageContents
  property_count: 2
  slug: stackone-smsmessagecontents
- name: SocialLink
  property_count: 2
  slug: stackone-sociallink
- name: Template
  property_count: 5
  slug: stackone-template
- name: TemplateResult
  property_count: 2
  slug: stackone-templateresult
- name: TemplatesPaginated
  property_count: 3
  slug: stackone-templatespaginated
- name: TimeOff
  property_count: 9
  slug: stackone-timeoff
- name: TimeOffPaginated
  property_count: 3
  slug: stackone-timeoffpaginated
- name: TimeOffResult
  property_count: 2
  slug: stackone-timeoffresult
- name: TimeOffStatusEnum
  property_count: 2
  slug: stackone-timeoffstatusenum
- name: TimeOffTypeEnum
  property_count: 2
  slug: stackone-timeofftypeenum
- name: UpdateResult
  property_count: 3
  slug: stackone-updateresult
- name: User
  property_count: 6
  slug: stackone-user
- name: UserResult
  property_count: 2
  slug: stackone-userresult
- name: UsersPaginated
  property_count: 3
  slug: stackone-userspaginated
json_structures:
- name: StackOne Employee Structure
  property_count: 0
  slug: stackone-employee-structure
- name: StackOne Structure
  property_count: 0
  slug: stackone-structure
jsonld:
- class_count: 11
  name: Stackone Context
  property_count: 5
  slug: stackone-context
layout: provider
mcp_servers:
- description: Endpoints https://api.stackone.com/mcp and https://mcp.stackone.com/mcp (both answer 401 without credentials, probed 2026-10-14).
  name: StackOne MCP Server Quickstart
  slug: stackone-mcp-server-quickstart
- description: Remote MCP server at mcp.stackone.com over HTTP.
  name: StackOne MCP Server
  slug: stackone
modified: '2026-10-14'
name: StackOne
nav: Providers
network: true
overview: 'StackOne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Accounts API, Applications API, Campaigns API, and 30 more. Tagged areas include AI Agents, MCP, and AI Agent Infrastructure.


  The StackOne catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  StackOne''s developer surface includes authentication, engineering blog, changelog, documentation, getting-started guide, pricing, and 44 more developer resources.'
plans:
- name: StackOne Plans Pricing
  plan_count: 5
  slug: stackone-plans-pricing
- name: StackOne Price Estimates
  plan_count: 0
  slug: stackone-price-estimates
random_paper: 16
rate_limits:
- limit_count: 3
  name: StackOne Rate Limits
  slug: stackone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: StackOne — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: stackone-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: StackOne API Rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: stackone-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.28
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.3
    catalog_earned_first_party: 12.0
    catalog_gap: 58.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 9.8
    contract_quality: 57.5
    developer_ergonomics: 59.8
    discoverability: 58.3
    operational_transparency: 45.2
  previous_composite: 50.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stackone/stackone-2026-06-20T194449.png
security:
- kind: authentication
  name: StackOne Authentication
  slug: stackone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StackOne Domain Security
  slug: stackone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: StackOne Trust Center
  slug: stackone-trust-center
  summary_line: SOC 2, ISO 27001
slug: stackone
tags:
- AI Agents
- MCP
- AI Agent Infrastructure
use_cases:
- name: AI Agents
- name: People Tech
- name: Recruitment
- name: Learning
- name: Assessment & Background Check
- name: Global Employment
- name: Benefits
- name: Fintech
- name: Security & Compliance
website: https://www.stackone.com/
---
