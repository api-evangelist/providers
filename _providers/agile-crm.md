---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 0
  name: Agile CRM Agentic Access
  operation_count: 71
  slug: agile-crm-agentic-access
  summary_line: 71 operations · 42 acting
api_count: 1
apis:
- description: HTTPS-only REST API for managing contacts, companies, deals, campaigns, tasks, notes, and tickets in Agile CRM. Authentication uses HTTP Basic auth with the account email as username and the REST clie
  name: Agile CRM REST API
  slug: rest-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Campaigns API from Agile CRM — 2 operation(s) for campaigns.
  name: Agile CRM Campaigns API
  phrasing_intents:
  - id: enrollContactInCampaign
    intent: Add a contact to a campaign
    question: How do I add a new contact to an email campaign?
  - id: listCampaigns
    intent: List email campaigns
    question: What email campaigns do I have set up?
  - id: removeCampaignSubscriber
    intent: Remove a contact from a campaign
    question: How do I take a contact out of a campaign workflow?
  phrasing_ops: 3
  slug: agile-crm-campaigns-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Companies API from Agile CRM — 1 operation(s) for companies.
  name: Agile CRM Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: How do I get the company records in my Agile CRM account?
  phrasing_ops: 1
  slug: agile-crm-companies-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Contacts API from Agile CRM — 18 operation(s) for contacts.
  name: Agile CRM Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: Who are my contacts, newest first?
  - id: createContact
    intent: Create a contact or company
    question: How do I add a new person to my contact list?
  - id: addLeadScore
    intent: Adjust a lead's score
    question: Can I add points to a lead's score?
  - id: updateContactProperty
    intent: Update one contact property
    question: Can I change just one field on a contact?
  - id: changeContactOwner
    intent: Reassign a contact's owner
    question: How do I hand a contact over to another user?
  - id: deleteContactTags
    intent: Remove tags from a contact
    question: Can I strip tags off a contact?
  - id: updateContactProperties
    intent: Partially update a contact's properties
    question: Can I update several contact fields at once without resending the whole record?
  - id: updateStarValue
    intent: Update a contact's star rating
    question: How do I star or unstar a contact?
  phrasing_ops: 20
  slug: agile-crm-contacts-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Deals API from Agile CRM — 11 operation(s) for deals.
  name: Agile CRM Deals API
  phrasing_intents:
  - id: listContactDeals
    intent: List deals linked to a contact
    question: Which deals are attached to a particular contact?
  - id: listDeals
    intent: List all deals
    question: What deals exist across the whole account?
  - id: createDeal
    intent: Create a deal
    question: How do I add a new opportunity?
  - id: listDealsByTrack
    intent: List deals from a track
    question: Which deals belong to a particular track?
  - id: bulkDeleteDeals
    intent: Delete many deals at once
    question: Can I remove several deals in one request?
  - id: listDealsByMilestone
    intent: List deals grouped by milestone
    question: Can I see deals grouped by milestone?
  - id: listDealsByPipeline
    intent: List deals by pipeline
    question: Which deals are in a particular pipeline?
  - id: createDealForContactByEmail
    intent: Create a deal for a contact by email
    question: Can I create a deal for a contact when I only have their email?
  phrasing_ops: 13
  slug: agile-crm-deals-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Documents API from Agile CRM — 2 operation(s) for documents.
  name: Agile CRM Documents API
  phrasing_intents:
  - id: createDocument
    intent: Attach a document to a contact
    question: How do I attach a file to a contact?
  - id: updateDocument
    intent: Update a contact document
    question: How do I edit an existing document attached to a contact?
  - id: listContactDocuments
    intent: List a contact's documents
    question: What documents are attached to a contact?
  phrasing_ops: 3
  slug: agile-crm-documents-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Events API from Agile CRM — 3 operation(s) for events.
  name: Agile CRM Events API
  phrasing_intents:
  - id: listContactEvents
    intent: List events for a contact
    question: What events have been logged against a specific contact?
  - id: listEvents
    intent: List all events
    question: How do I see every event in the system?
  - id: createEvent
    intent: Create an event
    question: How do I log a new event?
  - id: updateEvent
    intent: Update an event
    question: How do I edit an existing event?
  - id: deleteEvent
    intent: Delete an event
    question: How do I delete an event?
  phrasing_ops: 5
  slug: agile-crm-events-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The HelpDesk API from Agile CRM — 5 operation(s) for helpdesk.
  name: Agile CRM HelpDesk API
  phrasing_intents:
  - id: addTicketNote
    intent: Add a note to a ticket
    question: How do I add a note to a support ticket?
  - id: listTickets
    intent: List support tickets
    question: What support tickets exist in my helpdesk?
  - id: listTicketFilters
    intent: List ticket filters
    question: What filters can I use to search tickets?
  - id: createTicket
    intent: Create a support ticket
    question: How do I open a new support ticket?
  - id: listTicketMessages
    intent: List messages on a ticket
    question: What messages have been exchanged on a ticket?
  - id: deleteTicket
    intent: Delete a support ticket
    question: How do I delete a support ticket?
  phrasing_ops: 6
  slug: agile-crm-helpdesk-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Notes API from Agile CRM — 7 operation(s) for notes.
  name: Agile CRM Notes API
  phrasing_intents:
  - id: addNoteByEmail
    intent: Add a note to a contact by email
    question: How do I add a note to a contact when I only have their email?
  - id: bulkDeleteNotes
    intent: Delete notes in bulk
    question: Can I delete several notes at once?
  - id: listContactNotes
    intent: List notes on a contact
    question: What notes have been added to a particular contact?
  - id: deleteContactNote
    intent: Delete one note on a contact
    question: How do I remove a single note from a contact?
  - id: createNote
    intent: Create a note linked to contacts
    question: How do I create a note that is attached to one or more contacts?
  - id: createDealNote
    intent: Create a note on a deal
    question: How do I add a note to a deal?
  - id: updateDealNote
    intent: Update an existing deal note
    question: Can I edit a note that already exists on a deal?
  - id: listDealNotes
    intent: List notes on a deal
    question: Can I see the notes left on a deal?
  phrasing_ops: 8
  slug: agile-crm-notes-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Tasks API from Agile CRM — 6 operation(s) for tasks.
  name: Agile CRM Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List all tasks
    question: What tasks have been created in my Agile CRM account?
  - id: createTask
    intent: Create a task
    question: How do I add a new task to a contact?
  - id: listTasksFiltered
    intent: List tasks matching filters
    question: Can I list only overdue tasks?
  - id: createTaskForContactByEmail
    intent: Create a task for a contact by email
    question: How do I assign a task to a contact when I only have their email?
  - id: updateTask
    intent: Partially update a task
    question: Can I change just the due date of an existing task?
  - id: listPendingTasks
    intent: List tasks due within a number of days
    question: Which tasks are due within the next 3 days?
  - id: getTask
    intent: Get a task by ID
    question: What are the details of one specific task?
  - id: deleteTask
    intent: Delete a task
    question: How do I remove a task I created by mistake?
  phrasing_ops: 8
  slug: agile-crm-tasks-api
- baseURL: https://{domain}.agilecrm.com/dev
  baseurl_source: declared
  description: The Tracks API from Agile CRM — 2 operation(s) for tracks.
  name: Agile CRM Tracks API
  phrasing_intents:
  - id: listTracks
    intent: List milestone tracks
    question: Which milestone tracks are set up in my Agile CRM account?
  - id: createTrack
    intent: Create a milestone track
    question: How do I add a new milestone track to a pipeline?
  - id: updateTrack
    intent: Update a milestone track
    question: How do I rename or reconfigure an existing milestone track?
  - id: deleteTrack
    intent: Delete a milestone track
    question: How do I remove a milestone track from a pipeline?
  phrasing_ops: 4
  slug: agile-crm-tracks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Agile Crm Webhooks
  slug: agile-crm-webhooks
collections:
- collection_type: open
  name: Agile CRM REST Campaigns API
  slug: open-agile-crm-campaigns-api
- collection_type: open
  name: Agile CRM REST Campaigns Companies API
  slug: open-agile-crm-companies-api
- collection_type: open
  name: Agile CRM REST Campaigns Contacts API
  slug: open-agile-crm-contacts-api
- collection_type: open
  name: Agile CRM REST Campaigns Deals API
  slug: open-agile-crm-deals-api
- collection_type: open
  name: Agile CRM REST Campaigns Documents API
  slug: open-agile-crm-documents-api
- collection_type: open
  name: Agile CRM REST Campaigns Events API
  slug: open-agile-crm-events-api
- collection_type: open
  name: Agile CRM REST Campaigns HelpDesk API
  slug: open-agile-crm-helpdesk-api
- collection_type: open
  name: Agile CRM REST Campaigns Notes API
  slug: open-agile-crm-notes-api
- collection_type: open
  name: Agile CRM REST Campaigns Tasks API
  slug: open-agile-crm-tasks-api
- collection_type: open
  name: Agile CRM REST Campaigns Tracks API
  slug: open-agile-crm-tracks-api
- collection_type: open
  name: Agile CRM REST API
  slug: open-agile-crm
common:
- group: other
  href: https://artifacts.apis.io/agile-crm/capabilities/agile-crm-capability-edges.yml
  title: Agile CRM Business Capability Map
  type: CapabilityMap
  url: capabilities/agile-crm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/agile-crm/agentic-access/agile-crm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agile-crm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/agile-crm/security/agile-crm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agile-crm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/agile-crm/authentication/agile-crm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agile-crm-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agile-crm
- group: company
  title: ''
  type: Website
  url: https://www.agilecrm.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.agilecrm.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agilecrm.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.agilecrm.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.agilecrm.com/blog/feed/
- group: build
  href: https://artifacts.apis.io/agile-crm/packages/agile-crm-packages.yml
  title: ''
  type: Packages
  url: packages/agile-crm-packages.yml
- group: build
  href: https://artifacts.apis.io/agile-crm/packages/agile-crm-packages.yml
  title: ''
  type: SDKs
  url: packages/agile-crm-packages.yml
- group: agent
  href: https://artifacts.apis.io/agile-crm/mcp/agile-crm-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/agile-crm-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agile-crm/llms/agile-crm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agile-crm-llms.txt
- group: agent
  href: https://artifacts.apis.io/agile-crm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agile-crm/conventions/agile-crm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agile-crm-conventions.yml
- group: design
  href: https://artifacts.apis.io/agile-crm/errors/agile-crm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agile-crm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agile-crm/data-model/agile-crm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agile-crm-data-model.yml
- group: design
  href: https://artifacts.apis.io/agile-crm/lifecycle/agile-crm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agile-crm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agile-crm/conformance/agile-crm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agile-crm-conformance.yml
- group: design
  href: https://artifacts.apis.io/agile-crm/asyncapi/agile-crm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agile-crm-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agile-crm/components/agile-crm-components.yml
  title: ''
  type: Components
  url: components/agile-crm-components.yml
- group: commercial
  href: https://artifacts.apis.io/agile-crm/plans/agile-crm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agile-crm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agile-crm/rate-limits/agile-crm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agile-crm-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.agilecrm.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/agilecrm/rest-api/blob/master/README.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agilecrm
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agilecrm.com/setup-guides
- group: operate
  title: ''
  type: Support
  url: https://www.agilecrm.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agilecrm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agilecrm.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.agilecrm.com/login
- group: company
  title: ''
  type: Partners
  url: https://www.agilecrm.com/partners
- group: commercial
  href: https://artifacts.apis.io/agile-crm/terms/agile-crm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agile-crm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agile-crm/privacy/agile-crm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agile-crm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agile-crm/eligibility/agile-crm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agile-crm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agile-crm/ai-preferences/agile-crm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agile-crm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agile-crm/data-license/agile-crm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agile-crm-data-license.yml
created: '2026-05-11'
description: Agile CRM is an all-in-one customer relationship management platform aimed at small and mid-sized businesses, unifying contact management, sales pipeline tracking, marketing automation, helpdesk ticketing, and telephony in a single application. The platform offers visual workflow builders, email campaigns, landing pages, and web-to-lead forms with built-in reporting. The Agile CRM REST API exposes contacts, deals, campaigns, tasks, and tickets using HTTP Basic authentication with an email and API key.
finops:
- has_sources: true
  method: derived
  name: Agile CRM Finops
  primary_unit: user
  service_category: ''
  slug: agile-crm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agile-crm.png
layout: provider
modified: '2026-08-13'
name: Agile CRM
nav: Providers
network: true
overview: 'Agile CRM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Campaigns API, Companies API, Contacts API, and 8 more. Tagged areas include CRM, Sales Automation, Marketing Automation, Help Desk, and Small Business.


  The Agile CRM catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Agile CRM''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: Agile CRM Plans Pricing
  plan_count: 4
  slug: agile-crm-plans-pricing
- name: Agile CRM Price Estimates
  plan_count: 0
  slug: agile-crm-price-estimates
random_paper: 1
rate_limits:
- limit_count: 0
  name: Agile CRM Rate Limits
  slug: agile-crm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Agile CRM API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: agile-crm-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.55
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 55.5
    developer_ergonomics: 64.5
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agile-crm/agile-crm-2026-06-20T170154.png
security:
- kind: authentication
  name: Agile CRM Authentication
  slug: agile-crm-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Agile CRM Domain Security
  slug: agile-crm-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: agile-crm-campaign-enrollment
  slug: agile-crm-campaign-enrollment
  url: https://artifacts.apis.io/agile-crm/skills/agile-crm-campaign-enrollment.md
- name: agile-crm-contact-sync
  slug: agile-crm-contact-sync
  url: https://artifacts.apis.io/agile-crm/skills/agile-crm-contact-sync.md
- name: agile-crm-lead-to-deal
  slug: agile-crm-lead-to-deal
  url: https://artifacts.apis.io/agile-crm/skills/agile-crm-lead-to-deal.md
- name: agile-crm-support-ticket-triage
  slug: agile-crm-support-ticket-triage
  url: https://artifacts.apis.io/agile-crm/skills/agile-crm-support-ticket-triage.md
slug: agile-crm
tags:
- CRM
- Sales Automation
- Marketing Automation
- Help Desk
- Small Business
- Contact Management
website: https://www.agilecrm.com
---
