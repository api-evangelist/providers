---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 206
  human_in_the_loop: 0
  name: Divvy Agentic Access
  operation_count: 325
  slug: divvy-agentic-access
  summary_line: 325 operations · 206 acting
api_count: 2
apis:
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The attachments API from Divvy — 4 operation(s) for attachments.
  name: Divvy Attachments API
  phrasing_intents:
  - id: listCustomerAttachments
    intent: List a customer's uploaded attachments
    question: Which files have been uploaded for a customer?
  - id: createCustomerAttachment
    intent: Upload a file to a customer
    question: How do I attach a file to a customer record?
  - id: listInvoiceAttachments
    intent: List an invoice's attachments
    question: Which files are attached to an invoice?
  - id: createInvoiceAttachment
    intent: Upload a file to an invoice
    question: How do I attach a file to an invoice?
  - id: listVendorAttachments
    intent: List a vendor's attachments
    question: Which files have been uploaded for a vendor?
  - id: createVendorAttachment
    intent: Upload a file to a vendor
    question: How do I attach a file to a vendor record?
  - id: getAttachment
    intent: Get an attachment's details
    question: How do I download an attachment I uploaded?
  - id: deleteAttachment
    intent: Delete an attachment
    question: Can I delete an attachment I uploaded?
  phrasing_ops: 8
  slug: divvy-attachments-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The authentication API from Divvy — 4 operation(s) for authentication.
  name: Divvy Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to the BILL developer account
    question: How do I get an API session ID to call the BILL developer API?
  - id: listAllOrganizations
    intent: List organizations I can access
    question: Which organizations can my current API session access?
  - id: getSessionInfo
    intent: Get my current API session details
    question: Which organization and user is my current API session signed in as?
  - id: logout
    intent: Log out of the BILL developer account
    question: How do I end my current API session and sign out?
  phrasing_ops: 4
  slug: divvy-authentication-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The bill-approvals API from Divvy — 4 operation(s) for bill-approvals.
  name: Divvy Bill Approvals API
  phrasing_intents:
  - id: billApproveDenyActions
    intent: Approve or deny bills in bulk
    question: How do I approve several bills in one request?
  - id: listBillUserApprovals
    intent: List bills pending my approval
    question: Which bills are waiting on me to approve them?
  - id: listBillApprovalPolicies
    intent: List bill approval policies
    question: What bill approval policies are configured?
  - id: createBillApprovalPolicy
    intent: Create a bill approval policy
    question: How do I require approval for bills over a certain amount?
  - id: updateBillApprovalPolicy
    intent: Update a bill approval policy
    question: Can I change the approvers on an existing bill approval policy?
  - id: deletePolicy
    intent: Delete a bill approval policy
    question: Can I delete a bill approval policy I no longer use?
  phrasing_ops: 6
  slug: divvy-bill-approvals-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The bills API from Divvy — 6 operation(s) for bills.
  name: Divvy Bills API
  phrasing_intents:
  - id: listBills
    intent: List bills
    question: Which bills have I entered into BILL?
  - id: createBill
    intent: Create a bill
    question: How do I enter a new bill from a vendor?
  - id: createBulkBills
    intent: Create many bills at once
    question: Can I create up to 100 bills in one request?
  - id: recordPayment
    intent: Record an offline payment to a vendor
    question: How do I record a payment made outside BILL?
  - id: getBill
    intent: Get a bill
    question: What are the details of one bill?
  - id: replaceBill
    intent: Replace a bill's line items
    question: How do I change the number of line items on a bill?
  - id: updateBill
    intent: Update a bill's line item details
    question: Can I change the amount on a single line item?
  - id: archiveBill
    intent: Archive a bill
    question: How do I archive a bill I no longer need?
  phrasing_ops: 9
  slug: divvy-bills-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The budgets API from Divvy — 5 operation(s) for budgets.
  name: Divvy Budgets API
  phrasing_intents:
  - id: listBudgets
    intent: List spend budgets
    question: Which budgets are set up for spend tracking?
  - id: createBudget
    intent: Create a spend budget
    question: How do I cap spending for a team or project?
  - id: getBudget
    intent: Get a budget's details
    question: What are the limits and members of a specific budget?
  - id: deleteBudget
    intent: Delete a budget
    question: Can a deleted budget be restored?
  - id: updateBudget
    intent: Update a budget's limits or settings
    question: Can I change a budget's recurring limit?
  - id: listBudgetMembers
    intent: List users on a budget
    question: Who are the members of a budget?
  - id: upsertBulkBudgetUsers
    intent: Add or update many budget members at once
    question: How do I bulk add several users to a budget?
  - id: getBudgetMember
    intent: Get a budget member's details
    question: What limit is set on a specific user in a budget?
  phrasing_ops: 10
  slug: divvy-budgets-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The cards API from Divvy — 5 operation(s) for cards.
  name: Divvy Cards API
  phrasing_intents:
  - id: listCards
    intent: List spend cards
    question: Which vendor cards have been issued?
  - id: createBudgetCard
    intent: Create a vendor card
    question: How do I issue a new card to a vendor?
  - id: getCard
    intent: Get a vendor card
    question: What are the details of a particular vendor card?
  - id: deleteCard
    intent: Delete a vendor card
    question: Can I permanently remove a vendor card?
  - id: updateCard
    intent: Update a vendor card
    question: How do I change the name or limit on a corporate card?
  - id: freezeCard
    intent: Freeze a vendor card
    question: How do I stop a vendor card from being used?
  - id: getPanJWT
    intent: Get a PAN JWT token for a card
    question: How do I get the card number for a vendor card?
  - id: unfreezeCard
    intent: Unfreeze a vendor card
    question: How do I reactivate a frozen vendor card?
  phrasing_ops: 8
  slug: divvy-cards-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The classifications API from Divvy — 49 operation(s) for classifications.
  name: Divvy Classifications API
  phrasing_intents:
  - id: listClassificationAccountingClasses
    intent: List accounting classes
    question: What accounting classes are set up for our chart of accounts?
  - id: createClassificationAccountingClass
    intent: Create an accounting class
    question: How do I add a new accounting class for tracking?
  - id: bulkCreateClassificationAccountingClass
    intent: Create many accounting classes at once
    question: Can I create up to 50 accounting classes in one request?
  - id: bulkUpdateClassificationAccountingClass
    intent: Update many accounting classes at once
    question: Can I edit several accounting classes in one request?
  - id: bulkArchiveClassificationAccountingClass
    intent: Archive many accounting classes at once
    question: How do I archive several accounting classes together?
  - id: bulkRestoreClassificationAccountingClass
    intent: Restore many accounting classes at once
    question: Can I bring back several archived accounting classes together?
  - id: getClassificationAccountingClass
    intent: Get an accounting class
    question: What are the details of one accounting class?
  - id: updateClassificationAccountingClass
    intent: Update an accounting class
    question: How do I rename an existing accounting class?
  phrasing_ops: 70
  slug: divvy-classifications-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The credit-memos API from Divvy — 7 operation(s) for credit-memos.
  name: Divvy Credit Memos API
  phrasing_intents:
  - id: listCreditMemos
    intent: List credit memos
    question: Which credit memos have been issued to customers?
  - id: createCreditMemo
    intent: Issue a credit memo
    question: How do I issue a credit memo to a customer?
  - id: bulkReplaceCreditMemo
    intent: Replace line items across credit memos
    question: Can I change the line items on several credit memos in one request?
  - id: bulkCreateCreditMemo
    intent: Create many credit memos at once
    question: Can I create up to 50 credit memos in a single request?
  - id: bulkUpdateCreditMemo
    intent: Update line items on several credit memos
    question: Can I change the amount or quantity on several credit memos at once?
  - id: bulkArchiveCreditMemo
    intent: Archive several credit memos
    question: Can I archive multiple credit memos at once?
  - id: bulkRestoreCreditMemo
    intent: Restore several credit memos
    question: Can I restore several archived credit memos at once?
  - id: getCreditMemo
    intent: Get a credit memo
    question: What are the details of one credit memo?
  phrasing_ops: 12
  slug: divvy-credit-memos-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The custom-fields API from Divvy — 4 operation(s) for custom-fields.
  name: Divvy Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields for spend
    question: What custom fields are defined for my spend transactions?
  - id: createCustomField
    intent: Create a custom field for spend
    question: How do I add a custom field to spend transactions?
  - id: getCustomField
    intent: Get a custom field
    question: What values and settings does a custom field have?
  - id: deleteCustomField
    intent: Delete a custom field
    question: Can I delete a custom field I no longer use?
  - id: updateCustomField
    intent: Update a custom field
    question: How do I rename an existing custom field?
  - id: listCustomFieldValues
    intent: List values of a custom field
    question: What values are defined for a custom field?
  - id: createCustomFieldValues
    intent: Add values to a custom field
    question: How do I add new values to an existing custom field?
  - id: deleteCustomFieldValue
    intent: Delete values from a custom field
    question: Can I remove a value from a custom field?
  phrasing_ops: 9
  slug: divvy-custom-fields-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The customers API from Divvy — 12 operation(s) for customers.
  name: Divvy Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Which customers have been set up in BILL?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to BILL?
  - id: getCustomer
    intent: Get a customer
    question: What are the details of a specific customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or phone number?
  - id: archiveCustomer
    intent: Archive a customer
    question: How do I archive a customer?
  - id: listCustomerBankAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts are on file for a customer?
  - id: createCustomerBankAccount
    intent: Add a bank account to a customer
    question: How do I add a bank account so I can charge a customer?
  - id: getCustomerBankAccount
    intent: Get a customer bank account
    question: What are the details of one customer bank account?
  phrasing_ops: 18
  slug: divvy-customers-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The documents API from Divvy — 3 operation(s) for documents.
  name: Divvy Documents API
  phrasing_intents:
  - id: listDocuments
    intent: List documents attached to a bill
    question: Which files have been uploaded to a particular bill?
  - id: createBillDocument
    intent: Upload a document to a bill
    question: How do I attach a scanned copy of an invoice to a bill?
  - id: uploadStatus
    intent: Check whether a document upload is done
    question: Has the document upload I started finished yet?
  - id: getDocument
    intent: Get details of a bill document
    question: Where do I get the download link for a document on a bill?
  phrasing_ops: 4
  slug: divvy-documents-api
- baseURL: https://gateway.stage.bill.com/connect-events
  baseurl_source: spec
  description: The events API from Divvy — 3 operation(s) for events.
  name: Divvy Events API
  phrasing_intents:
  - id: getEventCatalog
    intent: List the events I can subscribe to
    question: Which events can I subscribe to for webhooks?
  - id: getEventsForSubscription
    intent: List events sent to a webhook subscription
    question: Did my webhook subscription receive a particular event?
  - id: resendEvent
    intent: Resend a webhook event
    question: How do I resend a failed webhook notification?
  phrasing_ops: 3
  slug: divvy-events-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The exports API from Divvy — 2 operation(s) for exports.
  name: Divvy Exports API
  phrasing_intents:
  - id: listExports
    intent: List exported records
    question: Which BILL records have been exported, like vendors, customers, bills and invoices?
  - id: getDownloadLink
    intent: Get a download URL for an export
    question: How do I download a file from an export I requested?
  phrasing_ops: 2
  slug: divvy-exports-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The funding-accounts API from Divvy — 13 operation(s) for funding-accounts.
  name: Divvy Funding Accounts API
  phrasing_intents:
  - id: listPayableAPCards
    intent: List AP Cards
    question: Which AP Cards can I pay bills with?
  - id: listBankAccounts
    intent: List bank accounts
    question: Which bank accounts hold my organization's funds?
  - id: createBankAccount
    intent: Create a bank account
    question: How do I add a new bank account for paying bills?
  - id: listBankAccountUsers
    intent: List users on bank accounts
    question: Who is allowed to pay from each bank account?
  - id: nominateBankAccountUser
    intent: Nominate a user for a bank account
    question: How do I let a user pay from a bank account?
  - id: archiveBankAccountUser
    intent: Archive a bank account user
    question: How do I revoke a user's access to a bank account?
  - id: getBankAccount
    intent: Get a bank account
    question: What are the details of one bank account?
  - id: updateBankAccount
    intent: Update a bank account
    question: Can I change the name on an existing bank account?
  phrasing_ops: 15
  slug: divvy-funding-accounts-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  conformant_ops: 1
  description: The health API from Divvy — 1 operation(s) for health.
  name: Divvy Health API
  phrasing_intents:
  - id: getHealthCheck
    intent: Check application health
    question: Is the BILL app up and responding?
  phrasing_ops: 1
  slug: divvy-health-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The invoices API from Divvy — 7 operation(s) for invoices.
  name: Divvy Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I sent to a customer?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  - id: recordInvoice
    intent: Record an offline payment
    question: How do I record a payment received outside the system?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of one invoice?
  - id: replaceInvoice
    intent: Replace an invoice's line items
    question: How do I overwrite all the line items on an invoice?
  - id: updateInvoice
    intent: Update an invoice line item
    question: How do I change the amount on an invoice line item?
  - id: archiveInvoice
    intent: Archive an invoice
    question: How do I archive an invoice?
  - id: sendInvoice
    intent: Email an invoice to a customer
    question: How do I email an invoice to a customer?
  phrasing_ops: 10
  slug: divvy-invoices-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The mfa API from Divvy — 6 operation(s) for mfa.
  name: Divvy Mfa API
  phrasing_intents:
  - id: generateChallenge
    intent: Start an MFA sign-in challenge
    question: How do I get a six-digit code to sign in with MFA?
  - id: validateChallenge
    intent: Validate an MFA sign-in challenge
    question: How do I finish signing in after receiving the MFA code?
  - id: listMfaPhones
    intent: List MFA phone numbers on file
    question: Which phone numbers are registered for MFA sign-in?
  - id: setup
    intent: Register a phone for MFA setup
    question: How do I add a phone number for MFA setup?
  - id: validate
    intent: Validate a phone number for MFA setup
    question: How do I finish setting up MFA by validating the phone number I just registered?
  - id: stepUpSession
    intent: Make the current session MFA trusted
    question: Can I make my current API session MFA trusted after signing in?
  phrasing_ops: 6
  slug: divvy-mfa-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The network API from Divvy — 5 operation(s) for network.
  name: Divvy Network API
  phrasing_intents:
  - id: search
    intent: Search the BILL Network for an organization
    question: How do I find a vendor or customer in the BILL Network by name?
  - id: acceptInvitation
    intent: Accept a network connection request
    question: How do I accept a connection request a vendor sent me?
  - id: getCustomerInvitation
    intent: Check a customer connection request
    question: Has the customer accepted my connection request?
  - id: createCustomerInvitation
    intent: Send a connection request to a customer
    question: How do I invite a customer to connect over the BILL Network?
  - id: deleteCustomerInvitation
    intent: Delete a customer connection request
    question: How do I cancel a pending connection request to a customer?
  - id: getVendorInvitation
    intent: Check a vendor connection request
    question: Has the vendor accepted my connection request?
  - id: createVendorInvitation
    intent: Send a network connection request to a vendor
    question: How do I invite a vendor to connect through the BILL Network?
  - id: deleteVendorInvitation
    intent: Cancel or delete a vendor connection request
    question: Can I cancel a pending vendor connection request before the vendor accepts it?
  phrasing_ops: 9
  slug: divvy-network-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The organization-users API from Divvy — 4 operation(s) for organization-users.
  name: Divvy Organization Users API
  phrasing_intents:
  - id: listOrganizationUsers
    intent: List users in the organization
    question: Who are the users in our BILL organization?
  - id: createOrganizationUser
    intent: Add a new user to the organization
    question: How do I invite a new person to our BILL organization?
  - id: getOrganizationUser
    intent: Get a user's details
    question: What role and status does a specific user have?
  - id: updateOrganizationUser
    intent: Change a user's role or name
    question: Can I change an existing user's role?
  - id: archiveOrganizationUser
    intent: Archive a user
    question: How do I deactivate a user without deleting them?
  - id: restoreOrganizationUser
    intent: Restore an archived user
    question: Can I bring back a user I archived by mistake?
  phrasing_ops: 6
  slug: divvy-organization-users-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The organizations API from Divvy — 5 operation(s) for organizations.
  name: Divvy Organizations API
  phrasing_intents:
  - id: listIndustries
    intent: List industries available for an organization
    question: Which industries can I set on an organization?
  - id: getOrganization
    intent: Get an organization's details
    question: What are the details of a BILL organization?
  - id: updateOrganization
    intent: Update an organization's details
    question: How do I change an organization's name or phone number?
  - id: listBillingStatements
    intent: List an organization's billing statements
    question: What billing statements has my organization received?
  - id: getBillingStatementDetail
    intent: Get a billing statement's details
    question: How do I see the line items on a billing statement?
  - id: getPricePlan
    intent: Get an organization's price plan
    question: What subscription and additional charges does my organization have?
  phrasing_ops: 6
  slug: divvy-organizations-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The partner API from Divvy — 11 operation(s) for partner.
  name: Divvy Partner API
  phrasing_intents:
  - id: partnerLogin
    intent: Sign in to the partner account
    question: How do I get a session ID to call the partner API?
  - id: loginAsUser
    intent: Sign in to an organization as a user
    question: Can I sign in to a child organization as one of its users?
  - id: listPartnerOrganizations
    intent: List organizations created as a partner
    question: Which organizations have I created as a partner?
  - id: createOrganization
    intent: Create a new organization
    question: How do I create a new organization for a customer?
  - id: updateOrgPartnerPricePlan
    intent: Change an organization's price plan
    question: Can I change the price plan of an organization I created?
  - id: createPhone
    intent: Add a phone for risk verification
    question: How do I add a phone number so risk verification can start?
  - id: listPartnerUserRoles
    intent: List user roles in an organization
    question: What user roles exist in an organization?
  - id: getPartnerUserRole
    intent: Get a user role
    question: What permissions does a particular user role grant?
  phrasing_ops: 14
  slug: divvy-partner-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The payment-terms API from Divvy — 2 operation(s) for payment-terms.
  name: Divvy Payment Terms API
  phrasing_intents:
  - id: listPaymentTerms
    intent: List payment terms
    question: What payment terms are set up for my organization?
  - id: createPaymentTerm
    intent: Create a payment term
    question: How do I add a new payment term like Net 30?
  - id: getPaymentTerm
    intent: Get a payment term
    question: How many days are in a specific payment term?
  - id: updatePaymentTerm
    intent: Update a payment term
    question: Can I change the days due on an existing payment term?
  phrasing_ops: 4
  slug: divvy-payment-terms-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The payments API from Divvy — 10 operation(s) for payments.
  name: Divvy Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments
    question: Which payments have I made recently?
  - id: createPayment
    intent: Pay a single bill
    question: How do I pay a single vendor bill?
  - id: createBulkPayment
    intent: Pay up to 50 vendor bills in one request
    question: How do I pay several vendor bills with one request?
  - id: getExchangeRate
    intent: Get the exchange rate for a payment
    question: What is the current exchange rate for paying a foreign vendor?
  - id: getExchangeRates
    intent: Get exchange rates for many vendors
    question: Can I get exchange rates for several international vendors at once?
  - id: createMassPayment
    intent: Pay up to 2000 bills without waiting for a result
    question: How do I pay thousands of vendor bills asynchronously without waiting for each?
  - id: getMassPayment
    intent: Check a mass payment batch
    question: Has my mass payment batch finished processing?
  - id: listPaymentOptions
    intent: See how a vendor can be paid
    question: What payment methods does a vendor accept for a given amount?
  phrasing_ops: 12
  slug: divvy-payments-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The receivable-payments API from Divvy — 2 operation(s) for receivable-payments.
  name: Divvy Receivable Payments API
  phrasing_intents:
  - id: listReceivablePayments
    intent: List received payments
    question: Which payments have I received on my invoices?
  - id: chargeCustomer
    intent: Charge a customer for invoices
    question: How do I collect payment from a customer for several invoices?
  - id: getReceivablePayment
    intent: Get a received payment
    question: What are the details of one payment I received?
  phrasing_ops: 3
  slug: divvy-receivable-payments-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The recurring-invoices API from Divvy — 4 operation(s) for recurring-invoices.
  name: Divvy Recurring Invoices API
  phrasing_intents:
  - id: listRecurringInvoices
    intent: List recurring invoices
    question: Which recurring invoices have I set up?
  - id: createRecurringInvoice
    intent: Create a recurring invoice
    question: How do I bill a customer on a recurring schedule?
  - id: getRecurringInvoice
    intent: Get a recurring invoice
    question: What schedule and line items does a recurring invoice have?
  - id: replaceRecurringInvoice
    intent: Replace a recurring invoice's line items
    question: How do I change the line items on a recurring invoice?
  - id: updateRecurringInvoice
    intent: Update a recurring invoice line item
    question: Can I change the amount on one line of a recurring invoice?
  - id: archiveRecurringInvoice
    intent: Archive a recurring invoice
    question: How do I stop billing a customer on a recurring schedule?
  - id: restoreRecurringInvoice
    intent: Restore an archived recurring invoice
    question: Can I bring back a recurring invoice I archived?
  phrasing_ops: 7
  slug: divvy-recurring-invoices-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The recurringbills API from Divvy — 4 operation(s) for recurringbills.
  name: Divvy Recurringbills API
  phrasing_intents:
  - id: listRecurringBills
    intent: List recurring bills
    question: Which bills are set up to repeat on a schedule?
  - id: createRecurringBill
    intent: Create a recurring bill
    question: How do I set up a recurring vendor bill?
  - id: getRecurringBill
    intent: Get a recurring bill
    question: What vendor and schedule does a recurring bill have?
  - id: replaceRecurringBill
    intent: Replace a recurring bill's line items
    question: How do I change the number of line items on a recurring bill?
  - id: updateRecurringBill
    intent: Update a recurring bill line item
    question: Can I change just the amount on one line item of a recurring bill?
  - id: archiveRecurringBill
    intent: Archive a recurring bill
    question: How do I stop a recurring bill from creating future bills?
  - id: restoreRecurringBill
    intent: Restore an archived recurring bill
    question: Can I bring back a recurring bill I archived?
  phrasing_ops: 7
  slug: divvy-recurringbills-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The reimbursements API from Divvy — 6 operation(s) for reimbursements.
  name: Divvy Reimbursements API
  phrasing_intents:
  - id: listReimbursements
    intent: List employee reimbursements
    question: Which employee reimbursements have been processed?
  - id: createReimbursement
    intent: Reimburse an employee expense
    question: How do I reimburse an employee for a business expense?
  - id: createImageUploadUrl
    intent: Create a receipt upload URL
    question: How do I upload a receipt image for a reimbursement?
  - id: getReimbursement
    intent: Get a reimbursement
    question: What are the details of a specific reimbursement?
  - id: deleteReimbursement
    intent: Delete a reimbursement
    question: Can I delete a reimbursement I already created?
  - id: updateReimbursement
    intent: Update a reimbursement
    question: Can I change the amount or merchant on an existing reimbursement?
  - id: approveOrDenyReimbursement
    intent: Approve or deny a reimbursement
    question: How do I approve or deny an employee's reimbursement request?
  - id: addReimbursementReceipt
    intent: Add a receipt to a reimbursement
    question: How do I attach a receipt image to an existing reimbursement?
  phrasing_ops: 9
  slug: divvy-reimbursements-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The reports API from Divvy — 1 operation(s) for reports.
  name: Divvy Reports API
  phrasing_intents:
  - id: getVendorAuditTrail
    intent: Get the audit trail for a vendor
    question: Who changed a vendor's details and when?
  phrasing_ops: 1
  slug: divvy-reports-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The risk-verifications API from Divvy — 2 operation(s) for risk-verifications.
  name: Divvy Risk Verifications API
  phrasing_intents:
  - id: getRiskVerifications
    intent: Get risk verification details for an organization
    question: What risk verification has been run on my organization?
  - id: initiateRiskVerifications
    intent: Start a risk verification for an organization
    question: How do I start a risk verification for my organization?
  - id: getRiskVerificationPhone
    intent: Check whether a phone number is linked for risk verification
    question: Has a phone number been added for the signed-in user?
  - id: createRiskVerificationPhone
    intent: Add a phone number for risk verification
    question: How do I add a phone number so I can start risk verification?
  phrasing_ops: 4
  slug: divvy-risk-verifications-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The roles API from Divvy — 2 operation(s) for roles.
  name: Divvy Roles API
  phrasing_intents:
  - id: listOrganizationUserRoles
    intent: List user roles
    question: What user roles exist in my organization?
  - id: getOrganizationUserRole
    intent: Get a user role
    question: What permissions does a particular user role grant?
  phrasing_ops: 2
  slug: divvy-roles-api
- baseURL: https://gateway.stage.bill.com/connect-events
  baseurl_source: spec
  description: The subscriptions API from Divvy — 4 operation(s) for subscriptions.
  name: Divvy Subscriptions API
  phrasing_intents:
  - id: getAllSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions have I created?
  - id: createSubscription
    intent: Subscribe to BILL events
    question: How do I get notified when a bill is created?
  - id: getSubscription
    intent: Get a webhook subscription
    question: What events is a particular subscription listening for?
  - id: replaceSubscription
    intent: Replace a subscription's events
    question: How do I swap one event for another in a subscription?
  - id: deleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop receiving notifications for a subscription?
  - id: updateSubscription
    intent: Patch a subscription's details
    question: Can I change just the notification URL of a subscription?
  - id: createNewSecurityKey
    intent: Rotate a subscription's security key
    question: How do I rotate the HMAC key used to sign my webhook notifications?
  - id: sendTestEvent
    intent: Send a test event notification
    question: How do I test that my webhook URL is receiving notifications?
  phrasing_ops: 8
  slug: divvy-subscriptions-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The transactions API from Divvy — 8 operation(s) for transactions.
  name: Divvy Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List spend transactions
    question: Which transactions have been recorded in our spend account?
  - id: createReceiptUploadUrl
    intent: Create a receipt upload URL
    question: How do I upload a receipt image for a spend transaction?
  - id: threeDsChallenge
    intent: Approve or reject a 3D Secure challenge
    question: How do I approve a cardholder's 3D Secure challenge?
  - id: getTransaction
    intent: Get a spend transaction
    question: What is the amount and status of a specific spend transaction?
  - id: updateTransaction
    intent: Change a transaction's budget
    question: How do I move a spend transaction into a different budget?
  - id: listTransactionCustomFields
    intent: List custom fields on a transaction
    question: Which custom fields are set on a spend transaction?
  - id: updateTransactionCustomFields
    intent: Update custom fields on a transaction
    question: How do I change the custom field values on a spend transaction?
  - id: listTransactionCustomFieldValues
    intent: List values of one custom field on a transaction
    question: What values have been recorded for a single custom field on a transaction?
  phrasing_ops: 10
  slug: divvy-transactions-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The users API from Divvy — 3 operation(s) for users.
  name: Divvy Users API
  phrasing_intents:
  - id: listUsers
    intent: List spend users
    question: Which users have spend accounts in my company?
  - id: createUser
    intent: Create a spend user
    question: How do I add a new employee as a spend user?
  - id: getCurrentUser
    intent: Get the current spend user
    question: Who is the user behind my current spend API token?
  - id: getUser
    intent: Get a spend user
    question: How do I look up one spend user by ID?
  - id: deleteUser
    intent: Delete a spend user
    question: How do I remove a spend user?
  - id: updateUser
    intent: Update a spend user
    question: How do I change an existing spend user's role?
  phrasing_ops: 6
  slug: divvy-users-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The vendor-credits API from Divvy — 5 operation(s) for vendor-credits.
  name: Divvy Vendor Credits API
  phrasing_intents:
  - id: listVendorCredits
    intent: List vendor credits
    question: Which vendor credits have I issued?
  - id: createVendorCredit
    intent: Issue a vendor credit
    question: How do I credit a vendor for an overpayment?
  - id: bulkReplaceVendorCredit
    intent: Replace line items in several vendor credits
    question: Can I add or remove line items from many vendor credits at once?
  - id: bulkCreateVendorCredit
    intent: Create several vendor credits at once
    question: Can I create up to 50 vendor credits in a single request?
  - id: bulkUpdateVendorCredit
    intent: Update line items in several vendor credits
    question: Can I change the amount or quantity on line items across several vendor credits?
  - id: bulkArchiveVendorCredit
    intent: Archive several vendor credits
    question: Can I archive multiple vendor credits in one request?
  - id: getVendorCredit
    intent: Get a vendor credit
    question: What are the details of one vendor credit?
  - id: replaceVendorCredit
    intent: Replace a vendor credit's line items
    question: Can I replace the line items on a vendor credit?
  phrasing_ops: 10
  slug: divvy-vendor-credits-api
- baseURL: https://gateway.stage.bill.com/connect
  baseurl_source: spec
  description: The vendors API from Divvy — 8 operation(s) for vendors.
  name: Divvy Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List vendors
    question: Which vendors have I added to BILL?
  - id: createVendor
    intent: Add a vendor
    question: How do I add a new vendor to BILL?
  - id: createBulkVendor
    intent: Add many vendors at once
    question: Can I add several vendors in one request?
  - id: getIntlConfig
    intent: Get international payment config for a vendor
    question: What payment purpose and regulatory fields does a vendor in a given country need?
  - id: getVendor
    intent: Get a vendor
    question: What are the details of a specific vendor?
  - id: updateVendor
    intent: Update a vendor
    question: Can I change a vendor's name or email?
  - id: archiveVendor
    intent: Archive a vendor
    question: How do I archive a vendor I no longer pay?
  - id: getVendorBankAccount
    intent: Get a vendor's bank account
    question: What bank account details are on file for a vendor?
  phrasing_ops: 12
  slug: divvy-vendors-api
artifact_total: 117
asyncapis:
- description: ''
  name: Divvy Spend Expense Webhooks
  slug: divvy-spend-expense-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/divvy/finops/divvy-finops.yml
  title: ''
  type: FinOps
  url: finops/divvy-finops.yml
- group: auth
  href: https://artifacts.apis.io/divvy/well-known/divvy-apis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/divvy-apis-security.txt
- group: commercial
  href: https://artifacts.apis.io/divvy/plans/divvy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/divvy-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/divvy/capabilities/divvy-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/divvy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/divvy/agentic-access/divvy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/divvy-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/divvy/rules/divvy-rules.yml
  title: ''
  type: Spectral
  url: rules/divvy-rules.yml
- group: design
  href: https://artifacts.apis.io/divvy/json-ld/divvy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/divvy-context.jsonld
- group: design
  href: https://artifacts.apis.io/divvy/vocabulary/divvy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/divvy-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/divvy/conventions/divvy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/divvy-conventions.yml
- group: design
  href: https://artifacts.apis.io/divvy/errors/divvy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/divvy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/divvy/conformance/divvy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/divvy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/divvy/well-known/divvy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/divvy-well-known.yml
- group: other
  href: https://artifacts.apis.io/divvy/hosts/divvy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/divvy-hosts.yml
- group: other
  href: https://artifacts.apis.io/divvy/vendors/divvy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/divvy-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bill.com/product/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.bill.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.bill.com/leadership
- group: other
  title: ''
  type: ParentCompany
  url: https://apis.io/providers/bill/
- group: company
  title: ''
  type: Website
  url: https://getdivvy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bill.com/docs/home
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bill.com/docs/spend-expense-api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bill.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bill.com/docs/bill-v3-api-get-started
- group: operate
  title: ''
  type: Support
  url: https://help.bill.com/direct/s/
- group: company
  title: ''
  type: Blog
  url: https://www.bill.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bill.com/product/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.bill.com/signup
- group: start
  title: ''
  type: Login
  url: https://login.us.bill.com/neo/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bill.com/legal/spend-expense-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bill.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://developer.bill.com/docs/bill-v3-api-postman-collection
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.bill.com/changelog
- group: operate
  href: https://artifacts.apis.io/divvy/changelog/divvy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/divvy-changelog.yml
- group: auth
  href: https://artifacts.apis.io/divvy/authentication/divvy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/divvy-authentication.yml
- group: operate
  href: https://artifacts.apis.io/divvy/rate-limits/divvy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/divvy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/divvy/asyncapi/divvy-spend-expense-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/divvy-spend-expense-webhooks.yml
- group: design
  href: https://artifacts.apis.io/divvy/conventions/divvy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/divvy-conventions.yml
- group: design
  href: https://artifacts.apis.io/divvy/errors/divvy-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/divvy-error-codes.yml
- group: design
  href: https://artifacts.apis.io/divvy/lifecycle/divvy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/divvy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/divvy/lifecycle/divvy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/divvy-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/divvy/sandbox/divvy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/divvy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/divvy/data-model/divvy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/divvy-data-model.yml
- group: auth
  href: https://artifacts.apis.io/divvy/security/divvy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divvy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/divvy/terms/divvy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/divvy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/divvy/privacy/divvy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/divvy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/divvy/eligibility/divvy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/divvy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/divvy/ai-preferences/divvy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/divvy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/divvy/data-license/divvy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/divvy-data-license.yml
created: '2026-07-17'
description: Divvy is a corporate card and spend-management platform (free software plus business credit cards) that was acquired by BILL and now operates as BILL Spend & Expense; getdivvy.com redirects to bill.com. Its API for budgets, users, virtual cards, transactions, and reimbursements is delivered through the BILL developer platform (developer.bill.com) as part of the BILL v3 API, authenticated with a Spend & Expense API token, with a documented webhook event surface, dated changelog, sandbox environment, and per-token rate limits. This profile was surfaced as an Insight Partners portfolio company and has been enriched from BILL's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Divvy Finops
  primary_unit: user
  service_category: ''
  slug: divvy-finops
  template: false
image: https://www.bill.com/product/spend-and-expense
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
jsonld:
- class_count: 120
  name: Divvy Context
  property_count: 149
  slug: divvy-context
layout: provider
modified: '2026-07-18'
name: Divvy
nav: Providers
network: true
overview: 'Divvy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Attachments API, Authentication API, Bill Approvals API, and 32 more. Tagged areas include Company, Payments, Spend Management, Corporate Cards, and Expense Management.


  The Divvy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Divvy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Divvy Plans Pricing
  plan_count: 7
  slug: divvy-plans-pricing
- name: Divvy Price Estimates
  plan_count: 0
  slug: divvy-price-estimates
random_paper: 2
rate_limits:
- limit_count: 5
  name: Divvy Rate Limits
  slug: divvy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Divvy API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 12
  slug: divvy-rules
score:
  band: exemplar
  composite: 68.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 19.5
      score: 22.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 66.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.18
  coverage:
    artifact_dirs: 42
    catalog_earned: 79.8
    catalog_earned_first_party: 24.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 67.4
    discoverability: 62.5
    operational_transparency: 66.7
  previous_composite: 68.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 35
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/divvy/divvy-2026-07-25T212135.png
security:
- kind: authentication
  name: Divvy Authentication
  slug: divvy-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Divvy Domain Security
  slug: divvy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: divvy
tags:
- Company
- Payments
- Spend Management
- Corporate Cards
- Expense Management
- Fintech
- Bills
website: https://getdivvy.com/
---
