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
    idempotency: verified
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: BILL Agentic Access
  operation_count: 40
  slug: bill-agentic-access
  summary_line: 40 operations · 26 acting
api_count: 1
apis:
- description: REST API providing full-breadth access to BILL's Accounts Payable, Accounts Receivable, and Spend & Expense capabilities including bills, invoices, vendors, customers, payments, approvals, and webhook
  name: BILL v3 API
  slug: v3-api
- description: Low-code, embeddable UI components that surface the BILL Accounts Payable workflow inside partner applications with minimal development effort.
  name: BILL Elements
  slug: elements
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Authentication API from BILL — 5 operation(s) for authentication.
  name: BILL Authentication API
  phrasing_intents:
  - id: login
    intent: Sign in to a BILL organization
    question: How do I start an API session with my BILL organization?
  - id: logout
    intent: Sign out of BILL
    question: How do I end my current BILL session?
  - id: setupMfa
    intent: Add a phone for multi-factor authentication
    question: How do I set up a phone number for two-factor sign-in?
  - id: challengeMfa
    intent: Request a multi-factor verification code
    question: How do I get an MFA code sent so I can approve a payment?
  - id: getSession
    intent: Check my current session details
    question: Which organization and user am I signed in as right now?
  phrasing_ops: 5
  slug: bill-authentication-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Bills API from BILL — 4 operation(s) for bills.
  name: BILL Bills API
  phrasing_intents:
  - id: listBills
    intent: List vendor bills
    question: How can I see all the bills we owe vendors?
  - id: createBill
    intent: Enter a new vendor bill
    question: How do I record a bill a vendor just sent us?
  - id: createBillsBulk
    intent: Enter many vendor bills at once
    question: Can I upload a batch of vendor bills in one go?
  - id: getBill
    intent: Look up a single bill
    question: Where can I see the details of one specific bill?
  - id: updateBill
    intent: Change an existing bill
    question: How do I fix the due date on a bill I already entered?
  - id: archiveBill
    intent: Archive a bill
    question: How do I remove a bill I entered by mistake from our active list?
  phrasing_ops: 6
  slug: bill-bills-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Customers API from BILL — 3 operation(s) for customers.
  name: BILL Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List my customers
    question: How can I see everyone we bill?
  - id: createCustomer
    intent: Add a new customer
    question: How do I add a new client we'll be invoicing?
  - id: getCustomer
    intent: Look up a customer
    question: Where do I find one customer's contact and balance details?
  - id: updateCustomer
    intent: Update a customer's details
    question: How do I change a customer's email or address?
  - id: addCustomerBankAccount
    intent: Add a customer's bank account
    question: How do I save a customer's bank details so we can collect by ACH?
  phrasing_ops: 5
  slug: bill-customers-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Funding Accounts API from BILL — 2 operation(s) for funding accounts.
  name: BILL Funding Accounts API
  phrasing_intents:
  - id: listBankFundingAccounts
    intent: List the bank accounts we pay from
    question: Which bank accounts are set up to fund our payments?
  - id: createBankFundingAccount
    intent: Add a bank account to pay from
    question: How do I connect a new bank account for paying bills?
  - id: verifyBankFundingAccount
    intent: Verify a funding bank account
    question: How do I verify a bank account before using it to pay?
  phrasing_ops: 3
  slug: bill-funding-accounts-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Invoices API from BILL — 3 operation(s) for invoices.
  name: BILL Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List customer invoices
    question: How can I see all the invoices we've issued?
  - id: createInvoice
    intent: Create an invoice for a customer
    question: How do I bill a customer for work we did?
  - id: getInvoice
    intent: Look up an invoice
    question: Where can I see the details of one invoice?
  - id: updateInvoice
    intent: Change an existing invoice
    question: How do I correct line items on an invoice I already created?
  - id: sendInvoice
    intent: Email an invoice to the customer
    question: How do I send an invoice to my customer?
  phrasing_ops: 5
  slug: bill-invoices-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Organizations API from BILL — 2 operation(s) for organizations.
  name: BILL Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List the organizations I can access
    question: Which BILL organizations can my login access?
  - id: restoreUser
    intent: Restore an archived user
    question: How do I bring back a team member's archived user?
  phrasing_ops: 2
  slug: bill-organizations-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Payments API from BILL — 5 operation(s) for payments.
  name: BILL Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments we've made
    question: How can I see the payments we've sent to vendors?
  - id: createPayment
    intent: Pay a vendor's bills
    question: How do I pay a vendor bill?
  - id: createPaymentsBulk
    intent: Pay several vendors in one batch
    question: Can I pay a whole batch of vendors at once?
  - id: getPayment
    intent: Check on a payment
    question: What's the status of a payment I sent?
  - id: cancelPayment
    intent: Cancel a scheduled payment
    question: How do I stop a payment that hasn't gone out yet?
  - id: voidPayment
    intent: Void a payment that already processed
    question: How do I void a payment that has already been processed?
  phrasing_ops: 6
  slug: bill-payments-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Vendors API from BILL — 3 operation(s) for vendors.
  name: BILL Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List my vendors
    question: Who are all the vendors we pay?
  - id: createVendor
    intent: Add a new vendor
    question: How do I add a new supplier we need to pay?
  - id: getVendor
    intent: Look up a vendor
    question: Where can I see a vendor's details on file?
  - id: updateVendor
    intent: Update a vendor's details
    question: How do I change a vendor's email or address?
  - id: addVendorBankAccount
    intent: Add a vendor's bank account
    question: How do I save a vendor's bank details so we can pay by ACH?
  phrasing_ops: 5
  slug: bill-vendors-api
- baseURL: https://gateway.prod.bill.com/connect/v3
  baseurl_source: declared
  description: The Webhooks API from BILL — 2 operation(s) for webhooks.
  name: BILL Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks are we subscribed to?
  - id: createWebhook
    intent: Subscribe to event notifications
    question: How do I get notified when a bill or payment changes?
  - id: deleteWebhook
    intent: Remove a webhook subscription
    question: How do I stop receiving a webhook?
  phrasing_ops: 3
  slug: bill-webhooks-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The attachments API from Divvy — 4 operation(s) for attachments.
  name: Divvy Attachments API
  slug: divvy-attachments-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The authentication API from Divvy — 4 operation(s) for authentication.
  name: Divvy Authentication API
  slug: divvy-authentication-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The bill-approvals API from Divvy — 4 operation(s) for bill-approvals.
  name: Divvy Bill Approvals API
  slug: divvy-bill-approvals-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The bills API from Divvy — 6 operation(s) for bills.
  name: Divvy Bills API
  slug: divvy-bills-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The budgets API from Divvy — 5 operation(s) for budgets.
  name: Divvy Budgets API
  slug: divvy-budgets-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The cards API from Divvy — 5 operation(s) for cards.
  name: Divvy Cards API
  slug: divvy-cards-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The classifications API from Divvy — 49 operation(s) for classifications.
  name: Divvy Classifications API
  slug: divvy-classifications-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The credit-memos API from Divvy — 7 operation(s) for credit-memos.
  name: Divvy Credit Memos API
  slug: divvy-credit-memos-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The custom-fields API from Divvy — 4 operation(s) for custom-fields.
  name: Divvy Custom Fields API
  slug: divvy-custom-fields-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The customers API from Divvy — 12 operation(s) for customers.
  name: Divvy Customers API
  slug: divvy-customers-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The documents API from Divvy — 3 operation(s) for documents.
  name: Divvy Documents API
  slug: divvy-documents-api
- baseURL: https://gateway.stage.bill.com/connect-events
  baseurl_source: spec
  description: The events API from Divvy — 3 operation(s) for events.
  name: Divvy Events API
  slug: divvy-events-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The exports API from Divvy — 2 operation(s) for exports.
  name: Divvy Exports API
  slug: divvy-exports-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The funding-accounts API from Divvy — 13 operation(s) for funding-accounts.
  name: Divvy Funding Accounts API
  slug: divvy-funding-accounts-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The health API from Divvy — 1 operation(s) for health.
  name: Divvy Health API
  slug: divvy-health-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The invoices API from Divvy — 7 operation(s) for invoices.
  name: Divvy Invoices API
  slug: divvy-invoices-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The mfa API from Divvy — 6 operation(s) for mfa.
  name: Divvy Mfa API
  slug: divvy-mfa-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The network API from Divvy — 5 operation(s) for network.
  name: Divvy Network API
  slug: divvy-network-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The organization-users API from Divvy — 4 operation(s) for organization-users.
  name: Divvy Organization Users API
  slug: divvy-organization-users-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The organizations API from Divvy — 5 operation(s) for organizations.
  name: Divvy Organizations API
  slug: divvy-organizations-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The partner API from Divvy — 11 operation(s) for partner.
  name: Divvy Partner API
  slug: divvy-partner-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The payment-terms API from Divvy — 2 operation(s) for payment-terms.
  name: Divvy Payment Terms API
  slug: divvy-payment-terms-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The payments API from Divvy — 10 operation(s) for payments.
  name: Divvy Payments API
  slug: divvy-payments-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The receivable-payments API from Divvy — 2 operation(s) for receivable-payments.
  name: Divvy Receivable Payments API
  slug: divvy-receivable-payments-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The recurring-invoices API from Divvy — 4 operation(s) for recurring-invoices.
  name: Divvy Recurring Invoices API
  slug: divvy-recurring-invoices-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The recurringbills API from Divvy — 4 operation(s) for recurringbills.
  name: Divvy Recurringbills API
  slug: divvy-recurringbills-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The reimbursements API from Divvy — 6 operation(s) for reimbursements.
  name: Divvy Reimbursements API
  slug: divvy-reimbursements-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The reports API from Divvy — 1 operation(s) for reports.
  name: Divvy Reports API
  slug: divvy-reports-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The risk-verifications API from Divvy — 2 operation(s) for risk-verifications.
  name: Divvy Risk Verifications API
  slug: divvy-risk-verifications-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The roles API from Divvy — 2 operation(s) for roles.
  name: Divvy Roles API
  slug: divvy-roles-api
- baseURL: https://gateway.stage.bill.com/connect-events
  baseurl_source: spec
  description: The subscriptions API from Divvy — 4 operation(s) for subscriptions.
  name: Divvy Subscriptions API
  slug: divvy-subscriptions-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The transactions API from Divvy — 8 operation(s) for transactions.
  name: Divvy Transactions API
  slug: divvy-transactions-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The users API from Divvy — 3 operation(s) for users.
  name: Divvy Users API
  slug: divvy-users-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The vendor-credits API from Divvy — 5 operation(s) for vendor-credits.
  name: Divvy Vendor Credits API
  slug: divvy-vendor-credits-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The vendors API from Divvy — 8 operation(s) for vendors.
  name: Divvy Vendors API
  slug: divvy-vendors-api
artifact_total: 136
asyncapis:
- description: Outbound webhook event notifications delivered by the BILL v3 API Platform to subscriber `notificationUrl` endpoints. Subscribers register through the BILL v3 webhook subscription endpoints; BILL POST
  name: BILL Webhooks
  slug: bill-webhooks-asyncapi
collections:
- collection_type: open
  name: BILL v3 Authentication API
  slug: open-bill-authentication-api
- collection_type: open
  name: BILL v3 Authentication Bills API
  slug: open-bill-bills-api
- collection_type: open
  name: BILL v3 Authentication Customers API
  slug: open-bill-customers-api
- collection_type: open
  name: BILL v3 Authentication Funding Accounts API
  slug: open-bill-funding-accounts-api
- collection_type: open
  name: BILL v3 Authentication Invoices API
  slug: open-bill-invoices-api
- collection_type: open
  name: BILL v3 Authentication Organizations API
  slug: open-bill-organizations-api
- collection_type: open
  name: BILL v3 Authentication Payments API
  slug: open-bill-payments-api
- collection_type: open
  name: BILL v3 Authentication Vendors API
  slug: open-bill-vendors-api
- collection_type: open
  name: BILL v3 Authentication Webhooks API
  slug: open-bill-webhooks-api
- collection_type: open
  name: BILL v3 API
  slug: open-bill
common:
- group: commercial
  href: https://artifacts.apis.io/bill/plans/bill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bill-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bill/capabilities/bill-capability-edges.yml
  title: BILL Business Capability Map
  type: CapabilityMap
  url: capabilities/bill-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bill.com/blog
- group: design
  title: ''
  type: Webhooks
  url: https://developer.bill.com/docs/webhooks
- group: start
  title: ''
  type: Sandbox
  url: https://developer.bill.com/docs/sandbox-bank-account-setup
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.bill.com/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bill.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bill.com/legal/terms-of-service
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bill.com/docs/get-started-in-production
- group: agent
  href: https://artifacts.apis.io/bill/agentic-access/bill-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bill-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bill/security/bill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bill-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bill/authentication/bill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bill-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bill.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bill.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bill.com/docs/home
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bill.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bill.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.bill.com/Signup
- group: operate
  title: ''
  type: Support
  url: https://developersupport.bill.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bill-com
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.bill.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/bill/terms/bill-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bill-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bill/privacy/bill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bill/eligibility/bill-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bill-eligibility.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bill.com/docs/spend-expense-api
created: '2026-05-11'
description: BILL (formerly Bill.com) is a cloud-based financial operations platform for small and midsize businesses that automates accounts payable, accounts receivable, and spend & expense management. The BILL API Platform exposes these workflows through the BILL v3 REST API and embeddable BILL Elements UI components, enabling partners and ERPs to integrate bill capture, approvals, payments, and real-time event notifications via webhooks. The API uses session-based authentication with API keys and developer keys against production and sandbox gateways.
finops:
- has_sources: true
  method: derived
  name: BILL Finops
  primary_unit: user
  service_category: ''
  slug: bill-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bill.png
json_schemas:
- name: APCardResponseDto
  property_count: 7
  slug: divvy-apcard-response-dto
- name: AttachmentResponseDto
  property_count: 4
  slug: divvy-attachment-response-dto
- name: BillApprovalPolicyRequestDto
  property_count: 3
  slug: divvy-bill-approval-policy-request-dto
- name: BillApprovalPolicyResponseDto
  property_count: 5
  slug: divvy-bill-approval-policy-response-dto
- name: BillApproveDenyActionRequestDto
  property_count: 3
  slug: divvy-bill-approve-deny-action-request-dto
- name: BillCreateRequestDto
  property_count: 12
  slug: divvy-bill-create-request-dto
- name: BillReadResponseDto
  property_count: 27
  slug: divvy-bill-read-response-dto
- name: BillResponseDto
  property_count: 24
  slug: divvy-bill-response-dto
- name: BillUpdateRequestDto
  property_count: 12
  slug: divvy-bill-update-request-dto
- name: BillWithoutApproversResponseDto
  property_count: 23
  slug: divvy-bill-without-approvers-response-dto
- name: BudgetCreateDto
  property_count: 21
  slug: divvy-budget-create-dto
- name: CardAccountResponseDto
  property_count: 13
  slug: divvy-card-account-response-dto
- name: CardPanTokenResponseDto
  property_count: 1
  slug: divvy-card-pan-token-response-dto
- name: CardResponseDto
  property_count: 19
  slug: divvy-card-response-dto
- name: ClassificationAccountingClassResponseDto
  property_count: 8
  slug: divvy-classification-accounting-class-response-dto
- name: ClassificationChartOfAccountsResponseDto
  property_count: 8
  slug: divvy-classification-chart-of-accounts-response-dto
- name: ClassificationItemResponseDto
  property_count: 16
  slug: divvy-classification-item-response-dto
- name: CreateCardRequestDto
  property_count: 7
  slug: divvy-create-card-request-dto
- name: CreateClassificationItemRequestDto
  property_count: 12
  slug: divvy-create-classification-item-request-dto
- name: CreateCreditMemoRequestDto
  property_count: 9
  slug: divvy-create-credit-memo-request-dto
- name: CreateCustomFieldRequestDto
  property_count: 10
  slug: divvy-create-custom-field-request-dto
- name: CreateCustomFieldValueRequestDto
  property_count: 1
  slug: divvy-create-custom-field-value-request-dto
- name: CreateCustomerBankAccountRequestDto
  property_count: 6
  slug: divvy-create-customer-bank-account-request-dto
- name: CreditMemoResponseDto
  property_count: 18
  slug: divvy-credit-memo-response-dto
- name: CreditMemoWithUsageResponseDto
  property_count: 19
  slug: divvy-credit-memo-with-usage-response-dto
- name: CustomFieldResponseDto
  property_count: 16
  slug: divvy-custom-field-response-dto
- name: CustomFieldValueResponseDto
  property_count: 4
  slug: divvy-custom-field-value-response-dto
- name: CustomerBankAccountResponseDto
  property_count: 11
  slug: divvy-customer-bank-account-response-dto
- name: CustomerContactResponseDto
  property_count: 11
  slug: divvy-customer-contact-response-dto
- name: CustomerCreateRequestDto
  property_count: 13
  slug: divvy-customer-create-request-dto
- name: CustomerResponseDto
  property_count: 20
  slug: divvy-customer-response-dto
- name: CustomerUpdateRequestDto
  property_count: 13
  slug: divvy-customer-update-request-dto
- name: DeleteCustomFieldValuesRequestDto
  property_count: 1
  slug: divvy-delete-custom-field-values-request-dto
- name: DocumentCreateResponseDto
  property_count: 1
  slug: divvy-document-create-response-dto
- name: DocumentResponseDto
  property_count: 6
  slug: divvy-document-response-dto
- name: DocumentUploadStatusResponseDto
  property_count: 4
  slug: divvy-document-upload-status-response-dto
- name: EventDto
  property_count: 7
  slug: divvy-event-dto
- name: ExportDownloadLinkResponseDto
  property_count: 1
  slug: divvy-export-download-link-response-dto
- name: HealthCheckDto
  property_count: 1
  slug: divvy-health-check-dto
- name: InvoiceReplaceRequestDto
  property_count: 14
  slug: divvy-invoice-replace-request-dto
- name: InvoiceResponseDto
  property_count: 28
  slug: divvy-invoice-response-dto
- name: ListAllOrganizationsResponseDto
  property_count: 3
  slug: divvy-list-all-organizations-response-dto
- name: ListAttachmentResponseDto
  property_count: 3
  slug: divvy-list-attachment-response-dto
- name: ListBillUserApprovalsResponseDto
  property_count: 1
  slug: divvy-list-bill-user-approvals-response-dto
- name: ListDocumentResponseDto
  property_count: 3
  slug: divvy-list-document-response-dto
- name: ListExportResponseDto
  property_count: 3
  slug: divvy-list-export-response-dto
- name: LoginRequestDto
  property_count: 7
  slug: divvy-login-request-dto
- name: LoginResponseDto
  property_count: 4
  slug: divvy-login-response-dto
- name: MfaChallengeValidateRequestDto
  property_count: 5
  slug: divvy-mfa-challenge-validate-request-dto
- name: OrganizationBankAccountCreateRequestDto
  property_count: 8
  slug: divvy-organization-bank-account-create-request-dto
- name: OrganizationBankAccountResponseDto
  property_count: 15
  slug: divvy-organization-bank-account-response-dto
- name: OrganizationBankAccountUpdateRequestDto
  property_count: 6
  slug: divvy-organization-bank-account-update-request-dto
- name: OrganizationBankAccountUserResponseDto
  property_count: 7
  slug: divvy-organization-bank-account-user-response-dto
- name: PaginatedCardsResponseDto
  property_count: 3
  slug: divvy-paginated-cards-response-dto
- name: PaymentRequestDto
  property_count: 12
  slug: divvy-payment-request-dto
- name: PaymentResponseDto
  property_count: 28
  slug: divvy-payment-response-dto
- name: RecordPaymentResponseDto
  property_count: 24
  slug: divvy-record-payment-response-dto
- name: ReplaceCreditMemoRequestDto
  property_count: 9
  slug: divvy-replace-credit-memo-request-dto
- name: ReplaceCreditMemoWithIdRequestDto
  property_count: 10
  slug: divvy-replace-credit-memo-with-id-request-dto
- name: SendTestEventRequestDto
  property_count: 12
  slug: divvy-send-test-event-request-dto
- name: SessionInfoResponseDto
  property_count: 4
  slug: divvy-session-info-response-dto
- name: StatusDto
  property_count: 1
  slug: divvy-status-dto
- name: SubscriptionRequestDto
  property_count: 4
  slug: divvy-subscription-request-dto
- name: SubscriptionResponseDto
  property_count: 8
  slug: divvy-subscription-response-dto
- name: SubscriptionUpdateRequestDto
  property_count: 4
  slug: divvy-subscription-update-request-dto
- name: SubscriptionWithSecurityKeyResponseDto
  property_count: 9
  slug: divvy-subscription-with-security-key-response-dto
- name: TransactionResponseDto
  property_count: 54
  slug: divvy-transaction-response-dto
- name: UpdateCardRequestDto
  property_count: 7
  slug: divvy-update-card-request-dto
- name: UpdateClassificationItemRequestDto
  property_count: 12
  slug: divvy-update-classification-item-request-dto
- name: UpdateClassificationItemWithIdRequestDto
  property_count: 13
  slug: divvy-update-classification-item-with-id-request-dto
- name: UpdateCreditMemoRequestDto
  property_count: 9
  slug: divvy-update-credit-memo-request-dto
- name: UpdateCustomFieldRequestDto
  property_count: 8
  slug: divvy-update-custom-field-request-dto
layout: provider
modified: '2026-05-30'
name: BILL
nav: Providers
network: true
overview: 'BILL publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including v3 API, Authentication API, Bills API, and 43 more. Tagged areas include Accounts Payable, Accounts Receivable, Spend Management, Expense Management, and Payments.


  The BILL catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  BILL''s developer surface includes engineering blog, sandbox, changelog, getting-started guide, authentication, documentation, API reference, and 18 more developer resources.'
plans:
- name: BILL Plans Pricing
  plan_count: 7
  slug: bill-plans-pricing
- name: BILL Price Estimates
  plan_count: 0
  slug: bill-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: BILL — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: bill-asyncapi-spectral-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.5
  coverage:
    artifact_dirs: 27
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 13.6
    contract_quality: 66.0
    developer_ergonomics: 67.4
    discoverability: 55.4
    operational_transparency: 21.4
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 79.5
      total: 44
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bill/bill-2026-06-20T173240.png
security:
- kind: authentication
  name: BILL Authentication
  slug: bill-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BILL Domain Security
  slug: bill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bill
tags:
- Accounts Payable
- Accounts Receivable
- Spend Management
- Expense Management
- Payments
- Bill Pay
- Financial Operations
- Fintech
- Accounting
- Corporate Cards
- Bills
website: https://www.bill.com
---
