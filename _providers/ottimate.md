---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 35.6
  scored_at: '2026-12-26'
api_count: 10
apis:
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The accounts API from Ottimate — 3 operation(s) for accounts.
  name: Ottimate Accounts API
  phrasing_intents:
  - id: get-accounts-id-companies
    intent: List companies linked to an account
    question: Which companies are associated with a given account?
  - id: get-accounts-id-locations
    intent: List locations linked to an account
    question: What locations belong to a particular account?
  - id: get-accounts-root
    intent: List accounts the user can access
    question: Which Ottimate accounts does my user have access to?
  phrasing_ops: 3
  slug: ottimate-accounts-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The batch API from Ottimate — 3 operation(s) for batch.
  name: Ottimate Batch API
  phrasing_intents:
  - id: get-batch-id-progress
    intent: Poll a batch job's progress
    question: Has my bulk operation finished yet?
  - id: get-batch-id-results
    intent: Retrieve a batch job's results
    question: What happened to each task in my bulk operation?
  - id: get-batch-root
    intent: List my batch jobs
    question: Which of my bulk operations are still in progress?
  phrasing_ops: 3
  slug: ottimate-batch-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The catalog API from Ottimate — 12 operation(s) for catalog.
  name: Ottimate Catalog API
  phrasing_intents:
  - id: get-catalog-entries
    intent: List catalog entries
    question: Which products are in my company's catalog?
  - id: post-catalog-entries
    intent: Create or update a catalog entry
    question: How do I add a new product to the catalog?
  - id: get-catalog-entries-id
    intent: Get a catalog entry
    question: What are the details of one catalog entry?
  - id: patch-catalog-entries-id
    intent: Update a catalog entry
    question: How do I change the price on an existing catalog entry?
  - id: get-catalog-allowances
    intent: List catalog allowances
    question: Which allowances are set up for my catalog items?
  - id: post-catalog-allowances
    intent: Create a catalog allowance
    question: How do I add an allowance to a catalog item?
  - id: patch-catalog-allowances-id
    intent: Update a catalog allowance
    question: How do I extend the end date of an existing allowance?
  - id: get-catalog-variances
    intent: List catalog price variances
    question: Which catalog items have price variances from my invoices?
  phrasing_ops: 16
  slug: ottimate-catalog-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The dimensions API from Ottimate — 3 operation(s) for dimensions.
  name: Ottimate Dimensions API
  phrasing_intents:
  - id: get-dimensions-root
    intent: List dimensions for an ERP type
    question: Which dimensions exist for a given ERP type?
  - id: post-dimensions-root
    intent: Create a single dimension
    question: How do I create a new dimension for an ERP type?
  - id: get-dimensions-id
    intent: Get a dimension by ID
    question: What are the details of one dimension?
  - id: post-dimensions-bulk
    intent: Create or update many dimensions at once
    question: Can I sync several dimensions in one request?
  phrasing_ops: 4
  slug: ottimate-dimensions-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The invoices API from Ottimate — 11 operation(s) for invoices.
  name: Ottimate Invoices API
  phrasing_intents:
  - id: get-invoices-root
    intent: List invoices with filters
    question: How do I list invoices approved within a date range?
  - id: get-invoices-id
    intent: Get an invoice's full details
    question: What are the full details of one invoice, including payment status and errors?
  - id: patch-invoices-id
    intent: Update an invoice and its line items
    question: How do I correct an invoice's amount and line items in one update?
  - id: post-invoices-upload
    intent: Create an invoice from an uploaded file
    question: How do I create an invoice record from a PDF file I upload?
  - id: post-invoices-mark-exported
    intent: Mark invoices as exported
    question: How do I mark several invoices as exported to the ERP?
  - id: post-invoices-mark-unexported
    intent: Unexport invoices
    question: How do I unexport invoices that were sent by mistake?
  - id: get-invoices-uploads
    intent: List unprocessed invoice uploads
    question: Which invoice files have been uploaded but not yet processed?
  - id: get-invoices-id-approvers
    intent: List approvers on an invoice
    question: Who is assigned to approve a particular invoice?
  phrasing_ops: 12
  slug: ottimate-invoices-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The oauth API from Ottimate — 1 operation(s) for oauth.
  name: Ottimate OAuth API
  phrasing_intents:
  - id: post-oauth-token
    intent: Get an access token for the API
    question: How do I get an access token for the Ottimate API?
  phrasing_ops: 1
  slug: ottimate-oauth-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The receipts API from Ottimate — 3 operation(s) for receipts.
  name: Ottimate Receipts API
  phrasing_intents:
  - id: get-receipts-root
    intent: List receipts
    question: Which receipts have been received in a date range?
  - id: post-receipts-root
    intent: Create a receipt
    question: How do I record a new receipt from an invoice?
  - id: get-receipts-id
    intent: Get a receipt
    question: What are the line items on a specific receipt?
  - id: patch-receipts-id
    intent: Update a receipt
    question: Can I change the amount or date on a receipt?
  - id: post-receipts-bulk
    intent: Create or update many receipts at once
    question: Can I import a batch of receipts in one request?
  phrasing_ops: 5
  slug: ottimate-receipts-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The vendors API from Ottimate — 3 operation(s) for vendors.
  name: Ottimate Vendors API
  phrasing_intents:
  - id: get-vendors-root
    intent: List accounting vendors
    question: Which accounting vendors are set up for my company?
  - id: post-vendors-root
    intent: Create an accounting vendor
    question: How do I add a new vendor to my accounting system?
  - id: get-vendors-id
    intent: Get an accounting vendor
    question: What details are stored for one vendor?
  - id: post-vendors-bulk
    intent: Create or update many vendors at once
    question: Can I bulk import or update vendors in one request?
  phrasing_ops: 4
  slug: ottimate-vendors-api
- baseURL: https://api.ottimate.com/v1
  baseurl_source: declared
  description: The Purchase Orders API from Ottimate — 3 operation(s) for purchase orders.
  name: Ottimate Purchase Orders API
  phrasing_intents:
  - id: get-purchase-orders-root
    intent: List purchase orders
    question: Which purchase orders have been raised in a company?
  - id: post-purchase-orders-root
    intent: Create a purchase order
    question: How do I create a purchase order from an ERP vendor?
  - id: get-purchase-orders-id
    intent: Get a purchase order
    question: What line items are on a specific purchase order?
  - id: patch-purchase-orders-id
    intent: Update a purchase order
    question: Can I change the date or total amount of an existing purchase order?
  - id: post-purchase-orders-bulk
    intent: Create or update purchase orders in bulk
    question: Can I create many purchase orders in one request?
  phrasing_ops: 5
  slug: ottimate-purchase-orders-api
artifact_total: 28
collections:
- collection_type: open
  name: API Reference accounts API
  slug: open-plateiq-accounts-api
- collection_type: open
  name: API Reference accounts batch API
  slug: open-plateiq-batch-api
- collection_type: open
  name: API Reference accounts catalog API
  slug: open-plateiq-catalog-api
- collection_type: open
  name: API Reference accounts dimensions API
  slug: open-plateiq-dimensions-api
- collection_type: open
  name: API Reference accounts invoices API
  slug: open-plateiq-invoices-api
- collection_type: open
  name: API Reference accounts oauth API
  slug: open-plateiq-oauth-api
- collection_type: open
  name: API Reference accounts purchaseOrders API
  slug: open-plateiq-purchaseorders-api
- collection_type: open
  name: API Reference accounts receipts API
  slug: open-plateiq-receipts-api
- collection_type: open
  name: API Reference accounts vendors API
  slug: open-plateiq-vendors-api
common:
- group: auth
  href: https://artifacts.apis.io/ottimate/security/ottimate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ottimate-domain-security.yml
- group: other
  href: https://artifacts.apis.io/ottimate/capabilities/ottimate-capability-edges.yml
  title: Ottimate Business Capability Map
  type: CapabilityMap
  url: capabilities/ottimate-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ottimate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ottimate.com/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ottimate.com/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ottimate.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ottimate.com/integration-journey
- group: company
  title: ''
  type: Blog
  url: https://ottimate.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://ottimate.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ottimate.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ottimate.com/terms-of-service/
- group: operate
  href: https://artifacts.apis.io/ottimate/lifecycle/plateiq-lifecycle.yml
  title: ''
  type: StatusPage
  url: lifecycle/plateiq-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ottimate/lifecycle/plateiq-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/plateiq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ottimate/lifecycle/plateiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plateiq-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ottimate/changelog/plateiq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plateiq-changelog.yml
- group: docs
  href: https://artifacts.apis.io/ottimate/openapi/_original/plateiq-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/plateiq-openapi.yaml
- group: auth
  href: https://artifacts.apis.io/ottimate/authentication/plateiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plateiq-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ottimate/scopes/plateiq-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plateiq-scopes.yml
- group: design
  href: https://artifacts.apis.io/ottimate/conventions/plateiq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plateiq-conventions.yml
- group: design
  href: https://artifacts.apis.io/ottimate/conventions/plateiq-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plateiq-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ottimate/rate-limits/plateiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plateiq-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ottimate/errors/plateiq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plateiq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ottimate/data-model/plateiq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plateiq-data-model.yml
- group: start
  href: https://artifacts.apis.io/ottimate/sandbox/plateiq-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/plateiq-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/ottimate/mcp/plateiq-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plateiq-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ottimate/llms/plateiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plateiq-llms.txt
- group: other
  href: https://artifacts.apis.io/ottimate/overlays/plateiq-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plateiq-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ottimate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ottimate/conformance/plateiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plateiq-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ottimate/conformance/plateiq-conformance.yml
  title: ''
  type: Compliance
  url: conformance/plateiq-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ottimate/security/plateiq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plateiq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ottimate/security/plateiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plateiq-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PlateIQ
- group: commercial
  href: https://artifacts.apis.io/ottimate/terms/ottimate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ottimate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ottimate/privacy/ottimate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ottimate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ottimate/eligibility/ottimate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ottimate-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ottimate/data-license/ottimate-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ottimate-data-license.yml
created: '2026-07-17'
description: Ottimate (formerly Plate IQ) is an AI-powered accounts payable automation platform for restaurants, hospitality, and multi-location businesses. It captures and GL-codes invoices with high accuracy via its InstantCapture engine, automates approval workflows and PO/receipt matching in Core AP, and sends vendor payments via ACH, check, or virtual card through VendorPay. Ottimate exposes a partner-provisioned REST API (OpenAPI 3.1) over JSON with OAuth2 client-credentials plus API-key auth, idempotent writes, bulk and asynchronous operations, and ERP integrations for QuickBooks, NetSuite, Sage Intacct, Acumatica, and Microsoft Dynamics.
image: https://ottimate.com/wp-content/uploads/2025/09/ottimate-cover-image.png
layout: provider
mcp_servers:
- description: Official hosted MCP server advertised by Ottimate for AI client integration (Claude Code, Cursor, etc.). Backed by Fern's docs MCP; it exposes the Ottimate developer documentation as a searchable tool
  name: Ottimate Docs MCP Server
  slug: ottimate-docs-mcp-server
modified: '2026-07-20'
name: Ottimate
nav: Providers
network: true
overview: 'Ottimate publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Batch API, Catalog API, and 6 more. Tagged areas include Company, Enterprise Saas, Accounts Payable, Invoice Automation, and Payments.


  The Ottimate catalog on APIs.io includes 1 Spectral governance ruleset.


  Ottimate''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, authentication, and 30 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 3
  name: Plateiq Rate Limits
  slug: plateiq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Ottimate API Rules
  rule_count: 57
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 7
  slug: ottimate-rules
scopes:
- name: Plateiq Scopes
  scope_count: 1
  slug: plateiq-scopes
  summary_line: 1 scope · client_credentials
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 19.5
      score: 30.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 56.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.39
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 58.1
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 69.0
  previous_composite: 62.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/ottimate/plateiq-2026-08-17T081300.png
security:
- kind: authentication
  name: Plateiq Authentication
  slug: plateiq-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Ottimate Domain Security
  slug: ottimate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: domain-security
  name: Plateiq Domain Security
  slug: plateiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Plateiq Trust Center
  slug: plateiq-trust-center
  summary_line: SOC 2 Type II, ISO 27001
skill_count: 2
skills:
- name: plateiq-invoice-capture-and-export
  slug: plateiq-invoice-capture-and-export
  url: https://artifacts.apis.io/ottimate/skills/plateiq-invoice-capture-and-export.md
- name: plateiq-sync-erp-master-data
  slug: plateiq-sync-erp-master-data
  url: https://artifacts.apis.io/ottimate/skills/plateiq-sync-erp-master-data.md
slug: ottimate
tags:
- Company
- Enterprise Saas
- Accounts Payable
- Invoice Automation
- Payments
- Fintech
- Restaurant
- Procurement
- Spend Management
- ERP Integration
website: https://ottimate.com/
---
