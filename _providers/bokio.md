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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Authorization operations for OAuth 2.0 Grants
  name: Bokio Authorization API
  phrasing_intents:
  - id: request-token
    intent: Get an access token
    question: How do I exchange an authorization code for an access token?
  - id: authorize
    intent: Start the OAuth authorization flow
    question: How do I begin the OAuth flow to get an access token for a company?
  phrasing_ops: 2
  slug: bokio-authorization-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for creating and reading bank payments
  name: Bokio Bank Payments API
  phrasing_intents:
  - id: post-bank-payment
    intent: Create a bank payment
    question: How do I create a bank payment through the integration?
  - id: get-bank-payments-limited
    intent: List bank payments created by the integration
    question: Which bank payments has my integration created for a company?
  - id: get-bank-payments-bank-payment-id
    intent: Get a bank payment created by the integration
    question: What is the status of a bank payment my integration created?
  - id: post-bank-payments-bulk
    intent: Create many bank payments at once
    question: Can I create up to 100 bank payments in one request?
  phrasing_ops: 4
  slug: bokio-bank-payments-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing chart of accounts
  name: Bokio Chart Of Accounts API
  phrasing_intents:
  - id: get-chart-of-accounts
    intent: Get a company's chart of accounts
    question: What accounts make up my company's chart of accounts?
  - id: get-account-with-number
    intent: Get one account from the chart of accounts
    question: Can I look up a single account by its number?
  phrasing_ops: 2
  slug: bokio-chart-of-accounts-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing company information
  name: Bokio Company Information API
  phrasing_intents:
  - id: get-company-information-with-id
    intent: Get a company's information
    question: What is the name and address of a company?
  phrasing_ops: 1
  slug: bokio-company-information-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Connections operations
  name: Bokio Connections API
  phrasing_intents:
  - id: get-connections
    intent: List connections
    question: Which connections have I set up with Bokio?
  - id: get-connection-by-id
    intent: Get a connection
    question: How do I look up one connection by ID?
  - id: delete-connection-by-id
    intent: Disconnect and remove a connection
    question: How do I disconnect from a tenant and remove its connection?
  phrasing_ops: 3
  slug: bokio-connections-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing credit notes
  name: Bokio Credit Notes API
  phrasing_intents:
  - id: list-credit-notes-v1
    intent: List a company's credit notes
    question: Which credit notes have been issued to my customers?
  - id: get-credit-note-v1
    intent: Get a credit note
    question: What are the details of one credit note?
  - id: update-credit-note-v1
    intent: Edit a draft credit note
    question: Can I change the line items on a credit note before it's published?
  - id: delete-credit-note-with-id
    intent: Delete a draft credit note
    question: Can I delete a credit note I created by mistake?
  - id: publish-credit-note-v1
    intent: Publish a draft credit note
    question: How do I make a draft credit note official?
  - id: record-credit-note-with-id
    intent: Record a credit note
    question: Can I record a credit note so it shows up in the books?
  - id: download-credit-note
    intent: Download a published credit note
    question: Can I download a credit note as a PDF?
  phrasing_ops: 7
  slug: bokio-credit-notes-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing customer data
  name: Bokio Customers API
  phrasing_intents:
  - id: post-customer
    intent: Create a customer
    question: How do I add a new customer to my company?
  - id: get-customer
    intent: List customers of a company
    question: Which customers are set up for my company?
  - id: get-customers-customerId
    intent: Get a customer
    question: What are the details of one customer?
  - id: put-customer
    intent: Update a customer
    question: How do I change a customer's payment terms?
  - id: delete-customer
    intent: Delete a customer
    question: Can I delete a customer from my company?
  phrasing_ops: 5
  slug: bokio-customers-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing fiscal years
  name: Bokio Fiscal Years API
  phrasing_intents:
  - id: get-fiscal-years
    intent: List a company's fiscal years
    question: What fiscal years exist for my company?
  - id: get-fiscal-year-with-id
    intent: Get one fiscal year
    question: How do I look up a single fiscal year by id?
  phrasing_ops: 2
  slug: bokio-fiscal-years-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing invoices
  name: Bokio Invoices API
  phrasing_intents:
  - id: post-invoice
    intent: Create a draft invoice
    question: How do I create a draft invoice for a customer?
  - id: get-invoice
    intent: List a company's invoices
    question: What invoices does a company have?
  - id: get-invoices-invoiceId
    intent: Get one invoice
    question: What are the details of a specific invoice?
  - id: put-invoice
    intent: Update a draft invoice
    question: How do I edit a draft invoice after creating it?
  - id: delete-invoice-with-id
    intent: Delete a draft invoice
    question: Can I delete an invoice that hasn't been sent yet?
  - id: post-invoice-attachment
    intent: Attach a file to a draft invoice
    question: How do I add a file to a draft invoice?
  - id: get-invoice-attachments
    intent: List attachments on an invoice
    question: Which files are attached to an invoice?
  - id: get-invoice-attachment
    intent: Get one invoice attachment
    question: What are the details of a single file attached to an invoice?
  phrasing_ops: 25
  slug: bokio-invoices-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing inventory items
  name: Bokio Items API
  phrasing_intents:
  - id: post-item
    intent: Create an item
    question: How do I add a new item to a company?
  - id: get-items
    intent: List a company's items
    question: What items are set up for my company?
  - id: get-items-itemId
    intent: Get one item
    question: What are the details of a specific item?
  - id: put-item
    intent: Update an item
    question: How do I edit an existing item?
  - id: delete-item
    intent: Delete an item
    question: How do I remove an item from a company?
  phrasing_ops: 5
  slug: bokio-items-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing accounting journal entries
  name: Bokio Journal Entries API
  phrasing_intents:
  - id: post-journalentry
    intent: Create a journal entry
    question: How do I post a new journal entry for a company?
  - id: get-journalentry
    intent: List a company's journal entries
    question: How do I pull all journal entries for a company?
  - id: get-journalentries-journalId
    intent: Get a journal entry
    question: What are the details of one journal entry?
  - id: reverse-journalentry
    intent: Reverse a journal entry
    question: How do I reverse a journal entry I posted?
  - id: put-journalentry-tags
    intent: Replace a journal entry's tags
    question: How do I replace all verification-level tags on a journal entry?
  - id: post-journal-entry-comment
    intent: Add a comment to a journal entry
    question: How do I add a comment to a journal entry?
  - id: get-journal-entry-comments
    intent: List comments on a journal entry
    question: What comments have been left on a journal entry?
  - id: get-journal-entry-comment
    intent: Get a comment on a journal entry
    question: Can I read a comment attached to a journal entry?
  phrasing_ops: 10
  slug: bokio-journal-entries-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing SIE files
  name: Bokio Sie Files API
  phrasing_intents:
  - id: download-sie-file
    intent: Download a company's SIE file
    question: How do I download the SIE file for a fiscal year?
  phrasing_ops: 1
  slug: bokio-sie-files-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing supplier invoices
  name: Bokio Supplier Invoices API
  phrasing_intents:
  - id: post-supplier-invoice
    intent: Create a supplier invoice
    question: How do I record a supplier invoice in Bokio?
  - id: get-supplier-invoices
    intent: List supplier invoices
    question: Which supplier invoices have I received for a vendor?
  - id: get-supplier-invoice-by-id
    intent: Get a supplier invoice
    question: What are the details of one supplier invoice?
  - id: put-supplier-invoice
    intent: Update a supplier invoice
    question: Can I change the amount or due date on a supplier invoice?
  - id: delete-supplier-invoice
    intent: Delete a supplier invoice
    question: How do I remove a supplier invoice I added by mistake?
  - id: post-supplier-invoice-upload
    intent: Attach a file to a supplier invoice
    question: How do I attach a scanned copy to a supplier invoice?
  phrasing_ops: 6
  slug: bokio-supplier-invoices-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing suppliers
  name: Bokio Suppliers API
  phrasing_intents:
  - id: post-supplier
    intent: Create a supplier
    question: How do I add a new supplier to a company?
  - id: get-suppliers
    intent: List a company's suppliers
    question: Which suppliers are set up for my company?
  - id: get-supplier-by-id
    intent: Get a supplier
    question: What are the details of one supplier?
  - id: put-supplier
    intent: Update a supplier
    question: How do I change a supplier's details?
  - id: delete-supplier
    intent: Delete a supplier
    question: How do I remove a supplier from a company?
  phrasing_ops: 5
  slug: bokio-suppliers-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing tag groups and tags
  name: Bokio Tag Groups API
  phrasing_intents:
  - id: post-tag-group
    intent: Create a tag group
    question: How do I create a new category for tagging journal entries?
  - id: get-tag-groups
    intent: List a company's tag groups
    question: Which tag groups exist for my company's journal entries?
  - id: get-tag-group-by-id
    intent: Get a tag group
    question: What tags belong to a specific tag group?
  - id: put-tag-group
    intent: Rename a tag group
    question: Can I rename an existing tag group?
  - id: delete-tag-group
    intent: Delete a tag group and its tags
    question: Can I delete a tag group that still has tags?
  - id: post-tag-group-tag
    intent: Add a tag to a tag group
    question: How do I add a new tag value to an existing tag group?
  - id: put-tag-group-tag
    intent: Rename a tag in a tag group
    question: Can I rename a tag value inside a tag group?
  - id: delete-tag-group-tag
    intent: Delete a tag from a tag group
    question: Can I delete a tag that is still used on journal entries?
  phrasing_ops: 8
  slug: bokio-tag-groups-api
- baseURL: https://api.bokio.se/v1
  baseurl_source: declared
  description: Operations for managing file uploads
  name: Bokio Uploads API
  phrasing_intents:
  - id: add-upload
    intent: Upload a receipt or document
    question: How do I upload a receipt to a company?
  - id: get-uploads
    intent: List a company's uploaded files
    question: Which receipts and documents has my company uploaded?
  - id: get-upload
    intent: Get a company upload
    question: What are the details of one uploaded file?
  - id: download-upload
    intent: Download a company upload
    question: How do I download the actual file behind an upload?
  phrasing_ops: 4
  slug: bokio-uploads-api
artifact_total: 59
collections:
- collection_type: postman
  name: Company authorization API
  slug: postman-bokio-authorization-api
- collection_type: postman
  name: Company authorization bank-payments API
  slug: postman-bokio-bank-payments-api
- collection_type: postman
  name: Company authorization chart-of-accounts API
  slug: postman-bokio-chart-of-accounts-api
- collection_type: postman
  name: Company authorization company-information API
  slug: postman-bokio-company-information-api
- collection_type: postman
  name: Company authorization connections API
  slug: postman-bokio-connections-api
- collection_type: postman
  name: Company authorization credit-notes API
  slug: postman-bokio-credit-notes-api
- collection_type: postman
  name: Company authorization customers API
  slug: postman-bokio-customers-api
- collection_type: postman
  name: Company authorization fiscal-years API
  slug: postman-bokio-fiscal-years-api
- collection_type: postman
  name: Company authorization invoices API
  slug: postman-bokio-invoices-api
- collection_type: postman
  name: Company authorization items API
  slug: postman-bokio-items-api
- collection_type: postman
  name: Company authorization journal-entries API
  slug: postman-bokio-journal-entries-api
- collection_type: postman
  name: Company authorization sie-files API
  slug: postman-bokio-sie-files-api
- collection_type: postman
  name: Company authorization supplier-invoices API
  slug: postman-bokio-supplier-invoices-api
- collection_type: postman
  name: Company authorization suppliers API
  slug: postman-bokio-suppliers-api
- collection_type: postman
  name: Company authorization tag-groups API
  slug: postman-bokio-tag-groups-api
- collection_type: postman
  name: Company authorization uploads API
  slug: postman-bokio-uploads-api
- collection_type: open
  name: Company authorization API
  slug: open-bokio-authorization-api
- collection_type: open
  name: Company authorization bank-payments API
  slug: open-bokio-bank-payments-api
- collection_type: open
  name: Company authorization chart-of-accounts API
  slug: open-bokio-chart-of-accounts-api
- collection_type: open
  name: Company authorization company-information API
  slug: open-bokio-company-information-api
- collection_type: open
  name: Company authorization connections API
  slug: open-bokio-connections-api
- collection_type: open
  name: Company authorization credit-notes API
  slug: open-bokio-credit-notes-api
- collection_type: open
  name: Company authorization customers API
  slug: open-bokio-customers-api
- collection_type: open
  name: Company authorization fiscal-years API
  slug: open-bokio-fiscal-years-api
- collection_type: open
  name: Company authorization invoices API
  slug: open-bokio-invoices-api
- collection_type: open
  name: Company authorization items API
  slug: open-bokio-items-api
- collection_type: open
  name: Company authorization journal-entries API
  slug: open-bokio-journal-entries-api
- collection_type: open
  name: Company authorization sie-files API
  slug: open-bokio-sie-files-api
- collection_type: open
  name: Company authorization supplier-invoices API
  slug: open-bokio-supplier-invoices-api
- collection_type: open
  name: Company authorization suppliers API
  slug: open-bokio-suppliers-api
- collection_type: open
  name: Company authorization tag-groups API
  slug: open-bokio-tag-groups-api
- collection_type: open
  name: Company authorization uploads API
  slug: open-bokio-uploads-api
common:
- group: commercial
  href: https://artifacts.apis.io/bokio/plans/bokio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bokio-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bokio/capabilities/bokio-capability-edges.yml
  title: Bokio Business Capability Map
  type: CapabilityMap
  url: capabilities/bokio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bokio/overlays/bokio-company-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bokio-company-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bokio/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.bokio.se/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bokio.se/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bokio.se/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bokio.se/docs/welcome
- group: operate
  title: ''
  type: Support
  url: mailto:support@bokio.se
- group: company
  title: ''
  type: Blog
  url: https://www.bokio.se/blogg/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bokio
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bokio.se/priser/
- group: start
  title: ''
  type: SignUp
  url: https://app.bokio.se/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.bokio.se/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.bokio.se/page/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bokio.se/villkor-och-gdpr/integritetspolicy/
- group: operate
  href: https://artifacts.apis.io/bokio/changelog/bokio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bokio-changelog.yml
- group: design
  href: https://artifacts.apis.io/bokio/lifecycle/bokio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bokio-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.bokio.se/reference/versioning
- group: auth
  href: https://artifacts.apis.io/bokio/authentication/bokio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bokio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bokio/scopes/bokio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bokio-scopes.yml
- group: design
  href: https://artifacts.apis.io/bokio/conventions/bokio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bokio-conventions.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.bokio.se/reference/rate-limits
- group: design
  href: https://artifacts.apis.io/bokio/errors/bokio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bokio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bokio/conformance/bokio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bokio-conformance.yml
- group: design
  href: https://artifacts.apis.io/bokio/data-model/bokio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bokio-data-model.yml
- group: start
  href: https://artifacts.apis.io/bokio/sandbox/bokio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bokio-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/bokio/mcp/bokio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bokio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bokio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bokio/llms/bokio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bokio-llms.txt
- group: agent
  href: https://artifacts.apis.io/bokio/well-known/bokio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bokio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bokio/well-known/bokio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bokio-security.txt
- group: auth
  href: https://artifacts.apis.io/bokio/security/bokio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bokio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.visma.com/trust-centre/security/products-and-services/bug-bounty-and-responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/bokio/security/bokio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bokio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bokio/security/bokio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bokio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bokio.se/
- group: commercial
  href: https://artifacts.apis.io/bokio/terms/bokio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bokio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bokio/privacy/bokio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bokio-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/bokio/deprecation/bokio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/bokio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/bokio/eligibility/bokio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bokio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bokio/data-license/bokio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bokio-data-license.yml
created: '2026-07-17'
description: Bokio is a Swedish cloud accounting and bookkeeping platform (a Visma company) for small businesses, sole traders and their accountants, combining automated bookkeeping, invoicing, a business bank account and financial reporting. Its public REST API is split into a Company API (journal entries, invoices, credit notes, customers, items, suppliers and supplier invoices, uploads, bank payments, chart of accounts, fiscal years and SIE export) and a General API that handles OAuth 2.0 token issuance and connection management for public multi-tenant integrations. Authentication is OAuth 2.0 (authorization code and client credentials) with 24 fine-grained resource:action scopes; the API uses URI-path versioning (v1), page-number pagination, per-token rate limits and a documented deprecation, brownout and sunset lifecycle.
finops:
- has_sources: true
  method: derived
  name: Bokio Finops
  primary_unit: företag
  service_category: ''
  slug: bokio-finops
  template: false
image: https://www.bokio.se/media/38801/open-graph.png?width=1200
layout: provider
modified: '2026-07-18'
name: Bokio
nav: Providers
network: true
overview: 'Bokio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authorization API, Bank Payments API, Chart Of Accounts API, and 13 more. Tagged areas include Company, Fintech, Accounting, Bookkeeping, and Invoicing.


  The Bokio catalog on APIs.io includes 1 Spectral governance ruleset.


  Bokio''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Bokio Plans Pricing
  plan_count: 4
  slug: bokio-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Bokio API Rules
  rule_count: 71
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 16
  slug: bokio-rules
scopes:
- name: Bokio Scopes
  scope_count: 24
  slug: bokio-scopes
  summary_line: 24 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 19.5
      score: 41.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.53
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
    contract_quality: 57.2
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 59.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bokio/bokio-2026-07-25T203526.png
security:
- kind: authentication
  name: Bokio Authentication
  slug: bokio-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Bokio Domain Security
  slug: bokio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bokio Vulnerability Disclosure
  slug: bokio-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Bokio Trust Center
  slug: bokio-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Connect a Bokio company via OAuth (public integration)
  slug: bokio-connect-public-integration
  url: https://artifacts.apis.io/bokio/skills/bokio-connect-public-integration.md
- name: Create and publish a Bokio invoice
  slug: bokio-create-and-send-invoice
  url: https://artifacts.apis.io/bokio/skills/bokio-create-and-send-invoice.md
- name: Record and reconcile a Bokio journal entry
  slug: bokio-record-journal-entry
  url: https://artifacts.apis.io/bokio/skills/bokio-record-journal-entry.md
slug: bokio
tags:
- Company
- Fintech
- Accounting
- Bookkeeping
- Invoicing
- Payments
- Sweden
- Small Business
- OAuth
- Authentication
website: https://bokio.se/
---
