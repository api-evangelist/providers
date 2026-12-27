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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 250
  human_in_the_loop: 5
  name: Monite Agentic Access
  operation_count: 418
  slug: monite-agentic-access
  summary_line: 418 operations · 250 acting · 5 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Access tokens API from Monite — 2 operation(s) for access tokens.
  name: Monite Access tokens API
  phrasing_intents:
  - id: post_auth_revoke
    intent: Revoke an access token
    question: How do I immediately cancel a leaked access token?
  - id: post_auth_token
    intent: Get an access token
    question: How do I get an access token to connect to Monite?
  phrasing_ops: 2
  slug: monite-access-tokens-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Accounting connections API from Monite — 4 operation(s) for accounting connections.
  name: Monite Accounting connections API
  phrasing_intents:
  - id: get_accounting_connections
    intent: List my accounting software connections
    question: Which accounting systems is my business connected to?
  - id: post_accounting_connections
    intent: Connect my accounting software
    question: How do I link my accounting software so invoices sync?
  - id: get_accounting_connections_id
    intent: View one accounting connection
    question: What is the status of this accounting connection?
  - id: post_accounting_connections_id_disconnect
    intent: Disconnect my accounting software
    question: Can I unlink my accounting system?
  - id: post_accounting_connections_id_sync
    intent: Sync with my accounting software now
    question: Can I force a sync with my accounting system right away?
  phrasing_ops: 5
  slug: monite-accounting-connections-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Accounting data pull API from Monite — 4 operation(s) for accounting data pull.
  name: Monite Accounting data pull API
  phrasing_intents:
  - id: get_accounting_payables
    intent: List bills from my accounting software
    question: Which supplier bills are recorded in my connected accounting system?
  - id: get_accounting_payables_id
    intent: View one bill from my accounting software
    question: Can I see a single bill as it appears in my accounting system?
  - id: get_accounting_receivables
    intent: List invoices from my accounting software
    question: Which customer invoices are recorded in my connected books?
  - id: get_accounting_receivables_id
    intent: View one invoice from my accounting software
    question: Can I look at one invoice as stored in my accounting system?
  phrasing_ops: 4
  slug: monite-accounting-data-pull-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Accounting synchronized records API from Monite — 3 operation(s) for accounting synchronized records.
  name: Monite Accounting synchronized records API
  phrasing_intents:
  - id: get_accounting_synced_records
    intent: List records synced to my accounting software
    question: Which invoices or bills have been synced to my books?
  - id: get_accounting_synced_records_id
    intent: View one accounting sync record
    question: Did this document sync successfully to my accounting system?
  - id: post_accounting_synced_records_id_push
    intent: Resend a record to my accounting software
    question: Can I retry pushing a document that failed to sync?
  phrasing_ops: 3
  slug: monite-accounting-synchronized-records-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Accounting tax rates API from Monite — 2 operation(s) for accounting tax rates.
  name: Monite Accounting tax rates API
  phrasing_intents:
  - id: get_accounting_tax_rates
    intent: List my tax rates
    question: Which tax rates are set up in my books?
  - id: post_accounting_tax_rates
    intent: Add a new tax rate
    question: How do I add a sales tax rate to my books?
  - id: get_accounting_tax_rates_id
    intent: Look up one tax rate
    question: What percentage is this tax rate set to?
  - id: patch_accounting_tax_rates_id
    intent: Change a tax rate
    question: How do I update a tax rate when the law changes?
  - id: delete_accounting_tax_rates_id
    intent: Delete a tax rate
    question: Can I remove a tax rate I don't use anymore?
  phrasing_ops: 5
  slug: monite-accounting-tax-rates-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Analytics API from Monite — 3 operation(s) for analytics.
  name: Monite Analytics API
  phrasing_intents:
  - id: get_analytics_credit_notes
    intent: Get credit note statistics
    question: How many credit notes did I issue each month?
  - id: get_analytics_payables
    intent: Get statistics on my bills
    question: How much did I spend on vendor bills each month?
  - id: get_analytics_receivables
    intent: Get statistics on my sales invoices
    question: How much did I invoice customers each month?
  phrasing_ops: 3
  slug: monite-analytics-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Approval policies API from Monite — 6 operation(s) for approval policies.
  name: Monite Approval policies API
  phrasing_intents:
  - id: get_approval_policies
    intent: List approval policies
    question: What approval rules do we have for bills?
  - id: post_approval_policies
    intent: Create an approval policy
    question: How do I require manager sign-off on large bills?
  - id: get_approval_policies_id
    intent: View an approval policy
    question: What does a particular approval rule require?
  - id: patch_approval_policies_id
    intent: Edit an approval policy
    question: Can I rename an approval rule or change its end date?
  - id: delete_approval_policies_id
    intent: Delete an approval policy
    question: Can I remove an approval rule we no longer use?
  - id: get_approval_policies_id_processes
    intent: List approvals running under a policy
    question: Which approval processes has a policy started?
  - id: get_approval_policies_id_processes_id
    intent: View one approval process
    question: What's the status of a specific approval in progress?
  - id: post_approval_policies_id_processes_id_cancel
    intent: Cancel an ongoing approval
    question: Can I stop an approval that's already in progress?
  phrasing_ops: 9
  slug: monite-approval-policies-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Approval requests API from Monite — 5 operation(s) for approval requests.
  name: Monite Approval requests API
  phrasing_intents:
  - id: get_approval_requests
    intent: List approval requests
    question: Which bills are waiting for my approval?
  - id: post_approval_requests
    intent: Request approval for a document
    question: How do I send a bill for approval?
  - id: get_approval_requests_id
    intent: View one approval request
    question: What is the status of this particular approval request?
  - id: post_approval_requests_id_approve
    intent: Approve a request
    question: Can I give my sign-off on a pending approval?
  - id: post_approval_requests_id_cancel
    intent: Cancel an approval request
    question: Can I withdraw an approval request I sent?
  - id: post_approval_requests_id_reject
    intent: Reject an approval request
    question: Can I turn down a bill sent for my approval?
  phrasing_ops: 6
  slug: monite-approval-requests-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Batch payment links API from Monite — 3 operation(s) for batch payment links.
  name: Monite Batch payment links API
  phrasing_intents:
  - id: post_batch_payment_links
    intent: Create one link to pay several bills
    question: How do I pay several bills through a single payment link?
  - id: get_batch_payment_links_id
    intent: View a combined payment link
    question: Has a combined payment link been used?
  - id: post_batch_payment_links_id_expire
    intent: Expire a combined payment link
    question: Can I disable a payment link so nobody can use it?
  phrasing_ops: 3
  slug: monite-batch-payment-links-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Batch payments API from Monite — 2 operation(s) for batch payments.
  name: Monite Batch payments API
  phrasing_intents:
  - id: post_batch_payments
    intent: Pay several bills in one batch
    question: How do I pay multiple suppliers at once?
  - id: get_batch_payments_id
    intent: Check a batch payment
    question: Did all the payments in a batch go through?
  phrasing_ops: 2
  slug: monite-batch-payments-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Comments API from Monite — 2 operation(s) for comments.
  name: Monite Comments API
  phrasing_intents:
  - id: get_comments
    intent: Read comments on a document
    question: What notes has the team left on a bill?
  - id: post_comments
    intent: Leave a comment on a document
    question: How do I add a note to a bill for a colleague?
  - id: get_comments_id
    intent: View a single comment
    question: Who wrote a particular comment and when?
  - id: patch_comments_id
    intent: Edit a comment
    question: Can I fix a typo in a comment?
  - id: delete_comments_id
    intent: Delete a comment
    question: Can I delete a comment I posted?
  phrasing_ops: 5
  slug: monite-comments-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Cost centers API from Monite — 2 operation(s) for cost centers.
  name: Monite Cost centers API
  phrasing_intents:
  - id: get_cost_centers
    intent: List my cost centers
    question: Which cost centers can I assign expenses to?
  - id: post_cost_centers
    intent: Create a cost center
    question: How do I add a new cost center for a department?
  - id: get_cost_centers_id
    intent: View one cost center
    question: Can I look up the details of a single cost center?
  - id: patch_cost_centers_id
    intent: Rename or edit a cost center
    question: Can I rename an existing cost center?
  - id: delete_cost_centers_id
    intent: Delete a cost center
    question: Can I remove a cost center we no longer use?
  phrasing_ops: 5
  slug: monite-cost-centers-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Counterpart addresses API from Monite — 3 operation(s) for counterpart addresses.
  name: Monite Counterpart addresses API
  phrasing_intents:
  - id: get_counterparts_id_addresses
    intent: List a customer's or vendor's addresses
    question: What addresses do I have on file for this customer?
  - id: post_counterparts_id_addresses
    intent: Add an address for a customer or vendor
    question: How do I add a new billing address for a client?
  - id: get_counterparts_id_addresses_id
    intent: View one address of a customer or vendor
    question: Can I look up one specific address for a client?
  - id: patch_counterparts_id_addresses_id
    intent: Edit an address of a customer or vendor
    question: Can I correct the street or postcode on a client's address?
  - id: delete_counterparts_id_addresses_id
    intent: Delete an address of a customer or vendor
    question: Can I remove an outdated address from a client?
  - id: post_counterparts_id_addresses_id_make_default
    intent: Set a customer's or vendor's main address
    question: Which address is used by default for this client, and can I change it?
  phrasing_ops: 6
  slug: monite-counterpart-addresses-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Counterpart bank accounts API from Monite — 4 operation(s) for counterpart bank accounts.
  name: Monite Counterpart bank accounts API
  phrasing_intents:
  - id: get_counterparts_id_bank_accounts
    intent: List a vendor's or customer's bank accounts
    question: Which bank accounts do I have on file for this supplier?
  - id: post_counterparts_id_bank_accounts
    intent: Add bank details for a vendor or customer
    question: How do I save a supplier's bank account so I can pay them?
  - id: get_counterparts_id_bank_accounts_id
    intent: Look up one saved bank account
    question: What are the details of a specific bank account for a supplier?
  - id: patch_counterparts_id_bank_accounts_id
    intent: Correct a saved bank account
    question: How do I fix a typo in a supplier's bank details?
  - id: delete_counterparts_id_bank_accounts_id
    intent: Remove a saved bank account
    question: How do I delete an old bank account from a supplier?
  - id: post_counterparts_id_bank_accounts_id_make_default
    intent: Make a bank account the default for its currency
    question: How do I choose which bank account a supplier gets paid into by default?
  - id: post_counterparts_id_bank_accounts_id_verify
    intent: Verify a vendor's bank account
    question: Can I check that a supplier's bank account is real before paying?
  phrasing_ops: 7
  slug: monite-counterpart-bank-accounts-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Counterpart contacts API from Monite — 3 operation(s) for counterpart contacts.
  name: Monite Counterpart contacts API
  phrasing_intents:
  - id: get_counterparts_id_contacts
    intent: List contact people at a vendor or customer
    question: Who are my contacts at this supplier?
  - id: post_counterparts_id_contacts
    intent: Add a contact person to a vendor or customer
    question: How do I add the accounts person at a supplier?
  - id: get_counterparts_id_contacts_id
    intent: Look up one contact person
    question: How do I see a specific contact's details at a supplier?
  - id: patch_counterparts_id_contacts_id
    intent: Edit a contact person's details
    question: How do I change a supplier contact's email?
  - id: delete_counterparts_id_contacts_id
    intent: Remove a contact person
    question: Can I delete a contact who left the supplier?
  - id: post_counterparts_id_contacts_id_make_default
    intent: Make someone the main contact
    question: How do I pick the default person to send documents to at a customer?
  phrasing_ops: 6
  slug: monite-counterpart-contacts-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Counterpart e-invoicing credentials API from Monite — 2 operation(s) for counterpart e-invoicing credentials.
  name: Monite Counterpart e-invoicing credentials API
  phrasing_intents:
  - id: get_counterparts_id_einvoicing_credentials
    intent: List a partner's e-invoicing credentials
    question: Which e-invoicing IDs do I have saved for this customer?
  - id: post_counterparts_id_einvoicing_credentials
    intent: Add e-invoicing credentials for a partner
    question: How do I set a customer up to receive e-invoices?
  - id: get_counterparts_id_einvoicing_credentials_id
    intent: Look up one e-invoicing credential
    question: What are the details of one e-invoicing credential?
  - id: patch_counterparts_id_einvoicing_credentials_id
    intent: Edit an e-invoicing credential
    question: How do I correct a partner's e-invoicing ID?
  - id: delete_counterparts_id_einvoicing_credentials_id
    intent: Remove an e-invoicing credential
    question: How do I delete an old e-invoicing ID from a customer?
  phrasing_ops: 5
  slug: monite-counterpart-e-invoicing-credentials-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Counterpart VAT IDs API from Monite — 2 operation(s) for counterpart vat ids.
  name: Monite Counterpart VAT IDs API
  phrasing_intents:
  - id: get_counterparts_id_vat_ids
    intent: List a supplier or customer's VAT IDs
    question: What VAT numbers do we have on file for a customer?
  - id: post_counterparts_id_vat_ids
    intent: Add a VAT ID to a counterpart
    question: How do I save a customer's VAT number?
  - id: get_counterparts_id_vat_ids_id
    intent: View one counterpart VAT ID
    question: Can I check a single VAT number we stored for a customer?
  - id: patch_counterparts_id_vat_ids_id
    intent: Correct a counterpart's VAT ID
    question: Can I fix a typo in a customer's VAT number?
  - id: delete_counterparts_id_vat_ids_id
    intent: Delete a counterpart's VAT ID
    question: Can I remove an outdated VAT number from a supplier?
  phrasing_ops: 5
  slug: monite-counterpart-vat-ids-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Counterparts API from Monite — 3 operation(s) for counterparts.
  name: Monite Counterparts API
  phrasing_intents:
  - id: get_counterparts
    intent: List my vendors and customers
    question: Who are all the suppliers and customers in my address book?
  - id: post_counterparts
    intent: Add a new vendor or customer
    question: How do I add a new supplier to my contacts?
  - id: get_counterparts_id
    intent: Look up a vendor or customer
    question: How do I see the details of one supplier?
  - id: patch_counterparts_id
    intent: Edit a vendor's or customer's details
    question: How do I update a supplier's name or details?
  - id: delete_counterparts_id
    intent: Delete a vendor or customer
    question: Can I remove a supplier I no longer work with?
  - id: get_counterparts_id_partner_metadata
    intent: See my custom data on a vendor or customer
    question: What custom metadata did we store on this supplier?
  - id: put_counterparts_id_partner_metadata
    intent: Replace my custom data on a vendor or customer
    question: How do I store my own reference IDs on a supplier record?
  phrasing_ops: 7
  slug: monite-counterparts-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Credit notes API from Monite — 13 operation(s) for credit notes.
  name: Monite Credit notes API
  phrasing_intents:
  - id: get_payable_credit_notes
    intent: List credit notes from suppliers
    question: Which supplier credit notes have we received this month?
  - id: post_payable_credit_notes
    intent: Record a supplier credit note
    question: How do I enter a credit note a supplier sent us by hand?
  - id: post_payable_credit_notes_upload_from_file
    intent: Upload a supplier credit note PDF or image
    question: Can I upload a scanned credit note and have it read automatically?
  - id: get_payable_credit_notes_validations
    intent: See required fields for credit notes
    question: Which fields must a supplier credit note have before it can be approved?
  - id: put_payable_credit_notes_validations
    intent: Change required fields for credit notes
    question: Can I make extra fields mandatory on supplier credit notes?
  - id: post_payable_credit_notes_validations_reset
    intent: Reset credit note required fields to default
    question: Can I undo my custom credit note validation rules?
  - id: get_payable_credit_notes_id
    intent: Look up one supplier credit note
    question: Where can I see the full details of a single credit note?
  - id: patch_payable_credit_notes_id
    intent: Edit a supplier credit note
    question: Can I fix the amount or date on a credit note I already entered?
  phrasing_ops: 21
  slug: monite-credit-notes-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Custom VAT rates API from Monite — 2 operation(s) for custom vat rates.
  name: Monite Custom VAT rates API
  phrasing_intents:
  - id: get_custom_vat_rates
    intent: List my custom VAT rates
    question: Which custom VAT rates have I set up?
  - id: post_custom_vat_rates
    intent: Create a custom VAT rate
    question: Can I define my own VAT rate made of several tax parts?
  - id: get_custom_vat_rates_id
    intent: View one custom VAT rate
    question: What parts make up this custom VAT rate?
  - id: patch_custom_vat_rates_id
    intent: Edit a custom VAT rate
    question: Can I change the components of a custom VAT rate?
  - id: delete_custom_vat_rates_id
    intent: Delete a custom VAT rate
    question: Can I remove a custom VAT rate I no longer need?
  phrasing_ops: 5
  slug: monite-custom-vat-rates-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Data export API from Monite — 3 operation(s) for data export.
  name: Monite Data export API
  phrasing_intents:
  - id: get_data_exports
    intent: List my data exports
    question: Which data exports have I run?
  - id: post_data_exports
    intent: Export my documents for a date range
    question: How do I export my invoices and bills for my accountant?
  - id: get_data_exports_supported_formats
    intent: See which export formats are supported
    question: What file formats can I export my data in?
  - id: get_data_exports_id
    intent: Check the status of an export
    question: Is my data export finished yet?
  phrasing_ops: 4
  slug: monite-data-export-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Data export - extra data API from Monite — 2 operation(s) for data export - extra data.
  name: Monite Data export - extra data API
  phrasing_intents:
  - id: get_data_exports_extra_data
    intent: List extra fields added to my exports
    question: Which custom fields are added to my accounting exports?
  - id: post_data_exports_extra_data
    intent: Add a custom field to my exports
    question: How do I add my own field to a vendor in exported data?
  - id: get_data_exports_extra_data_id
    intent: Look up one extra export field
    question: What does a specific extra export field contain?
  - id: patch_data_exports_extra_data_id
    intent: Change an extra export field
    question: Can I change the value of a custom export field?
  - id: delete_data_exports_extra_data_id
    intent: Remove an extra export field
    question: How do I stop a custom field from appearing in exports?
  phrasing_ops: 5
  slug: monite-data-export-extra-data-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Delivery notes API from Monite — 4 operation(s) for delivery notes.
  name: Monite Delivery notes API
  phrasing_intents:
  - id: get_delivery_notes
    intent: List delivery notes
    question: Which delivery notes are still waiting to be delivered?
  - id: post_delivery_notes
    intent: Create a delivery note
    question: How do I make a delivery note for goods we ship?
  - id: get_delivery_notes_id
    intent: View a delivery note
    question: What's on a specific delivery note?
  - id: patch_delivery_notes_id
    intent: Edit a delivery note
    question: Can I change the delivery date on a delivery note?
  - id: delete_delivery_notes_id
    intent: Delete a delivery note
    question: Can I delete a delivery note created by mistake?
  - id: post_delivery_notes_id_cancel
    intent: Cancel a delivery note
    question: Can I cancel a delivery that's no longer going out?
  - id: post_delivery_notes_id_mark_as_delivered
    intent: Mark goods as delivered
    question: How do I record that a customer received their goods?
  phrasing_ops: 7
  slug: monite-delivery-notes-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The E-invoicing connections API from Monite — 3 operation(s) for e-invoicing connections.
  name: Monite E-invoicing connections API
  phrasing_intents:
  - id: get_einvoicing_connections
    intent: List e-invoicing connections
    question: Which e-invoicing network connections does our business have?
  - id: post_einvoicing_connections
    intent: Connect to e-invoicing
    question: How do I register our business to send electronic invoices?
  - id: get_einvoicing_connections_id
    intent: View an e-invoicing connection
    question: What's the status of our e-invoicing registration?
  - id: patch_einvoicing_connections_id
    intent: Edit an e-invoicing connection
    question: Can I turn on receiving for an existing e-invoicing connection?
  - id: delete_einvoicing_connections_id
    intent: Remove an e-invoicing connection
    question: Can I disconnect from e-invoicing?
  - id: post_einvoicing_connections_id_network_credentials
    intent: Add network credentials to e-invoicing
    question: How do I add our network identifier to an e-invoicing connection?
  phrasing_ops: 6
  slug: monite-e-invoicing-connections-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The E-invoicing search API from Monite — 1 operation(s) for e-invoicing search.
  name: Monite E-invoicing search API
  phrasing_intents:
  - id: get_einvoice_search
    intent: Check if a company can receive e-invoices
    question: Is this customer registered on the e-invoicing network?
  phrasing_ops: 1
  slug: monite-e-invoicing-search-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Entities API from Monite — 10 operation(s) for entities.
  name: Monite Entities API
  phrasing_intents:
  - id: get_entities
    intent: List all business entities
    question: Which businesses are set up under our account?
  - id: post_entities
    intent: Add a new business entity
    question: How do I onboard a new business onto our platform?
  - id: get_entities_me
    intent: Get my entity (older endpoint)
    question: Where's the older call to see the business I'm logged in as?
  - id: patch_entities_me
    intent: Update my entity (older endpoint)
    question: Can I still edit my own business with the deprecated entities/me call?
  - id: get_entities_id
    intent: Look up a business entity
    question: Where can I see the details of one business on our platform?
  - id: patch_entities_id
    intent: Edit a business entity's details
    question: Can I change a client business's email or address?
  - id: put_entities_id_logo
    intent: Upload a business logo
    question: How do I put our logo on invoices and other PDFs?
  - id: delete_entities_id_logo
    intent: Remove a business logo
    question: Can I take the logo off a business's documents?
  phrasing_ops: 17
  slug: monite-entities-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Entity bank account verifications API from Monite — 5 operation(s) for entity bank account verifications.
  name: Monite Entity bank account verifications API
  phrasing_intents:
  - id: post_bank_accounts_complete_verification
    intent: Finish verifying a new bank account
    question: How do I complete bank verification after logging into my bank?
  - id: post_bank_accounts_start_verification
    intent: Start verifying our bank account
    question: How do I begin verifying our business bank account?
  - id: post_bank_accounts_id_complete_verification
    intent: Finish verifying an existing bank account
    question: Can I complete verification for a bank account we already added?
  - id: post_bank_accounts_id_refresh_verification
    intent: Redo a bank account verification
    question: Can I re-verify a bank account whose check expired?
  - id: get_bank_accounts_id_verifications
    intent: Check a bank account's verification status
    question: Is our bank account verified yet?
  phrasing_ops: 5
  slug: monite-entity-bank-account-verifications-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Entity bank accounts API from Monite — 4 operation(s) for entity bank accounts.
  name: Monite Entity bank accounts API
  phrasing_intents:
  - id: get_bank_accounts
    intent: List my business bank accounts
    question: Which bank accounts are set up for my business?
  - id: post_bank_accounts
    intent: Add a business bank account
    question: How do I add my company's IBAN for receiving payments?
  - id: get_bank_accounts_id
    intent: View one business bank account
    question: Can I see the details of a single bank account on file?
  - id: patch_bank_accounts_id
    intent: Rename a bank account or change its holder
    question: Can I change the display name of a bank account?
  - id: delete_bank_accounts_id
    intent: Remove a business bank account
    question: Can I delete a bank account I closed?
  - id: post_bank_accounts_id_make_default
    intent: Make a bank account the default for its currency
    question: Which account will invoices show for a currency, and can I change it?
  - id: post_bank_accounts_id_verify
    intent: Verify a business bank account
    question: Do I need to verify my bank account before using it?
  phrasing_ops: 7
  slug: monite-entity-bank-accounts-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Entity onboarding data API from Monite — 1 operation(s) for entity onboarding data.
  name: Monite Entity onboarding data API
  phrasing_intents:
  - id: get_entities_id_onboarding_data
    intent: View my business onboarding details
    question: What onboarding information have I submitted for my business?
  - id: put_entities_id_onboarding_data
    intent: Replace my business onboarding details
    question: Can I resubmit all my onboarding information at once?
  - id: patch_entities_id_onboarding_data
    intent: Update part of my onboarding details
    question: Can I change just one part of my onboarding info?
  phrasing_ops: 3
  slug: monite-entity-onboarding-data-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Entity persons API from Monite — 2 operation(s) for entity persons.
  name: Monite Entity persons API
  phrasing_intents:
  - id: get_persons
    intent: List the people linked to my business
    question: Which owners, directors and representatives are on file for my company?
  - id: post_persons
    intent: Add an owner, director or representative
    question: How do I add a business owner for verification?
  - id: get_persons_id
    intent: View one person linked to my business
    question: Can I see the details stored for one owner or director?
  - id: patch_persons_id
    intent: Update an owner's or director's details
    question: Can I change the email or phone of a listed owner?
  - id: delete_persons_id
    intent: Remove a person from my business
    question: Can I remove a director who has left the company?
  phrasing_ops: 5
  slug: monite-entity-persons-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Entity users API from Monite — 4 operation(s) for entity users.
  name: Monite Entity users API
  phrasing_intents:
  - id: get_entity_users
    intent: List the people on my team account
    question: Who has a login to our company account?
  - id: post_entity_users
    intent: Add a new team member
    question: How do I give a colleague their own login?
  - id: get_entity_users_me
    intent: See my own user profile
    question: Which user am I signed in as?
  - id: patch_entity_users_me
    intent: Update my own profile
    question: How do I change my own phone number or email?
  - id: get_entity_users_my_role
    intent: See my own role and permissions
    question: What am I allowed to do in this account?
  - id: get_entity_users_id
    intent: Look up a team member
    question: How do I see the details of a colleague's account?
  - id: patch_entity_users_id
    intent: Edit a team member's details or role
    question: Can I change a colleague's role?
  - id: delete_entity_users_id
    intent: Remove a team member
    question: How do I remove someone who left the company?
  phrasing_ops: 8
  slug: monite-entity-users-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Entity VAT IDs API from Monite — 2 operation(s) for entity vat ids.
  name: Monite Entity VAT IDs API
  phrasing_intents:
  - id: get_entities_id_vat_ids
    intent: List my company's VAT numbers
    question: Which VAT IDs are registered for my company?
  - id: post_entities_id_vat_ids
    intent: Add a VAT number to my company
    question: How do I add my VAT registration number?
  - id: get_entities_id_vat_ids_id
    intent: Look up one of my VAT numbers
    question: What country is this VAT ID registered in?
  - id: patch_entities_id_vat_ids_id
    intent: Correct one of my VAT numbers
    question: How do I fix a typo in my VAT number?
  - id: delete_entities_id_vat_ids_id
    intent: Remove a VAT number from my company
    question: How do I delete an old VAT registration?
  phrasing_ops: 5
  slug: monite-entity-vat-ids-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Events API from Monite — 2 operation(s) for events.
  name: Monite Events API
  phrasing_intents:
  - id: get_events
    intent: List activity events
    question: What changes have happened in my account recently?
  - id: get_events_id
    intent: View one activity event
    question: Can I look up the details of a single event?
  phrasing_ops: 2
  slug: monite-events-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Files API from Monite — 2 operation(s) for files.
  name: Monite Files API
  phrasing_intents:
  - id: get_files
    intent: List uploaded files
    question: Which files have we uploaded?
  - id: post_files
    intent: Upload a file
    question: How do I upload a document to attach later?
  - id: get_files_id
    intent: View an uploaded file
    question: Where can I get the link to one uploaded file?
  - id: delete_files_id
    intent: Delete an uploaded file
    question: Can I delete a file I uploaded by mistake?
  phrasing_ops: 4
  slug: monite-files-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Financing API from Monite — 3 operation(s) for financing.
  name: Monite Financing API
  phrasing_intents:
  - id: get_financing_invoices
    intent: List invoices submitted for financing
    question: Which invoices have I sent for financing and what is their status?
  - id: post_financing_invoices
    intent: Get financing for my invoices
    question: How do I get paid early by financing my invoices?
  - id: get_financing_offers
    intent: Check my financing offers and eligibility
    question: What financing offers is my business eligible for?
  - id: post_financing_tokens
    intent: Create a token for the Kanmon financing widget
    question: Do I need a token to open the Kanmon financing screens?
  phrasing_ops: 4
  slug: monite-financing-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Ledger accounts API from Monite — 2 operation(s) for ledger accounts.
  name: Monite Ledger accounts API
  phrasing_intents:
  - id: get_ledger_accounts
    intent: List chart of accounts
    question: What ledger accounts are in our chart of accounts?
  - id: post_ledger_accounts
    intent: Add a ledger account
    question: How do I add a new expense account to our books?
  - id: get_ledger_accounts_id
    intent: View a ledger account
    question: What nominal code is a particular ledger account?
  - id: patch_ledger_accounts_id
    intent: Edit a ledger account
    question: Can I rename a ledger account?
  - id: delete_ledger_accounts_id
    intent: Delete a ledger account
    question: Can I delete a ledger account we don't use?
  phrasing_ops: 5
  slug: monite-ledger-accounts-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Mail templates API from Monite — 5 operation(s) for mail templates.
  name: Monite Mail templates API
  phrasing_intents:
  - id: get_mail_templates
    intent: List our custom email templates
    question: Which custom email templates have we written?
  - id: post_mail_templates
    intent: Create a custom email template
    question: How do I write our own email for sending invoices?
  - id: post_mail_templates_preview
    intent: Preview how an email template looks
    question: Can I see what an email will look like before sending it?
  - id: get_mail_templates_system
    intent: List built-in email templates
    question: What standard email templates come out of the box?
  - id: get_mail_templates_id
    intent: View one custom email template
    question: What does one of our custom emails say?
  - id: patch_mail_templates_id
    intent: Edit a custom email template
    question: Can I change the wording of our invoice email?
  - id: delete_mail_templates_id
    intent: Delete a custom email template
    question: Can I delete a custom email we no longer use?
  - id: post_mail_templates_id_make_default
    intent: Make an email template the default
    question: How do I make our custom email the one used by default?
  phrasing_ops: 8
  slug: monite-mail-templates-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Mailbox domains API from Monite — 3 operation(s) for mailbox domains.
  name: Monite Mailbox domains API
  phrasing_intents:
  - id: get_mailbox_domains
    intent: List my email receiving domains
    question: Which email domains are set up to receive bills?
  - id: post_mailbox_domains
    intent: Add an email domain for receiving bills
    question: How do I use my own domain for the inbox that receives bills?
  - id: delete_mailbox_domains_id
    intent: Remove an email receiving domain
    question: How do I delete a mailbox domain?
  - id: post_mailbox_domains_id_verify
    intent: Verify an email receiving domain
    question: How do I confirm my mailbox domain's DNS is set up?
  phrasing_ops: 4
  slug: monite-mailbox-domains-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Mailboxes API from Monite — 3 operation(s) for mailboxes.
  name: Monite Mailboxes API
  phrasing_intents:
  - id: get_mailboxes
    intent: List our inbound mailboxes
    question: Which email inboxes do we have for receiving bills?
  - id: post_mailboxes
    intent: Create an inbox for receiving bills
    question: How do I set up an email address suppliers can send bills to?
  - id: post_mailboxes_search
    intent: Find mailboxes across several entities
    question: Can I look up the mailboxes of several businesses at once?
  - id: delete_mailboxes_id
    intent: Delete an inbound mailbox
    question: Can I shut down an email inbox for bills?
  phrasing_ops: 4
  slug: monite-mailboxes-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Measure units API from Monite — 2 operation(s) for measure units.
  name: Monite Measure units API
  phrasing_intents:
  - id: get_measure_units
    intent: List my units of measure
    question: Which units like hours or kilograms can I use on invoices?
  - id: post_measure_units
    intent: Create a unit of measure
    question: Can I add a custom unit such as days or boxes?
  - id: get_measure_units_id
    intent: View one unit of measure
    question: Can I check the details of a single unit?
  - id: patch_measure_units_id
    intent: Rename or edit a unit of measure
    question: Can I rename an existing unit of measure?
  - id: delete_measure_units_id
    intent: Delete a unit of measure
    question: Can I remove a unit I no longer use?
  phrasing_ops: 5
  slug: monite-measure-units-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Monite AI API from Monite — 7 operation(s) for monite ai.
  name: Monite Monite AI API
  phrasing_intents:
  - id: get_ai_conversations
    intent: List my assistant conversations
    question: Where are my past chats with the Monite assistant?
  - id: post_ai_conversations
    intent: Start a new assistant conversation
    question: Can I open a fresh chat with the AI assistant?
  - id: get_ai_conversations_id
    intent: Open one assistant conversation
    question: Can I reread a previous chat with the assistant?
  - id: post_ai_conversations_id_messages
    intent: Ask the assistant a question
    question: Can I ask the AI assistant questions about my invoices and bills?
  - id: post_ai_message_feedbacks
    intent: Rate an assistant answer
    question: Can I tell the assistant whether an answer was helpful?
  - id: post_ai_message_feedbacks_commentary
    intent: Leave a comment on an assistant answer
    question: Can I write feedback explaining what was wrong with an assistant reply?
  - id: get_ai_prompts
    intent: List my saved assistant prompts
    question: What prompts have I saved for the assistant?
  - id: post_ai_prompts
    intent: Save a reusable assistant prompt
    question: Can I save a question I ask the assistant often?
  phrasing_ops: 11
  slug: monite-monite-ai-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The OCR API from Monite — 3 operation(s) for ocr.
  name: Monite OCR API
  phrasing_intents:
  - id: get_ocr_tasks
    intent: List my document scanning jobs
    question: Which uploaded documents are still being read by OCR?
  - id: post_ocr_tasks
    intent: Scan a document from a web link
    question: Can I extract data from an invoice that is online at a URL?
  - id: post_ocr_tasks_upload_from_file
    intent: Scan an uploaded document with OCR
    question: How do I upload a PDF so its details are read automatically?
  - id: get_ocr_tasks_id
    intent: Check the result of a scanning job
    question: Is my scanned document finished processing?
  phrasing_ops: 4
  slug: monite-ocr-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Onboarding documents API from Monite — 4 operation(s) for onboarding documents.
  name: Monite Onboarding documents API
  phrasing_intents:
  - id: post_entities_id_documents
    intent: Upload company documents (older endpoint)
    question: Where was the older way to upload my company's onboarding documents?
  - id: post_onboarding_documents
    intent: Upload company verification documents
    question: How do I upload documents to verify my business?
  - id: post_persons_id_documents
    intent: Upload a person's documents (older endpoint)
    question: Is there an older way to update a person's onboarding documents?
  - id: post_persons_id_onboarding_documents
    intent: Upload ID documents for a person
    question: How do I upload a director's ID for verification?
  phrasing_ops: 4
  slug: monite-onboarding-documents-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Onboarding links API from Monite — 2 operation(s) for onboarding links.
  name: Monite Onboarding links API
  phrasing_intents:
  - id: post_onboarding_links
    intent: Create a link to complete account setup
    question: How do I get a link to finish setting up my business account?
  - id: post_payment_onboarding_links
    intent: Create a link to set up payments
    question: How do I get a link to enable online payments for my business?
  phrasing_ops: 2
  slug: monite-onboarding-links-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Onboarding requirements API from Monite — 2 operation(s) for onboarding requirements.
  name: Monite Onboarding requirements API
  phrasing_intents:
  - id: get_entities_id_onboarding_requirements
    intent: Get onboarding needs (older per-entity call)
    question: Where's the deprecated per-entity onboarding requirements call?
  - id: get_onboarding_requirements
    intent: See what's left to finish onboarding
    question: What information do we still need to provide to get verified?
  phrasing_ops: 2
  slug: monite-onboarding-requirements-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Overdue reminders API from Monite — 2 operation(s) for overdue reminders.
  name: Monite Overdue reminders API
  phrasing_intents:
  - id: get_overdue_reminders
    intent: List my overdue payment reminder setups
    question: What reminders go out when an invoice is overdue?
  - id: post_overdue_reminders
    intent: Set up reminders for overdue invoices
    question: How do I automatically chase customers who pay late?
  - id: get_overdue_reminders_id
    intent: Look up one overdue reminder setup
    question: What's the schedule of a specific overdue reminder?
  - id: patch_overdue_reminders_id
    intent: Change an overdue reminder setup
    question: Can I change when overdue reminders are sent?
  - id: delete_overdue_reminders_id
    intent: Delete an overdue reminder setup
    question: How do I stop an overdue reminder schedule?
  phrasing_ops: 5
  slug: monite-overdue-reminders-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Partner settings API from Monite — 1 operation(s) for partner settings.
  name: Monite Partner settings API
  phrasing_intents:
  - id: get_settings
    intent: View my platform-wide settings
    question: What default currency and email settings does my platform use?
  - id: patch_settings
    intent: Change my platform-wide settings
    question: Can I change the default currency for all businesses?
  phrasing_ops: 2
  slug: monite-partner-settings-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payable line items API from Monite — 2 operation(s) for payable line items.
  name: Monite Payable line items API
  phrasing_intents:
  - id: get_payables_id_line_items
    intent: List the items on a bill
    question: What items were charged on this supplier bill?
  - id: post_payables_id_line_items
    intent: Add an item to a bill
    question: Can I add a missing line to a supplier bill?
  - id: put_payables_id_line_items
    intent: Replace all items on a bill
    question: Can I overwrite every line on a bill in one go?
  - id: get_payables_id_line_items_id
    intent: View one item on a bill
    question: Can I look at a single line on a bill?
  - id: patch_payables_id_line_items_id
    intent: Edit an item on a bill
    question: Can I fix the quantity or price of one bill line?
  - id: delete_payables_id_line_items_id
    intent: Remove an item from a bill
    question: Can I delete one wrong line from a supplier bill?
  phrasing_ops: 6
  slug: monite-payable-line-items-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payables API from Monite — 19 operation(s) for payables.
  name: Monite Payables API
  phrasing_intents:
  - id: get_payables
    intent: List my vendor bills
    question: Which vendor bills do I have waiting to be paid?
  - id: post_payables
    intent: Enter a new vendor bill
    question: How do I add a supplier invoice by typing in its details?
  - id: get_payables_analytics
    intent: Get summary counts and totals for my bills
    question: How much do I owe across all my bills right now?
  - id: post_payables_upload_from_file
    intent: Upload a bill file and scan it
    question: Can I upload a PDF of a supplier invoice and have it read automatically?
  - id: get_payables_validations
    intent: See which fields a bill must have
    question: Which fields are required before a bill can move forward?
  - id: put_payables_validations
    intent: Change which fields a bill must have
    question: Can I make the due date a required field on every bill?
  - id: post_payables_validations_reset
    intent: Reset bill required-field rules to defaults
    question: How do I go back to the default required fields for bills?
  - id: get_payables_variables
    intent: List placeholders for bill email templates
    question: What placeholders can I use in emails about bills?
  phrasing_ops: 24
  slug: monite-payables-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payment intents API from Monite — 3 operation(s) for payment intents.
  name: Monite Payment intents API
  phrasing_intents:
  - id: get_payment_intents
    intent: List payment intents
    question: Which payments are pending for our invoices and bills?
  - id: get_payment_intents_id
    intent: View a payment intent
    question: What's the status of a specific payment?
  - id: patch_payment_intents_id
    intent: Change the amount of a payment
    question: Can I change how much is paid on a payment intent?
  - id: get_payment_intents_id_history
    intent: See a payment's status history
    question: When did a payment change status?
  phrasing_ops: 4
  slug: monite-payment-intents-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payment links API from Monite — 3 operation(s) for payment links.
  name: Monite Payment links API
  phrasing_intents:
  - id: post_payment_links
    intent: Create a payment link for a customer
    question: How do I send a customer a link to pay an invoice online?
  - id: get_payment_links_id
    intent: Look up a payment link
    question: Has my customer paid through this link yet?
  - id: post_payment_links_id_expire
    intent: Deactivate a payment link
    question: How do I stop a payment link from being used?
  phrasing_ops: 3
  slug: monite-payment-links-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payment methods API from Monite — 1 operation(s) for payment methods.
  name: Monite Payment methods API
  phrasing_intents:
  - id: get_entities_id_payment_methods
    intent: See which payment methods are turned on
    question: Which ways can my customers pay me?
  - id: put_entities_id_payment_methods
    intent: Turn payment methods on
    question: How do I let customers pay by card or bank transfer?
  phrasing_ops: 2
  slug: monite-payment-methods-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payment records API from Monite — 5 operation(s) for payment records.
  name: Monite Payment records API
  phrasing_intents:
  - id: get_payment_records
    intent: List recorded payments
    question: Which payments have been recorded against my invoices and bills?
  - id: post_payment_records
    intent: Record a payment made or received
    question: How do I log a payment I received for an invoice?
  - id: get_payment_records_id
    intent: Look up a recorded payment
    question: How do I see the details of one recorded payment?
  - id: patch_payment_records_id
    intent: Correct a recorded payment
    question: Can I fix the amount on a payment I already recorded?
  - id: post_payment_records_id_cancel
    intent: Cancel a recorded payment
    question: How do I cancel a payment I recorded by mistake?
  - id: post_payment_records_id_mark_as_succeeded
    intent: Mark a recorded payment as completed
    question: How do I confirm a payment actually went through?
  - id: post_payment_records_id_start_processing
    intent: Mark a recorded payment as in progress
    question: How do I show a payment is being processed?
  phrasing_ops: 7
  slug: monite-payment-records-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payment reminders API from Monite — 2 operation(s) for payment reminders.
  name: Monite Payment reminders API
  phrasing_intents:
  - id: get_payment_reminders
    intent: List payment reminder setups
    question: What payment reminder schedules do we have?
  - id: post_payment_reminders
    intent: Set up payment reminders
    question: How do I automatically remind customers to pay?
  - id: get_payment_reminders_id
    intent: View a payment reminder setup
    question: When does a particular reminder setup send emails?
  - id: patch_payment_reminders_id
    intent: Edit a payment reminder setup
    question: Can I change who gets payment reminders?
  - id: delete_payment_reminders_id
    intent: Delete a payment reminder setup
    question: Can I delete a reminder schedule we stopped using?
  phrasing_ops: 5
  slug: monite-payment-reminders-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Payment terms API from Monite — 2 operation(s) for payment terms.
  name: Monite Payment terms API
  phrasing_intents:
  - id: get_payment_terms
    intent: List my payment terms
    question: Which payment terms like net 30 have I set up?
  - id: post_payment_terms
    intent: Create payment terms
    question: How do I set up net 30 payment terms?
  - id: get_payment_terms_id
    intent: View one set of payment terms
    question: Can I see the details of one payment term?
  - id: patch_payment_terms_id
    intent: Edit payment terms
    question: Can I change the due days on existing payment terms?
  - id: delete_payment_terms_id
    intent: Delete payment terms
    question: Can I remove payment terms I no longer offer?
  phrasing_ops: 5
  slug: monite-payment-terms-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The PDF templates API from Monite — 5 operation(s) for pdf templates.
  name: Monite PDF templates API
  phrasing_intents:
  - id: get_document_templates
    intent: List my invoice PDF designs
    question: Which PDF layouts can I use for my invoices?
  - id: get_document_templates_system
    intent: List the built-in PDF designs
    question: What standard PDF layouts come built in?
  - id: get_document_templates_id
    intent: Look up one PDF design
    question: What does a specific PDF template contain?
  - id: post_document_templates_id_make_default
    intent: Use a PDF design by default
    question: How do I choose the default look of my invoices?
  - id: get_document_templates_id_preview
    intent: Preview a PDF design
    question: Can I see what an invoice will look like with a template?
  phrasing_ops: 5
  slug: monite-pdf-templates-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Products API from Monite — 2 operation(s) for products.
  name: Monite Products API
  phrasing_intents:
  - id: get_products
    intent: List products and services
    question: What products and services do we sell?
  - id: post_products
    intent: Add a product or service
    question: How do I add a new service to our price list?
  - id: get_products_id
    intent: View a product
    question: What price is a particular product set at?
  - id: patch_products_id
    intent: Edit a product
    question: Can I change the price of a product?
  - id: delete_products_id
    intent: Delete a product
    question: Can I remove a product we no longer sell?
  phrasing_ops: 5
  slug: monite-products-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Projects API from Monite — 2 operation(s) for projects.
  name: Monite Projects API
  phrasing_intents:
  - id: get_projects
    intent: List my projects
    question: Which projects have I set up for tracking costs and revenue?
  - id: post_projects
    intent: Create a project
    question: How do I set up a new project to track invoices against?
  - id: get_projects_id
    intent: View one project
    question: Can I see the details of a single project?
  - id: patch_projects_id
    intent: Edit a project
    question: Can I change a project's end date?
  - id: delete_projects_id
    intent: Delete a project
    question: Can I remove a project that was created by mistake?
  phrasing_ops: 5
  slug: monite-projects-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Purchase orders API from Monite — 5 operation(s) for purchase orders.
  name: Monite Purchase orders API
  phrasing_intents:
  - id: get_payable_purchase_orders
    intent: List my purchase orders
    question: Which purchase orders have I sent to suppliers?
  - id: post_payable_purchase_orders
    intent: Create a purchase order for a supplier
    question: How do I raise a purchase order to a vendor?
  - id: get_payable_purchase_orders_variables
    intent: See placeholders for purchase order emails
    question: What placeholders can I use in purchase order emails?
  - id: get_payable_purchase_orders_id
    intent: View one purchase order
    question: Where can I see the details of a single purchase order?
  - id: patch_payable_purchase_orders_id
    intent: Edit a purchase order
    question: Can I change the items or supplier on an existing purchase order?
  - id: delete_payable_purchase_orders_id
    intent: Delete a purchase order
    question: Can I remove a purchase order I no longer need?
  - id: post_payable_purchase_orders_id_preview
    intent: Preview a purchase order email
    question: Can I see the PO email before it goes to the supplier?
  - id: post_payable_purchase_orders_id_send
    intent: Email a purchase order to a supplier
    question: How do I send a purchase order to my vendor by email?
  phrasing_ops: 8
  slug: monite-purchase-orders-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Receipts API from Monite — 6 operation(s) for receipts.
  name: Monite Receipts API
  phrasing_intents:
  - id: get_receipts
    intent: List my expense receipts
    question: Which receipts have I stored so far?
  - id: post_receipts
    intent: Record a new receipt
    question: Can I log a receipt by typing in the merchant and amount?
  - id: post_receipts_upload_from_file
    intent: Upload a receipt file
    question: Can I upload a photo or PDF of a receipt?
  - id: get_receipts_id
    intent: View one receipt
    question: Where do I see the details of a single receipt?
  - id: patch_receipts_id
    intent: Edit a receipt's details
    question: Can I correct the amount or merchant on a saved receipt?
  - id: delete_receipts_id
    intent: Delete a receipt
    question: Can I remove a receipt I added by mistake?
  - id: post_receipts_id_attach_file
    intent: Attach a file to an existing receipt
    question: Can I add the scanned image to a receipt I typed in earlier?
  - id: get_receipts_id_line_items
    intent: List the items on a receipt
    question: What individual items were bought on this receipt?
  phrasing_ops: 11
  slug: monite-receipts-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Receivables API from Monite — 23 operation(s) for receivables.
  name: Monite Receivables API
  phrasing_intents:
  - id: get_receivables
    intent: List my invoices, quotes and credit notes
    question: Which of my customer invoices are still unpaid?
  - id: post_receivables
    intent: Create an invoice, quote or credit note
    question: How do I draft a new invoice for a customer?
  - id: get_receivables_required_fields
    intent: Check which fields an invoice needs
    question: What details do I have to fill in before I can create an invoice for this customer?
  - id: post_receivables_search
    intent: Search my invoices with detailed filters
    question: Can I search my invoices by free text and amount range at the same time?
  - id: get_receivables_variables
    intent: See placeholders for invoice email templates
    question: What placeholders can I use in invoice email templates?
  - id: get_receivables_id
    intent: View one invoice or quote
    question: Where can I see the full details of a single invoice?
  - id: patch_receivables_id
    intent: Edit an invoice or quote
    question: Can I change details on an invoice after drafting it?
  - id: delete_receivables_id
    intent: Delete a receivable
    question: Can I permanently delete a draft invoice I no longer need?
  phrasing_ops: 26
  slug: monite-receivables-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Recurrences API from Monite — 5 operation(s) for recurrences.
  name: Monite Recurrences API
  phrasing_intents:
  - id: get_recurrences
    intent: List recurring invoice schedules
    question: Which invoices are set to repeat automatically?
  - id: post_recurrences
    intent: Set up a recurring invoice
    question: How do I bill a customer the same invoice every month?
  - id: get_recurrences_id
    intent: View a recurring invoice schedule
    question: When will a recurring invoice next go out?
  - id: patch_recurrences_id
    intent: Change a recurring invoice schedule
    question: Can I change the end date of a recurring invoice?
  - id: post_recurrences_id_cancel
    intent: Stop a recurring invoice for good
    question: How do I permanently end a recurring invoice?
  - id: post_recurrences_id_pause
    intent: Pause a recurring invoice
    question: Can I temporarily stop a recurring invoice?
  - id: post_recurrences_id_resume
    intent: Resume a paused recurring invoice
    question: How do I restart a paused recurring invoice?
  phrasing_ops: 7
  slug: monite-recurrences-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Roles API from Monite — 2 operation(s) for roles.
  name: Monite Roles API
  phrasing_intents:
  - id: get_roles
    intent: List user roles
    question: What roles exist for my team?
  - id: post_roles
    intent: Create a user role
    question: How do I create an approver role with limited permissions?
  - id: get_roles_id
    intent: Look up one role
    question: What permissions does a specific role have?
  - id: patch_roles_id
    intent: Change a role's name or permissions
    question: How do I give a role more permissions?
  - id: delete_roles_id
    intent: Delete a role
    question: Can I remove a role nobody uses?
  phrasing_ops: 5
  slug: monite-roles-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The System health API from Monite — 1 operation(s) for system health.
  name: Monite System health API
  phrasing_intents:
  - id: get_health
    intent: Check whether the service is up
    question: Is the payments platform up right now?
  phrasing_ops: 1
  slug: monite-system-health-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Tags API from Monite — 2 operation(s) for tags.
  name: Monite Tags API
  phrasing_intents:
  - id: get_tags
    intent: List tags
    question: What tags do we use to organize documents?
  - id: post_tags
    intent: Create a tag
    question: How do I make a new label like Marketing for bills?
  - id: get_tags_id
    intent: View a tag
    question: What category is a particular tag in?
  - id: patch_tags_id
    intent: Rename or edit a tag
    question: Can I rename a tag without retagging everything?
  - id: delete_tags_id
    intent: Delete a tag everywhere
    question: If I delete a tag, is it removed from all documents?
  phrasing_ops: 5
  slug: monite-tags-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Text templates API from Monite — 3 operation(s) for text templates.
  name: Monite Text templates API
  phrasing_intents:
  - id: get_text_templates
    intent: List my document text templates
    question: Which text templates do I have for invoices and quotes?
  - id: post_text_templates
    intent: Create a text template for documents
    question: How do I write a standard message to use on my invoices?
  - id: get_text_templates_id
    intent: Look up one text template
    question: How do I read the wording of a specific template?
  - id: patch_text_templates_id
    intent: Edit a text template
    question: How do I change the wording of an existing template?
  - id: delete_text_templates_id
    intent: Delete a text template
    question: Can I remove a text template I no longer use?
  - id: post_text_templates_id_make_default
    intent: Make a text template the default
    question: How do I pick which text goes on new invoices by default?
  phrasing_ops: 6
  slug: monite-text-templates-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Transactions API from Monite — 3 operation(s) for transactions.
  name: Monite Transactions API
  phrasing_intents:
  - id: get_transactions
    intent: List card and spend transactions
    question: Which transactions did we make over a certain amount?
  - id: post_transactions
    intent: Record a transaction
    question: How do I log a card purchase as a transaction?
  - id: post_transactions_bulk
    intent: Import many transactions at once
    question: Can I upload a batch of transactions in one go?
  - id: get_transactions_id
    intent: View one transaction
    question: What are the details of a specific purchase?
  - id: patch_transactions_id
    intent: Edit a transaction
    question: Can I correct the amount on a recorded transaction?
  - id: delete_transactions_id
    intent: Delete a transaction
    question: Can I delete a transaction recorded twice?
  phrasing_ops: 6
  slug: monite-transactions-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The VAT rates API from Monite — 1 operation(s) for vat rates.
  name: Monite VAT rates API
  phrasing_intents:
  - id: get_vat_rates
    intent: Find the right VAT rates to charge
    question: Which VAT rates apply when I invoice this customer?
  phrasing_ops: 1
  slug: monite-vat-rates-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Webhook deliveries API from Monite — 2 operation(s) for webhook deliveries.
  name: Monite Webhook deliveries API
  phrasing_intents:
  - id: get_webhooks
    intent: Webhook delivery log (older webhooks path)
    question: Is the legacy webhooks path for delivery logs still usable?
  - id: get_webhook_deliveries
    intent: Check webhook delivery attempts
    question: Did our webhook notifications reach our server?
  phrasing_ops: 2
  slug: monite-webhook-deliveries-api
- baseURL: https://api.monite.com/v1
  baseurl_source: declared
  description: The Webhook subscriptions API from Monite — 10 operation(s) for webhook subscriptions.
  name: Monite Webhook subscriptions API
  phrasing_intents:
  - id: get_webhook_settings
    intent: List my webhook settings
    question: Which webhook settings do I have set up on the older webhook settings endpoint?
  - id: post_webhook_settings
    intent: Create a webhook setting for events
    question: How do I get notified at my URL when something changes on the older webhook settings endpoint?
  - id: get_webhook_settings_id
    intent: Look up one webhook setting
    question: What URL and events does this webhook setting use?
  - id: patch_webhook_settings_id
    intent: Change a webhook setting
    question: Can I change the URL of an existing webhook setting?
  - id: delete_webhook_settings_id
    intent: Delete a webhook setting
    question: How do I permanently remove a webhook setting?
  - id: post_webhook_settings_id_disable
    intent: Pause a webhook setting
    question: Can I temporarily turn off a webhook setting without deleting it?
  - id: post_webhook_settings_id_enable
    intent: Turn a webhook setting back on
    question: How do I re-enable a paused webhook setting?
  - id: post_webhook_settings_id_regenerate_secret
    intent: Rotate the signing secret of a webhook setting
    question: How do I rotate the secret on a webhook setting?
  phrasing_ops: 16
  slug: monite-webhook-subscriptions-api
artifact_total: 150
asyncapis:
- description: ''
  name: Monite Webhooks
  slug: monite-webhooks
common:
- group: other
  href: https://artifacts.apis.io/monite/capabilities/monite-capability-edges.yml
  title: Monite Business Capability Map
  type: CapabilityMap
  url: capabilities/monite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/monite/agentic-access/monite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monite-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/monite/rate-limits/monite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monite-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/monite/rules/monite-rules.yml
  title: ''
  type: Spectral
  url: rules/monite-rules.yml
- group: design
  href: https://artifacts.apis.io/monite/rules/monite-api-style-guide-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/monite-api-style-guide-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/monite/json-ld/monite-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monite-context.jsonld
- group: design
  href: https://artifacts.apis.io/monite/vocabulary/monite-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monite-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/monite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/monite/asyncapi/monite-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/monite-webhooks.yml
- group: design
  href: https://artifacts.apis.io/monite/data-model/monite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monite-data-model.yml
- group: design
  href: https://artifacts.apis.io/monite/components/monite-components.yml
  title: ''
  type: Components
  url: components/monite-components.yml
- group: operate
  href: https://artifacts.apis.io/monite/changelog/monite-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/monite-changelog.yml
- group: design
  href: https://artifacts.apis.io/monite/conventions/monite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monite-conventions.yml
- group: start
  href: https://artifacts.apis.io/monite/sandbox/monite-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/monite-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/monite/scopes/monite-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/monite-scopes.yml
- group: operate
  href: https://artifacts.apis.io/monite/lifecycle/monite-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/monite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/monite/lifecycle/monite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/monite/errors/monite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/monite/conformance/monite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monite-conformance.yml
- group: other
  href: https://artifacts.apis.io/monite/overlays/monite-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/monite-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/monite/llms/monite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monite-llms.txt
- group: build
  href: https://artifacts.apis.io/monite/mcp/monite-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/monite-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/monite/mcp/monite-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/monite-mcp.yml
- group: agent
  href: https://artifacts.apis.io/monite/well-known/monite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monite-well-known.yml
- group: other
  href: https://artifacts.apis.io/monite/hosts/monite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/monite-hosts.yml
- group: other
  href: https://artifacts.apis.io/monite/vendors/monite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/monite-vendors.yml
- group: build
  href: https://artifacts.apis.io/monite/packages/monite-packages.yml
  title: ''
  type: SDKs
  url: packages/monite-packages.yml
- group: build
  href: https://artifacts.apis.io/monite/packages/monite-packages.yml
  title: ''
  type: Packages
  url: packages/monite-packages.yml
- group: auth
  href: https://artifacts.apis.io/monite/authentication/monite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monite-authentication.yml
- group: auth
  href: https://artifacts.apis.io/monite/security/monite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docs.monite.com/api/concepts/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.monite.com/home
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.monite.com/get-started/credentials
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.monite.com/intro/release-notes/index
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.sandbox.monite.com/
- group: start
  title: ''
  type: SignUp
  url: https://portal.sandbox.monite.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://portal.sandbox.monite.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://docs.monite.com/intro/support
- group: company
  title: ''
  type: Blog
  url: https://www.monite.com/blog
- group: company
  title: ''
  type: About
  url: https://www.monite.com/about
- group: start
  title: ''
  type: Demo
  url: https://www.monite.com/free-demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/team-monite
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/monite/workspace/monite-public-workspace
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.monite.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.monite.com/data-privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.monite.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/monitehq
- group: other
  title: ''
  type: X
  url: https://x.com/Monite_
- group: docs
  title: ''
  type: StyleGuide
  url: https://github.com/team-monite/api-style-guide
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/team-monite/api-style-guide/blob/6b3d64c03345a46a5bd643a7e93d15b49716332f/spectral/monite.all.yaml
- group: commercial
  href: https://artifacts.apis.io/monite/terms/monite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/monite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/monite/privacy/monite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monite/eligibility/monite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/monite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/monite/ai-preferences/monite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/monite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/monite/data-license/monite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/monite-data-license.yml
created: '2026-10-09'
description: Monite (Monite GmbH) is an embedded finance API platform that lets neobanks and B2B SaaS platforms add invoicing, accounts payable automation, payments and related financial workflows to their own products, with a fully embeddable SDK and UI components. Its REST API (api.monite.com, with a sandbox at api.sandbox.monite.com) is documented at docs.monite.com, and the company publishes a public API style guide with Spectral rules on GitHub.
image: https://framerusercontent.com/images/PH8mkvz4WO907aVf6N6yabuqhA.png
json_schemas:
- name: AccessTokenResponse
  property_count: 3
  slug: monite-access-token-response
- name: AccountingConnectionList
  property_count: 1
  slug: monite-accounting-connection-list
- name: AccountingConnectionResponse
  property_count: 9
  slug: monite-accounting-connection-response
- name: AccountingCostCenterCreateRequest
  property_count: 2
  slug: monite-accounting-cost-center-create-request
- name: AccountingCostCenterListResponse
  property_count: 3
  slug: monite-accounting-cost-center-list-response
- name: AccountingCostCenterResponse
  property_count: 6
  slug: monite-accounting-cost-center-response
- name: AccountingCostCenterUpdateRequest
  property_count: 2
  slug: monite-accounting-cost-center-update-request
- name: AccountingMessageResponse
  property_count: 1
  slug: monite-accounting-message-response
- name: AccountingPayableList
  property_count: 1
  slug: monite-accounting-payable-list
- name: AccountingPayable
  property_count: 15
  slug: monite-accounting-payable
- name: AccountingReceivableList
  property_count: 1
  slug: monite-accounting-receivable-list
- name: AccountingReceivable
  property_count: 10
  slug: monite-accounting-receivable
- name: AccountingTaxRateCreateRequest
  property_count: 4
  slug: monite-accounting-tax-rate-create-request
- name: AccountingTaxRateListResponse
  property_count: 3
  slug: monite-accounting-tax-rate-list-response
- name: AccountingTaxRateResponse
  property_count: 11
  slug: monite-accounting-tax-rate-response
- name: AccountingTaxRateUpdateRequest
  property_count: 4
  slug: monite-accounting-tax-rate-update-request
- name: ApprovalPolicyCreate
  property_count: 7
  slug: monite-approval-policy-create
- name: ApprovalPolicyResourceList
  property_count: 3
  slug: monite-approval-policy-resource-list
- name: ApprovalPolicyResource
  property_count: 13
  slug: monite-approval-policy-resource
- name: ApprovalPolicyUpdate
  property_count: 8
  slug: monite-approval-policy-update
- name: ApprovalProcessStepResourceList
  property_count: 1
  slug: monite-approval-process-step-resource-list
- name: ApprovalRequestCreateRequest
  property_count: 0
  slug: monite-approval-request-create-request
- name: ApprovalRequestResourceList
  property_count: 3
  slug: monite-approval-request-resource-list
- name: ApprovalRequestResourceWithMetadata
  property_count: 12
  slug: monite-approval-request-resource-with-metadata
- name: BatchPaymentLinkRequest
  property_count: 5
  slug: monite-batch-payment-link-request
- name: BatchPaymentLinkResponse
  property_count: 7
  slug: monite-batch-payment-link-response
- name: BatchPaymentLinkWithPaymentIntents
  property_count: 8
  slug: monite-batch-payment-link-with-payment-intents
- name: CommentCreateRequest
  property_count: 4
  slug: monite-comment-create-request
- name: CommentResourceList
  property_count: 3
  slug: monite-comment-resource-list
- name: CommentResource
  property_count: 10
  slug: monite-comment-resource
- name: CommentUpdateRequest
  property_count: 2
  slug: monite-comment-update-request
- name: CounterpartAddressResourceList
  property_count: 1
  slug: monite-counterpart-address-resource-list
- name: CounterpartAddressResponseWithCounterpartID
  property_count: 9
  slug: monite-counterpart-address-response-with-counterpart-id
- name: CounterpartAddress
  property_count: 6
  slug: monite-counterpart-address
- name: CounterpartBankAccountResourceList
  property_count: 1
  slug: monite-counterpart-bank-account-resource-list
- name: CounterpartBankAccountResponse
  property_count: 15
  slug: monite-counterpart-bank-account-response
- name: CounterpartContactResponse
  property_count: 9
  slug: monite-counterpart-contact-response
- name: CounterpartContactsResourceList
  property_count: 1
  slug: monite-counterpart-contacts-resource-list
- name: CounterpartEinvoicingCredentialResponseList
  property_count: 1
  slug: monite-counterpart-einvoicing-credential-response-list
- name: CounterpartEinvoicingCredentialResponse
  property_count: 3
  slug: monite-counterpart-einvoicing-credential-response
- name: CounterpartUpdateAddress
  property_count: 6
  slug: monite-counterpart-update-address
- name: CounterpartUpdateVatID
  property_count: 3
  slug: monite-counterpart-update-vat-id
- name: CounterpartVatID
  property_count: 3
  slug: monite-counterpart-vat-id
- name: CounterpartVatIDResponse
  property_count: 5
  slug: monite-counterpart-vat-idresponse
- name: CreateCounterpartBankAccount
  property_count: 11
  slug: monite-create-counterpart-bank-account
- name: CreateCounterpartContactPayload
  property_count: 6
  slug: monite-create-counterpart-contact-payload
- name: CreateCounterpartEinvoicingCredentialPayload
  property_count: 0
  slug: monite-create-counterpart-einvoicing-credential-payload
- name: CreditNoteResponse
  property_count: 34
  slug: monite-credit-note-response
- name: DeliveryNoteResource
  property_count: 23
  slug: monite-delivery-note-resource
- name: MessageResponse
  property_count: 1
  slug: monite-message-response
- name: ObtainTokenPayload
  property_count: 4
  slug: monite-obtain-token-payload
- name: PayableAnalyticsResponse
  property_count: 1
  slug: monite-payable-analytics-response
- name: PayableResponseSchema
  property_count: 49
  slug: monite-payable-response-schema
- name: PayableUpdateSchema
  property_count: 24
  slug: monite-payable-update-schema
- name: PayableUploadWithDataSchema
  property_count: 24
  slug: monite-payable-upload-with-data-schema
- name: PaymentsBatchPaymentRequest
  property_count: 3
  slug: monite-payments-batch-payment-request
- name: PaymentsBatchPaymentResponse
  property_count: 8
  slug: monite-payments-batch-payment-response
- name: ProcessResource
  property_count: 10
  slug: monite-process-resource
- name: ReceivablesAnalyticsResponse
  property_count: 1
  slug: monite-receivables-analytics-response
- name: ReceivablesSearchRequest
  property_count: 48
  slug: monite-receivables-search-request
- name: RevokeTokenPayload
  property_count: 3
  slug: monite-revoke-token-payload
- name: SyncRecordResourceList
  property_count: 3
  slug: monite-sync-record-resource-list
- name: SyncRecordResource
  property_count: 15
  slug: monite-sync-record-resource
- name: UpdateCounterpartBankAccount
  property_count: 10
  slug: monite-update-counterpart-bank-account
- name: UpdateCounterpartContactPayload
  property_count: 6
  slug: monite-update-counterpart-contact-payload
- name: UpdateCounterpartEinvoicingCredentialSchema
  property_count: 2
  slug: monite-update-counterpart-einvoicing-credential-schema
jsonld:
- class_count: 120
  name: Monite Context
  property_count: 166
  slug: monite-context
layout: provider
mcp_servers:
- description: Monite's llms.txt instructs AI clients (Claude Code, Cursor, etc.) to connect to the MCP server at https://docs.monite.com/_mcp/server. It is a Fern-hosted documentation MCP server (serverInfo name "f
  name: Monite Docs MCP Server
  slug: monite-docs-mcp-server
modified: '2026-10-09'
name: Monite
nav: Providers
network: true
overview: 'Monite publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 70 APIs, including Access tokens API, Accounting connections API, Accounting data pull API, and 67 more. Tagged areas include Company, Embedded Finance, Invoicing, Accounts Payable, and Payments.


  The Monite catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Monite''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, signup flow, support, and 48 more developer resources.'
plans:
- name: Monite Plans Pricing
  plan_count: 0
  slug: monite-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Monite Rate Limits
  slug: monite-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  - monite.openapi-structure.yaml
  - monite.section1-general.yaml
  - monite.section2-language.yaml
  - monite.section3-security.yaml
  - monite.section4-data-types.yaml
  - monite.section5-uri.yaml
  - monite.section6-rest.yaml
  - monite.section7-json.yaml
  - monite.section8-requests.yaml
  - monite.section9-responses.yaml
  - monite.section10-headers.yaml
  - monite.section13-performance.yaml
  - monite.section15-versioning.yaml
  name: Monite — api style guide rules
  rule_count: 0
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 0
  slug: monite-api-style-guide-spectral-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Monite API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: monite-rules
scopes:
- name: Monite Scopes
  scope_count: 27
  slug: monite-scopes
  summary_line: 27 scopes
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.11
  coverage:
    artifact_dirs: 43
    catalog_earned: 71.3
    catalog_earned_first_party: 8.0
    catalog_gap: 43.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 28.0
    contract_quality: 85.3
    developer_ergonomics: 54.1
    discoverability: 90.0
    operational_transparency: 45.2
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.1
      total: 70
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/monite/monite-2026-10-11T111245.png
security:
- kind: authentication
  name: Monite Authentication
  slug: monite-authentication
  summary_line: http/oauth2-style token endpoint · 1 scheme
- kind: domain-security
  name: Monite Domain Security
  slug: monite-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: monite-issue-and-send-invoice
  slug: monite-issue-and-send-invoice
  url: https://artifacts.apis.io/monite/skills/monite-issue-and-send-invoice.md
- name: monite-onboard-entity
  slug: monite-onboard-entity
  url: https://artifacts.apis.io/monite/skills/monite-onboard-entity.md
- name: monite-process-payable
  slug: monite-process-payable
  url: https://artifacts.apis.io/monite/skills/monite-process-payable.md
slug: monite
tags:
- Company
- Embedded Finance
- Invoicing
- Accounts Payable
- Payments
- B2B
- Fintech
- Software-as-a-Service
website: https://docs.monite.com/api/concepts/overview
---
