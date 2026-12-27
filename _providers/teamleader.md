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
  band: agent-aware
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
    error_semantics: false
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
    pagination_ratio: na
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
  score: 22.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Teamleader Agentic Access
  operation_count: 58
  slug: teamleader-agentic-access
  summary_line: 58 operations · 43 acting
api_count: 14
apis:
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Contacts API from Teamleader — 11 operation(s) for contacts.
  name: Teamleader Contacts API
  phrasing_intents:
  - id: post_contacts_add
    intent: Add a new contact
    question: How do I add a new person to my contact list?
  - id: post_contacts_delete
    intent: Delete a contact
    question: How do I remove a contact from my CRM?
  - id: post_contacts_info
    intent: Get a contact's details
    question: What are the details of a specific contact?
  - id: post_contacts_linkToCompany
    intent: Link a contact to a company
    question: How do I associate a contact with a company?
  - id: post_contacts_list
    intent: List contacts
    question: Which contacts do I have in my CRM?
  - id: post_contacts_tag
    intent: Add tags to a contact
    question: How do I tag a contact?
  - id: post_contacts_unlinkFromCompany
    intent: Unlink a contact from a company
    question: How do I remove a contact from a company?
  - id: post_contacts_untag
    intent: Remove tags from a contact
    question: How do I remove tags from a contact?
  phrasing_ops: 11
  slug: teamleader-contacts-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Daysoff API from Teamleader — 1 operation(s) for daysoff.
  name: Teamleader Daysoff API
  phrasing_intents:
  - id: post_daysOff_bulkDelete
    intent: Delete several days off for a user
    question: How do I remove a batch of days off for one employee?
  phrasing_ops: 1
  slug: teamleader-daysoff-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Deals API from Teamleader — 8 operation(s) for deals.
  name: Teamleader Deals API
  phrasing_intents:
  - id: post_deals_create
    intent: Create a new deal for a lead
    question: How do I create a new deal for a lead in Teamleader?
  - id: post_deals_delete
    intent: Delete a deal
    question: How do I delete a deal I no longer need?
  - id: post_deals_info
    intent: Get a deal's details
    question: What are the details of one deal, including its responsible user?
  - id: post_deals_list
    intent: List deals
    question: Which deals are in my pipeline right now?
  - id: post_deals_lose
    intent: Mark a deal as lost
    question: How do I mark a deal as lost?
  - id: post_deals_move
    intent: Move a deal to a different phase
    question: How do I move a deal to a different sales phase?
  - id: post_deals_update
    intent: Update a deal
    question: How do I change the value or responsible user of an existing deal?
  - id: post_deals_win
    intent: Mark a deal as won
    question: How do I mark a deal as won?
  phrasing_ops: 8
  slug: teamleader-deals-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Expenses API from Teamleader — 1 operation(s) for expenses.
  name: Teamleader Expenses API
  phrasing_intents:
  - id: post_expenses_list
    intent: List expenses
    question: How do I get a list of all my company's expenses?
  phrasing_ops: 1
  slug: teamleader-expenses-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Files API from Teamleader — 5 operation(s) for files.
  name: Teamleader Files API
  phrasing_intents:
  - id: post_files_delete
    intent: Delete a file
    question: How do I delete a file from the files area?
  - id: post_files_download
    intent: Get a download link for a file
    question: How do I get a link to download a file?
  - id: post_files_info
    intent: Get details for a file
    question: What details are stored for a file?
  - id: post_files_list
    intent: List files
    question: Which files are stored in the files area?
  - id: post_files_upload
    intent: Request an upload link for a file
    question: How do I upload a file to the files area?
  phrasing_ops: 5
  slug: teamleader-files-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Invoices API from Teamleader — 9 operation(s) for invoices.
  name: Teamleader Invoices API
  phrasing_intents:
  - id: post_invoices_book
    intent: Book a draft invoice
    question: How do I book a draft invoice so it can be sent to the customer?
  - id: post_invoices_copy
    intent: Create a draft invoice from another
    question: How do I copy an existing invoice into a new draft?
  - id: post_invoices_delete
    intent: Delete a draft or the last booked invoice
    question: Can I delete a draft invoice?
  - id: post_invoices_download
    intent: Download an invoice as PDF or UBL
    question: How do I download an invoice as a PDF?
  - id: post_invoices_draft
    intent: Create a draft invoice
    question: How do I create a draft invoice for a customer?
  - id: post_invoices_info
    intent: Get details of one invoice
    question: What are the details of a specific invoice?
  - id: post_invoices_list
    intent: List invoices with filtering
    question: How do I list all my invoices?
  - id: post_invoices_update
    intent: Update a draft invoice
    question: Can I edit a draft invoice before it's booked?
  phrasing_ops: 9
  slug: teamleader-invoices-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Leveltwoareas API from Teamleader — 1 operation(s) for leveltwoareas.
  name: Teamleader Leveltwoareas API
  phrasing_intents:
  - id: post_levelTwoAreas_list
    intent: List level two areas of a country
    question: What provinces or departments does a country have?
  phrasing_ops: 1
  slug: teamleader-leveltwoareas-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Lostreasons API from Teamleader — 1 operation(s) for lostreasons.
  name: Teamleader Lostreasons API
  phrasing_intents:
  - id: post_lostReasons_list
    intent: List reasons deals were lost
    question: What reasons do sales reps give for deals that were lost?
  phrasing_ops: 1
  slug: teamleader-lostreasons-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Tasks API from Teamleader — 8 operation(s) for tasks.
  name: Teamleader Tasks API
  phrasing_intents:
  - id: post_tasks_complete
    intent: Mark a task as complete
    question: How do I mark a task as done?
  - id: post_tasks_create
    intent: Create a new task
    question: How do I create a new to-do task?
  - id: post_tasks_delete
    intent: Delete a task
    question: How do I delete a task?
  - id: post_tasks_info
    intent: Get information about a task
    question: What are the details of a specific task?
  - id: post_tasks_list
    intent: List tasks
    question: Which tasks do I have assigned?
  - id: post_tasks_reopen
    intent: Reopen a completed task
    question: How do I reopen a task I already marked as complete?
  - id: post_tasks_schedule
    intent: Schedule a task in my calendar
    question: How do I schedule a task into my calendar?
  - id: post_tasks_update
    intent: Update a task
    question: How do I change the due date or assignee of a task?
  phrasing_ops: 8
  slug: teamleader-tasks-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Tickets API from Teamleader — 9 operation(s) for tickets.
  name: Teamleader Tickets API
  phrasing_intents:
  - id: post_tickets_addInternalMessage
    intent: Add an internal note to a ticket
    question: How do I add an internal note to a ticket without notifying the customer?
  - id: post_tickets_addReply
    intent: Reply to a ticket
    question: How do I reply to a customer's ticket with a message?
  - id: post_tickets_create
    intent: Create a ticket
    question: How do I create a new support ticket for a customer?
  - id: post_tickets_getMessage
    intent: Get one ticket message
    question: How do I read a single message inside a ticket?
  - id: post_tickets_importMessage
    intent: Import an existing message into a ticket
    question: How do I import an email that already exists into a ticket?
  - id: post_tickets_info
    intent: Get a ticket's details
    question: What are the details of a particular ticket?
  - id: post_tickets_list
    intent: List tickets
    question: Which tickets are open in my helpdesk?
  - id: post_tickets_listMessages
    intent: List messages in a ticket
    question: What messages have been exchanged on a ticket?
  phrasing_ops: 9
  slug: teamleader-tickets-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Ticketstatus API from Teamleader — 1 operation(s) for ticketstatus.
  name: Teamleader Ticketstatus API
  phrasing_intents:
  - id: post_ticketStatus_list
    intent: List ticket statuses
    question: What ticket statuses are available for tickets?
  phrasing_ops: 1
  slug: teamleader-ticketstatus-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Timers API from Teamleader — 1 operation(s) for timers.
  name: Teamleader Timers API
  phrasing_intents:
  - id: post_timers_update
    intent: Update the current time tracking timer
    question: How do I change the work type of the timer I'm currently tracking?
  phrasing_ops: 1
  slug: teamleader-timers-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Useravailability API from Teamleader — 1 operation(s) for useravailability.
  name: Teamleader Useravailability API
  phrasing_intents:
  - id: post_userAvailability_daily
    intent: Get daily availability for all users
    question: How do I see how busy each team member is every day?
  phrasing_ops: 1
  slug: teamleader-useravailability-api
- baseURL: https://api.focus.teamleader.eu
  baseurl_source: declared
  description: The Payment Methods API from Teamleader — 1 operation(s) for payment methods.
  name: Teamleader Payment Methods API
  phrasing_intents:
  - id: post_paymentMethods_list
    intent: List payment methods
    question: Which payment methods are set up for my customers?
  phrasing_ops: 1
  slug: teamleader-payment-methods-api
artifact_total: 51
asyncapis:
- description: ''
  name: Teamleader Webhooks
  slug: teamleader-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/teamleader/plans/teamleader-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamleader-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/teamleader/agentic-access/teamleader-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/teamleader-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/teamleader/rules/teamleader-rules.yml
  title: ''
  type: Spectral
  url: rules/teamleader-rules.yml
- group: design
  href: https://artifacts.apis.io/teamleader/json-ld/teamleader-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/teamleader-context.jsonld
- group: design
  href: https://artifacts.apis.io/teamleader/vocabulary/teamleader-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/teamleader-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/teamleader/data-model/teamleader-data-model.yml
  title: ''
  type: DataModel
  url: data-model/teamleader-data-model.yml
- group: design
  href: https://artifacts.apis.io/teamleader/conformance/teamleader-conformance.yml
  title: ''
  type: Conformance
  url: conformance/teamleader-conformance.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.teamleader.eu/about/team
- group: auth
  href: https://artifacts.apis.io/teamleader/authentication/teamleader-authentication.yml
  title: ''
  type: Authentication
  url: authentication/teamleader-authentication.yml
- group: auth
  href: https://artifacts.apis.io/teamleader/well-known/teamleader-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/teamleader-status-security.txt
- group: agent
  href: https://artifacts.apis.io/teamleader/well-known/teamleader-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamleader-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.teamleader.eu/legal/terms-of-service-teamleader-focus
- group: design
  href: https://artifacts.apis.io/teamleader/asyncapi/teamleader-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/teamleader-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/teamleader/changelog/teamleader-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/teamleader-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.teamleader.eu/legal/security-teamleader-focus
- group: auth
  href: https://artifacts.apis.io/teamleader/security/teamleader-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/teamleader-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/teamleader/llms/teamleader-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamleader-llms.txt
- group: build
  href: https://artifacts.apis.io/teamleader/packages/teamleader-packages.yml
  title: ''
  type: SDKs
  url: packages/teamleader-packages.yml
- group: build
  href: https://artifacts.apis.io/teamleader/packages/teamleader-packages.yml
  title: ''
  type: Packages
  url: packages/teamleader-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.teamleader.eu/
- group: auth
  href: https://artifacts.apis.io/teamleader/security/teamleader-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teamleader-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/teamleader/security/teamleader-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/teamleader-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/teamleader/security/teamleader-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamleader-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.teamleader.eu/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.focus.teamleader.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.focus.teamleader.eu/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.focus.teamleader.eu/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.focus.teamleader.eu/docs/introduction
- group: operate
  title: ''
  type: Support
  url: https://support.focus.teamleader.eu/hc/en-150
- group: company
  title: ''
  type: Blog
  url: https://www.teamleader.eu/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.teamleader.eu/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.teamleader.eu/legal/privacy-statement
- group: start
  title: ''
  type: SignUp
  url: https://signup.focus.teamleader.eu/
- group: commercial
  href: https://artifacts.apis.io/teamleader/terms/teamleader-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/teamleader-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/teamleader/privacy/teamleader-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/teamleader-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/teamleader/compliance/teamleader-compliance.yml
  title: ''
  type: Attestations
  url: compliance/teamleader-compliance.yml
- group: other
  href: https://artifacts.apis.io/teamleader/eligibility/teamleader-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/teamleader-eligibility.yml
coverage:
  checked: 2026-09-21
  detail: Developer docs provide markdown but no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://api.teamleader.eu/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-21'
description: Teamleader provides an integrated CRM, invoicing, quotations, and project management platform for SMEs. Its Focus product offers a unified workspace to manage customers, sales, finances, and projects, with a marketplace for extensions and robust API access for developers.
finops:
- has_sources: true
  method: derived
  name: Teamleader Finops
  primary_unit: account
  service_category: ''
  slug: teamleader-finops
  template: false
image: https://cdn.craft.cloud/019c94d2-1a0c-72a9-9aeb-fca40a9cddd3/assets/general/SEO-images/Teamleader-SEO.jpg?fit=cover&height=630&width=1200&s=qRou8Ix0kelrG98e5NrDsPf-6SZBB_wNOxzMj9zJnug
json_schemas:
- name: PostContactsAddRequest
  property_count: 18
  slug: teamleader-post-contacts-add-request
- name: PostDaysoffBulkdeleteRequest
  property_count: 2
  slug: teamleader-post-daysoff-bulkdelete-request
- name: PostDealsCreateRequest
  property_count: 14
  slug: teamleader-post-deals-create-request
- name: PostExpensesListRequest
  property_count: 3
  slug: teamleader-post-expenses-list-request
- name: PostExpensesListResponse
  property_count: 2
  slug: teamleader-post-expenses-list-response
- name: PostFilesDeleteRequest
  property_count: 1
  slug: teamleader-post-files-delete-request
- name: PostFilesDownloadRequest
  property_count: 1
  slug: teamleader-post-files-download-request
- name: PostFilesDownloadResponse
  property_count: 1
  slug: teamleader-post-files-download-response
- name: PostFilesInfoRequest
  property_count: 1
  slug: teamleader-post-files-info-request
- name: PostFilesListRequest
  property_count: 3
  slug: teamleader-post-files-list-request
- name: PostFilesUploadRequest
  property_count: 3
  slug: teamleader-post-files-upload-request
- name: PostInvoicesDraftRequest
  property_count: 16
  slug: teamleader-post-invoices-draft-request
- name: PostInvoicesUpdateRequest
  property_count: 15
  slug: teamleader-post-invoices-update-request
- name: PostLeveltwoareasListRequest
  property_count: 2
  slug: teamleader-post-leveltwoareas-list-request
- name: PostLeveltwoareasListResponse
  property_count: 1
  slug: teamleader-post-leveltwoareas-list-response
- name: PostLostreasonsListRequest
  property_count: 3
  slug: teamleader-post-lostreasons-list-request
- name: PostLostreasonsListResponse
  property_count: 1
  slug: teamleader-post-lostreasons-list-response
- name: PostPaymentmethodsListRequest
  property_count: 2
  slug: teamleader-post-paymentmethods-list-request
- name: PostPaymentmethodsListResponse
  property_count: 1
  slug: teamleader-post-paymentmethods-list-response
- name: PostTasksCreateRequest
  property_count: 12
  slug: teamleader-post-tasks-create-request
- name: PostTicketsCreateRequest
  property_count: 10
  slug: teamleader-post-tickets-create-request
- name: PostTicketstatusListRequest
  property_count: 1
  slug: teamleader-post-ticketstatus-list-request
- name: PostTicketstatusListResponse
  property_count: 1
  slug: teamleader-post-ticketstatus-list-response
- name: PostTimersUpdateRequest
  property_count: 5
  slug: teamleader-post-timers-update-request
- name: PostUseravailabilityDailyRequest
  property_count: 3
  slug: teamleader-post-useravailability-daily-request
- name: PostUseravailabilityDailyResponse
  property_count: 1
  slug: teamleader-post-useravailability-daily-response
jsonld:
- class_count: 92
  name: Teamleader Context
  property_count: 97
  slug: teamleader-context
layout: provider
modified: '2026-09-21'
name: Teamleader
nav: Providers
network: true
overview: 'Teamleader is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Contacts API, Daysoff API, Deals API, and 11 more. Tagged areas include CRM, Invoicing, Project Management, Software-as-a-Service, and Small Business.


  The Teamleader catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Teamleader''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 30 more developer resources.'
plans:
- name: Teamleader Plans Pricing
  plan_count: 14
  slug: teamleader-plans-pricing
- name: Teamleader Price Estimates
  plan_count: 0
  slug: teamleader-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Teamleader API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: teamleader-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.28
  coverage:
    artifact_dirs: 32
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 34.8
    developer_ergonomics: 62.8
    discoverability: 91.1
    operational_transparency: 45.2
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 15
      marker_coverage: 100.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/teamleader/teamleader-2026-10-11T130717.png
security:
- kind: authentication
  name: Teamleader Authentication
  slug: teamleader-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Teamleader Domain Security
  slug: teamleader-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Teamleader Vulnerability Disclosure
  slug: teamleader-vulnerability-disclosure
  summary_line: Intigriti
- kind: trust-center
  name: Teamleader Trust Center
  slug: teamleader-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: teamleader
tags:
- CRM
- Invoicing
- Project Management
- Software-as-a-Service
- Small Business
website: https://www.teamleader.eu/
---
