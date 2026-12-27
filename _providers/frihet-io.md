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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 1
  name: Frihet Agentic Access
  operation_count: 143
  slug: frihet-io-agentic-access
  summary_line: 143 operations · 81 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Immutable activity timeline for a client. System activities are auto-generated; manual activities can be created via API.
  name: Frihet Activities API
  slug: frihet-io-activities-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Bank accounts, transactions, categorization, and read-only reconciliation helpers.
  name: Frihet Banking API
  slug: frihet-io-banking-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Batch creation of resources (up to 50 items per request).
  name: Frihet Batch API
  slug: frihet-io-batch-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: 'Frihet Stay: Manage channel connections (iCal feeds) for calendar sync with OTAs.'
  name: Frihet Channels API
  slug: frihet-io-channels-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Manage your client database with contact details, tax IDs, and addresses.
  name: Frihet Clients API
  slug: frihet-io-clients-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Contact persons associated with a client. Manage multiple contacts per client for CRM.
  name: Frihet Contacts API
  slug: frihet-io-contacts-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Manage client deposits and prepayments. Apply deposits against invoices or process refunds.
  name: Frihet Deposits API
  slug: frihet-io-deposits-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: EN16931-compliant e-invoicing export and B2G submission endpoints. Supports 9 formats (Facturae, XRechnung-CII/UBL, Factur-X, FatturaPA, PEPPOL-BIS-3, FA-2-KSeF, UBL, CII). FACe (Spain B2G portal) sub
  name: Frihet E Invoicing API
  slug: frihet-io-e-invoicing-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Manage business expenses with categories, tax deductions, and receipt attachments.
  name: Frihet Expenses API
  slug: frihet-io-expenses-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: The Gestoria API from Frihet — 1 operation(s) for gestoria.
  name: Frihet Gestoria API
  slug: frihet-io-gestoria-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: 'Frihet Stay: Read compliance records for guest check-in (document verification, police reports).'
  name: Frihet Guests API
  slug: frihet-io-guests-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: AI-optimized endpoints providing business context, monthly P&L, and quarterly tax figures in a single call.
  name: Frihet Intelligence API
  slug: frihet-io-intelligence-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: The Inventory API from Frihet — 3 operation(s) for inventory.
  name: Frihet Inventory API
  slug: frihet-io-inventory-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Create, read, update, and delete invoices. Includes PDF generation, email sending, and payment tracking.
  name: Frihet Invoices API
  slug: frihet-io-invoices-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: The Kitchen API from Frihet — 5 operation(s) for kitchen.
  name: Frihet Kitchen API
  slug: frihet-io-kitchen-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Free-form notes attached to a client.
  name: Frihet Notes API
  slug: frihet-io-notes-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: The Pos API from Frihet — 8 operation(s) for pos.
  name: Frihet Pos API
  slug: frihet-io-pos-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Product and service catalog with pricing, tax rates, and SKUs.
  name: Frihet Products API
  slug: frihet-io-products-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: 'Frihet Stay: Manage rental properties with owner info, capacity, and licensing.'
  name: Frihet Properties API
  slug: frihet-io-properties-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Create and manage quotes with PDF generation and email delivery. Convert accepted quotes to invoices.
  name: Frihet Quotes API
  slug: frihet-io-quotes-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: 'Frihet Stay: Manage vacation rental reservations with guest info, dates, and compliance tracking.'
  name: Frihet Reservations API
  slug: frihet-io-reservations-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Read-only global search across Frihet business records.
  name: Frihet Search API
  slug: frihet-io-search-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: The Stay API from Frihet — 4 operation(s) for stay.
  name: Frihet Stay API
  slug: frihet-io-stay-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Financial dashboard data including revenue, expenses, and profit aggregations.
  name: Frihet Summary API
  slug: frihet-io-summary-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: The Team API from Frihet — 4 operation(s) for team.
  name: Frihet Team API
  slug: frihet-io-team-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: Manage your vendor database with contact details, tax IDs, and addresses.
  name: Frihet Vendors API
  slug: frihet-io-vendors-api
- baseURL: https://api.frihet.io
  baseurl_source: declared
  description: CRUD endpoints for managing webhook subscriptions that receive real-time event notifications.
  name: Frihet Webhooks API
  slug: frihet-io-webhooks-api
artifact_total: 88
common:
- group: other
  href: https://artifacts.apis.io/frihet-io/capabilities/frihet-io-capability-edges.yml
  title: Frihet Business Capability Map
  type: CapabilityMap
  url: capabilities/frihet-io-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://www.frihet.io/es/help
- group: docs
  title: ''
  type: Documentation
  url: https://docs.frihet.io/
- group: agent
  href: https://artifacts.apis.io/frihet-io/agentic-access/frihet-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/frihet-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/frihet-io/plans/frihet-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frihet-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frihet-io/rules/frihet-io-rules.yml
  title: ''
  type: Spectral
  url: rules/frihet-io-rules.yml
- group: design
  href: https://artifacts.apis.io/frihet-io/json-ld/frihet-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frihet-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/frihet-io/vocabulary/frihet-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frihet-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/frihet-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frihet-io/data-model/frihet-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frihet-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/frihet-io/cli/frihet-io-cli.yml
  title: ''
  type: CLI
  url: cli/frihet-io-cli.yml
- group: design
  href: https://artifacts.apis.io/frihet-io/conventions/frihet-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/frihet-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/frihet-io/conventions/frihet-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frihet-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/frihet-io/authentication/frihet-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frihet-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/frihet-io/errors/frihet-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/frihet-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/frihet-io/conformance/frihet-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frihet-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frihet-io/llms/frihet-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frihet-io-llms.txt
- group: other
  href: https://artifacts.apis.io/frihet-io/a2a/frihet-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/frihet-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/frihet-io/well-known/frihet-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frihet-io-security.txt
- group: auth
  href: https://artifacts.apis.io/frihet-io/well-known/frihet-io-frihet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frihet-io-frihet-security.txt
- group: auth
  href: https://artifacts.apis.io/frihet-io/well-known/frihet-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frihet-io-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/frihet-io/well-known/frihet-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frihet-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/frihet-io/hosts/frihet-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frihet-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/frihet-io/vendors/frihet-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frihet-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/frihet-io/packages/frihet-io-packages.yml
  title: ''
  type: Packages
  url: packages/frihet-io-packages.yml
- group: start
  href: https://app.frihet.io/register?ref=header
  title: ''
  type: SignUp
  url: https://app.frihet.io/register?ref=header&utm_source=frihet_io&utm_medium=nav&utm_campaign=header
- group: auth
  title: ''
  type: Security
  url: https://www.frihet.io/es/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@frihet/sdk
- group: company
  title: ''
  type: Newsroom
  url: https://www.frihet.io/es/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Frihet-io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.frihet.io/es/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.frihet.io/desarrolladores/api-rest.md
- group: auth
  href: https://artifacts.apis.io/frihet-io/security/frihet-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/frihet-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/frihet-io/security/frihet-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frihet-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frihet.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.frihet.io/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.frihet.io/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frihet.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frihet.io/en/privacy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/frihet-io/frihet-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/frihet-io/hermes-frihet
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.frihet.io/.well-known/skills/index.json
created: '2026-11-08'
description: Frihet provides an all‑in‑one business management platform for invoicing, expense tracking, tax handling, banking integration, CRM and more. It targets freelancers, self‑employed professionals and small‑to‑medium companies, offering a free forever tier and paid plans starting at €9 per month, all without requiring a credit card. The service is available in multiple languages and emphasizes simplicity and automation.
image: https://www.frihet.io/og-default.jpg
json_schemas:
- name: ActivityCreate
  property_count: 4
  slug: frihet-io-activity-create
- name: Activity
  property_count: 6
  slug: frihet-io-activity
- name: BankAccount
  property_count: 11
  slug: frihet-io-bank-account
- name: BankCategorize
  property_count: 2
  slug: frihet-io-bank-categorize
- name: BankMatch
  property_count: 3
  slug: frihet-io-bank-match
- name: BankTransactionCreate
  property_count: 8
  slug: frihet-io-bank-transaction-create
- name: BankTransaction
  property_count: 18
  slug: frihet-io-bank-transaction
- name: BatchResponse
  property_count: 3
  slug: frihet-io-batch-response
- name: BusinessContext
  property_count: 2
  slug: frihet-io-business-context
- name: ChannelCreate
  property_count: 5
  slug: frihet-io-channel-create
- name: Channel
  property_count: 10
  slug: frihet-io-channel
- name: ClientCreate
  property_count: 7
  slug: frihet-io-client-create
- name: Client
  property_count: 10
  slug: frihet-io-client
- name: ContactCreate
  property_count: 5
  slug: frihet-io-contact-create
- name: Contact
  property_count: 8
  slug: frihet-io-contact
- name: CreditNoteResult
  property_count: 1
  slug: frihet-io-credit-note-result
- name: DepositCreate
  property_count: 8
  slug: frihet-io-deposit-create
- name: Deposit
  property_count: 16
  slug: frihet-io-deposit
- name: EInvoiceValidationIssue
  property_count: 4
  slug: frihet-io-einvoice-validation-issue
- name: ExpenseCreate
  property_count: 15
  slug: frihet-io-expense-create
- name: GlobalSearchResult
  property_count: 7
  slug: frihet-io-global-search-result
- name: Guest
  property_count: 10
  slug: frihet-io-guest
- name: InventoryBalance
  property_count: 5
  slug: frihet-io-inventory-balance
- name: InventoryConservationFinding
  property_count: 1
  slug: frihet-io-inventory-conservation-finding
- name: InventoryOpeningRunOutcome
  property_count: 13
  slug: frihet-io-inventory-opening-run-outcome
- name: InvoiceCreate
  property_count: 20
  slug: frihet-io-invoice-create
- name: InvoiceUpdatePreconditions
  property_count: 2
  slug: frihet-io-invoice-update-preconditions
- name: NoteCreate
  property_count: 1
  slug: frihet-io-note-create
- name: Note
  property_count: 4
  slug: frihet-io-note
- name: PaginatedResponse
  property_count: 6
  slug: frihet-io-paginated-response
- name: ProductCreate
  property_count: 4
  slug: frihet-io-product-create
- name: Product
  property_count: 7
  slug: frihet-io-product
- name: Property
  property_count: 12
  slug: frihet-io-property
- name: QuarterlySummary
  property_count: 2
  slug: frihet-io-quarterly-summary
- name: QuoteCreate
  property_count: 5
  slug: frihet-io-quote-create
- name: Quote
  property_count: 12
  slug: frihet-io-quote
- name: ReconciliationSuggestion
  property_count: 9
  slug: frihet-io-reconciliation-suggestion
- name: ResendInboundPayload
  property_count: 6
  slug: frihet-io-resend-inbound-payload
- name: Reservation
  property_count: 15
  slug: frihet-io-reservation
- name: SendEmailRequest
  property_count: 4
  slug: frihet-io-send-email-request
- name: Summary
  property_count: 7
  slug: frihet-io-summary
- name: TeamInviteRequest
  property_count: 3
  slug: frihet-io-team-invite-request
- name: TeamMember
  property_count: 8
  slug: frihet-io-team-member
- name: TeamRoleUpdateRequest
  property_count: 1
  slug: frihet-io-team-role-update-request
- name: VendorCreate
  property_count: 5
  slug: frihet-io-vendor-create
- name: Vendor
  property_count: 8
  slug: frihet-io-vendor
- name: WebhookCreate
  property_count: 6
  slug: frihet-io-webhook-create
- name: Webhook
  property_count: 11
  slug: frihet-io-webhook
- name: WebhookUpdate
  property_count: 6
  slug: frihet-io-webhook-update
jsonld:
- class_count: 62
  name: Frihet Io Context
  property_count: 193
  slug: frihet-io-context
layout: provider
modified: '2026-11-08'
name: Frihet
nav: Providers
network: true
overview: 'Frihet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Activities API, Banking API, Batch API, and 24 more. Tagged areas include Business Management, Invoicing, Expense Tracking, CRM, and Software-as-a-Service.


  The Frihet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Frihet''s developer surface includes support, documentation, CLI, authentication, signup flow, API reference, pricing, and 35 more developer resources.'
plans:
- name: Frihet Plans Pricing
  plan_count: 4
  slug: frihet-io-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Frihet API Rules
  rule_count: 66
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 13
  slug: frihet-io-rules
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.0
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 78.7
    developer_ergonomics: 62.2
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/frihet-io/frihet-io-2026-12-08T210848.png
security:
- kind: authentication
  name: Frihet Authentication
  slug: frihet-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Frihet Domain Security
  slug: frihet-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Frihet Vulnerability Disclosure
  slug: frihet-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: frihet-io-create-and-get-client
  slug: frihet-io-create-and-get-client
  url: https://artifacts.apis.io/frihet-io/skills/frihet-io-create-and-get-client.md
- name: frihet-io-create-and-retrieve-webhook
  slug: frihet-io-create-and-retrieve-webhook
  url: https://artifacts.apis.io/frihet-io/skills/frihet-io-create-and-retrieve-webhook.md
- name: frihet-io-create-and-send-invoice
  slug: frihet-io-create-and-send-invoice
  url: https://artifacts.apis.io/frihet-io/skills/frihet-io-create-and-send-invoice.md
- name: frihet-io-create-categorize-match-transaction
  slug: frihet-io-create-categorize-match-transaction
  url: https://artifacts.apis.io/frihet-io/skills/frihet-io-create-categorize-match-transaction.md
- name: frihet-io-deposit-creation-and-application
  slug: frihet-io-deposit-creation-and-application
  url: https://artifacts.apis.io/frihet-io/skills/frihet-io-deposit-creation-and-application.md
slug: frihet-io
tags:
- Business Management
- Invoicing
- Expense Tracking
- CRM
- Software-as-a-Service
website: https://frihet.io/
---
