---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Freshdesk Agentic Access
  operation_count: 82
  slug: freshdesk-agentic-access
  summary_line: 82 operations · 44 acting
api_count: 1
apis:
- baseURL: https://api.example.com
  baseurl_source: declared
  description: The Freshdesk Webhook API enables real-time communication between Freshdesk and external systems by sending HTTP POST requests when specific events occur within the helpdesk. Webhooks can be triggered
  name: Freshdesk Webhook API
  slug: webhook-api
- description: 'The Freshdesk App SDK allows developers to build custom applications that extend the functionality of the Freshdesk helpdesk platform. Backed by a Platform-as-a-Service infrastructure that includes a '
  name: Freshdesk App SDK
  slug: app-sdk
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage support agents and their properties.
  name: freshdesk Agents API
  phrasing_intents:
  - id: listAgents
    intent: List support agents
    question: Who are the agents in my helpdesk?
  - id: getAgent
    intent: View an agent
    question: What are the details of a specific agent?
  - id: updateAgent
    intent: Update an agent's details
    question: Can I change an agent's role or groups?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I remove an agent from the helpdesk?
  phrasing_ops: 4
  slug: freshdesk-agents-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage business hour schedules used in SLA calculations.
  name: freshdesk Business Hours API
  phrasing_intents:
  - id: listBusinessHours
    intent: List business hour schedules
    question: What business hours are configured for my support team?
  - id: getBusinessHour
    intent: View a business hour schedule
    question: What hours does a specific business hour schedule cover?
  phrasing_ops: 2
  slug: freshdesk-business-hours-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage companies (organizations) associated with contacts.
  name: freshdesk Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies are in my helpdesk?
  - id: createCompany
    intent: Create a company
    question: How do I add a new company to the helpdesk?
  - id: getCompany
    intent: View a company
    question: What details are stored for one company?
  - id: updateCompany
    intent: Update a company
    question: How do I change a company's name or industry?
  - id: deleteCompany
    intent: Delete a company
    question: How do I remove a company from the helpdesk?
  - id: listCompanyFields
    intent: List company fields
    question: What fields can I set on a company?
  phrasing_ops: 6
  slug: freshdesk-companies-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage contacts (end users) who submit support tickets.
  name: freshdesk Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I find all the contacts in my helpdesk?
  - id: createContact
    intent: Create a contact
    question: How do I add a new customer to the helpdesk?
  - id: getContact
    intent: View a contact
    question: How do I see the details of one contact?
  - id: updateContact
    intent: Update a contact
    question: How do I change a customer's phone number?
  - id: deleteContact
    intent: Delete a contact
    question: How do I remove a customer from the helpdesk?
  - id: restoreContact
    intent: Restore a deleted contact
    question: How do I bring back a contact I deleted by mistake?
  - id: mergeContacts
    intent: Merge duplicate contacts
    question: How do I combine duplicate customer records?
  - id: exportContacts
    intent: Export contacts
    question: How do I download all my contacts as a file?
  phrasing_ops: 9
  slug: freshdesk-contacts-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage replies, notes, and conversation threads on tickets.
  name: freshdesk Conversations API
  phrasing_intents:
  - id: listTicketConversations
    intent: List a ticket's conversations
    question: What replies and notes have been left on a ticket?
  - id: replyToTicket
    intent: Reply to a ticket
    question: How do I reply to a customer's ticket by email?
  - id: createNote
    intent: Add an internal or public note to a ticket
    question: How do I add an internal note to a ticket?
  - id: forwardTicket
    intent: Forward a ticket to email addresses
    question: How do I forward a ticket to someone outside the support team?
  - id: updateConversation
    intent: Edit a ticket reply or note
    question: Can I edit a reply a customer already saw?
  - id: deleteConversation
    intent: Delete a note from a ticket
    question: Can I delete a note from a ticket?
  phrasing_ops: 6
  slug: freshdesk-conversations-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage email mailbox configurations for the helpdesk.
  name: freshdesk Email Configs API
  phrasing_intents:
  - id: listEmailConfigs
    intent: List email mailbox configurations
    question: Which email mailbox configurations are set up in my Freshdesk account?
  - id: getEmailConfig
    intent: View one email mailbox configuration
    question: What are the details of a specific email config?
  phrasing_ops: 2
  slug: freshdesk-email-configs-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage agent groups for ticket assignment and routing.
  name: freshdesk Groups API
  phrasing_intents:
  - id: listGroups
    intent: List agent groups
    question: Which agent groups exist in my helpdesk?
  - id: createGroup
    intent: Create an agent group
    question: How do I create a new group of agents?
  - id: getGroup
    intent: View an agent group
    question: What agents are in a particular group?
  - id: updateGroup
    intent: Update an agent group
    question: How do I change the agents in an existing group?
  - id: deleteGroup
    intent: Delete an agent group
    question: How do I remove a group from the helpdesk?
  phrasing_ops: 5
  slug: freshdesk-groups-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage products to categorize tickets by product line.
  name: freshdesk Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: Which products are available in my helpdesk?
  - id: getProduct
    intent: View a product
    question: What are the details of a specific product?
  - id: updateProduct
    intent: Update a product
    question: Can I rename or redescribe an existing product?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to the helpdesk?
  phrasing_ops: 4
  slug: freshdesk-products-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage roles that define agent permissions.
  name: freshdesk Roles API
  phrasing_intents:
  - id: listRoles
    intent: List all helpdesk roles
    question: What roles are defined in my helpdesk?
  - id: getRole
    intent: View a role
    question: What permissions does a particular role have?
  phrasing_ops: 2
  slug: freshdesk-roles-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: View customer satisfaction survey ratings on tickets.
  name: freshdesk Satisfaction Ratings API
  phrasing_intents:
  - id: createSatisfactionRating
    intent: Rate a ticket's satisfaction
    question: Can I record a customer's satisfaction rating on a ticket?
  - id: listSatisfactionRatings
    intent: List satisfaction ratings
    question: What satisfaction ratings have customers given across tickets?
  phrasing_ops: 2
  slug: freshdesk-satisfaction-ratings-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Search across tickets, contacts, and companies using query syntax.
  name: freshdesk Search API
  phrasing_intents:
  - id: searchTickets
    intent: Search tickets with a query
    question: How do I find tickets matching a query like priority and status?
  - id: searchContacts
    intent: Search contacts with a query
    question: How do I find a contact by email or company?
  - id: searchCompanies
    intent: Search companies with a query
    question: How do I find companies by name or industry?
  phrasing_ops: 3
  slug: freshdesk-search-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage service level agreement policies for ticket response and resolution times.
  name: freshdesk SLA Policies API
  phrasing_intents:
  - id: listSLAPolicies
    intent: List SLA policies
    question: Which SLA policies are defined in my helpdesk?
  - id: getSLAPolicy
    intent: View an SLA policy
    question: How do I see the response and resolution times of one SLA policy?
  phrasing_ops: 2
  slug: freshdesk-sla-policies-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage knowledge base solution categories, folders, and articles.
  name: freshdesk Solutions API
  phrasing_intents:
  - id: listSolutionCategories
    intent: List knowledge base solution categories
    question: What solution categories exist in my knowledge base?
  - id: createSolutionCategory
    intent: Create a solution category
    question: How do I add a new category to the knowledge base?
  - id: getSolutionCategory
    intent: View a solution category
    question: What are the details of one solution category?
  - id: updateSolutionCategory
    intent: Update a solution category
    question: Can I rename an existing solution category?
  - id: deleteSolutionCategory
    intent: Delete a solution category
    question: How do I remove a solution category and everything in it?
  - id: listSolutionFolders
    intent: List solution folders in a category
    question: Which solution folders are in a particular category?
  - id: createSolutionFolder
    intent: Create a solution folder
    question: How do I create a folder inside a solution category?
  - id: getSolutionFolder
    intent: View a solution folder
    question: What are the details of one solution folder?
  phrasing_ops: 15
  slug: freshdesk-solutions-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Manage support tickets including creation, updates, bulk operations, merging, and lifecycle management.
  name: freshdesk Tickets API
  phrasing_intents:
  - id: listTickets
    intent: List support tickets
    question: What tickets are open or pending in my helpdesk?
  - id: createTicket
    intent: Create a support ticket
    question: How do I open a new ticket for a customer?
  - id: getTicket
    intent: View a ticket
    question: What are the details of a specific ticket?
  - id: updateTicket
    intent: Update a ticket
    question: How do I change the status or priority of an existing ticket?
  - id: deleteTicket
    intent: Delete a ticket
    question: How do I delete a single ticket?
  - id: restoreTicket
    intent: Restore a deleted ticket
    question: Can I bring back a ticket I deleted by mistake?
  - id: createOutboundEmail
    intent: Create an outbound email ticket
    question: How do I start a new email conversation with a customer?
  - id: listTicketWatchers
    intent: List agents watching a ticket
    question: Who is watching a particular ticket?
  phrasing_ops: 14
  slug: freshdesk-tickets-api
- baseURL: https://yourdomain.freshdesk.com/api/v2
  baseurl_source: declared
  description: Track time spent on tickets by agents.
  name: freshdesk Time Entries API
  phrasing_intents:
  - id: listTicketTimeEntries
    intent: List time entries on a ticket
    question: How much time has been logged on a particular ticket?
  - id: createTimeEntry
    intent: Log time on a ticket
    question: How do I record an agent's time spent on a ticket?
  - id: listAllTimeEntries
    intent: List all time entries across tickets
    question: Can I see every time entry across all tickets?
  - id: updateTimeEntry
    intent: Edit a time entry
    question: Can I change the time spent on an existing time entry?
  - id: deleteTimeEntry
    intent: Delete a time entry
    question: How do I remove a time entry from a ticket?
  - id: toggleTimer
    intent: Start or stop a time entry timer
    question: Can I pause or resume the timer on a time entry?
  phrasing_ops: 6
  slug: freshdesk-time-entries-api
artifact_total: 45
asyncapis:
- description: The Freshdesk Webhook API enables real-time communication between Freshdesk and external systems by sending HTTP POST requests when specific events occur within the helpdesk. Webhooks can be triggered
  name: Freshdesk Webhook Events
  slug: freshdesk-webhook-api-asyncapi
collections:
- collection_type: open
  name: Freshdesk REST Agents API
  slug: open-freshdesk-agents-api
- collection_type: open
  name: Freshdesk REST Agents Business Hours API
  slug: open-freshdesk-business-hours-api
- collection_type: open
  name: Freshdesk REST Agents Companies API
  slug: open-freshdesk-companies-api
- collection_type: open
  name: Freshdesk REST Agents Contacts API
  slug: open-freshdesk-contacts-api
- collection_type: open
  name: Freshdesk REST Agents Conversations API
  slug: open-freshdesk-conversations-api
- collection_type: open
  name: Freshdesk REST Agents Email Configs API
  slug: open-freshdesk-email-configs-api
- collection_type: open
  name: Freshdesk REST Agents Groups API
  slug: open-freshdesk-groups-api
- collection_type: open
  name: Freshdesk REST Agents Products API
  slug: open-freshdesk-products-api
- collection_type: open
  name: Freshdesk REST API
  slug: open-freshdesk-rest-api
- collection_type: open
  name: Freshdesk REST Agents Roles API
  slug: open-freshdesk-roles-api
- collection_type: open
  name: Freshdesk REST Agents Satisfaction Ratings API
  slug: open-freshdesk-satisfaction-ratings-api
- collection_type: open
  name: Freshdesk REST Agents Search API
  slug: open-freshdesk-search-api
- collection_type: open
  name: Freshdesk REST Agents SLA Policies API
  slug: open-freshdesk-sla-policies-api
- collection_type: open
  name: Freshdesk REST Agents Solutions API
  slug: open-freshdesk-solutions-api
- collection_type: open
  name: Freshdesk REST Agents Tickets API
  slug: open-freshdesk-tickets-api
- collection_type: open
  name: Freshdesk REST Agents Time Entries API
  slug: open-freshdesk-time-entries-api
common:
- group: commercial
  href: https://artifacts.apis.io/freshdesk/plans/freshdesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freshdesk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freshdesk/rate-limits/freshdesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/freshdesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/freshdesk/finops/freshdesk-finops.yml
  title: ''
  type: FinOps
  url: finops/freshdesk-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.freshworks.com/company/newsroom/
- group: other
  href: https://artifacts.apis.io/freshdesk/capabilities/freshdesk-capability-edges.yml
  title: Freshdesk Business Capability Map
  type: CapabilityMap
  url: capabilities/freshdesk-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/freshdesk/vendor-facets/freshdesk-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/freshdesk-vendor-facets.yml
- group: company
  title: ''
  type: Website
  url: https://freshdesk.com
- group: agent
  href: https://artifacts.apis.io/freshdesk/agentic-access/freshdesk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freshdesk-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freshdesk/security/freshdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshdesk-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freshdesk/authentication/freshdesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freshdesk-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freshdesk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/freshdesk
- group: design
  href: https://artifacts.apis.io/freshdesk/json-ld/freshdesk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freshdesk-context.jsonld
- group: docs
  href: https://artifacts.apis.io/freshdesk/json-schema/freshdesk-ticket-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/freshdesk-ticket-schema.json
description: Freshdesk API.
finops:
- has_sources: true
  method: generated
  name: Freshdesk Finops
  primary_unit: ''
  service_category: Customer Support SaaS
  slug: freshdesk-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshdesk.png
json_schemas:
- name: Freshdesk Ticket
  property_count: 29
  slug: freshdesk-ticket
jsonld:
- class_count: 0
  name: Freshdesk Context
  property_count: 8
  slug: freshdesk-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.freshdesk.com over HTTP.
  name: Freshdesk MCP Server
  slug: freshdesk
modified: '2026-10-06'
name: Freshdesk
nav: Providers
network: true
overview: 'Freshdesk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Webhook API, Agents API, Business Hours API, and 14 more. Tagged areas include Automation, Customer Service, Application, Help Desk, and Ticketing.


  The Freshdesk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Freshdesk''s developer surface includes engineering blog, authentication, and 12 more developer resources.'
plans:
- name: Freshdesk Plans Pricing
  plan_count: 5
  slug: freshdesk-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 7
  name: Freshdesk Rate Limits
  slug: freshdesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Freshdesk — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: freshdesk-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Freshdesk — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: freshdesk-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 21
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 67.1
    developer_ergonomics: 23.3
    discoverability: 55.0
    operational_transparency: 11.9
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freshdesk/freshdesk-2026-06-20T181554.png
security:
- kind: authentication
  name: Freshdesk Authentication
  slug: freshdesk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Freshdesk Domain Security
  slug: freshdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freshdesk
tags:
- Automation
- Customer Service
- Application
- Help Desk
- Ticketing
website: https://freshdesk.com
---
