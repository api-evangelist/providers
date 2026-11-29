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
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Copper Financial Agentic Access
  operation_count: 27
  slug: copper-financial-agentic-access
  summary_line: 27 operations
api_count: 1
apis:
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Account and user information operations
  name: Copper Financial Account API
  phrasing_intents:
  - id: listUsers
    intent: Find users in Copper
    question: How do I fetch the full list of users from Copper?
  - id: getUser
    intent: Get a user
    question: How do I look up a user by ID?
  phrasing_ops: 2
  slug: copper-financial-account-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Activity tracking operations
  name: Copper Financial Activities API
  phrasing_intents:
  - id: searchActivities
    intent: Search activities
    question: How do I find all the calls and meetings a sales rep had last month?
  - id: listActivityTypes
    intent: List activity types
    question: What activity types are available in Copper?
  phrasing_ops: 2
  slug: copper-financial-activities-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Company management operations
  name: Copper Financial Companies API
  phrasing_intents:
  - id: searchCompanies
    intent: Search companies
    question: How do I find companies by name or email domain?
  - id: getCompanyActivities
    intent: List a company's activities
    question: What activities have been logged against a company?
  phrasing_ops: 2
  slug: copper-financial-companies-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Custom field definitions and operations
  name: Copper Financial Custom Fields API
  phrasing_intents:
  - id: listCustomActivityTypes
    intent: List custom activity types
    question: What custom activity types have I defined?
  - id: listCustomFieldDefinitions
    intent: List custom field definitions
    question: What custom field definitions exist in my account?
  phrasing_ops: 2
  slug: copper-financial-custom-fields-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Field layout configuration for entity types
  name: Copper Financial Field Layouts API
  phrasing_intents:
  - id: listFieldLayoutByEntityType
    intent: Get the field layout for an entity type
    question: Which fields are shown on contacts and in what order?
  phrasing_ops: 1
  slug: copper-financial-field-layouts-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Lead management operations
  name: Copper Financial Leads API
  phrasing_intents:
  - id: searchLeads
    intent: Search leads
    question: How do I find leads named Jane Smith in Copper?
  - id: getLeadActivities
    intent: List activities for a lead
    question: What calls, emails and meetings have been logged against a lead?
  - id: listCustomerSources
    intent: List customer sources
    question: What customer sources are set up in my account?
  - id: listLeadStatuses
    intent: List lead statuses
    question: What lead statuses exist in my account?
  phrasing_ops: 4
  slug: copper-financial-leads-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Sales opportunity operations
  name: Copper Financial Opportunities API
  phrasing_intents:
  - id: getOpportunity
    intent: Get one opportunity
    question: How do I look up a single opportunity by its ID?
  - id: getOpportunityActivities
    intent: List activities on an opportunity
    question: What activities have been logged against a particular opportunity?
  - id: searchOpportunities
    intent: Search opportunities
    question: Which deals are worth more than $100k and have a win probability over 50%?
  - id: listLossReasons
    intent: List lost deal reasons
    question: What reasons can I record when a deal is lost?
  - id: listPipelines
    intent: List deal pipelines
    question: What deal pipelines does my account have?
  - id: listPipelineStages
    intent: List all pipeline stages
    question: What stages exist across every pipeline?
  phrasing_ops: 6
  slug: copper-financial-opportunities-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: People/contact management operations
  name: Copper Financial People API
  phrasing_intents:
  - id: searchPeople
    intent: Search people in Copper
    question: How do I find a person by email address?
  - id: getPersonByEmail
    intent: Look up a person by email
    question: How do I find a person's record from their email address?
  - id: getPersonActivities
    intent: List a person's activities
    question: What meetings and calls has a person had?
  - id: listContactTypes
    intent: List contact types
    question: What contact types exist in the account?
  phrasing_ops: 4
  slug: copper-financial-people-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Related items and relationship operations
  name: Copper Financial Related Items API
  phrasing_intents:
  - id: getRelatedItems
    intent: List everything related to an entity
    question: What leads, people and opportunities are connected to a company?
  - id: getRelatedItemsByType
    intent: List one type of record related to an entity
    question: Which opportunities are linked to a person?
  phrasing_ops: 2
  slug: copper-financial-related-items-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Tag management operations
  name: Copper Financial Tags API
  phrasing_intents:
  - id: listTags
    intent: List all tags and their usage counts
    question: Which tags exist in Copper and how many times are they used?
  phrasing_ops: 1
  slug: copper-financial-tags-api
- baseURL: https://api.copper.com/developer_api/v1
  baseurl_source: declared
  description: Task management operations
  name: Copper Financial Tasks API
  phrasing_intents:
  - id: searchTasks
    intent: Search tasks
    question: How do I find tasks due before a certain date?
  phrasing_ops: 1
  slug: copper-financial-tasks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Copper Financial Webhooks
  slug: copper-financial-webhooks
common:
- group: other
  href: https://artifacts.apis.io/copper-financial/capabilities/copper-financial-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/copper-financial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/copper-financial/agentic-access/copper-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/copper-financial-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/copper-financial/plans/copper-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/copper-financial-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/copper-financial/rules/copper-financial-rules.yml
  title: ''
  type: Spectral
  url: rules/copper-financial-rules.yml
- group: design
  href: https://artifacts.apis.io/copper-financial/json-ld/copper-financial-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/copper-financial-context.jsonld
- group: design
  href: https://artifacts.apis.io/copper-financial/vocabulary/copper-financial-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/copper-financial-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/copper-financial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/copper-financial/asyncapi/copper-financial-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/copper-financial-webhooks.yml
- group: design
  href: https://artifacts.apis.io/copper-financial/data-model/copper-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/copper-financial-data-model.yml
- group: operate
  href: https://artifacts.apis.io/copper-financial/changelog/copper-financial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/copper-financial-changelog.yml
- group: design
  href: https://artifacts.apis.io/copper-financial/conventions/copper-financial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/copper-financial-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.copper.com/
- group: auth
  href: https://artifacts.apis.io/copper-financial/authentication/copper-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/copper-financial-authentication.yml
- group: design
  href: https://artifacts.apis.io/copper-financial/errors/copper-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/copper-financial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/copper-financial/conformance/copper-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/copper-financial-conformance.yml
- group: agent
  href: https://artifacts.apis.io/copper-financial/llms/copper-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/copper-financial-llms.txt
- group: auth
  href: https://artifacts.apis.io/copper-financial/well-known/copper-financial-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/copper-financial-support-security.txt
- group: auth
  href: https://artifacts.apis.io/copper-financial/well-known/copper-financial-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/copper-financial-status-security.txt
- group: agent
  href: https://artifacts.apis.io/copper-financial/well-known/copper-financial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/copper-financial-well-known.yml
- group: other
  href: https://artifacts.apis.io/copper-financial/hosts/copper-financial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/copper-financial-hosts.yml
- group: other
  href: https://artifacts.apis.io/copper-financial/vendors/copper-financial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/copper-financial-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.copper.com/
- group: auth
  title: ''
  type: Security
  url: https://www.copper.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.copper.com/press
- group: auth
  href: https://artifacts.apis.io/copper-financial/security/copper-financial-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/copper-financial-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/copper-financial/security/copper-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copper-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.copper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.copper.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.copper.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.copper.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.copper.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.copper.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.copper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.copper.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.copper.com/introduction/oauth/quickstart.html
- group: start
  title: ''
  type: SignUp
  url: https://www.copper.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.copper.com/users/sign_in
- group: commercial
  href: https://artifacts.apis.io/copper-financial/terms/copper-financial-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/copper-financial-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/copper-financial/privacy/copper-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/copper-financial-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/copper-financial/eligibility/copper-financial-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/copper-financial-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/copper-financial/ai-preferences/copper-financial-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/copper-financial-ai-preferences.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://developer.copper.com/v1/openapi.json
  - status: 401
    url: https://api.copper.com/mcp
  - status: 401
    url: https://app.copper.com/mcp
  - status: 403
    url: https://developer.copper.com/mcp
  - status: 403
    url: https://support.copper.com/mcp
  - status: 200
    url: https://www.copper.com/
  reason: partner-login
  state: gated
created: '2026-10-10'
description: Copper Financial provides a CRM platform for service‑based businesses, offering tools to organize contacts, track deals, manage projects, automate workflows, and generate custom reports. The solution integrates with popular apps such as Google Workspace and supports mobile access, aiming to streamline sales and customer relationship processes for agencies, consulting firms, and other service industries.
finops:
- has_sources: true
  method: derived
  name: Copper Financial Finops
  primary_unit: seat
  service_category: ''
  slug: copper-financial-finops
  template: false
json_schemas:
- name: Activity
  property_count: 10
  slug: copper-financial-activity
- name: Company
  property_count: 16
  slug: copper-financial-company
- name: CustomActivityType
  property_count: 6
  slug: copper-financial-custom-activity-type
- name: CustomFieldDefinition
  property_count: 7
  slug: copper-financial-custom-field-definition
- name: Lead
  property_count: 25
  slug: copper-financial-lead
- name: Opportunity
  property_count: 23
  slug: copper-financial-opportunity
- name: PaginationEnvelope
  property_count: 3
  slug: copper-financial-pagination-envelope
- name: Person
  property_count: 26
  slug: copper-financial-person
- name: RelatedItem
  property_count: 2
  slug: copper-financial-related-item
- name: Tag
  property_count: 8
  slug: copper-financial-tag
- name: Task
  property_count: 15
  slug: copper-financial-task
- name: User
  property_count: 4
  slug: copper-financial-user
jsonld:
- class_count: 15
  name: Copper Financial Context
  property_count: 77
  slug: copper-financial-context
layout: provider
modified: '2026-10-10'
name: Copper Financial
nav: Providers
network: true
overview: 'Copper Financial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Activities API, Companies API, and 8 more. Tagged areas include Company, CRM, Software-as-a-Service, Sales, and Marketing.


  The Copper Financial catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Copper Financial''s developer surface includes changelog, authentication, documentation, API reference, pricing, support, engineering blog, and 34 more developer resources.'
plans:
- name: Copper Financial Plans Pricing
  plan_count: 3
  slug: copper-financial-plans-pricing
- name: Copper Financial Price Estimates
  plan_count: 0
  slug: copper-financial-price-estimates
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Copper Financial API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: copper-financial-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.39
  coverage:
    artifact_dirs: 36
    catalog_earned: 75.8
    catalog_earned_first_party: 12.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 49.4
    discoverability: 82.1
    operational_transparency: 45.2
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/copper-financial/copper-financial-2026-11-03T125306.png
security:
- kind: authentication
  name: Copper Financial Authentication
  slug: copper-financial-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Copper Financial Domain Security
  slug: copper-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Copper Financial Trust Center
  slug: copper-financial-trust-center
  summary_line: GDPR
skill_count: 4
skills:
- name: copper-financial-companies-activity-report
  slug: copper-financial-companies-activity-report
- name: copper-financial-find-user
  slug: copper-financial-find-user
- name: copper-financial-opportunity-search-and-retrieve
  slug: copper-financial-opportunity-search-and-retrieve
- name: copper-financial-people-lookup
  slug: copper-financial-people-lookup
slug: copper-financial
tags:
- Company
- CRM
- Software-as-a-Service
- Sales
- Marketing
website: https://www.copper.com/
---
