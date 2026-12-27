---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Activity API from Velaris — 4 operation(s) for activity.
  name: Velaris Activity API
  phrasing_intents:
  - id: getAllActivities
    intent: List all activities
    question: What activities have been logged across my organization?
  - id: createActivity
    intent: Create an activity
    question: How do I log a new activity like a call or email?
  - id: updateActivity
    intent: Update an activity
    question: How do I change the details of an existing activity?
  - id: deleteActivityById
    intent: Delete an activity by its ID
    question: How do I delete an activity when I no longer need it?
  - id: getActivityTypes
    intent: List activity types
    question: What activity types can I log, like call or meeting?
  - id: getActivityBySourceId
    intent: Get an activity by source ID
    question: How do I find an activity by its source ID?
  - id: getActivityByExternalId
    intent: Get an activity by external ID
    question: How do I find an activity by its external ID?
  phrasing_ops: 7
  slug: velaris-activity-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Attribute Change Log API from Velaris — 1 operation(s) for attribute change log.
  name: Velaris Attribute Change Log API
  slug: velaris-attribute-change-log-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Currencies API from Velaris — 3 operation(s) for currencies.
  name: Velaris Currencies API
  phrasing_intents:
  - id: getBaseCurrency
    intent: Get the base currency
    question: What base currency does Velaris use?
  - id: getExchangeRates
    intent: Get current exchange rates
    question: What are the current exchange rates between currencies?
  - id: getExchangeRateByMonth
    intent: Get an exchange rate for a month
    question: What was the exchange rate for a specific month?
  phrasing_ops: 3
  slug: velaris-currencies-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Custom Objects API from Velaris — 15 operation(s) for custom objects.
  name: Velaris Custom Objects API
  phrasing_intents:
  - id: getEntityCustomLinksById
    intent: List links on a system entity
    question: Which custom links are attached to an organization, account, contact, opportunity or risk?
  - id: addCustomLinksForSystemEntities
    intent: Add links to a system entity
    question: Can I attach custom links to an account, contact, opportunity or risk?
  - id: getCustomObjectInstanceCustomLinksById
    intent: List links on a custom object instance
    question: What links are attached to a single custom object record?
  - id: addCustomLinksForCustomObjectInstances
    intent: Add links to a custom object instance
    question: Can I link a custom object record to contacts by email?
  - id: getEntityCustomLinksByLinkApiName
    intent: Get one link type on a system entity
    question: Can I fetch just one named custom link type from an account or contact?
  - id: getCustomLinksForCustomObjectsByLinkApiName
    intent: Get one link type on a custom object instance
    question: Can I fetch just one named link type from a custom object record?
  - id: archiveCustomLinksForSystemEntity
    intent: Archive links on a system entity
    question: Can I archive existing links on an account, contact or opportunity?
  - id: archiveCustomLinksForCustomObjectInstance
    intent: Archive links on a custom object instance
    question: Can I archive the links on one custom object record?
  phrasing_ops: 18
  slug: velaris-custom-objects-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Entity Management V1 API from Velaris — 24 operation(s) for entity management v1.
  name: Velaris Entity Management V1 API
  phrasing_intents:
  - id: getAllOrganizationsV1
    intent: List organizations (V1)
    question: Can I still use the V1 endpoint to list organizations?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization?
  - id: getOrganizationsById
    intent: Get one organization by its ID
    question: What are the details of a single customer organization I know the ID of?
  - id: updateOrganization
    intent: Update an existing organization
    question: How do I change the details of an organization that already exists?
  - id: churnOrganization
    intent: Mark an organization as churned
    question: How do I record that a customer organization has churned?
  - id: archiveOrganization
    intent: Archive an organization
    question: How do I archive a customer organization I no longer work with?
  - id: restoreOrganization
    intent: Restore an archived organization
    question: How do I bring back an organization I archived earlier?
  - id: getAllAccountsV1
    intent: List accounts (V1)
    question: Can I still use the V1 endpoint to list accounts?
  phrasing_ops: 33
  slug: velaris-entity-management-v1-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Entity Management V2 API from Velaris — 11 operation(s) for entity management v2.
  name: Velaris Entity Management V2 API
  phrasing_intents:
  - id: getAllOrganizations
    intent: List all organizations
    question: Which organizations are in my account?
  - id: searchOrganization
    intent: Search organizations by custom attribute
    question: How do I find organizations where a custom field matches a value?
  - id: getAllAccounts
    intent: List all accounts
    question: What accounts are set up in my account?
  - id: searchAccounts
    intent: Search accounts by custom attribute
    question: How do I find accounts where a custom field matches a value?
  - id: getAllContacts
    intent: List all contacts
    question: Which contacts are in my account?
  - id: getContactsByEmails
    intent: Look up contacts by email
    question: How do I find the contacts whose emails I have?
  - id: searchContacts
    intent: Search contacts by custom attribute
    question: How do I find contacts where a custom field matches a value?
  - id: getAllOpportunities
    intent: List all opportunities
    question: What opportunities are in my account?
  phrasing_ops: 11
  slug: velaris-entity-management-v2-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Field Definitions API from Velaris — 2 operation(s) for field definitions.
  name: Velaris Field Definitions API
  phrasing_intents:
  - id: getPicklistDefinitions
    intent: List picklist field definitions
    question: Which picklist fields exist in Velaris?
  - id: getSystemFieldDefinitions
    intent: List system field definitions
    question: What system fields does Velaris have?
  phrasing_ops: 2
  slug: velaris-field-definitions-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Integrations API from Velaris — 1 operation(s) for integrations.
  name: Velaris Integrations API
  phrasing_intents:
  - id: getUserIntegrations
    intent: List user-level integrations
    question: Which integrations are set up at the user level?
  phrasing_ops: 1
  slug: velaris-integrations-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Lifecycles API from Velaris — 1 operation(s) for lifecycles.
  name: Velaris Lifecycles API
  phrasing_intents:
  - id: getLifecycleStages
    intent: List lifecycle stages by level
    question: What lifecycle stages exist at each level?
  phrasing_ops: 1
  slug: velaris-lifecycles-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Notes API from Velaris — 2 operation(s) for notes.
  name: Velaris Notes API
  slug: velaris-notes-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Surveys API from Velaris — 1 operation(s) for surveys.
  name: Velaris Surveys API
  phrasing_intents:
  - id: postResponses
    intent: Submit a survey response
    question: How do I record a customer's answers to a survey?
  phrasing_ops: 1
  slug: velaris-surveys-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Tasks API from Velaris — 3 operation(s) for tasks.
  name: Velaris Tasks API
  phrasing_intents:
  - id: tasks
    intent: List project management tasks
    question: Which tasks are assigned to me in project management?
  - id: archiveTask
    intent: Archive a task
    question: Can I archive a task I'm done with instead of deleting it?
  - id: getTaskById
    intent: Get a task by its ID
    question: How do I look up a single task by its unique ID?
  - id: updateTaskByTaskId
    intent: Update an existing task
    question: Can I edit the details of a task that already exists?
  - id: getTaskBySourceAndSourceId
    intent: Get a task by external ID and source
    question: Can I find a task using its external ID and source?
  phrasing_ops: 5
  slug: velaris-tasks-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Ticketing API from Velaris — 6 operation(s) for ticketing.
  name: Velaris Ticketing API
  phrasing_intents:
  - id: getAllTickets
    intent: List support tickets
    question: What support tickets exist across my organization?
  - id: createTicket
    intent: Create a support ticket
    question: How do I log a support ticket for a customer?
  - id: getTicketById
    intent: Get a support ticket by ID
    question: What are the full details of one specific ticket?
  - id: updateTicket
    intent: Update a support ticket
    question: Can I edit a ticket after it has been created?
  - id: deleteTicket
    intent: Delete a support ticket
    question: Can I remove a ticket I no longer need?
  - id: restoreTicket
    intent: Restore a deleted ticket
    question: Can I recover a ticket that was deleted?
  - id: getAllComments
    intent: List comments on a ticket
    question: What comments have been left on a ticket?
  - id: createComment
    intent: Post a comment on a ticket
    question: How do I reply to a support ticket?
  phrasing_ops: 12
  slug: velaris-ticketing-api
- baseURL: https://api.euw1.velaris.io
  baseurl_source: declared
  description: The Users API from Velaris — 2 operation(s) for users.
  name: Velaris Users API
  phrasing_intents:
  - id: getAllUsers
    intent: List all users
    question: Which users are active, invited or deactivated in Velaris?
  - id: getUsersByEmails
    intent: Look up users by email
    question: How do I find users from a list of emails?
  - id: getUserById
    intent: Get a user's details by ID
    question: How do I fetch the details of one specific user when I already know their ID?
  phrasing_ops: 3
  slug: velaris-users-api
artifact_total: 39
collections:
- collection_type: open
  name: Velaris Public Activity API
  slug: open-velaris-activity-api
- collection_type: open
  name: Velaris Public Activity Attribute Change Log API
  slug: open-velaris-attribute-change-log-api
- collection_type: open
  name: Velaris Public Activity Currencies API
  slug: open-velaris-currencies-api
- collection_type: open
  name: Velaris Public Activity Custom Objects API
  slug: open-velaris-custom-objects-api
- collection_type: open
  name: Velaris Public Activity Entity Management V1 API
  slug: open-velaris-entity-management-v1-api
- collection_type: open
  name: Velaris Public Activity Entity Management V2 API
  slug: open-velaris-entity-management-v2-api
- collection_type: open
  name: Velaris Public Activity Field Definitions API
  slug: open-velaris-field-definitions-api
- collection_type: open
  name: Velaris Public Activity Integrations API
  slug: open-velaris-integrations-api
- collection_type: open
  name: Velaris Public Activity Lifecycles API
  slug: open-velaris-lifecycles-api
- collection_type: open
  name: Velaris Public Activity Notes API
  slug: open-velaris-notes-api
- collection_type: open
  name: Velaris Public Activity Surveys API
  slug: open-velaris-surveys-api
- collection_type: open
  name: Velaris Public Activity Tasks API
  slug: open-velaris-tasks-api
- collection_type: open
  name: Velaris Public Activity Ticketing API
  slug: open-velaris-ticketing-api
- collection_type: open
  name: Velaris Public Activity Users API
  slug: open-velaris-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/velaris/plans/velaris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/velaris-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/velaris/capabilities/velaris-capability-edges.yml
  title: Velaris Business Capability Map
  type: CapabilityMap
  url: capabilities/velaris-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.velaris.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.velaris.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.velaris.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.velaris.io/
- group: operate
  title: ''
  type: Support
  url: https://www.velaris.io/resources/help-center
- group: company
  title: ''
  type: Blog
  url: https://www.velaris.io/resources/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://www.velaris.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.euw1.velaris.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.velaris.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.velaris.io/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.velaris.io/resources/product-updates
- group: operate
  href: https://artifacts.apis.io/velaris/changelog/velaris-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/velaris-changelog.yml
- group: auth
  href: https://artifacts.apis.io/velaris/security/velaris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velaris-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/velaris/authentication/velaris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/velaris-authentication.yml
- group: agent
  href: https://artifacts.apis.io/velaris/llms/velaris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/velaris-llms.txt
- group: agent
  href: https://artifacts.apis.io/velaris/mcp/velaris-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/velaris-mcp.yml
- group: other
  href: https://artifacts.apis.io/velaris/overlays/velaris-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/velaris-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/velaris/conformance/velaris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/velaris-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.velaris.io/velaris-security-portal
- group: design
  href: https://artifacts.apis.io/velaris/errors/velaris-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/velaris-problem-types.yml
- group: design
  href: https://artifacts.apis.io/velaris/lifecycle/velaris-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/velaris-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/velaris/conventions/velaris-conventions.yml
  title: ''
  type: Conventions
  url: conventions/velaris-conventions.yml
- group: design
  href: https://artifacts.apis.io/velaris/data-model/velaris-data-model.yml
  title: ''
  type: DataModel
  url: data-model/velaris-data-model.yml
- group: auth
  href: https://artifacts.apis.io/velaris/security/velaris-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/velaris-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/velaris/security/velaris-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/velaris-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.velaris.io/velaris-security-portal
- group: agent
  href: https://artifacts.apis.io/velaris/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/velaris/terms/velaris-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/velaris-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/velaris/privacy/velaris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/velaris-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/velaris/compliance/velaris-compliance.yml
  title: ''
  type: Attestations
  url: compliance/velaris-compliance.yml
- group: other
  href: https://artifacts.apis.io/velaris/eligibility/velaris-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/velaris-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/velaris/data-license/velaris-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/velaris-data-license.yml
created: '2026-07-17'
description: Velaris is an AI-native Customer Success platform for mid-market and enterprise B2B SaaS teams, centralizing customer data, health scoring, churn and expansion signals, and lifecycle automation with AI agents and a Copilot workspace assistant. Its Public API (developers.velaris.io) exposes organizations, accounts, contacts, opportunities, risks, custom objects, activities, notes, tickets, tasks, users, surveys, currencies, and lifecycle stages over REST with user-scoped bearer tokens. Velaris is a Battery Ventures portfolio company.
finops:
- has_sources: true
  method: derived
  name: Velaris Finops
  primary_unit: ''
  service_category: ''
  slug: velaris-finops
  template: true
image: https://cdn.prod.website-files.com/6082c882cae3781954fcc067/68907364a5c043be5750b3ea_velaris-favicon.png
layout: provider
modified: '2026-07-21'
name: Velaris
nav: Providers
network: true
overview: 'Velaris publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Activity API, Attribute Change Log API, Currencies API, and 11 more. Tagged areas include Customer Success, Artificial Intelligence, Software-as-a-Service, Customer Data, and CRM.


  The Velaris catalog on APIs.io includes 1 Spectral governance ruleset.


  Velaris'' developer surface includes documentation, API reference, support, engineering blog, pricing, changelog, authentication, and 27 more developer resources.'
plans:
- name: Velaris Plans Pricing
  plan_count: 1
  slug: velaris-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Velaris API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: velaris-rules
score:
  band: developing
  composite: 53.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.79
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 53.0
    developer_ergonomics: 47.1
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 53.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/velaris/velaris-2026-08-17T082724.png
security:
- kind: authentication
  name: Velaris Authentication
  slug: velaris-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Velaris Domain Security
  slug: velaris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Velaris Vulnerability Disclosure
  slug: velaris-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Velaris Trust Center
  slug: velaris-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type II, GDPR
skill_count: 4
skills:
- name: Log customer engagement (activities and notes)
  slug: velaris-log-engagement
  url: https://artifacts.apis.io/velaris/skills/velaris-log-engagement.md
- name: Track and manage customer risks
  slug: velaris-manage-risks
  url: https://artifacts.apis.io/velaris/skills/velaris-manage-risks.md
- name: Create and work customer tickets
  slug: velaris-manage-tickets
  url: https://artifacts.apis.io/velaris/skills/velaris-manage-tickets.md
- name: Read and search the customer portfolio (V2)
  slug: velaris-read-customer-portfolio
  url: https://artifacts.apis.io/velaris/skills/velaris-read-customer-portfolio.md
slug: velaris
tags:
- Customer Success
- Artificial Intelligence
- Software-as-a-Service
- Customer Data
- CRM
- Analytics
- Automation
- Company
website: https://www.velaris.io/
---
