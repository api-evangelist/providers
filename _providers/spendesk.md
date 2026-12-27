---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Spendesk Agentic Access
  operation_count: 106
  slug: spendesk-agentic-access
  summary_line: 106 operations · 50 acting
api_count: 1
apis:
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental: generate purchase and bank journals from the company''s templates, download them, and check which entities are exported. Part of: [Exporting accounting data](/reference/exporting-accounti'
  name: Spendesk Accounting exports API
  phrasing_intents:
  - id: v1-get-integrations-export-status
    intent: Check which payables were exported
    question: Which payables were exported to accounting last month?
  - id: v1-create-journal
    intent: Export payables to accounting
    question: How do I export my payables to an accounting system?
  - id: v1-get-journal-templates
    intent: List accounting export templates
    question: What journal templates are available for accounting exports?
  - id: v1-get-journal
    intent: Download an accounting export CSV
    question: How do I download the CSV of an accounting export?
  phrasing_ops: 4
  slug: spendesk-accounting-exports-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: Cost centers and analytical fields used to categorise spend. The `v1` endpoints read analytical fields and manage cost centers; the experimental `v2` endpoints also create, update and delete analytica
  name: Spendesk Analytical fields and cost centers API
  phrasing_intents:
  - id: v1-get-analytical-fields
    intent: List analytical fields
    question: What analytical fields exist in my company?
  - id: v1-get-analytical-field-values
    intent: List values of an analytical field
    question: What values are set on a given analytical field?
  - id: v1-get-cost-centers
    intent: List cost centers
    question: Which cost centers exist in my company?
  - id: v1-create-cost-centers
    intent: Create a cost center
    question: How do I create a new cost center?
  - id: v1-update-cost-centers
    intent: Update a cost center
    question: How do I rename an existing cost center?
  - id: v1-delete-cost-centers
    intent: Delete a cost center
    question: How do I delete a cost center?
  - id: v2-list-analytical-fields
    intent: List analytical fields (v2)
    question: Which analytical fields does the v2 API return, excluding expense categories?
  - id: v2-create-analytical-field
    intent: Create an analytical field (v2)
    question: How do I create a new analytical field?
  phrasing_ops: 16
  slug: spendesk-analytical-fields-and-cost-centers-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  conformant_ops: 2
  description: 'How to get an access token: Public API credentials (API keys) exchanged with HTTP Basic authentication, or OAuth 2.0 for partner apps — authorization code with PKCE, the token endpoint (code exchange '
  name: Spendesk Authentication API
  phrasing_intents:
  - id: mcp-authorization-server-metadata
    intent: Get OAuth server metadata
    question: Where are the authorization and token endpoints for the Spendesk OAuth server?
  - id: mcp-protected-resource-metadata-mcp
    intent: Get metadata for the MCP protected resource
    question: What does the protected resource metadata for the MCP resource path say?
  - id: v1-create-auth-token
    intent: Create an access token for Public API credentials
    question: How do I get a bearer token for a server-to-server integration with Public API credentials?
  - id: v1-request-authorization
    intent: Start the PKCE flow for an OAuth app
    question: How do I start the PKCE authorization-code flow for an OAuth app?
  - id: v1-register-oauth2-client
    intent: Register an OAuth client dynamically
    question: How do I register a new OAuth client through dynamic client registration?
  - id: v1-create-oauth2-token
    intent: Exchange an authorization code for tokens
    question: How do I exchange an authorization code for access and refresh tokens?
  - id: v1-refresh-oauth2-token
    intent: Refresh an OAuth token (deprecated)
    question: Is there a deprecated endpoint that refreshes an OAuth token with a refresh token?
  phrasing_ops: 7
  slug: spendesk-authentication-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental: cards, their blocking history, and the order of a physical card.'
  name: Spendesk Cards API
  phrasing_intents:
  - id: v1-get-cards
    intent: List cards
    question: Which cards does Spendesk have issued to my company?
  - id: v1-get-card
    intent: Get a card
    question: What are the details of one card?
  - id: v1-get-card-blocking-history
    intent: Get a card's block history
    question: Why has a card been blocked, and when did it start?
  - id: v1-get-card-order
    intent: Get a card's shipping order
    question: Where is a physical card being shipped to?
  phrasing_ops: 4
  slug: spendesk-cards-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental chart of accounts: read, create, update, bulk-sync and archive accounts, set their purpose, and assign suppliers and employees to their accounts. Part of: [Building an accounting integrat'
  name: Spendesk Chart of accounts API
  phrasing_intents:
  - id: v1-get-accounts
    intent: List chart of accounts
    question: What bank and expense accounts exist in our chart of accounts?
  - id: v1-create-account
    intent: Create a chart of accounts entry
    question: How do I create a new bank or expense account in the chart of accounts?
  - id: v1-sync-accounts
    intent: Bulk upsert chart of accounts
    question: How do I bulk sync all my chart of accounts from my ERP?
  - id: v1-patch-accounts
    intent: Partially update chart of accounts
    question: Can I change the description on several chart of accounts entries at once?
  - id: v1-assign-creditors-to-accounts
    intent: Assign creditors to chart of accounts
    question: How do I assign suppliers to chart of accounts entries?
  - id: v1-remove-creditors-from-accounts
    intent: Remove creditor assignments from chart of accounts
    question: How do I unlink suppliers from chart of accounts entries?
  - id: v1-search-creditor-account-assignments
    intent: Search creditor to account assignments
    question: Which chart of accounts entries are assigned to a given supplier?
  - id: v1-set-account-purpose
    intent: Set the purpose of chart of accounts entries
    question: How do I set the purpose on several chart of accounts entries?
  phrasing_ops: 11
  slug: spendesk-chart-of-accounts-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'The companies (legal entities) of an organisation. Requires an organisation-level token (experimental). Part of: [Organisation-level access](/reference/organisation-level-access).'
  name: Spendesk Companies API
  phrasing_intents:
  - id: v2-get-companies
    intent: List companies in the organisation
    question: Which legal entities are in our organisation?
  phrasing_ops: 1
  slug: spendesk-companies-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Expense categories. `v1` reads them; the experimental `v2` endpoints manage expense category fields and their categories. Part of: [Building an accounting integration](/reference/building-an-accountin'
  name: Spendesk Expense categories API
  phrasing_intents:
  - id: v1-get-expense-categories
    intent: List expense categories
    question: What expense categories are configured for my company?
  - id: v2-list-expense-category-fields
    intent: List expense category fields
    question: Which expense category fields does my company have?
  - id: v2-create-expense-category-field
    intent: Create an expense category field
    question: How do I add a new expense category field?
  - id: v2-get-expense-category-field
    intent: Get an expense category field
    question: What settings does a particular expense category field have?
  - id: v2-update-expense-category-field
    intent: Update an expense category field
    question: Can I change whether a category field is required?
  - id: v2-delete-expense-category-field
    intent: Delete an expense category field
    question: How do I remove an expense category field?
  - id: v2-list-expense-categories
    intent: List categories of a category field
    question: What expense categories belong to a category field?
  - id: v2-create-expense-category
    intent: Create an expense category
    question: Can I add a new expense category to a field?
  phrasing_ops: 11
  slug: spendesk-expense-categories-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental: store and look up the IDs your ERP gives to Spendesk objects — suppliers, cost centers, expense categories, analytical fields and values, accounts — per provider. Part of: [Building an a'
  name: Spendesk External references API
  phrasing_intents:
  - id: v1-get-external-references
    intent: Look up external IDs for Spendesk entities
    question: Which external IDs does Spendesk hold for my suppliers or employees?
  - id: v1-upsert-external-references
    intent: Record external IDs for Spendesk entities
    question: How do I record an external ID for a Spendesk supplier or employee?
  phrasing_ops: 2
  slug: spendesk-external-references-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental supplier invoices and invoice intake: send invoices and credit notes to a company''s inbox by uploading their file, track the intakes, then list, summarise and retrieve the invoices.'
  name: Spendesk Invoices and intakes API
  phrasing_intents:
  - id: v2-post-company-intakes
    intent: Create an incoming invoice or credit note
    question: How do I add a new supplier invoice to my company's inbox?
  - id: v2-list-company-intakes
    intent: List incoming supplier documents
    question: What invoices and credit notes has my company received and is still processing?
  - id: v2-create-intake-file-upload
    intent: Upload a file for an intake
    question: How do I upload a supplier invoice file to create an intake?
  - id: v2-get-intake-file-upload-status
    intent: Check an intake file upload
    question: Has my uploaded invoice file finished processing?
  - id: v2-get-company-intake
    intent: Get an incoming supplier document
    question: What files were received with a particular intake?
  - id: v2-list-invoices
    intent: List supplier invoices
    question: Which supplier invoices has my company already recorded?
  - id: v2-get-invoices-summary
    intent: Summarize supplier invoices
    question: How many invoices has my company recorded in total?
  - id: v2-get-invoice
    intent: Get a supplier invoice
    question: What are the details of one supplier invoice?
  phrasing_ops: 8
  slug: spendesk-invoices-and-intakes-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: The Spendesk MCP server (Streamable HTTP transport), for AI assistants connected through OAuth 2.0.
  name: Spendesk MCP API
  phrasing_intents:
  - id: v1-post-mcp
    intent: Send MCP messages
    question: How do I send a message over MCP?
  - id: v1-get-mcp
    intent: Open the MCP event stream
    question: How do I open an MCP event stream for my account?
  - id: v1-delete-mcp
    intent: End an MCP session
    question: How do I end an MCP session?
  phrasing_ops: 3
  slug: spendesk-mcp-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: Payables — invoices, credit notes, card purchases and expense claims — with their attachments. Retrieve them in bulk through snapshots, search them, read one by ID; experimental endpoints let accounti
  name: Spendesk Payables API
  phrasing_intents:
  - id: v1-put-payables-bookkeeping-status
    intent: Update the bookkeeping status of payables
    question: How do I set the accounting status of several payables at once?
  - id: v1-search-payables
    intent: Search payables
    question: Which payables match a supplier or date range?
  - id: v1-get-payable-by-id
    intent: Get a payable
    question: What are the details of one payable?
  - id: v1-patch-payable-accounting-fields
    intent: Update a payable's accounting fields
    question: How do I set the accounting date or account payable on a payable?
  - id: v1-post-payable-mark-as-ready
    intent: Mark a payable as ready for export
    question: How do I validate a payable so it can be exported?
  - id: v1-get-payable-attachments
    intent: Get a payable's attachments
    question: Where are the receipts attached to a payable?
  - id: v1-create-payable-attachment-upload
    intent: Start a receipt upload for a payable
    question: How do I attach a receipt to a card transaction payable?
  - id: v1-create-snapshot-payables
    intent: Request a snapshot of payables
    question: Can I export a batch of payables as an extract?
  phrasing_ops: 9
  slug: spendesk-payables-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental purchase orders: list, retrieve, create, cancel and close them, and download a purchase order''s document.'
  name: Spendesk Purchase orders API
  phrasing_intents:
  - id: v1-get-purchase-orders
    intent: List purchase orders
    question: Which purchase orders have been raised in our company?
  - id: v1-create-purchase-order
    intent: Create a purchase order
    question: How do I raise a purchase order for a supplier?
  - id: v1-get-purchase-order
    intent: Get a purchase order
    question: What are the details of one purchase order?
  - id: v1-cancel-purchase-order
    intent: Cancel a purchase order
    question: How do I cancel a purchase order that hasn't been paid yet?
  - id: v1-close-purchase-order
    intent: Close a purchase order
    question: How do I close a purchase order so it can't be changed?
  - id: v1-get-purchase-order-document
    intent: Get a purchase order document
    question: Where do I download the PDF of a purchase order?
  phrasing_ops: 6
  slug: spendesk-purchase-orders-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental: spend requests, and successful and failed card transactions.'
  name: Spendesk Requests and transactions API
  phrasing_intents:
  - id: v1-get-requests
    intent: List card requests
    question: Which card requests are waiting for approval?
  - id: v1-get-request
    intent: Get a card request
    question: What is the status of a single card request?
  - id: v1-get-transactions
    intent: List card transactions (deprecated)
    question: Can I still use the old transactions list endpoint?
  - id: v1-get-failed-transactions
    intent: List declined card transactions
    question: Which card transactions were declined?
  - id: v1-get-successful-transactions
    intent: List settled card transactions
    question: Which card transactions have been settled?
  phrasing_ops: 5
  slug: spendesk-requests-and-transactions-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Money movements on the Spendesk wallet: settlements (payments) and their export state, bank fees, wallet loads and the wallet summary. Part of: [What is Spend Data?](/reference/how-to-use-spend-data),'
  name: Spendesk Settlements and wallet API
  phrasing_intents:
  - id: v1-get-bank-fees
    intent: List bank fees
    question: What bank fees has my company been charged?
  - id: v1-get-settlements
    intent: List settlements
    question: Which supplier settlements have been paid?
  - id: v1-put-settlements-state
    intent: Mark settlements as exported
    question: How do I mark settlements as exported after creating their accounting entries?
  - id: v1-get-wallet-loads
    intent: List wallet loads
    question: How has my company's wallet been loaded?
  - id: v1-get-wallet-summary
    intent: Get the wallet balance summary
    question: What is the remaining amount in my company's wallet?
  phrasing_ops: 5
  slug: spendesk-settlements-and-wallet-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: The Spendesk Public API API from Spendesk — 0 operation(s) for spendesk public api.
  name: Spendesk Spendesk Public API
  slug: spendesk-spendesk-public-api-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Suppliers of a company: read them with `supplier:read`; create, update, archive and unarchive them with `experimental:supplier:manage`. Part of: [Building an accounting integration](/reference/buildin'
  name: Spendesk Suppliers API
  phrasing_intents:
  - id: v1-patch-suppliers-status
    intent: Archive or unarchive several suppliers
    question: How do I archive a batch of suppliers in one request?
  - id: v1-patch-supplier-status
    intent: Archive or unarchive one supplier
    question: How do I archive a single supplier by its ID?
  - id: v1-get-suppliers
    intent: List suppliers
    question: Which suppliers do we have on file?
  - id: v1-create-suppliers
    intent: Create suppliers
    question: How do I add new suppliers to Spendesk?
  - id: v1-update-suppliers
    intent: Update multiple suppliers
    question: Can I update several suppliers in a single request?
  - id: v1-get-supplier-by-id
    intent: Get a supplier
    question: How do I look up one supplier by ID?
  - id: v1-update-supplier
    intent: Update a supplier
    question: How do I change a supplier's name or bank details?
  phrasing_ops: 7
  slug: spendesk-suppliers-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: Members of a company (`user:read`).
  name: Spendesk Users API
  phrasing_intents:
  - id: v1-get-users
    intent: List company users
    question: Which users are members of my company?
  - id: v1-get-user-by-id
    intent: Get a company user
    question: How do I look up one company user by ID?
  phrasing_ops: 2
  slug: spendesk-users-api
- baseURL: https://api.spendesk.com
  baseurl_source: declared
  description: 'Experimental webhook instances: subscribe an endpoint to payable and settlement events, and list, update or delete instances. Part of: [Using webhooks](/reference/using-webhooks), [Building an account'
  name: Spendesk Webhooks API
  phrasing_intents:
  - id: v1-create-webhook
    intent: Create a webhook instance
    question: How do I receive payment events at my own endpoint?
  - id: v1-get-webhook
    intent: List webhook instances
    question: Which webhook endpoints are configured for my company?
  - id: v1-get-webhook-by-id
    intent: Get a webhook instance
    question: Is a particular webhook instance enabled?
  - id: v1-update-webhook
    intent: Enable or change a webhook instance
    question: How do I re-enable a webhook that stopped receiving events?
  - id: v1-delete-webhook
    intent: Delete a webhook instance
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 5
  slug: spendesk-webhooks-api
artifact_total: 56
asyncapis:
- description: ''
  name: Spendesk Webhooks
  slug: spendesk-webhooks
common:
- group: design
  href: https://artifacts.apis.io/spendesk/conventions/spendesk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spendesk-conventions.yml
- group: design
  href: https://artifacts.apis.io/spendesk/conventions/spendesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spendesk-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spendesk/well-known/spendesk-spendesk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spendesk-spendesk-security.txt
- group: agent
  href: https://artifacts.apis.io/spendesk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.spendesk.com/reference/versioning-deprecation.md
- group: design
  href: https://artifacts.apis.io/spendesk/lifecycle/spendesk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spendesk-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/spendesk/overlays/spendesk-accounting-exports-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/spendesk-accounting-exports-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/spendesk/well-known/spendesk-helpcenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spendesk-helpcenter-security.txt
- group: build
  href: https://artifacts.apis.io/spendesk/integrations/spendesk-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/spendesk-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/spendesk/packages/spendesk-packages.yml
  title: ''
  type: SDKs
  url: packages/spendesk-packages.yml
- group: build
  href: https://artifacts.apis.io/spendesk/packages/spendesk-packages.yml
  title: ''
  type: Packages
  url: packages/spendesk-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.spendesk.com/reference/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developer.spendesk.com/reference/introduction.md
- group: other
  href: https://artifacts.apis.io/spendesk/capabilities/spendesk-capability-edges.yml
  title: Spendesk Business Capability Map
  type: CapabilityMap
  url: capabilities/spendesk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spendesk/agentic-access/spendesk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spendesk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/spendesk/rules/spendesk-rules.yml
  title: ''
  type: Spectral
  url: rules/spendesk-rules.yml
- group: design
  href: https://artifacts.apis.io/spendesk/json-ld/spendesk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spendesk-context.jsonld
- group: design
  href: https://artifacts.apis.io/spendesk/vocabulary/spendesk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spendesk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spendesk/asyncapi/spendesk-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/spendesk-webhooks.yml
- group: design
  href: https://artifacts.apis.io/spendesk/data-model/spendesk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spendesk-data-model.yml
- group: design
  href: https://artifacts.apis.io/spendesk/errors/spendesk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spendesk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spendesk/conformance/spendesk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spendesk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spendesk/llms/spendesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spendesk-llms.txt
- group: auth
  href: https://artifacts.apis.io/spendesk/well-known/spendesk-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spendesk-status-security.txt
- group: auth
  href: https://artifacts.apis.io/spendesk/well-known/spendesk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spendesk-security.txt
- group: agent
  href: https://artifacts.apis.io/spendesk/well-known/spendesk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spendesk-well-known.yml
- group: other
  href: https://artifacts.apis.io/spendesk/hosts/spendesk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spendesk-hosts.yml
- group: other
  href: https://artifacts.apis.io/spendesk/vendors/spendesk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spendesk-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.spendesk.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spendesk.com/legals/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.spendesk.com/sl/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spendesk.com/legals/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.spendesk.com/press/
- group: start
  title: ''
  type: Login
  url: https://app.spendesk.com/auth/login
- group: auth
  href: https://artifacts.apis.io/spendesk/scopes/spendesk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spendesk-scopes.yml
- group: auth
  href: https://artifacts.apis.io/spendesk/authentication/spendesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spendesk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spendesk/security/spendesk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spendesk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spendesk/security/spendesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spendesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spendesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spendesk.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spendesk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Spendesk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spendesk
- group: other
  title: ''
  type: X
  url: https://twitter.com/Spendesk
- group: company
  title: ''
  type: Blog
  url: https://www.spendesk.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spendesk.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spendesk.com/
- group: commercial
  href: https://artifacts.apis.io/spendesk/plans/spendesk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spendesk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spendesk/rate-limits/spendesk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spendesk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spendesk/finops/spendesk-finops.yml
  title: ''
  type: FinOps
  url: finops/spendesk-finops.yml
- group: company
  href: https://artifacts.apis.io/spendesk/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/spendesk/json-ld/spendesk-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/spendesk-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/spendesk/terms/spendesk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spendesk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spendesk/privacy/spendesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spendesk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spendesk/compliance/spendesk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spendesk-compliance.yml
created: '2026-06-12'
description: Spendesk is an AI-powered spend management and procurement platform serving over 200,000 users across Europe. Its public REST API enables partners and customers to integrate programmatic card issuance, transaction retrieval, expense claims processing, vendor and invoice management, and accounting exports into their own tools and workflows. Authentication is supported via API keys (for customers) and OAuth2 (for partners building native integrations). API access requires a Premium or Enterprise subscription plan, and the developer portal at developer.spendesk.com provides reference documentation, changelogs, a Postman collection, and webhook administration.
finops:
- has_sources: true
  method: derived
  name: Spendesk Finops
  primary_unit: ''
  service_category: ''
  slug: spendesk-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spendesk.png
json_schemas:
- name: accountingExportQuery
  property_count: 6
  slug: spendesk-accounting-export-query
- name: analyticalFieldV2
  property_count: 8
  slug: spendesk-analytical-field-v2
- name: analyticalFieldV2Value
  property_count: 6
  slug: spendesk-analytical-field-v2-value
- name: analyticalFieldV2ValuesMeta
  property_count: 1
  slug: spendesk-analytical-field-v2-values-meta
- name: bankFee
  property_count: 7
  slug: spendesk-bank-fee
- name: bulkUpdateSettlementsStatePartialSuccess
  property_count: 1
  slug: spendesk-bulk-update-settlements-state-partial-success
- name: expenseCategoryFieldV2
  property_count: 7
  slug: spendesk-expense-category-field-v2
- name: expenseCategoryV2Meta
  property_count: 1
  slug: spendesk-expense-category-v2-meta
- name: expenseCategoryV2
  property_count: 4
  slug: spendesk-expense-category-v2
- name: intake
  property_count: 26
  slug: spendesk-intake
- name: intakeSummary
  property_count: 23
  slug: spendesk-intake-summary
- name: invoice
  property_count: 37
  slug: spendesk-invoice
- name: meta
  property_count: 1
  slug: spendesk-meta
- name: pagination
  property_count: 3
  slug: spendesk-pagination
- name: payable
  property_count: 34
  slug: spendesk-payable
- name: searchPayable
  property_count: 0
  slug: spendesk-search-payable
- name: settlement
  property_count: 16
  slug: spendesk-settlement
- name: supplier
  property_count: 19
  slug: spendesk-supplier
- name: token
  property_count: 0
  slug: spendesk-token
- name: user
  property_count: 5
  slug: spendesk-user
- name: walletLoad
  property_count: 6
  slug: spendesk-wallet-load
- name: walletSummary
  property_count: 9
  slug: spendesk-wallet-summary
- name: webhook
  property_count: 11
  slug: spendesk-webhook
jsonld:
- class_count: 9
  name: Spendesk Context
  property_count: 10
  slug: spendesk-context
layout: provider
modified: '2026-06-12'
name: Spendesk
nav: Providers
network: true
overview: 'Spendesk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounting exports API, Analytical fields and cost centers API, Authentication API, and 15 more. Tagged areas include Spend Management, Corporate Cards, Expense Management, Invoices, and Procurement.


  The Spendesk catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Spendesk''s developer surface includes getting-started guide, API reference, authentication, documentation, engineering blog, pricing, and 49 more developer resources.'
plans:
- name: Spendesk Plans Pricing
  plan_count: 1
  slug: spendesk-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: Spendesk Rate Limits
  slug: spendesk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 119
  extends:
  - spectral:oas
  name: Spendesk API Rules
  rule_count: 78
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 21
  slug: spendesk-rules
scopes:
- name: Spendesk Scopes
  scope_count: 39
  slug: spendesk-scopes
  summary_line: 39 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 73.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 19.5
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 64.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.64
  coverage:
    artifact_dirs: 42
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 81.8
    developer_ergonomics: 64.5
    discoverability: 85.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 73.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/spendesk/spendesk-2026-06-20T194306.png
security:
- kind: authentication
  name: Spendesk Authentication
  slug: spendesk-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Spendesk Domain Security
  slug: spendesk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spendesk Vulnerability Disclosure
  slug: spendesk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: spendesk-create-intake-with-file
  slug: spendesk-create-intake-with-file
  url: https://artifacts.apis.io/spendesk/skills/spendesk-create-intake-with-file.md
- name: spendesk-create-purchase-order
  slug: spendesk-create-purchase-order
  url: https://artifacts.apis.io/spendesk/skills/spendesk-create-purchase-order.md
- name: spendesk-manage-webhook-lifecycle
  slug: spendesk-manage-webhook-lifecycle
  url: https://artifacts.apis.io/spendesk/skills/spendesk-manage-webhook-lifecycle.md
- name: spendesk-payables-process
  slug: spendesk-payables-process
  url: https://artifacts.apis.io/spendesk/skills/spendesk-payables-process.md
slug: spendesk
tags:
- Spend Management
- Corporate Cards
- Expense Management
- Invoices
- Procurement
- Fintech
- Accounting
- Payments
website: https://www.spendesk.com/
---
