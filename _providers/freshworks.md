---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Freshworks Agentic Access
  operation_count: 158
  slug: freshworks-agentic-access
  summary_line: 158 operations · 70 acting
api_count: 6
apis:
- description: 'The Freshmarketer API provides developer access to marketing automation capabilities within the Freshmarketer platform. It enables programmatic management of marketing campaigns, contact lists, email '
  name: Freshworks Freshmarketer API
  slug: freshmarketer-api
- description: The Freshworks App SDK enables developers to build custom applications and extensions that run within the Freshworks product ecosystem. It provides tools for creating apps for Freshdesk, Freshservice,
  name: Freshworks App SDK
  slug: freshworks-app-sdk
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage company accounts with which you have business relationships.
  name: freshworks Accounts API
  slug: freshworks-accounts-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage chat agents and their availability.
  name: freshworks Agents API
  slug: freshworks-agents-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage job applicants and their application details.
  name: freshworks Applicants API
  slug: freshworks-applicants-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage scheduled appointments and meetings.
  name: freshworks Appointments API
  slug: freshworks-appointments-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage IT assets including hardware, software, and configurations.
  name: freshworks Assets API
  slug: freshworks-assets-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage organizational branch or office locations.
  name: freshworks Branches API
  slug: freshworks-branches-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage business hours configurations.
  name: freshworks Business Hours API
  slug: freshworks-business-hours-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Access call center metrics and analytics data.
  name: freshworks Call Metrics API
  slug: freshworks-call-metrics-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Access call records, call details, and call metrics from the Freshcaller system.
  name: freshworks Calls API
  slug: freshworks-calls-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage change requests for controlled modifications to IT infrastructure.
  name: freshworks Changes API
  slug: freshworks-changes-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage messaging channels and their configurations.
  name: freshworks Channels API
  slug: freshworks-channels-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage company records associated with contacts.
  name: freshworks Companies API
  slug: freshworks-companies-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage customer contacts including creation, updates, merging, and deactivation.
  name: freshworks Contacts API
  slug: freshworks-contacts-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage customer conversations and their lifecycle.
  name: freshworks Conversations API
  slug: freshworks-conversations-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage sales deals and their pipeline progression.
  name: freshworks Deals API
  slug: freshworks-deals-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage organizational department records.
  name: freshworks Departments API
  slug: freshworks-departments-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage email configuration settings for the helpdesk.
  name: freshworks Email Configs API
  slug: freshworks-email-configs-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage employee records including personal information, job details, and employment history.
  name: freshworks Employees API
  slug: freshworks-employees-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage agent groups for conversation routing.
  name: freshworks Groups API
  slug: freshworks-groups-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage job postings and their associated applicant fields.
  name: freshworks Job Postings API
  slug: freshworks-job-postings-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage sales leads before they are converted to contacts or accounts.
  name: freshworks Leads API
  slug: freshworks-leads-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage employee levels and designations.
  name: freshworks Levels API
  slug: freshworks-levels-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage office and facility locations.
  name: freshworks Locations API
  slug: freshworks-locations-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Send and retrieve messages within conversations.
  name: freshworks Messages API
  slug: freshworks-messages-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage notes attached to CRM records.
  name: freshworks Notes API
  slug: freshworks-notes-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage problem records for root cause analysis of recurring incidents.
  name: freshworks Problems API
  slug: freshworks-problems-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage products associated with the helpdesk.
  name: freshworks Products API
  slug: freshworks-products-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage release records for deploying changes to production.
  name: freshworks Releases API
  slug: freshworks-releases-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage requesters who submit tickets to the service desk.
  name: freshworks Requesters API
  slug: freshworks-requesters-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage agent roles and permissions.
  name: freshworks Roles API
  slug: freshworks-roles-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Track and manage sales activity records.
  name: freshworks Sales Activities API
  slug: freshworks-sales-activities-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage service catalog items available for request.
  name: freshworks Service Catalog API
  slug: freshworks-service-catalog-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage SLA policies for ticket response and resolution targets.
  name: freshworks SLA Policies API
  slug: freshworks-sla-policies-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage sub-departments within departments.
  name: freshworks Sub-Departments API
  slug: freshworks-sub-departments-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage customer satisfaction surveys.
  name: freshworks Surveys API
  slug: freshworks-surveys-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage tasks associated with sales activities.
  name: freshworks Tasks API
  slug: freshworks-tasks-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage agent teams for call routing and organization.
  name: freshworks Teams API
  slug: freshworks-teams-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage helpdesk tickets including creation, updates, assignment, and resolution workflows.
  name: freshworks Tickets API
  slug: freshworks-tickets-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Track time spent on tickets.
  name: freshworks Time Entries API
  slug: freshworks-time-entries-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage time-off types and employee leave requests.
  name: freshworks Time Off API
  slug: freshworks-time-off-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage agent users in the Freshcaller system including creation, updates, and status management.
  name: freshworks Users API
  slug: freshworks-users-api
- baseURL: https://domain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage vendor records for IT procurement and contracts.
  name: freshworks Vendors API
  slug: freshworks-vendors-api
artifact_total: 197
asyncapis:
- description: Freshworks products support webhook callbacks that notify external applications when specific events occur within the helpdesk, service desk, CRM, and messaging platforms. Webhooks are configured thro
  name: Freshworks Webhook Events
  slug: freshworks-webhooks-asyncapi
collections:
- collection_type: open
  name: Freshworks Freshcaller Accounts API
  slug: open-freshworks-accounts-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Agents API
  slug: open-freshworks-agents-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Applicants API
  slug: open-freshworks-applicants-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Appointments API
  slug: open-freshworks-appointments-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Assets API
  slug: open-freshworks-assets-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Branches API
  slug: open-freshworks-branches-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Business Hours API
  slug: open-freshworks-business-hours-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Call Metrics API
  slug: open-freshworks-call-metrics-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Calls API
  slug: open-freshworks-calls-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Changes API
  slug: open-freshworks-changes-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Channels API
  slug: open-freshworks-channels-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Companies API
  slug: open-freshworks-companies-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Contacts API
  slug: open-freshworks-contacts-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Conversations API
  slug: open-freshworks-conversations-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Deals API
  slug: open-freshworks-deals-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Departments API
  slug: open-freshworks-departments-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Email Configs API
  slug: open-freshworks-email-configs-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Employees API
  slug: open-freshworks-employees-api
- collection_type: open
  name: Freshworks Freshcaller API
  slug: open-freshworks-freshcaller-api
- collection_type: open
  name: Freshworks Freshchat API
  slug: open-freshworks-freshchat-api
- collection_type: open
  name: Freshworks Freshdesk API
  slug: open-freshworks-freshdesk-api
- collection_type: open
  name: Freshworks Freshsales API
  slug: open-freshworks-freshsales-api
- collection_type: open
  name: Freshworks Freshservice API
  slug: open-freshworks-freshservice-api
- collection_type: open
  name: Freshworks Freshteam API
  slug: open-freshworks-freshteam-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Groups API
  slug: open-freshworks-groups-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Job Postings API
  slug: open-freshworks-job-postings-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Leads API
  slug: open-freshworks-leads-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Levels API
  slug: open-freshworks-levels-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Locations API
  slug: open-freshworks-locations-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Messages API
  slug: open-freshworks-messages-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Notes API
  slug: open-freshworks-notes-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Problems API
  slug: open-freshworks-problems-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Products API
  slug: open-freshworks-products-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Releases API
  slug: open-freshworks-releases-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Requesters API
  slug: open-freshworks-requesters-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Roles API
  slug: open-freshworks-roles-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Sales Activities API
  slug: open-freshworks-sales-activities-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Service Catalog API
  slug: open-freshworks-service-catalog-api
- collection_type: open
  name: Freshworks Freshcaller Accounts SLA Policies API
  slug: open-freshworks-sla-policies-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Sub-Departments API
  slug: open-freshworks-sub-departments-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Surveys API
  slug: open-freshworks-surveys-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Tasks API
  slug: open-freshworks-tasks-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Teams API
  slug: open-freshworks-teams-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Tickets API
  slug: open-freshworks-tickets-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Time Entries API
  slug: open-freshworks-time-entries-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Time Off API
  slug: open-freshworks-time-off-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Users API
  slug: open-freshworks-users-api
- collection_type: open
  name: Freshworks Freshcaller Accounts Vendors API
  slug: open-freshworks-vendors-api
common:
- group: commercial
  href: https://artifacts.apis.io/freshworks/finops/freshworks-finops.yml
  title: ''
  type: FinOps
  url: finops/freshworks-finops.yml
- group: operate
  href: https://artifacts.apis.io/freshworks/rate-limits/freshworks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freshworks-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freshworks.com/freshservice/pricing/
- group: commercial
  href: https://artifacts.apis.io/freshworks/plans/freshworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freshworks-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://freshworks.com
- group: other
  href: https://artifacts.apis.io/freshworks/capabilities/freshworks-capability-edges.yml
  title: freshworks Business Capability Map
  type: CapabilityMap
  url: capabilities/freshworks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freshworks/agentic-access/freshworks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freshworks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freshworks/security/freshworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshworks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freshworks/authentication/freshworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freshworks-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freshworks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freshworks-inc
- group: docs
  href: https://artifacts.apis.io/freshworks/asyncapi/freshworks-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/freshworks-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/freshworks/json-schema/freshworks-ticket-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/freshworks-ticket-schema.json
- group: docs
  href: https://artifacts.apis.io/freshworks/json-schema/freshworks-contact-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/freshworks-contact-schema.json
- group: design
  href: https://artifacts.apis.io/freshworks/json-ld/freshworks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freshworks-context.jsonld
description: Freshworks is a software company that develops cloud-based business software including customer support, IT service management, sales force automation, marketing automation, and HR applications.
features:
- Freshdesk Growth at $19/agent/mo with shared inbox + reports
- Freshdesk Pro at $55/agent/mo with custom objects + Freddy AI
- Freshdesk Enterprise at $89/agent/mo with audit logs + approval workflows
- Freshchat, Freshsales (CRM), Freshservice (ITSM) parallel tiers
- 'Freddy AI Agent: 500 sessions/mo on Pro+'
- Freddy AI Copilot and Insights
- REST API per product (Freshdesk, Freshchat, Freshsales)
- 'Tier-based rate limits: 100 (Growth), 400 (Pro), 700 (Enterprise) req/min'
- OAuth 2.0 + API keys
- Webhooks for ticket, contact, conversation events
- Marketplace for Freshworks apps
- Custom Apps SDK
- Multilingual help desk (40+ languages)
- 5,000 collaborators included on Growth+
- Unified CRM across Sales, Marketing, Support
- Audit logs and skills-based routing on Enterprise
finops:
- has_sources: true
  method: derived
  name: Freshworks Finops
  primary_unit: agent
  service_category: ''
  slug: freshworks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshworks.png
json_schemas:
- name: Account
  property_count: 17
  slug: freshworks-account
- name: AccountCreate
  property_count: 14
  slug: freshworks-accountcreate
- name: Agent
  property_count: 10
  slug: freshworks-agent
- name: AgentUpdate
  property_count: 4
  slug: freshworks-agentupdate
- name: Applicant
  property_count: 12
  slug: freshworks-applicant
- name: ApplicantCreate
  property_count: 6
  slug: freshworks-applicantcreate
- name: Appointment
  property_count: 11
  slug: freshworks-appointment
- name: AppointmentCreate
  property_count: 7
  slug: freshworks-appointmentcreate
- name: Asset
  property_count: 15
  slug: freshworks-asset
- name: AssetCreate
  property_count: 10
  slug: freshworks-assetcreate
- name: Branch
  property_count: 12
  slug: freshworks-branch
- name: BusinessHours
  property_count: 7
  slug: freshworks-businesshours
- name: Call
  property_count: 18
  slug: freshworks-call
- name: CallMetric
  property_count: 8
  slug: freshworks-callmetric
- name: Change
  property_count: 15
  slug: freshworks-change
- name: ChangeCreate
  property_count: 12
  slug: freshworks-changecreate
- name: Channel
  property_count: 7
  slug: freshworks-channel
- name: Company
  property_count: 12
  slug: freshworks-company
- name: CompanyCreate
  property_count: 9
  slug: freshworks-companycreate
- name: Freshworks Contact
  property_count: 25
  slug: freshworks-contact
- name: ContactCreate
  property_count: 12
  slug: freshworks-contactcreate
- name: Conversation
  property_count: 8
  slug: freshworks-conversation
- name: ConversationCreate
  property_count: 4
  slug: freshworks-conversationcreate
- name: ConversationUpdate
  property_count: 3
  slug: freshworks-conversationupdate
- name: Deal
  property_count: 13
  slug: freshworks-deal
- name: DealCreate
  property_count: 9
  slug: freshworks-dealcreate
- name: Department
  property_count: 9
  slug: freshworks-department
- name: EmailConfig
  property_count: 8
  slug: freshworks-emailconfig
- name: Employee
  property_count: 22
  slug: freshworks-employee
- name: EmployeeUpdate
  property_count: 11
  slug: freshworks-employeeupdate
- name: Error
  property_count: 2
  slug: freshworks-error
- name: Field
  property_count: 7
  slug: freshworks-field
- name: Group
  property_count: 6
  slug: freshworks-group
- name: GroupCreate
  property_count: 6
  slug: freshworks-groupcreate
- name: JobPosting
  property_count: 13
  slug: freshworks-jobposting
- name: Lead
  property_count: 15
  slug: freshworks-lead
- name: LeadCreate
  property_count: 9
  slug: freshworks-leadcreate
- name: Level
  property_count: 4
  slug: freshworks-level
- name: Location
  property_count: 6
  slug: freshworks-location
- name: Message
  property_count: 7
  slug: freshworks-message
- name: MessageCreate
  property_count: 4
  slug: freshworks-messagecreate
- name: Meta
  property_count: 3
  slug: freshworks-meta
- name: Note
  property_count: 6
  slug: freshworks-note
- name: NoteCreate
  property_count: 3
  slug: freshworks-notecreate
- name: PaginationLinks
  property_count: 2
  slug: freshworks-paginationlinks
- name: Problem
  property_count: 13
  slug: freshworks-problem
- name: ProblemCreate
  property_count: 10
  slug: freshworks-problemcreate
- name: Product
  property_count: 5
  slug: freshworks-product
- name: Release
  property_count: 10
  slug: freshworks-release
- name: ReleaseCreate
  property_count: 7
  slug: freshworks-releasecreate
- name: ReplyCreate
  property_count: 3
  slug: freshworks-replycreate
- name: Requester
  property_count: 14
  slug: freshworks-requester
- name: RequesterCreate
  property_count: 9
  slug: freshworks-requestercreate
- name: Role
  property_count: 6
  slug: freshworks-role
- name: SalesActivity
  property_count: 12
  slug: freshworks-salesactivity
- name: SalesActivityCreate
  property_count: 8
  slug: freshworks-salesactivitycreate
- name: SatisfactionRating
  property_count: 9
  slug: freshworks-satisfactionrating
- name: ServiceItem
  property_count: 10
  slug: freshworks-serviceitem
- name: SLAPolicy
  property_count: 7
  slug: freshworks-slapolicy
- name: SubDepartment
  property_count: 5
  slug: freshworks-subdepartment
- name: Task
  property_count: 12
  slug: freshworks-task
- name: TaskCreate
  property_count: 7
  slug: freshworks-taskcreate
- name: Team
  property_count: 6
  slug: freshworks-team
- name: TeamCreate
  property_count: 3
  slug: freshworks-teamcreate
- name: Freshworks Ticket
  property_count: 22
  slug: freshworks-ticket
- name: TicketCreate
  property_count: 17
  slug: freshworks-ticketcreate
- name: TicketUpdate
  property_count: 9
  slug: freshworks-ticketupdate
- name: TimeEntry
  property_count: 10
  slug: freshworks-timeentry
- name: TimeEntryCreate
  property_count: 5
  slug: freshworks-timeentrycreate
- name: TimeOffRequest
  property_count: 9
  slug: freshworks-timeoffrequest
- name: TimeOffRequestCreate
  property_count: 5
  slug: freshworks-timeoffrequestcreate
- name: TimeOffType
  property_count: 4
  slug: freshworks-timeofftype
- name: User
  property_count: 9
  slug: freshworks-user
- name: UserCreate
  property_count: 5
  slug: freshworks-usercreate
- name: UserStatus
  property_count: 5
  slug: freshworks-userstatus
- name: Vendor
  property_count: 9
  slug: freshworks-vendor
- name: VendorCreate
  property_count: 6
  slug: freshworks-vendorcreate
json_structures:
- name: Freshworks Structure
  property_count: 0
  slug: freshworks-structure
jsonld:
- class_count: 0
  name: Freshworks Context
  property_count: 9
  slug: freshworks-context
layout: provider
modified: '2026-09-16'
name: Freshworks
nav: Providers
network: true
overview: 'Freshworks publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Accounts API, Agents API, Applicants API, and 41 more. Tagged areas include Analytics, Campaigns, Email Marketing, Marketing, and Marketing Automation.


  The Freshworks catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Freshworks'' developer surface includes pricing, authentication, and 13 more developer resources.'
plans:
- name: Freshworks Plans Pricing
  plan_count: 11
  slug: freshworks-plans-pricing
- name: Freshworks Price Estimates
  plan_count: 0
  slug: freshworks-price-estimates
random_paper: 22
rate_limits:
- limit_count: 22
  name: Freshworks Rate Limits
  slug: freshworks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Freshworks — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: freshworks-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Freshworks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: freshworks-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.6
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 67.1
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 33.3
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freshworks/freshworks-2026-06-20T181551.png
security:
- kind: authentication
  name: Freshworks Authentication
  slug: freshworks-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Freshworks Domain Security
  slug: freshworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freshworks
tags:
- Analytics
- Campaigns
- Email Marketing
- Marketing
- Marketing Automation
- Freshworks
website: https://freshworks.com
---
