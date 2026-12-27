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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 6
  name: LuckPanda Agentic Access
  operation_count: 210
  slug: luckpanda-app-agentic-access
  summary_line: 210 operations · 118 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: Two-step sign-in policy, resets and recovery decisions (enrolment itself is session-bound at /mfa), and the accountant's client list (D122)
  name: LuckPanda Access API
  phrasing_intents:
  - id: listAccountantClients
    intent: List the businesses I belong to as an accountant
    question: Which businesses is this accountant a member of?
  - id: pushAccountantTemplates
    intent: Push bank rules and chart of accounts to client businesses
    question: How do I push bank rules and dimension sets to my client businesses?
  - id: listAccountantExports
    intent: List statutory exports available to my client businesses
    question: Which statutory exports can each of my client businesses have?
  - id: createAccountantExport
    intent: Create a statutory export for a client business
    question: How do I create a statutory export for a client business?
  - id: listScreenPreferences
    intent: List redesigned screens with classic versions
    question: Which redesigned screens still have a classic version?
  - id: setScreenPreference
    intent: Choose the classic or new version of a redesigned screen
    question: How do I switch a redesigned screen back to its classic version?
  - id: getSandbox
    intent: Check whether this business is a sandbox
    question: Is this business a sandbox?
  - id: createSandbox
    intent: Create a sandbox for this business
    question: How do I create a sandbox for my business?
  phrasing_ops: 8
  slug: luckpanda-app-access-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: People only (a signed-in session); a key cannot manage keys
  name: LuckPanda API keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys have I created?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my agent?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I immediately disable an API key?
  phrasing_ops: 3
  slug: luckpanda-app-api-keys-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Approvals API from LuckPanda — 1 operation(s) for approvals.
  name: LuckPanda Approvals API
  phrasing_intents:
  - id: listApprovals
    intent: List approvals
    question: Which proposals are waiting for approval?
  phrasing_ops: 1
  slug: luckpanda-app-approvals-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: Statement import, the review queue, bank rules, reconciliation, deposits, transfers and registers (Books phase 2)
  name: LuckPanda Banking API
  phrasing_intents:
  - id: importBankStatement
    intent: Import a bank statement for matching
    question: How do I load a CSV bank statement so it can be matched to transactions?
  - id: listBankStatements
    intent: List imported bank statements
    question: Which bank statements have been imported?
  - id: listBankLines
    intent: List unmatched bank lines for review
    question: What bank lines are waiting in the review queue?
  - id: reviewBankLines
    intent: Exclude, restore or unmatch bank lines
    question: How do I exclude a bank line from matching?
  - id: createFromBankLine
    intent: Propose an expense or transfer from a bank line
    question: Can I turn a bank line into an expense or a receipt?
  - id: proposeBankMatches
    intent: Run matching rules on unmatched lines
    question: How do I run the matcher and rules over unmatched bank lines?
  - id: acceptBankMatches
    intent: Accept proposed bank matches
    question: How do I accept the proposed matches for my bank lines?
  - id: rejectBankMatches
    intent: Reject proposed bank matches
    question: How do I reject a proposed match for a bank line?
  phrasing_ops: 22
  slug: luckpanda-app-banking-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: Periods, year-end close, tie-outs, exceptions and the audit trail (Books phase 1)
  name: LuckPanda Books API
  phrasing_intents:
  - id: listAccounts
    intent: List the chart of accounts
    question: What ledger accounts exist in my accounting system?
  - id: manageAccount
    intent: Create, rename or archive a ledger account
    question: How do I create a new ledger account?
  - id: listJournals
    intent: List accounting journals
    question: Which journals have been posted, proposed or reversed?
  - id: createJournal
    intent: Post a manual journal
    question: How do I post a balanced manual journal in one currency?
  - id: getJournal
    intent: Get one journal with its lines
    question: What lines make up a specific journal?
  - id: reverseJournal
    intent: Reverse a posted journal
    question: How do I reverse a journal without deleting the original?
  - id: decideJournalProposal
    intent: Accept or reject a proposed journal
    question: How do I post a journal that is still proposed?
  - id: getLedgerStatement
    intent: Get a ledger account's statement
    question: What is the opening balance, lines and closing balance for an account?
  phrasing_ops: 76
  slug: luckpanda-app-books-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: Support tickets (D147). The rest of the chatbot module has REST routes whose bodies are its tool inputs in architecture/mcp/chatbot.json.
  name: LuckPanda Chatbot API
  phrasing_intents:
  - id: listChatbotTickets
    intent: List chatbot support tickets
    question: Which chatbot conversations have been escalated to support tickets?
  - id: openChatbotTicket
    intent: Open a support ticket for a chatbot conversation
    question: How do I escalate a chatbot conversation to a support ticket?
  - id: updateChatbotTicket
    intent: Update a chatbot support ticket
    question: Can I change the category or subject of an existing chatbot ticket?
  phrasing_ops: 3
  slug: luckpanda-app-chatbot-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Connectors API from LuckPanda — 1 operation(s) for connectors.
  name: LuckPanda Connectors API
  phrasing_intents:
  - id: beginConnector
    intent: Start a new connector
    question: How do I begin a new connector?
  phrasing_ops: 1
  slug: luckpanda-app-connectors-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Context API from LuckPanda — 2 operation(s) for context.
  name: LuckPanda Context API
  phrasing_intents:
  - id: getCompanyContext
    intent: Get the company's business context
    question: What legal entities does my company have?
  - id: search
    intent: Search the company context
    question: Can I search the company context for a term?
  phrasing_ops: 2
  slug: luckpanda-app-context-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Documents API from LuckPanda — 14 operation(s) for documents.
  name: LuckPanda Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents
    question: Which invoices, quotes or credit notes have been issued to a customer?
  - id: createDocumentDraft
    intent: Create a draft document
    question: How do I start a quote or invoice as a draft?
  - id: getDocument
    intent: Get a document
    question: What lines and totals are on a document?
  - id: reviseDocument
    intent: Revise a document
    question: How do I revise an existing document?
  - id: listDocumentAttachments
    intent: List a document's attachments
    question: Which files are attached to a document?
  - id: attachDocumentFile
    intent: Attach a file to a document
    question: How do I attach a file to a document?
  - id: downloadDocumentAttachment
    intent: Download a document attachment
    question: How do I download an attachment from a document?
  - id: removeDocumentAttachment
    intent: Remove an attachment from a document
    question: How do I remove a file from a document?
  phrasing_ops: 17
  slug: luckpanda-app-documents-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Guest Access Grants API from LuckPanda — 1 operation(s) for guest access grants.
  name: LuckPanda Guest Access Grants API
  phrasing_intents:
  - id: grantGuestAccess
    intent: Grant a guest user access to a room
    question: How do I let a guest join a room without a full account?
  phrasing_ops: 1
  slug: luckpanda-app-guest-access-grants-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: One call from your billing code
  name: LuckPanda Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Create, issue and email an invoice
    question: How do I send an invoice to a customer and record their payment in one call?
  phrasing_ops: 1
  slug: luckpanda-app-invoices-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Members API from LuckPanda — 1 operation(s) for members.
  name: LuckPanda Members API
  phrasing_intents:
  - id: inviteMember
    intent: Invite a member to the workspace
    question: How do I invite a new member to the workspace?
  phrasing_ops: 1
  slug: luckpanda-app-members-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Parties API from LuckPanda — 4 operation(s) for parties.
  name: LuckPanda Parties API
  phrasing_intents:
  - id: listParties
    intent: List customers and vendors
    question: Which customers and vendors are in my account?
  - id: createParty
    intent: Create a customer or vendor
    question: How do I add a new customer to my account?
  - id: getParty
    intent: Get a party
    question: What are the details of one customer or vendor?
  - id: updateParty
    intent: Update a party's details
    question: How do I change a customer's payment terms?
  - id: upsertPartyByRef
    intent: Create or update a party by external reference
    question: How do I create a party if I already have my own customer ID?
  - id: createEngagement
    intent: Create an engagement
    question: How do I create a new engagement?
  phrasing_ops: 6
  slug: luckpanda-app-parties-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Payments API from LuckPanda — 6 operation(s) for payments.
  name: LuckPanda Payments API
  phrasing_intents:
  - id: listPaymentReceipts
    intent: List money received receipts
    question: Which payments have I recorded as received?
  - id: recordPaymentReceipt
    intent: Record a received payment and allocate it to invoices
    question: How do I record a customer's payment and allocate it to specific invoices?
  - id: getPaymentReceipt
    intent: Get a payment receipt
    question: How do I look up one payment receipt by its ID?
  - id: reversePaymentReceipt
    intent: Reverse a payment receipt
    question: How do I correct a payment receipt I recorded by mistake?
  - id: recordPayment
    intent: Record a single-invoice payment (legacy)
    question: Is there still an older single-invoice payment endpoint?
  - id: allocatePayment
    intent: Allocate a payment to invoices
    question: How do I split a payment across several invoices?
  - id: listPaymentAccounts
    intent: List payment accounts
    question: Which payment accounts do I have?
  phrasing_ops: 7
  slug: luckpanda-app-payments-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: UK, US federal and Canada (outside Québec) payroll; journal import elsewhere. Never holds or moves money (D109).
  name: LuckPanda Payroll API
  phrasing_intents:
  - id: getPayrollSettings
    intent: Get payroll setup and rule version
    question: What payroll rules and setup issues does my legal entity have?
  - id: setPayrollSettings
    intent: Set payroll rules and setup
    question: How do I change the rules my payroll uses?
  - id: getPayrollBilling
    intent: See employees billed this period
    question: How many employees am I being billed for this payroll period?
  - id: listPayrollRules
    intent: List payroll rule versions and test results
    question: Which rule versions are available for payroll, and which passed their tests?
  - id: listPayrollEmployees
    intent: List employees with masked bank details
    question: Who are the employees on my payroll?
  - id: createPayrollEmployee
    intent: Add an employee to payroll
    question: How do I add a new employee to payroll?
  - id: getPayrollEmployee
    intent: Get one employee's payslips and year-to-date
    question: What payslips and year-to-date totals does one employee have?
  - id: managePayrollEmployee
    intent: Update, terminate or rehire an employee
    question: How do I terminate an employee from payroll?
  phrasing_ops: 29
  slug: luckpanda-app-payroll-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: Free allowance and trial, connected apps (OAuth for /mcp), AI policy and kill switch, proposals, change feed, personal keys
  name: LuckPanda Platform API
  phrasing_intents:
  - id: getBillingUsage
    intent: See this month's free allowance usage
    question: How many sales documents and purchase orders have I used this month?
  - id: listConnectedApps
    intent: List apps connected over OAuth
    question: Which apps have my agent access through OAuth?
  - id: revokeConnectedApp
    intent: Disconnect an app by its grant
    question: How do I revoke an app's access to my agent?
  - id: getAiPolicy
    intent: View the AI policy for agents and apps
    question: Which agents and connected apps are allowed to read or propose?
  - id: setAgentControl
    intent: Turn off agent control
    question: How do I make agents read-only for my business?
  - id: listProposals
    intent: List proposals with confidence and source
    question: What proposals have been made, and how confident are they?
  - id: submitProposalBatch
    intent: Propose a batch of tool calls
    question: How do I send a batch of proposed tool calls at once?
  - id: getProposalBatch
    intent: Get a proposal batch by ID
    question: What did each item in a proposal batch run make?
  phrasing_ops: 15
  slug: luckpanda-app-platform-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Security API from LuckPanda — 1 operation(s) for security.
  name: LuckPanda Security API
  phrasing_intents:
  - id: getFieldEncryptionStatus
    intent: Check field encryption status
    question: Are identifiers and bank details encrypted at rest?
  phrasing_ops: 1
  slug: luckpanda-app-security-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Tasks API from LuckPanda — 1 operation(s) for tasks.
  name: LuckPanda Tasks API
  phrasing_intents:
  - id: createTask
    intent: Create a task
    question: How do I add a new task to my to-do list?
  phrasing_ops: 1
  slug: luckpanda-app-tasks-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Teams API from LuckPanda — 1 operation(s) for teams.
  name: LuckPanda Teams API
  phrasing_intents:
  - id: createTeam
    intent: Create a team
    question: How do I create a new team in Luckpanda Workspace?
  phrasing_ops: 1
  slug: luckpanda-app-teams-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Webhooks API from LuckPanda — 8 operation(s) for webhooks.
  name: LuckPanda Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I set up?
  - id: createWebhookEndpoint
    intent: Add a webhook endpoint
    question: How do I send webhooks to my own URL?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint
    question: What events and URL does a particular webhook endpoint have?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop webhooks being sent to a URL?
  - id: rollWebhookSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret of a webhook endpoint?
  - id: testWebhookEndpoint
    intent: Send a test event to a webhook endpoint
    question: Can I check that my webhook endpoint is receiving events?
  - id: listWebhookDeliveries
    intent: List deliveries to a webhook endpoint
    question: Which events has a webhook endpoint received?
  phrasing_ops: 11
  slug: luckpanda-app-webhooks-api
- baseURL: https://luckpanda.app/api/v1
  baseurl_source: declared
  description: The Workspace API from LuckPanda — 2 operation(s) for workspace.
  name: LuckPanda Workspace API
  phrasing_intents:
  - id: listLegalEntities
    intent: List the business's legal entities
    question: Which legal entities does my business have?
  - id: createLegalEntity
    intent: Create a legal entity
    question: How do I add a new legal entity for my business?
  - id: updateLegalEntity
    intent: Update a legal entity
    question: How do I change the address of an existing legal entity?
  phrasing_ops: 3
  slug: luckpanda-app-workspace-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/luckpanda-app/capabilities/luckpanda-app-capability-edges.yml
  title: LuckPanda Business Capability Map
  type: CapabilityMap
  url: capabilities/luckpanda-app-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/luckpanda-app/overlays/luckpanda-app-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/luckpanda-app-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/luckpanda-app/agentic-access/luckpanda-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/luckpanda-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/luckpanda-app/plans/luckpanda-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luckpanda-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/rules/luckpanda-app-rules.yml
  title: ''
  type: Spectral
  url: rules/luckpanda-app-rules.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/json-ld/luckpanda-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/luckpanda-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/luckpanda-app/vocabulary/luckpanda-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/luckpanda-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/luckpanda-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/data-model/luckpanda-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/luckpanda-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/luckpanda-app/changelog/luckpanda-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/luckpanda-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/conventions/luckpanda-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/luckpanda-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/conventions/luckpanda-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/luckpanda-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/luckpanda-app/authentication/luckpanda-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/luckpanda-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/lifecycle/luckpanda-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/luckpanda-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/errors/luckpanda-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/luckpanda-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/luckpanda-app/conformance/luckpanda-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/luckpanda-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/luckpanda-app/llms/luckpanda-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luckpanda-app-llms.txt
- group: build
  href: https://artifacts.apis.io/luckpanda-app/mcp/luckpanda-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/luckpanda-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/luckpanda-app/mcp/luckpanda-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/luckpanda-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/luckpanda-app/well-known/luckpanda-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luckpanda-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/luckpanda-app/hosts/luckpanda-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luckpanda-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/luckpanda-app/vendors/luckpanda-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luckpanda-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://luckpanda.app/chatbot/security
- group: other
  title: ''
  type: Leadership
  url: https://luckpanda.app/modules/workspace/team
- group: docs
  title: ''
  type: Documentation
  url: https://luckpanda.app/chatbot/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://luckpanda.app/modules/workspace/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://luckpanda.app/changelog
- group: start
  title: ''
  type: Login
  url: https://luckpanda.app/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://luckpanda.app/chatbot/tools/chatbot-setup
- group: docs
  title: ''
  type: APIReference
  url: https://luckpanda.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/luckpanda-app/security/luckpanda-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luckpanda-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luckpanda.app
- group: company
  title: ''
  type: Blog
  url: https://luckpanda.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://luckpanda.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://luckpanda.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://luckpanda.app/privacy
- group: commercial
  href: https://artifacts.apis.io/luckpanda-app/terms/luckpanda-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luckpanda-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luckpanda-app/privacy/luckpanda-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luckpanda-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luckpanda-app/eligibility/luckpanda-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luckpanda-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/luckpanda-app/ai-preferences/luckpanda-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/luckpanda-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/luckpanda-app/data-license/luckpanda-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/luckpanda-app-data-license.yml
created: '2026-10-28'
description: LuckPanda provides a unified workspace for sales, CRM, purchasing, inventory, finance and compliance, enabling small businesses to manage invoicing, inventory, accounts and regulatory requirements across borders. The platform offers modular tools, a free starter plan, API and MCP keys for developers, and is built by Vynara.
finops:
- has_sources: true
  method: derived
  name: LuckPanda Finops
  primary_unit: ''
  service_category: ''
  slug: luckpanda-app-finops
  template: true
image: https://luckpanda.app/icon-512.png
json_schemas:
- name: ApiKeyInput
  property_count: 4
  slug: luckpanda-app-api-key-input
- name: CreateInvoiceRequest
  property_count: 28
  slug: luckpanda-app-create-invoice-request
- name: CreateLegalEntityCommand
  property_count: 12
  slug: luckpanda-app-create-legal-entity-command
- name: CreatePartyCommand
  property_count: 20
  slug: luckpanda-app-create-party-command
- name: Document
  property_count: 11
  slug: luckpanda-app-document
- name: InvoiceResult
  property_count: 8
  slug: luckpanda-app-invoice-result
- name: RecordPaymentReceipt
  property_count: 14
  slug: luckpanda-app-record-payment-receipt
- name: ToolInput
  property_count: 0
  slug: luckpanda-app-tool-input
- name: UpdateLegalEntityCommand
  property_count: 14
  slug: luckpanda-app-update-legal-entity-command
- name: UpdatePartyCommand
  property_count: 21
  slug: luckpanda-app-update-party-command
- name: UpsertPartyCommand
  property_count: 19
  slug: luckpanda-app-upsert-party-command
- name: WebhookDelivery
  property_count: 11
  slug: luckpanda-app-webhook-delivery
jsonld:
- class_count: 21
  name: Luckpanda App Context
  property_count: 104
  slug: luckpanda-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at luckpanda.app.
  name: LuckPanda MCP Server
  slug: luckpanda-app-mcp-yml
modified: '2026-10-28'
name: LuckPanda
nav: Providers
network: true
overview: 'LuckPanda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Access API, API keys API, Approvals API, and 18 more. Tagged areas include Company, Business Management, CRM, Accounting, and Inventory.


  The LuckPanda catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LuckPanda''s developer surface includes changelog, authentication, documentation, getting-started guide, API reference, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: LuckPanda Plans Pricing
  plan_count: 10
  slug: luckpanda-app-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: LuckPanda Rate Limits
  slug: luckpanda-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: LuckPanda API Rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 3
  slug: luckpanda-app-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.09
  coverage:
    artifact_dirs: 41
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 66.0
    developer_ergonomics: 57.4
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/luckpanda-app/luckpanda-app-2026-11-03T135109.png
security:
- kind: authentication
  name: LuckPanda Authentication
  slug: luckpanda-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LuckPanda Domain Security
  slug: luckpanda-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: create-invoice
  slug: luckpanda-app-create-invoice
  url: https://artifacts.apis.io/luckpanda-app/skills/luckpanda-app-create-invoice.md
- name: get-document
  slug: luckpanda-app-get-document
  url: https://artifacts.apis.io/luckpanda-app/skills/luckpanda-app-get-document.md
- name: issue-document
  slug: luckpanda-app-issue-document
  url: https://artifacts.apis.io/luckpanda-app/skills/luckpanda-app-issue-document.md
slug: luckpanda-app
tags:
- Company
- Business Management
- CRM
- Accounting
- Inventory
website: https://luckpanda.app
---
