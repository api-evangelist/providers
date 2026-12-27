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
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Navan Agentic Access
  operation_count: 29
  slug: navan-agentic-access
  summary_line: 29 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.navan.com/v1/expense
  baseurl_source: declared
  description: Booking (trip) records for downstream reporting. MODELED.
  name: Navan Bookings API
  phrasing_intents:
  - id: listBookings
    intent: List travel bookings
    question: Which trips has a given employee booked?
  - id: getBooking
    intent: Get a travel booking
    question: What are the details of one booking?
  phrasing_ops: 2
  slug: navan-bookings-api
- baseURL: https://api.navan.com/v1/expense
  baseurl_source: declared
  description: Company custom fields used for cost-center / GL coding. CONFIRMED.
  name: Navan Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List expense custom fields
    question: Which custom fields are defined for our expense reports?
  - id: getCustomField
    intent: Get one expense custom field
    question: What type and options does a specific custom field have?
  - id: manageCustomFieldOptions
    intent: Create or update custom field options
    question: How do I add new values to an existing custom field?
  - id: getCustomFieldJob
    intent: Check a custom field options job
    question: Has my custom field options job finished?
  phrasing_ops: 4
  slug: navan-custom-fields-api
- baseURL: https://api.navan.com/v1/expense
  baseurl_source: declared
  description: Fees, credit/debit adjustments, daily rebates, and disputes. CONFIRMED.
  name: Navan Fees and Adjustments API
  phrasing_intents:
  - id: listFees
    intent: List direct-reimbursement, FX and platform fees
    question: What direct-reimbursement, FX and platform fees were charged?
  - id: listAdjustments
    intent: List credit and debit memo adjustments
    question: Which credit and debit memo adjustments were made?
  - id: listDailyRebates
    intent: List daily rebate transactions
    question: What daily rebate transactions were posted?
  - id: listDisputes
    intent: List dispute transactions
    question: Which dispute transactions were opened?
  phrasing_ops: 4
  slug: navan-fees-and-adjustments-api
- baseURL: https://api.navan.com/v1/expense
  baseurl_source: declared
  description: Receipt URLs and downloads for expense transactions. CONFIRMED.
  name: Navan Receipts API
  phrasing_intents:
  - id: getTransactionReceipt
    intent: Get receipt URLs for an expense transaction
    question: Where can I get the receipt images for an expense transaction?
  - id: downloadTransactionReceipt
    intent: Download a transaction receipt file
    question: How do I download the actual receipt file for an expense transaction?
  - id: listReceipts
    intent: Batch-get receipt URLs for transactions
    question: Can I fetch receipt URLs for many transactions in one call?
  phrasing_ops: 3
  slug: navan-receipts-api
- baseURL: https://api.navan.com/v1/expense
  baseurl_source: declared
  description: Expense transactions across Navan card, Connect, manual, and repayment types. CONFIRMED.
  name: Navan Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List all expense transactions
    question: How do I see every expense transaction in a date range?
  - id: updateTransactions
    intent: Batch update expense transactions
    question: How do I correct custom field coding on many expense transactions at once?
  - id: getTransaction
    intent: Get one expense transaction
    question: What details are on a single expense transaction?
  - id: listCardTransactions
    intent: List corporate card transactions
    question: What charges did employees make on their Navan corporate cards?
  - id: listConnectTransactions
    intent: List Connect card transactions
    question: What transactions came in from external cards tied to Connect?
  - id: listManualTransactions
    intent: List manual and payroll transactions
    question: Which expense submissions and payroll entries have been recorded?
  - id: listRepayments
    intent: List user repayments
    question: Which users have repaid company card balances?
  phrasing_ops: 7
  slug: navan-transactions-api
- baseURL: https://api.navan.com/v1/expense
  baseurl_source: declared
  description: User provisioning and lifecycle under travel/v1. CONFIRMED.
  name: Navan Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in my travel program?
  - id: createUser
    intent: Create a user
    question: How do I add a new employee to the travel program?
  - id: getUser
    intent: Get a user
    question: What department and cost center does a user have?
  - id: updateUser
    intent: Update a user
    question: Can I change a user's email address?
  - id: deactivateUser
    intent: Deactivate a user
    question: How do I deactivate a former employee's account?
  phrasing_ops: 5
  slug: navan-users-api
- baseURL: https://api.navan.com/v1/expense
  baseurl_source: declared
  description: Webhook subscription management for change notifications. MODELED.
  name: Navan Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List expense webhook subscriptions
    question: Which webhook subscriptions are configured for my expense app?
  - id: createWebhook
    intent: Subscribe an endpoint to expense events
    question: How do I get expense change notifications sent to my own endpoint?
  - id: getWebhook
    intent: Get an expense webhook subscription
    question: What events and endpoint does one expense webhook subscription cover?
  - id: deleteWebhook
    intent: Delete an expense webhook subscription
    question: How do I stop expense change notifications going to an endpoint?
  phrasing_ops: 4
  slug: navan-webhooks-api
artifact_total: 43
collections:
- collection_type: open
  name: Navan Bookings API
  slug: open-navan-bookings-api
- collection_type: open
  name: Navan Bookings Custom Fields API
  slug: open-navan-custom-fields-api
- collection_type: open
  name: Navan Bookings Fees and Adjustments API
  slug: open-navan-fees-and-adjustments-api
- collection_type: open
  name: Navan Bookings Receipts API
  slug: open-navan-receipts-api
- collection_type: open
  name: Navan Bookings Transactions API
  slug: open-navan-transactions-api
- collection_type: open
  name: Navan Bookings Users API
  slug: open-navan-users-api
- collection_type: open
  name: Navan Bookings Webhooks API
  slug: open-navan-webhooks-api
- collection_type: open
  name: Navan API
  slug: open-navan
common:
- group: design
  href: https://artifacts.apis.io/navan/rules/navan-rules.yml
  title: ''
  type: Spectral
  url: rules/navan-rules.yml
- group: design
  href: https://artifacts.apis.io/navan/json-ld/navan-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/navan-context.jsonld
- group: design
  href: https://artifacts.apis.io/navan/vocabulary/navan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/navan-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/navan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/navan/data-model/navan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/navan-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.navan.com/
- group: design
  href: https://artifacts.apis.io/navan/errors/navan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/navan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/navan/conformance/navan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navan-conformance.yml
- group: other
  href: https://artifacts.apis.io/navan/overlays/navan-bookings-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/navan-bookings-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/navan/llms/navan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navan-llms.txt
- group: agent
  href: https://artifacts.apis.io/navan/mcp/navan-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/navan-mcp.yml
- group: agent
  href: https://artifacts.apis.io/navan/well-known/navan-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navan-well-known.yml
- group: other
  href: https://artifacts.apis.io/navan/hosts/navan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navan-hosts.yml
- group: build
  href: https://artifacts.apis.io/navan/integrations/navan-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/navan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/navan/vendors/navan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navan-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://navan.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.navan.com/
- group: auth
  title: ''
  type: Security
  url: https://navan.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://navan.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://navan.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://navan.com/press/news
- group: start
  title: ''
  type: Login
  url: https://navan.com/signin
- group: other
  title: ''
  type: Leadership
  url: https://navan.com/de/management
- group: start
  title: ''
  type: GettingStarted
  url: https://navan.com/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://navan.com/press/releases
- group: auth
  href: https://artifacts.apis.io/navan/security/navan-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/navan-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/navan/capabilities/navan-capability-edges.yml
  title: Navan Business Capability Map
  type: CapabilityMap
  url: capabilities/navan-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/navan/agentic-access/navan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/navan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/navan/security/navan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/navan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/navan/security/navan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navan-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/navan/authentication/navan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/navan-authentication.yml
- group: auth
  href: https://artifacts.apis.io/navan/scopes/navan-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/navan-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/navan-public
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/navan
- group: company
  title: ''
  type: Website
  url: https://navan.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.navan.com/
- group: commercial
  href: https://artifacts.apis.io/navan/plans/navan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/navan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/navan/rate-limits/navan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/navan-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/navan/finops/navan-finops.yml
  title: ''
  type: FinOps
  url: finops/navan-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://navan.com/blog/rss.xml
coverage:
  checked: '2026-12-10'
  detail: API host https://api.navan.com/openapi.json returns 404 and other spec URLs are blocked, indicating the OpenAPI spec is not publicly accessible.
  evidence:
  - status: 404
    url: https://api.navan.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-03'
description: Navan (formerly TripActions, rebranded to Navan in February 2022) is a corporate travel, expense, and corporate card management platform. Its public developer surface centers on the Navan Expense API (OAuth 2.0 client-credentials) for retrieving and updating transactions, fees, adjustments, receipts, and custom fields, plus a Travel/User Management API for provisioning users and reading booking data, and webhooks for change notifications. Navan also publishes an MCP server for connecting AI assistants to Navan data. Booking (travel) is offered at no platform cost and funded by supplier commissions and per-trip fees, while Expense is a per-user subscription.
finops:
- has_sources: true
  method: generated
  name: Navan Finops
  primary_unit: ''
  service_category: Travel and Expense Management
  slug: navan-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/navan.png
json_schemas:
- name: Booking
  property_count: 9
  slug: navan-booking
- name: CustomFieldOptionsInput
  property_count: 1
  slug: navan-custom-field-options-input
- name: CustomField
  property_count: 5
  slug: navan-custom-field
- name: DeleteResponse
  property_count: 2
  slug: navan-delete-response
- name: Job
  property_count: 2
  slug: navan-job
- name: ReceiptList
  property_count: 1
  slug: navan-receipt-list
- name: TransactionBatchUpdate
  property_count: 1
  slug: navan-transaction-batch-update
- name: TransactionList
  property_count: 2
  slug: navan-transaction-list
- name: Transaction
  property_count: 9
  slug: navan-transaction
- name: UserInput
  property_count: 7
  slug: navan-user-input
- name: User
  property_count: 9
  slug: navan-user
- name: WebhookInput
  property_count: 3
  slug: navan-webhook-input
- name: Webhook
  property_count: 4
  slug: navan-webhook
jsonld:
- class_count: 13
  name: Navan Context
  property_count: 36
  slug: navan-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.navan.com over HTTP.
  name: Navan MCP Server
  slug: navan
modified: '2026-07-03'
name: Navan
nav: Providers
network: true
overview: 'Navan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bookings API, Custom Fields API, Fees and Adjustments API, and 4 more. Tagged areas include Corporate Travel, Expense Management, Corporate Cards, Spend Management, and T&E.


  The Navan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Navan''s developer surface includes pricing, getting-started guide, changelog, authentication, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: Navan Plans Pricing
  plan_count: 3
  slug: navan-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Navan Rate Limits
  slug: navan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Navan API Rules
  rule_count: 59
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 7
  slug: navan-rules
scopes:
- name: Navan Scopes
  scope_count: 6
  slug: navan-scopes
  summary_line: 6 scopes · clientCredentials
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.54
      facet: regulatory
      mean: 19.5
      score: 43.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.0
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 72.7
    developer_ergonomics: 44.8
    discoverability: 78.3
    operational_transparency: 50.0
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 43.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/navan/navan-2026-08-07T184736.png
security:
- kind: authentication
  name: Navan Authentication
  slug: navan-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Navan Domain Security
  slug: navan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Navan Vulnerability Disclosure
  slug: navan-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Navan Trust Center
  slug: navan-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR
skill_count: 3
skills:
- name: navan-create-and-manage-user
  slug: navan-create-and-manage-user
  url: https://artifacts.apis.io/navan/skills/navan-create-and-manage-user.md
- name: navan-custom-fields-management
  slug: navan-custom-fields-management
  url: https://artifacts.apis.io/navan/skills/navan-custom-fields-management.md
- name: navan-manage-webhooks
  slug: navan-manage-webhooks
  url: https://artifacts.apis.io/navan/skills/navan-manage-webhooks.md
slug: navan
tags:
- Corporate Travel
- Expense Management
- Corporate Cards
- Spend Management
- T&E
- Fintech
- Business Travel
website: https://navan.com
---
