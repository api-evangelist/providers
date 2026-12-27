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
    agent_skills: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Copper Agentic Access
  operation_count: 31
  slug: copper-agentic-access
  summary_line: 31 operations · 19 acting
api_count: 2
apis:
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Event subscription webhooks
  name: Copper Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions are set up on my Copper account?
  - id: createWebhook
    intent: Subscribe a URL to a webhook event
    question: How do I get a webhook sent to my server when a deal is won?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending to my server?
  phrasing_ops: 3
  slug: copper-webhooks-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Account and user information operations
  name: Copper Account API
  phrasing_intents:
  - id: listUsers
    intent: Search users
    question: How do I find a user by name or email?
  - id: getUser
    intent: Get a user
    question: How do I look up a user by ID?
  phrasing_ops: 2
  slug: copper-account-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Custom field definitions and operations
  name: Copper Custom Fields API
  phrasing_intents:
  - id: listCustomActivityTypes
    intent: List custom activity types
    question: What custom activity types are defined in my account?
  - id: listCustomFieldDefinitions
    intent: List custom field definitions
    question: Which custom field definitions exist in my account?
  phrasing_ops: 2
  slug: copper-custom-fields-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Field layout configuration for entity types
  name: Copper Field Layouts API
  phrasing_intents:
  - id: listFieldLayoutByEntityType
    intent: Get the field layout for an entity type
    question: Which fields are shown on deals and in what order?
  phrasing_ops: 1
  slug: copper-field-layouts-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Related items and relationship operations
  name: Copper Related Items API
  phrasing_intents:
  - id: getRelatedItems
    intent: List all records related to an entity
    question: Which leads, people and opportunities are related to a company?
  - id: getRelatedItemsByType
    intent: List one related entity type for an entity
    question: Which opportunities are related to a person?
  phrasing_ops: 2
  slug: copper-related-items-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Tag management operations
  name: Copper Tags API
  phrasing_intents:
  - id: listTags
    intent: List all tags
    question: What tags exist in Copper?
  phrasing_ops: 1
  slug: copper-tags-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Activity tracking operations
  name: Copper Activities API
  phrasing_intents:
  - id: searchActivities
    intent: Search calls, emails and meetings
    question: Which meetings, calls and emails did a contact have?
  - id: createActivity
    intent: Log a call or email as an activity
    question: How do I log a phone call or email as an activity?
  phrasing_ops: 2
  slug: copper-activities-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Company management operations
  name: Copper Companies API
  phrasing_intents:
  - id: searchCompanies
    intent: Search company records
    question: How do I find companies by name or tag?
  - id: createCompany
    intent: Create a company record
    question: How do I add a new company to Copper?
  - id: getCompany
    intent: Get a company record
    question: How do I look up one company by ID?
  - id: updateCompany
    intent: Update a company record
    question: How do I change a company's name or address?
  - id: deleteCompany
    intent: Delete a company record
    question: How do I delete a company I no longer track?
  phrasing_ops: 5
  slug: copper-companies-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Lead management operations
  name: Copper Leads API
  phrasing_intents:
  - id: searchLeads
    intent: Search leads by name or email
    question: How do I find leads named Smith?
  - id: createLead
    intent: Create a new lead
    question: How do I add a new lead to Copper?
  - id: getLead
    intent: Get a lead
    question: What details are stored for one lead?
  - id: updateLead
    intent: Update a lead
    question: How do I change a lead's status?
  - id: deleteLead
    intent: Delete a lead
    question: How do I remove a lead?
  - id: convertLead
    intent: Convert a lead into a person, company and opportunity
    question: How do I turn a lead into a person and company?
  phrasing_ops: 6
  slug: copper-leads-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Sales opportunity operations
  name: Copper Opportunities API
  phrasing_intents:
  - id: getOpportunity
    intent: Get an opportunity
    question: What are the details of a specific opportunity?
  - id: updateOpportunity
    intent: Update an opportunity
    question: How do I change the stage of an existing opportunity?
  - id: deleteOpportunity
    intent: Delete an opportunity
    question: How do I remove an opportunity from a pipeline?
  - id: searchOpportunities
    intent: Search opportunities
    question: How do I find opportunities in a pipeline stage?
  - id: createOpportunity
    intent: Create an opportunity
    question: How do I create a new opportunity for a company?
  phrasing_ops: 5
  slug: copper-opportunities-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: People/contact management operations
  name: Copper People API
  phrasing_intents:
  - id: searchPeople
    intent: Search people by name or email
    question: How do I find a contact by name or email address?
  - id: createPerson
    intent: Create a person contact
    question: How do I add a new contact to Copper?
  - id: getPerson
    intent: Get a person contact
    question: How do I look up one contact by ID?
  - id: updatePerson
    intent: Update a person contact
    question: How do I change a contact's email or phone number?
  - id: deletePerson
    intent: Delete a person contact
    question: How do I remove a contact from Copper?
  phrasing_ops: 5
  slug: copper-people-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Task management operations
  name: Copper Tasks API
  phrasing_intents:
  - id: searchTasks
    intent: Search tasks
    question: How do I search my tasks for a keyword or assignee?
  - id: createTask
    intent: Create a task
    question: How do I create a follow-up task on a lead?
  - id: getTask
    intent: Get a task
    question: How do I read one task by its ID?
  - id: updateTask
    intent: Update a task
    question: How do I mark a task as completed?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task?
  phrasing_ops: 5
  slug: copper-tasks-api
artifact_total: 76
asyncapis:
- description: AsyncAPI definition for the Copper CRM webhook surface. Copper webhooks are HTTP POST deliveries from Copper to a subscriber-defined `target` URL that was registered via the Copper Developer API (`POS
  name: Copper CRM Webhooks
  slug: copper-webhooks-asyncapi
collections:
- collection_type: postman
  name: Copper Developer Activities API
  slug: postman-copper-activities-api
- collection_type: postman
  name: Copper Developer Activities Companies API
  slug: postman-copper-companies-api
- collection_type: postman
  name: Copper Developer Activities Leads API
  slug: postman-copper-leads-api
- collection_type: postman
  name: Copper Developer Activities Opportunities API
  slug: postman-copper-opportunities-api
- collection_type: postman
  name: Copper Developer Activities People API
  slug: postman-copper-people-api
- collection_type: postman
  name: Copper Developer Activities Tasks API
  slug: postman-copper-tasks-api
- collection_type: postman
  name: Copper Developer Activities Webhooks API
  slug: postman-copper-webhooks-api
- collection_type: open
  name: Copper Developer Activities API
  slug: open-copper-activities-api
- collection_type: open
  name: Copper Developer Activities Companies API
  slug: open-copper-companies-api
- collection_type: open
  name: Copper Developer API
  slug: open-copper-developer-api
- collection_type: open
  name: Copper Developer Activities Leads API
  slug: open-copper-leads-api
- collection_type: open
  name: Copper Developer Activities Opportunities API
  slug: open-copper-opportunities-api
- collection_type: open
  name: Copper Developer Activities People API
  slug: open-copper-people-api
- collection_type: open
  name: Copper Developer Activities Tasks API
  slug: open-copper-tasks-api
- collection_type: open
  name: Copper Developer Activities Webhooks API
  slug: open-copper-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/copper/plans/copper-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/copper-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/copper/finops/copper-finops.yml
  title: ''
  type: FinOps
  url: finops/copper-finops.yml
- group: other
  href: https://artifacts.apis.io/copper/capabilities/copper-capability-edges.yml
  title: Copper Business Capability Map
  type: CapabilityMap
  url: capabilities/copper-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/copper/overview
- group: agent
  href: https://artifacts.apis.io/copper/agentic-access/copper-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/copper-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/copper/security/copper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/copper-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/copper/security/copper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copper-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/copper/authentication/copper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/copper-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ProsperWorks
- group: company
  title: ''
  type: Website
  url: https://www.copper.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.copper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.copper.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.copper.com/introduction/requests.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.copper.com/introduction/quick-start.html
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.copper.com/introduction/requests.html
- group: design
  title: ''
  type: ErrorCodes
  url: https://developer.copper.com/introduction/responses.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.copper.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.copper.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.copper.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.copper.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.copper.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/copperinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/copperinc/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/CopperCRM
- group: build
  title: ''
  type: Integrations
  url: https://www.copper.com/integrations
- group: other
  href: https://artifacts.apis.io/copper/compliance/copper-compliance.yml
  title: ''
  type: Attestations
  url: compliance/copper-compliance.yml
- group: company
  title: ''
  type: Blog
  url: https://www.copper.com/resources
created: '2025-01-07'
description: Copper is a CRM platform built natively for Google Workspace, designed to help teams cultivate enduring client relationships through purposeful collaboration. Copper offers a RESTful Developer API providing programmatic access to People, Companies, Leads, Opportunities, Projects, Tasks, Activities, Webhooks, and related resources for CRM integration and automation.
features:
- 'Starter $9/mo: 1K contacts, Google Workspace integration'
- 'Basic $23/mo: 2,500 contacts, pipelines, project management'
- 'Professional $59/mo: 15K contacts, workflow automation, bulk email'
- 'Business $99/mo: unlimited contacts, custom reports, multi-currency'
- Native Google Workspace integration (Gmail, Calendar, Drive, Docs)
- REST API at api.copper.com/developer_api/v1
- Default 600 req/min, 10 req/sec
- OAuth 2.0 + API keys
- Webhooks for record/activity events
- Pipelines and opportunity stages
- Lead scoring (Professional+)
- Workflow automation (Professional+)
- Bulk email (Professional+)
- Email templates and tracking
- Project Management module
- Mobile apps (iOS + Android)
finops:
- has_sources: true
  method: derived
  name: Copper Finops
  primary_unit: seat
  service_category: ''
  slug: copper-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/copper.png
json_schemas:
- name: Activity
  property_count: 10
  slug: copper-activity
- name: Address
  property_count: 5
  slug: copper-address
- name: Company
  property_count: 14
  slug: copper-company
- name: CompanySearchRequest
  property_count: 6
  slug: copper-companysearchrequest
- name: CustomActivityType
  property_count: 6
  slug: copper-custom-activity-type
- name: CustomFieldDefinition
  property_count: 7
  slug: copper-custom-field-definition
- name: CustomFieldValue
  property_count: 2
  slug: copper-customfieldvalue
- name: Error
  property_count: 2
  slug: copper-error
- name: Lead
  property_count: 16
  slug: copper-lead
- name: LeadSearchRequest
  property_count: 7
  slug: copper-leadsearchrequest
- name: Opportunity
  property_count: 18
  slug: copper-opportunity
- name: PaginationEnvelope
  property_count: 3
  slug: copper-pagination-envelope
- name: PeopleSearchRequest
  property_count: 8
  slug: copper-peoplesearchrequest
- name: Person
  property_count: 21
  slug: copper-person
- name: RelatedItem
  property_count: 2
  slug: copper-related-item
- name: Tag
  property_count: 8
  slug: copper-tag
- name: Task
  property_count: 12
  slug: copper-task
- name: User
  property_count: 4
  slug: copper-user
- name: Webhook
  property_count: 5
  slug: copper-webhook
json_structures:
- name: Copper Structure
  property_count: 0
  slug: copper-structure
jsonld:
- class_count: 44
  name: Copper Context
  property_count: 0
  slug: copper-context
layout: provider
modified: '2026-05-30'
name: Copper
nav: Providers
network: true
overview: 'Copper publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Webhooks API, Account API, Custom Fields API, and 9 more. Tagged areas include Activities, Companies, Contact Relationship Management, Contacts, and CRM.


  The Copper catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Copper''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, YouTube channel, and 21 more developer resources.'
plans:
- name: Copper Plans Pricing
  plan_count: 6
  slug: copper-plans-pricing
- name: Copper Price Estimates
  plan_count: 0
  slug: copper-price-estimates
random_paper: 9
rate_limits:
- limit_count: 2
  name: Copper Rate Limits
  slug: copper-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Copper — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: copper-asyncapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Copper — developer api rules
  rule_count: 14
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 7
  slug: copper-developer-api-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Copper — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: copper-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.94
  coverage:
    artifact_dirs: 31
    catalog_earned: 80.0
    catalog_earned_first_party: 12.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 51.1
    contract_governance: 27.3
    contract_quality: 75.4
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/copper/copper-2026-06-20T175018.png
security:
- kind: authentication
  name: Copper Authentication
  slug: copper-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Copper Domain Security
  slug: copper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Copper Trust Center
  slug: copper-trust-center
  summary_line: HIPAA, FedRAMP, GDPR
slug: copper
tags:
- Activities
- Companies
- Contact Relationship Management
- Contacts
- CRM
- Google Workspace
- Leads
- Opportunities
- People
- Project
- Sales
- Task
- Software-as-a-Service
- Marketing
website: https://www.copper.com
---
