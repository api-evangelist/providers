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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Perk Agentic Access
  operation_count: 42
  slug: perk-agentic-access
  summary_line: 42 operations · 15 acting
api_count: 8
apis:
- description: 'REST API for Perk travel, expense, invoice, trip, cost-center, event, and card data. Authenticate with an account API key (customers) or OAuth 2.0 (partners); send Api-Version: 1.'
  name: Perk Travel & Spend API
  slug: perk-travel-spend-api
- description: SCIM 2.0 user-provisioning API for creating, updating, and deactivating Perk users from identity providers (Okta, Microsoft Entra ID), including an expense extension schema.
  name: Perk SCIM API
  slug: perk-scim-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: Create, retrieve, modify, and archive cost objects (cost centers) in your Perk organization. For more information, see [Cost objects in Perk](https://support.perk.com/hc/en-us/articles/21926030522908-
  name: Perk Cost centers API
  phrasing_intents:
  - id: list-cost-centers
    intent: List cost centers
    question: What cost centers exist in my organization?
  - id: create-cost-center
    intent: Create a cost center
    question: How do I add a new cost center with an approver?
  - id: bulk-update-cost-centers
    intent: Archive or retype many cost centers at once
    question: Can I archive several cost centers in one request?
  - id: get-cost-center
    intent: Get one cost center's details
    question: Who is the approver and delegate on a specific cost center?
  - id: update-cost-center
    intent: Update a cost center
    question: How do I rename an existing cost center?
  - id: set-cost-center-access
    intent: Set who can use a cost center
    question: Can I restrict a cost center to specific groups?
  - id: set-cost-center-users
    intent: Replace the users assigned to a cost center
    question: How do I replace the full list of users on a cost center?
  phrasing_ops: 7
  slug: perk-cost-centers-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: Retrieve select options for custom fields in your Perk account.
  name: Perk Custom fields API
  phrasing_intents:
  - id: create-custom-field-select-options
    intent: Add select options to a custom field
    question: How do I add new dropdown choices to a custom field?
  - id: list-custom-field-select-options
    intent: List a custom field's select options
    question: What dropdown options does a custom field offer?
  - id: archive-custom-field-select-option
    intent: Archive or restore a select option
    question: Can I retire a dropdown option without deleting it?
  phrasing_ops: 3
  slug: perk-custom-fields-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Bookings API from Perk — 1 operation(s) for bookings.
  name: Perk Bookings API
  phrasing_intents:
  - id: list-all-bookings
    intent: List travel bookings
    question: Which bookings changed since last week?
  phrasing_ops: 1
  slug: perk-bookings-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Companies API from Perk — 1 operation(s) for companies.
  name: Perk Companies API
  phrasing_intents:
  - id: list-invoice-profiles-1
    intent: List companies on the account
    question: Which companies are tied to my Perk account?
  phrasing_ops: 1
  slug: perk-companies-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Invoices API from Perk — 4 operation(s) for invoices.
  name: Perk Invoices API
  phrasing_intents:
  - id: list-invoice
    intent: List invoices
    question: Which invoices are still unpaid?
  - id: list-invoice-lines-1
    intent: List invoice line items
    question: What individual charges make up my invoices?
  - id: get-invoice
    intent: Get an invoice's details
    question: What is on a specific invoice?
  - id: download-pdf
    intent: Download an invoice as PDF
    question: Can I get a PDF copy of an invoice?
  phrasing_ops: 4
  slug: perk-invoices-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Profiles API from Perk — 1 operation(s) for profiles.
  name: Perk Profiles API
  phrasing_intents:
  - id: list-invoice-profiles
    intent: List invoice profiles
    question: What invoice profiles does my account bill to?
  phrasing_ops: 1
  slug: perk-profiles-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Schemas API from Perk — 5 operation(s) for schemas.
  name: Perk Schemas API
  phrasing_intents:
  - id: list-all-schemas
    intent: List all SCIM schemas
    question: What SCIM schemas are available and what attributes do they have?
  - id: get-user-schema
    intent: Get the core SCIM user schema
    question: Which attributes are in the core SCIM user schema?
  - id: retrieve-an-enterprise-user
    intent: Get the enterprise user schema
    question: What attributes does the enterprise user extension include?
  - id: get_schemas-urn-ietf-params-scim-schemas-extension-perkcustomfields-2-0-user
    intent: Get the perkCustomFields user schema
    question: Which custom fields can be provisioned through the perkCustomFields extension?
  - id: custom-user-schema-details
    intent: Get the travelperk custom user schema
    question: What attributes are in the travelperk custom user extension?
  phrasing_ops: 5
  slug: perk-schemas-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Suppliers API from Perk — 1 operation(s) for suppliers.
  name: Perk Suppliers API
  phrasing_intents:
  - id: list-all-suppliers
    intent: List suppliers
    question: Which suppliers were used for a booking?
  phrasing_ops: 1
  slug: perk-suppliers-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Trips API from Perk — 3 operation(s) for trips.
  name: Perk Trips API
  phrasing_intents:
  - id: list-all-trips
    intent: List trips
    question: Which trips has a traveler taken?
  - id: retrieve-a-trip-by-id
    intent: Get a trip
    question: What are the details of one specific trip?
  - id: retrieve-custom-fields
    intent: Get a trip's custom field values
    question: What custom field values were entered on a trip?
  phrasing_ops: 3
  slug: perk-trips-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Users API from Perk — 3 operation(s) for users.
  name: Perk Users API
  phrasing_intents:
  - id: create-a-new-user
    intent: Provision a new user via SCIM
    question: How do I provision a new employee into Perk?
  - id: list-all-users
    intent: Search SCIM users with a filter
    question: How do I find a provisioned user by email with a SCIM filter?
  - id: update-a-user
    intent: Update selected SCIM user attributes
    question: Can I change only a user's department without touching other fields?
  - id: replace-a-user
    intent: Replace all of a user's SCIM attributes
    question: Can I overwrite a user's entire SCIM record?
  - id: retrieve-a-user-1
    intent: Get a SCIM user
    question: What SCIM attributes does a given user have?
  - id: deactivate-a-user
    intent: Delete a SCIM user
    question: How do I remove a departed employee from Perk?
  - id: list-all-users-1
    intent: List travel users
    question: Who travelled on a particular trip?
  phrasing_ops: 7
  slug: perk-users-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Webhooks API from Perk — 4 operation(s) for webhooks.
  name: Perk Webhooks API
  phrasing_intents:
  - id: subscribe-to-event
    intent: Create a webhook endpoint
    question: How do I get notified when an invoice is issued?
  - id: list-webhooks
    intent: List webhook endpoints
    question: What webhook subscriptions do I have set up?
  - id: list-events
    intent: List subscribable webhook events
    question: Which events can I subscribe a webhook to?
  - id: update-subscription
    intent: Update a webhook endpoint
    question: Can I change the URL or secret on an existing webhook?
  - id: get-subscription-details
    intent: Get a webhook endpoint
    question: What events and URL is a given webhook configured with?
  - id: delete-webhook-subscription
    intent: Delete a webhook endpoint
    question: Can I remove a webhook I no longer need?
  - id: test-webhook
    intent: Send a test payload to a webhook
    question: How can I check my webhook receiver works?
  phrasing_ops: 7
  slug: perk-webhooks-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Resource Types API from Perk — 1 operation(s) for resource types.
  name: Perk Resource Types API
  phrasing_intents:
  - id: list-resource-types
    intent: List SCIM resource types
    question: What resource types does the SCIM API support?
  phrasing_ops: 1
  slug: perk-resource-types-api
- baseURL: https://api.perk.com
  baseurl_source: declared
  description: The Service Provider Config API from Perk — 1 operation(s) for service provider config.
  name: Perk Service Provider Config API
  phrasing_intents:
  - id: service-provider-configuration
    intent: Get SCIM service provider configuration
    question: Which SCIM operations does Perk support?
  phrasing_ops: 1
  slug: perk-service-provider-config-api
artifact_total: 28
asyncapis:
- description: ''
  name: Perk Webhooks
  slug: perk-webhooks
common:
- group: other
  href: https://artifacts.apis.io/perk/capabilities/perk-capability-edges.yml
  title: Perk Business Capability Map
  type: CapabilityMap
  url: capabilities/perk-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/perk/plans/perk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/perk/agentic-access/perk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/perk/rules/perk-rules.yml
  title: ''
  type: Spectral
  url: rules/perk-rules.yml
- group: design
  href: https://artifacts.apis.io/perk/vocabulary/perk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perk-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/perk/hosts/perk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perk-hosts.yml
- group: other
  href: https://artifacts.apis.io/perk/vendors/perk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perk-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perk.com/legal/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.perk.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.perk.com/blog/
- group: company
  title: ''
  type: Website
  url: https://www.perk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.perk.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.perk.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.perk.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.perk.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.perk.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.perk.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.perk.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.perk.com/docs/travelperk-marketplace-and-api-terms-of-use
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/26205026-08341f0b-356a-460b-b386-54f8c30b9bad
- group: operate
  title: ''
  type: StatusPage
  url: https://status.perk.com
- group: agent
  href: https://artifacts.apis.io/perk/mcp/perk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/perk-mcp.yml
- group: agent
  href: https://artifacts.apis.io/perk/llms/perk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perk-llms.txt
- group: auth
  href: https://artifacts.apis.io/perk/authentication/perk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/perk/scopes/perk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/perk-scopes.yml
- group: design
  href: https://artifacts.apis.io/perk/conventions/perk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perk-conventions.yml
- group: design
  href: https://artifacts.apis.io/perk/errors/perk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perk/lifecycle/perk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/perk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/perk/lifecycle/perk-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/perk-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/perk/changelog/perk-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/perk-changelog.yml
- group: start
  href: https://artifacts.apis.io/perk/sandbox/perk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/perk-sandbox.yml
- group: design
  href: https://artifacts.apis.io/perk/asyncapi/perk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/perk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/perk/conformance/perk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perk-conformance.yml
- group: design
  href: https://artifacts.apis.io/perk/data-model/perk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perk-data-model.yml
- group: agent
  href: https://artifacts.apis.io/perk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/perk/security/perk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perk-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/perk/well-known/perk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perk-well-known.yml
- group: auth
  href: https://artifacts.apis.io/perk/well-known/perk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perk-security.txt
- group: auth
  href: https://artifacts.apis.io/perk/security/perk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perk/security/perk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/perk-vulnerability-disclosure.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/travelperk
- group: commercial
  href: https://artifacts.apis.io/perk/terms/perk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/perk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/perk/privacy/perk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/perk/eligibility/perk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/perk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/perk/ai-preferences/perk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/perk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/perk/data-license/perk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/perk-data-license.yml
created: '2026-07-17'
description: Perk (formerly TravelPerk) is the intelligent platform for corporate travel and spend management, combining travel booking with expense, invoice, and card controls for finance teams. Founded in Barcelona in 2015, Perk serves thousands of global teams and is backed by General Catalyst, SoftBank Vision Fund, Speedinvest and others. Its developer platform exposes a Travel & Spend REST API, a SCIM 2.0 user-provisioning API, webhooks, a sandbox, a public Postman collection, and an official hosted Model Context Protocol (MCP) server for AI clients.
finops:
- has_sources: true
  method: derived
  name: Perk Finops
  primary_unit: active user
  service_category: ''
  slug: perk-finops
  template: false
image: https://d2balr5nj4353r.cloudfront.net/favicon-192x192.png
layout: provider
mcp_servers:
- description: Perk's official hosted Model Context Protocol (MCP) server. Connects MCP-compatible AI clients (Claude Code, Cursor, Codex, MCP Inspector) to Perk travel, spend, invoice, event, policy, and card data.
  name: Perk MCP Server
  slug: perk-mcp-server
modified: '2026-10-06'
name: Perk
nav: Providers
network: true
overview: 'Perk publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Cost centers API, Custom fields API, Bookings API, and 12 more. Tagged areas include Company, Corporate Travel, Expense Management, Spend Management, and Travel.


  The Perk catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Perk''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 39 more developer resources.'
plans:
- name: Perk Plans Pricing
  plan_count: 11
  slug: perk-plans-pricing
- name: Perk Price Estimates
  plan_count: 0
  slug: perk-price-estimates
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Perk API Rules
  rule_count: 10
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 3
  slug: perk-rules
scopes:
- name: Perk Scopes
  scope_count: 5
  slug: perk-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.9
  coverage:
    artifact_dirs: 40
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 69.2
    discoverability: 78.3
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/perk/perk-2026-08-17T081158.png
security:
- kind: authentication
  name: Perk Authentication
  slug: perk-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Perk Domain Security
  slug: perk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Perk Vulnerability Disclosure
  slug: perk-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
skill_count: 2
skills:
- name: perk-export-expenses
  slug: perk-export-expenses
  url: https://artifacts.apis.io/perk/skills/perk-export-expenses.md
- name: perk-sync-trips-webhook
  slug: perk-sync-trips-webhook
  url: https://artifacts.apis.io/perk/skills/perk-sync-trips-webhook.md
slug: perk
tags:
- Company
- Corporate Travel
- Expense Management
- Spend Management
- Travel
- Invoices
- Fintech
- Software-as-a-Service
- Business Travel
- Travel Management
- Expenses
- Booking
website: https://www.perk.com/
---
