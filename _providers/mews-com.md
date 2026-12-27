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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 150
  human_in_the_loop: 1
  name: Mews Agentic Access
  operation_count: 291
  slug: mews-com-agentic-access
  summary_line: 291 operations · 150 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Two-way API for channel managers and distribution channels. Mews-side operations let channel managers receive reservations from Mews; channel-manager-side endpoints let Mews push availability, rate, a
  name: Mews Channel Manager API
  slug: mews-channel-manager-api
- description: 'API for Point-of-Sale systems to integrate with Mews — provides real-time visibility into F&B operations including outlets, items, orders, and invoices, and pushes charges onto guest bills inside the '
  name: Mews POS API
  slug: mews-pos-api
- description: Reverse API for loyalty program providers — Mews calls the partner's endpoints to look up members, validate enrollment, fetch tier and benefit data, and record earn/redeem activity during the guest jo
  name: Mews Loyalty Partner API
  slug: mews-loyalty-partner-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Account notes API from Mews — 4 operation(s) for account notes.
  name: Mews Account notes API
  phrasing_intents:
  - id: accountNotes_getAll
    intent: List account notes
    question: What notes have been added to a guest's account?
  - id: accountNotes_add
    intent: Add notes to a guest account
    question: How do I add notes to a guest account in Mews?
  - id: accountNotes_update
    intent: Update account notes
    question: Can I edit the text of an existing account note?
  - id: accountNotes_delete
    intent: Delete account notes
    question: How do I remove notes from a guest account?
  phrasing_ops: 4
  slug: mews-com-account-notes-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Accounting categories API from Mews — 1 operation(s) for accounting categories.
  name: Mews Accounting categories API
  phrasing_intents:
  - id: accountingCategories_getAll
    intent: List accounting categories
    question: What accounting categories exist in my enterprise?
  phrasing_ops: 1
  slug: mews-com-accounting-categories-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Accounting items API from Mews — 2 operation(s) for accounting items.
  name: Mews Accounting items API
  phrasing_intents:
  - id: accountingItems_update
    intent: Move accounting items to a different account or bill
    question: How do I reassign an open order item to another account?
  - id: accountingItems_getAll
    intent: Get accounting items by ID or state
    question: How do I fetch specific accounting items by ID?
  phrasing_ops: 2
  slug: mews-com-accounting-items-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Accounts API from Mews — 3 operation(s) for accounts.
  name: Mews Accounts API
  phrasing_intents:
  - id: accounts_update
    intent: Update existing accounts
    question: How do I update a guest's account details in Mews?
  - id: accounts_addFile
    intent: Upload and link a file to an account
    question: How do I attach a PDF to a guest account?
  - id: accounts_merge
    intent: Merge duplicate accounts
    question: How do I merge two guest accounts into one?
  phrasing_ops: 3
  slug: mews-com-accounts-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Addresses API from Mews — 4 operation(s) for addresses.
  name: Mews Addresses API
  phrasing_intents:
  - id: addresses_getAll
    intent: List addresses across accounts
    question: Which addresses are stored for my accounts?
  - id: addresses_add
    intent: Add addresses to accounts
    question: How do I add new addresses to my accounts?
  - id: addresses_update
    intent: Update existing addresses
    question: How do I correct an address on an account?
  - id: addresses_delete
    intent: Delete addresses
    question: How do I remove an address from an account?
  phrasing_ops: 4
  slug: mews-com-addresses-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Age categories API from Mews — 1 operation(s) for age categories.
  name: Mews Age categories API
  phrasing_intents:
  - id: ageCategories_getAll
    intent: List age categories
    question: What age categories are configured for a service?
  phrasing_ops: 1
  slug: mews-com-age-categories-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Availability adjustments API from Mews — 1 operation(s) for availability adjustments.
  name: Mews Availability adjustments API
  phrasing_intents:
  - id: availabilityAdjustments_getAll
    intent: List availability adjustments
    question: Which availability adjustments have been made across my properties?
  phrasing_ops: 1
  slug: mews-com-availability-adjustments-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Availability blocks API from Mews — 4 operation(s) for availability blocks.
  name: Mews Availability blocks API
  phrasing_intents:
  - id: availabilityBlocks_delete
    intent: Delete availability blocks
    question: Can I delete an availability block that still has active reservations?
  - id: availabilityBlocks_getAll
    intent: List availability blocks
    question: Which availability blocks are set on a property?
  - id: availabilityBlocks_add
    intent: Add availability blocks
    question: How do I group related availability updates into an availability block?
  - id: availabilityBlocks_update
    intent: Update availability blocks
    question: Can I change the details of an existing availability block?
  phrasing_ops: 4
  slug: mews-com-availability-blocks-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Billing automations API from Mews — 5 operation(s) for billing automations.
  name: Mews Billing automations API
  phrasing_intents:
  - id: billingAutomations_getAll
    intent: List billing automations
    question: Which billing automations are set up for my properties?
  - id: billingAutomations_add
    intent: Create billing automations
    question: How do I set up a new billing automation for a company?
  - id: billingAutomations_update
    intent: Update billing automations
    question: Can I change an existing billing automation's settings?
  - id: billingAutomations_updateAssignments
    intent: Add, update or remove billing automation assignments
    question: How do I assign a billing automation to a company?
  - id: billingAutomations_delete
    intent: Delete billing automations
    question: How do I delete a billing automation?
  phrasing_ops: 5
  slug: mews-com-billing-automations-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Bills API from Mews — 6 operation(s) for bills.
  name: Mews Bills API
  phrasing_intents:
  - id: bills_update
    intent: Update existing bills
    question: Can I change the amounts on bills that have already been issued?
  - id: bills_getAll
    intent: List all bills
    question: Which bills have been issued to a particular customer?
  - id: bills_getPdf
    intent: Get a PDF of a bill
    question: How do I print a copy of a bill for a guest?
  - id: bills_add
    intent: Create empty bills
    question: How do I create a blank bill for a guest account?
  - id: bills_delete
    intent: Delete empty bills
    question: Can I delete a bill that still has charges on it?
  - id: bills_close
    intent: Close a bill and set its type
    question: How do I mark a bill as paid and close it?
  phrasing_ops: 6
  slug: mews-com-bills-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The BookingEngineApi API from Mews — 21 operation(s) for bookingengineapi.
  name: Mews BookingEngineApi API
  phrasing_intents:
  - id: postApiBookingEngineV1ServicesGetAvailability
    intent: Check a service's availability (POST)
    question: How do I check if a spa treatment is still available for a date range?
  - id: optionsApiBookingEngineV1ServicesGetAvailability
    intent: Describe the service availability endpoint
    question: What does the service availability endpoint accept for a language code?
  - id: getApiBookingEngineV1ServicesGetAvailability
    intent: Check a service's availability (GET)
    question: Can I check a service's availability for a date range with a GET request?
  - id: postApiBookingEngineV1ReservationsGetPricing
    intent: Get pricing for a reservation
    question: How much will a booking for a room category cost for a given stay?
  - id: optionsApiBookingEngineV1ReservationsGetPricing
    intent: Describe the reservation pricing endpoint
    question: What does the reservation pricing endpoint accept for a culture code?
  - id: postApiBookingEngineV1AvailabilityBlocksGetAll
    intent: Get availability blocks (POST)
    question: How do I fetch a batch of availability blocks by id?
  - id: optionsApiBookingEngineV1AvailabilityBlocksGetAll
    intent: Describe the availability block batch endpoint
    question: What does the availability block batch endpoint accept for a language code?
  - id: getApiBookingEngineV1AvailabilityBlocksGetAll
    intent: Get availability blocks (GET)
    question: Can I fetch several availability blocks by id with a GET?
  phrasing_ops: 55
  slug: mews-com-bookingengineapi-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Business segments API from Mews — 1 operation(s) for business segments.
  name: Mews Business segments API
  phrasing_intents:
  - id: businessSegments_getAll
    intent: List business segments
    question: Which business segments exist in my portfolio?
  phrasing_ops: 1
  slug: mews-com-business-segments-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Cancellation policies API from Mews — 3 operation(s) for cancellation policies.
  name: Mews Cancellation policies API
  phrasing_intents:
  - id: cancellationPolicies_getAll
    intent: List cancellation policies
    question: Which cancellation policies apply to a given service?
  - id: cancellationPolicies_getByReservations
    intent: Get cancellation policies for reservations
    question: What cancellation policy applies to a specific reservation?
  - id: cancellationPolicies_getByRates
    intent: Get cancellation policies for rates
    question: What cancellation policy applies to a rate over a date range?
  phrasing_ops: 3
  slug: mews-com-cancellation-policies-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Cashier transactions API from Mews — 1 operation(s) for cashier transactions.
  name: Mews Cashier transactions API
  phrasing_intents:
  - id: cashierTransactions_getAll
    intent: List cash register transactions
    question: How do I pull all cash register transactions from Mews?
  phrasing_ops: 1
  slug: mews-com-cashier-transactions-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Cashiers API from Mews — 1 operation(s) for cashiers.
  name: Mews Cashiers API
  phrasing_intents:
  - id: cashiers_getAll
    intent: List cashiers
    question: Which cashiers are set up in my Mews account?
  phrasing_ops: 1
  slug: mews-com-cashiers-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Commands API from Mews — 7 operation(s) for commands.
  name: Mews Commands API
  phrasing_intents:
  - id: commands_getAllByIds
    intent: Get several connector commands by id
    question: How do I fetch a batch of connector commands when I know their ids?
  - id: commands_getAllActive
    intent: List connector commands still pending
    question: Which connector commands are still pending or received from my client's point of view?
  - id: commands_addPrinter
    intent: Queue a document to print on a printer
    question: How do I send a PDF to a printer device for printing?
  - id: commands_addKeyCutter
    intent: Cut keys for a reservation
    question: How do I cut keys for a guest's reservation on a key cutter?
  - id: commands_addPaymentTerminal
    intent: Take a payment on a payment terminal
    question: How do I take a customer's payment on a payment terminal?
  - id: commands_update
    intent: Update a connector command's state
    question: How do I mark a connector command as processed or cancelled?
  - id: fiscalMachineCommands_getAll
    intent: List fiscal machine commands
    question: What fiscal machine commands have been issued?
  phrasing_ops: 7
  slug: mews-com-commands-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Companies API from Mews — 4 operation(s) for companies.
  name: Mews Companies API
  phrasing_intents:
  - id: companies_add
    intent: Add a company profile
    question: How do I add a new company profile to the enterprise?
  - id: companies_update
    intent: Update a company profile
    question: How do I change a company's invoicing email or billing code?
  - id: companies_getAll
    intent: List company profiles
    question: Which companies are in my enterprise?
  - id: companies_delete
    intent: Delete company profiles
    question: How do I delete companies from the enterprise?
  phrasing_ops: 4
  slug: mews-com-companies-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Companionships API from Mews — 1 operation(s) for companionships.
  name: Mews Companionships API
  phrasing_intents:
  - id: companionships_getAll
    intent: List companionships for customers, reservations or groups
    question: Which guests are linked to a particular reservation or reservation group?
  phrasing_ops: 1
  slug: mews-com-companionships-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Company contracts API from Mews — 4 operation(s) for company contracts.
  name: Mews Company contracts API
  phrasing_intents:
  - id: companyContracts_getAll
    intent: List travel agency contracts
    question: Which travel agency contracts exist between my enterprise and other companies?
  - id: companyContracts_add
    intent: Add travel agency contracts
    question: How do I add new contracts with travel agencies?
  - id: companyContracts_update
    intent: Update travel agency contracts
    question: Can I change the terms of an existing travel agency contract?
  - id: companyContracts_delete
    intent: Delete travel agency contracts
    question: How do I delete travel agency contracts?
  phrasing_ops: 4
  slug: mews-com-company-contracts-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Configuration API from Mews — 1 operation(s) for configuration.
  name: Mews Configuration API
  phrasing_intents:
  - id: configuration_get
    intent: Get an enterprise's configuration
    question: What configuration is set up for my enterprise?
  phrasing_ops: 1
  slug: mews-com-configuration-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Counters API from Mews — 1 operation(s) for counters.
  name: Mews Counters API
  phrasing_intents:
  - id: counters_getAll
    intent: List counters
    question: Which counters exist in my enterprise?
  phrasing_ops: 1
  slug: mews-com-counters-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Countries API from Mews — 1 operation(s) for countries.
  name: Mews Countries API
  phrasing_intents:
  - id: countries_getAll
    intent: List all supported countries
    question: Which countries does the connector API support?
  phrasing_ops: 1
  slug: mews-com-countries-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Credit cards API from Mews — 4 operation(s) for credit cards.
  name: Mews Credit cards API
  phrasing_intents:
  - id: creditCards_getAll
    intent: List credit cards
    question: Which credit cards are stored for my customers?
  - id: creditCards_addTokenized
    intent: Add a tokenized credit card
    question: How do I add a guest's card to their profile?
  - id: creditCards_charge
    intent: Charge a credit card
    question: How do I charge a guest's card for a reservation?
  - id: creditCards_disable
    intent: Disable a gateway credit card
    question: Can I disable a card that was added to a customer?
  phrasing_ops: 4
  slug: mews-com-credit-cards-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Currencies API from Mews — 1 operation(s) for currencies.
  name: Mews Currencies API
  phrasing_intents:
  - id: currencies_getAll
    intent: List all supported currencies
    question: Which currencies does the connector API support?
  phrasing_ops: 1
  slug: mews-com-currencies-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Customers API from Mews — 8 operation(s) for customers.
  name: Mews Customers API
  phrasing_intents:
  - id: customers_getAll
    intent: List all customers
    question: How do I pull every customer profile from Mews?
  - id: customers_search
    intent: Search customers active in the enterprise
    question: Which guests are companions of checked-in reservations?
  - id: customers_getOpenItems
    intent: Get a customer's open items
    question: What does a guest owe on their account?
  - id: customers_add
    intent: Add a customer
    question: How do I add a new guest profile?
  - id: customers_update
    intent: Update a customer's profile
    question: Can I change a guest's email address?
  - id: customers_merge
    intent: Merge customer profiles
    question: How do I merge duplicate guest profiles?
  - id: customers_addFile
    intent: Attach a file to a customer profile
    question: How do I attach a passport or ID to a guest profile?
  - id: customers_getRelationships
    intent: Get relationships between customers
    question: Which guests are spouses or friends of each other?
  phrasing_ops: 8
  slug: mews-com-customers-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Departments API from Mews — 1 operation(s) for departments.
  name: Mews Departments API
  phrasing_intents:
  - id: departments_getAll
    intent: List departments across enterprises
    question: Which departments exist across my connected enterprises?
  phrasing_ops: 1
  slug: mews-com-departments-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Devices API from Mews — 1 operation(s) for devices.
  name: Mews Devices API
  phrasing_intents:
  - id: devices_getAll
    intent: List all devices in the enterprise
    question: Which devices are registered in my enterprise?
  phrasing_ops: 1
  slug: mews-com-devices-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The DistributorApi API from Mews — 20 operation(s) for distributorapi.
  name: Mews DistributorApi API
  phrasing_intents:
  - id: postApiDistributorV1HotelsGetAvailability
    intent: Check hotel room availability
    question: Is a hotel room available for my dates?
  - id: optionsApiDistributorV1HotelsGetAvailability
    intent: Describe the hotel availability endpoint
    question: What does the hotel availability endpoint accept?
  - id: postApiDistributorV1ServicesGetAvailability
    intent: Check service availability
    question: Is a spa or activity available on my dates?
  - id: optionsApiDistributorV1ServicesGetAvailability
    intent: Describe the service availability endpoint
    question: What does the service availability endpoint accept?
  - id: postApiDistributorV1ReservationsGetPricing
    intent: Get pricing for a hotel reservation
    question: How much does a hotel stay cost?
  - id: optionsApiDistributorV1ReservationsGetPricing
    intent: Describe the reservation pricing endpoint
    question: What does the reservation pricing endpoint accept?
  - id: postApiDistributorV1AvailabilityBlocksGetAll
    intent: Get availability blocks for an enterprise
    question: What availability blocks exist for an enterprise?
  - id: optionsApiDistributorV1AvailabilityBlocksGetAll
    intent: Describe the availability blocks endpoint
    question: What does the availability blocks endpoint accept?
  phrasing_ops: 39
  slug: mews-com-distributorapi-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Enterprises API from Mews — 1 operation(s) for enterprises.
  name: Mews Enterprises API
  phrasing_intents:
  - id: enterprises_getAll
    intent: List connector enterprises
    question: Which enterprises are connected to my app?
  phrasing_ops: 1
  slug: mews-com-enterprises-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Exchange rates API from Mews — 1 operation(s) for exchange rates.
  name: Mews Exchange rates API
  phrasing_intents:
  - id: exchangeRates_getAll
    intent: Get currency exchange rates
    question: What exchange rates are available for my enterprise?
  phrasing_ops: 1
  slug: mews-com-exchange-rates-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Exports API from Mews — 2 operation(s) for exports.
  name: Mews Exports API
  phrasing_intents:
  - id: exports_add
    intent: Request an export of entities
    question: How do I export all reservations or payments from Mews?
  - id: exports_getAll
    intent: Get the status of exports
    question: Which exports have finished downloading?
  phrasing_ops: 2
  slug: mews-com-exports-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Identity documents API from Mews — 5 operation(s) for identity documents.
  name: Mews Identity documents API
  phrasing_intents:
  - id: identityDocuments_getAll
    intent: List identity documents for customers
    question: Which identity documents have been uploaded for a set of guests?
  - id: identityDocuments_delete
    intent: Delete identity documents
    question: How do I remove specific identity documents from a guest?
  - id: identityDocuments_clear
    intent: Clear all identity documents for customers
    question: Can I wipe every identity document on a guest's file?
  - id: identityDocuments_update
    intent: Update identity documents
    question: How do I correct the details on an existing identity document?
  - id: identityDocuments_add
    intent: Add identity documents
    question: How do I upload a new passport or ID for a guest?
  phrasing_ops: 5
  slug: mews-com-identity-documents-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Images API from Mews — 1 operation(s) for images.
  name: Mews Images API
  phrasing_intents:
  - id: images_getUrls
    intent: Get URLs for images
    question: How do I get download links for images stored in Mews?
  phrasing_ops: 1
  slug: mews-com-images-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Languages API from Mews — 2 operation(s) for languages.
  name: Mews Languages API
  phrasing_intents:
  - id: languages_getAll
    intent: List all supported languages
    question: Which languages does the connector API support?
  - id: languages_getTexts
    intent: Get translated texts for languages
    question: How do I get the translated texts for a set of languages?
  phrasing_ops: 2
  slug: mews-com-languages-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Ledger balances API from Mews — 1 operation(s) for ledger balances.
  name: Mews Ledger balances API
  phrasing_intents:
  - id: ledgerBalances_getAll
    intent: Get daily ledger balances for a date range
    question: What were the opening and closing balances of my ledgers each day last month?
  phrasing_ops: 1
  slug: mews-com-ledger-balances-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Loyalty memberships API from Mews — 4 operation(s) for loyalty memberships.
  name: Mews Loyalty memberships API
  phrasing_intents:
  - id: loyaltyMemberships_getAll
    intent: List loyalty memberships
    question: Which loyalty memberships exist across my enterprise?
  - id: loyaltyMemberships_add
    intent: Add loyalty memberships
    question: How do I add new loyalty memberships to the enterprise?
  - id: loyaltyMemberships_update
    intent: Update loyalty memberships
    question: How do I change details of existing loyalty memberships?
  - id: loyaltyMemberships_delete
    intent: Delete loyalty memberships
    question: How do I delete loyalty memberships?
  phrasing_ops: 4
  slug: mews-com-loyalty-memberships-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Loyalty programs API from Mews — 4 operation(s) for loyalty programs.
  name: Mews Loyalty programs API
  phrasing_intents:
  - id: loyaltyPrograms_getAll
    intent: List loyalty programs
    question: Which loyalty programs exist in my enterprise?
  - id: loyaltyPrograms_add
    intent: Add loyalty programs
    question: How do I add a new loyalty program to my enterprise?
  - id: loyaltyPrograms_update
    intent: Update loyalty programs
    question: Can I change the details of an existing loyalty program?
  - id: loyaltyPrograms_delete
    intent: Delete loyalty programs
    question: How do I delete loyalty programs that are no longer used?
  phrasing_ops: 4
  slug: mews-com-loyalty-programs-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Loyalty tiers API from Mews — 4 operation(s) for loyalty tiers.
  name: Mews Loyalty tiers API
  phrasing_intents:
  - id: loyaltyTiers_getAll
    intent: List loyalty tiers
    question: What loyalty tiers exist in my loyalty program?
  - id: loyaltyTiers_add
    intent: Add loyalty tiers to a program
    question: How do I add new loyalty tiers to a loyalty program?
  - id: loyaltyTiers_update
    intent: Update loyalty tiers
    question: How do I change the details of an existing loyalty tier?
  - id: loyaltyTiers_delete
    intent: Delete loyalty tiers
    question: How do I remove loyalty tiers I no longer offer?
  phrasing_ops: 4
  slug: mews-com-loyalty-tiers-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Message threads API from Mews — 2 operation(s) for message threads.
  name: Mews Message threads API
  phrasing_intents:
  - id: messageThreads_getAll
    intent: List message threads
    question: Which message threads have been created in a date range?
  - id: messageThreads_add
    intent: Start a message thread
    question: How do I start a new message thread on behalf of a customer?
  phrasing_ops: 2
  slug: mews-com-message-threads-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Messages API from Mews — 2 operation(s) for messages.
  name: Mews Messages API
  phrasing_intents:
  - id: messages_getAll
    intent: Get messages from message threads
    question: How do I read the messages inside message threads I created?
  - id: messages_add
    intent: Add messages to message threads
    question: How do I post a reply into a message thread I created?
  phrasing_ops: 2
  slug: mews-com-messages-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Order items API from Mews — 2 operation(s) for order items.
  name: Mews Order items API
  phrasing_intents:
  - id: orderItems_cancel
    intent: Cancel order items
    question: How do I cancel several order items at once?
  - id: orderItems_getAll
    intent: List order items
    question: Which order items have been consumed or canceled?
  phrasing_ops: 2
  slug: mews-com-order-items-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Orders API from Mews — 1 operation(s) for orders.
  name: Mews Orders API
  phrasing_intents:
  - id: orders_add
    intent: Add a product order to a customer
    question: How do I charge a guest for a product they bought in the hotel?
  phrasing_ops: 1
  slug: mews-com-orders-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Outlet bills API from Mews — 1 operation(s) for outlet bills.
  name: Mews Outlet bills API
  phrasing_intents:
  - id: outletBills_add
    intent: Add outlet bills with items
    question: How do I post new outlet bills from my POS to Mews?
  phrasing_ops: 1
  slug: mews-com-outlet-bills-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Outlet items API from Mews — 1 operation(s) for outlet items.
  name: Mews Outlet items API
  phrasing_intents:
  - id: outletItems_getAll
    intent: List outlet items consumed in a period
    question: Which outlet items were consumed by restaurants in a date range?
  phrasing_ops: 1
  slug: mews-com-outlet-items-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Outlets API from Mews — 1 operation(s) for outlets.
  name: Mews Outlets API
  phrasing_intents:
  - id: outlets_getAll
    intent: List outlets in an enterprise
    question: Which outlets exist in my enterprise?
  phrasing_ops: 1
  slug: mews-com-outlets-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Payment method requests API from Mews — 1 operation(s) for payment method requests.
  name: Mews Payment method requests API
  phrasing_intents:
  - id: paymentMethodRequests_add
    intent: Request a guest's payment method
    question: How do I collect a guest's card without charging them right away?
  phrasing_ops: 1
  slug: mews-com-payment-method-requests-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Payment plans API from Mews — 1 operation(s) for payment plans.
  name: Mews Payment plans API
  phrasing_intents:
  - id: billingAutomationPaymentPlans_add
    intent: Add a billing automation payment plan
    question: How do I set up a recurring payment plan tied to a billing automation?
  phrasing_ops: 1
  slug: mews-com-payment-plans-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Payment requests API from Mews — 3 operation(s) for payment requests.
  name: Mews Payment requests API
  phrasing_intents:
  - id: paymentRequests_getAll
    intent: List payment requests
    question: Which payment requests have been issued to a customer?
  - id: paymentRequests_add
    intent: Issue a payment request
    question: How do I send a payment request to a hotel guest?
  - id: paymentRequests_cancel
    intent: Cancel pending payment requests
    question: Can I cancel a payment request that hasn't been paid yet?
  phrasing_ops: 3
  slug: mews-com-payment-requests-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Payments API from Mews — 5 operation(s) for payments.
  name: Mews Payments API
  phrasing_intents:
  - id: payments_getAll
    intent: List payments across properties
    question: How do I pull all payments from every property I have access to?
  - id: payments_refund
    intent: Refund a payment
    question: How do I refund a guest's card payment?
  - id: payments_addCreditCard
    intent: Record a credit card payment
    question: How do I record a card payment taken outside Mews?
  - id: payments_addExternal
    intent: Record an external payment
    question: How do I track a payment made outside Mews, like cash or a check?
  - id: payments_addAlternative
    intent: Record an alternative payment
    question: How do I record a payment made through a third-party alternative payment method?
  phrasing_ops: 5
  slug: mews-com-payments-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Preauthorizations API from Mews — 1 operation(s) for preauthorizations.
  name: Mews Preauthorizations API
  phrasing_intents:
  - id: preauthorizations_getAllByCustomers
    intent: Get preauthorizations for customers
    question: Which preauthorizations have been taken out against my guests?
  phrasing_ops: 1
  slug: mews-com-preauthorizations-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Product categories API from Mews — 1 operation(s) for product categories.
  name: Mews Product categories API
  phrasing_intents:
  - id: productCategories_getAll
    intent: List product categories for services
    question: Which product categories exist for a set of services?
  phrasing_ops: 1
  slug: mews-com-product-categories-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Product service orders API from Mews — 1 operation(s) for product service orders.
  name: Mews Product service orders API
  phrasing_intents:
  - id: productServiceOrders_getAll
    intent: List product service orders
    question: How do I pull product service orders for a set of service IDs?
  phrasing_ops: 1
  slug: mews-com-product-service-orders-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Products API from Mews — 4 operation(s) for products.
  name: Mews Products API
  phrasing_intents:
  - id: products_getPricing
    intent: Get a product's price over time
    question: What is the price of a product for a given date range?
  - id: products_updatePrice
    intent: Update a product's price
    question: How do I change the price of a product?
  - id: products_getAll
    intent: List products offered with a service
    question: Which products are offered together with a service?
  - id: products_delete
    intent: Delete products
    question: How do I remove products from a property?
  phrasing_ops: 4
  slug: mews-com-products-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Rate groups API from Mews — 1 operation(s) for rate groups.
  name: Mews Rate groups API
  phrasing_intents:
  - id: rateGroups_getAll
    intent: List rate groups
    question: Which rate groups are available for my connector?
  phrasing_ops: 1
  slug: mews-com-rate-groups-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Rates API from Mews — 7 operation(s) for rates.
  name: Mews Rates API
  phrasing_intents:
  - id: rates_updateCapacityOffset
    intent: Update capacity offset pricing for rates
    question: How do I change the capacity offset pricing on a rate?
  - id: rates_getAll
    intent: List all rates for services
    question: What pricing setups exist for my enterprise's services?
  - id: rates_add
    intent: Create rates for an enterprise
    question: How do I add new rates to an enterprise?
  - id: rates_set
    intent: Create or update rates
    question: Can I create a rate if it doesn't exist yet, or update it if it does?
  - id: rates_delete
    intent: Delete rates
    question: How do I remove rates from an enterprise?
  - id: rates_getPricing
    intent: Get price for a rate over a time interval
    question: What price does a rate charge over a given date range?
  - id: rates_updatePrice
    intent: Update a rate's price over time
    question: How do I change a rate's price for a specific period?
  phrasing_ops: 7
  slug: mews-com-rates-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Reservation groups API from Mews — 1 operation(s) for reservation groups.
  name: Mews Reservation groups API
  phrasing_intents:
  - id: reservationGroups_getAll
    intent: List reservation groups
    question: Which reservation groups exist in my portfolio?
  phrasing_ops: 1
  slug: mews-com-reservation-groups-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Reservations API from Mews — 16 operation(s) for reservations.
  name: Mews Reservations API
  phrasing_intents:
  - id: reservations_getChannelManagerDetails
    intent: Get channel manager details for reservations
    question: Which channel manager details are stored for a set of reservations?
  - id: reservations_getAll_2023-06-06
    intent: List reservations (2023-06-06)
    question: How do I list all reservations for a date range using the 2023-06-06 version?
  - id: reservations_getAll
    intent: List reservations (2017-04-12)
    question: How do I list reservations from the older 2017-04-12 version?
  - id: reservations_price
    intent: Price reservations
    question: How do I get the price of a reservation before booking it?
  - id: reservations_add
    intent: Book a group of reservations
    question: How do I book several reservations as one group?
  - id: reservations_update
    intent: Update a reservation
    question: How do I change a reservation's dates or rate?
  - id: reservations_confirm
    intent: Confirm a reservation
    question: How do I confirm a reservation that's still optional?
  - id: reservations_start
    intent: Check a guest in
    question: How do I mark a reservation as checked in?
  phrasing_ops: 16
  slug: mews-com-reservations-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Resource access tokens API from Mews — 4 operation(s) for resource access tokens.
  name: Mews Resource access tokens API
  phrasing_intents:
  - id: resourceAccessTokens_getAll
    intent: List resource access tokens
    question: Which connector resource access tokens have been issued to my app?
  - id: resourceAccessTokens_add
    intent: Create resource access tokens
    question: How do I issue new resource access tokens for my connector?
  - id: resourceAccessTokens_update
    intent: Update a resource access token
    question: Can I extend the validity of a resource access token?
  - id: resourceAccessTokens_delete
    intent: Delete a resource access token
    question: How do I revoke a resource access token?
  phrasing_ops: 4
  slug: mews-com-resource-access-tokens-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Resource blocks API from Mews — 3 operation(s) for resource blocks.
  name: Mews Resource blocks API
  phrasing_intents:
  - id: resourceBlocks_getAll
    intent: List resource blocks
    question: Which out-of-order or internal-use resource blocks exist on a resource?
  - id: resourceBlocks_add
    intent: Add a resource block
    question: How do I block a resource for a period of time?
  - id: resourceBlocks_delete
    intent: Delete resource blocks
    question: How do I remove resource blocks from a resource?
  phrasing_ops: 3
  slug: mews-com-resource-blocks-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Resource categories API from Mews — 3 operation(s) for resource categories.
  name: Mews Resource categories API
  phrasing_intents:
  - id: resourceCategories_getAll
    intent: List resource categories
    question: What resource categories are available for my services?
  - id: resourceCategoryAssignments_getAll
    intent: List resource category assignments
    question: Which resources are assigned to which categories?
  - id: resourceCategoryImageAssignments_getAll
    intent: List image assignments for resource categories
    question: Which images are assigned to each resource category?
  phrasing_ops: 3
  slug: mews-com-resource-categories-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Resource features API from Mews — 2 operation(s) for resource features.
  name: Mews Resource features API
  phrasing_intents:
  - id: resourceFeatureAssignments_getAll
    intent: List resource feature assignments
    question: Which rooms or resources have a given feature assigned to them?
  - id: resourceFeatures_getAll
    intent: List resource features for a service
    question: What features are available on a particular service?
  phrasing_ops: 2
  slug: mews-com-resource-features-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Resources API from Mews — 3 operation(s) for resources.
  name: Mews Resources API
  phrasing_intents:
  - id: resources_getAll
    intent: List resources across enterprises
    question: How do I get every resource across all my connected enterprises?
  - id: resources_update
    intent: Update resources
    question: How do I update the details of several resources at once?
  - id: resources_getOccupancyState
    intent: Get the current occupancy state of resources
    question: What is the occupancy state of a resource category today?
  phrasing_ops: 3
  slug: mews-com-resources-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Restrictions API from Mews — 3 operation(s) for restrictions.
  name: Mews Restrictions API
  phrasing_intents:
  - id: restrictions_set
    intent: Set restrictions on a service
    question: How do I block a rate on a service for a date range?
  - id: restrictions_clear
    intent: Clear restrictions on a service
    question: How do I remove restrictions that exactly match a time interval?
  - id: restrictions_getAll
    intent: List restrictions on a service
    question: What restrictions are currently blocking a rate on a service?
  phrasing_ops: 3
  slug: mews-com-restrictions-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Routing rules API from Mews — 4 operation(s) for routing rules.
  name: Mews Routing rules API
  phrasing_intents:
  - id: routingRules_getAll
    intent: List routing rules
    question: Which routing rules are set up for my billing automations?
  - id: routingRules_add
    intent: Add routing rules
    question: How do I add new routing rules for billing automations?
  - id: routingRules_update
    intent: Update routing rules
    question: Can I change existing routing rules?
  - id: routingRules_delete
    intent: Delete routing rules
    question: How do I remove routing rules?
  phrasing_ops: 4
  slug: mews-com-routing-rules-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Rules API from Mews — 1 operation(s) for rules.
  name: Mews Rules API
  phrasing_intents:
  - id: rules_getAll
    intent: List rules applied to reservations
    question: Which rules are applied to a property's reservations?
  phrasing_ops: 1
  slug: mews-com-rules-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Service order notes API from Mews — 4 operation(s) for service order notes.
  name: Mews Service order notes API
  phrasing_intents:
  - id: serviceOrderNotes_add
    intent: Add notes to a service order
    question: Can I leave a note on a guest's reservation?
  - id: serviceOrderNotes_update
    intent: Update service order notes
    question: Can I edit a note I already left on a service order?
  - id: serviceOrderNotes_getAll
    intent: List notes on service orders
    question: What notes are on a reservation or product order?
  - id: serviceOrderNotes_delete
    intent: Delete service order notes
    question: Can I remove notes from a service order?
  phrasing_ops: 4
  slug: mews-com-service-order-notes-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Service overbooking limits API from Mews — 3 operation(s) for service overbooking limits.
  name: Mews Service overbooking limits API
  phrasing_intents:
  - id: serviceOverbookingLimits_getAll
    intent: List service overbooking limits
    question: What is the overbooking limit for a spa service?
  - id: serviceOverbookingLimits_set
    intent: Set service overbooking limits
    question: How do I allow a spa service to be overbooked by a set number of guests?
  - id: serviceOverbookingLimits_clear
    intent: Clear service overbooking limits
    question: How do I remove an overbooking limit for a spa service?
  phrasing_ops: 3
  slug: mews-com-service-overbooking-limits-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Services API from Mews — 4 operation(s) for services.
  name: Mews Services API
  phrasing_intents:
  - id: services_getAll
    intent: List bookable services
    question: Which bookable services does my enterprise offer?
  - id: services_updateAvailability
    intent: Adjust bookable service availability
    question: How do I add or remove resources from a bookable service?
  - id: services_getAvailability
    intent: Get bookable service availability
    question: How many resources of a bookable service are still available?
  - id: services_getAvailability_2024-01-22
    intent: Get bookable service metrics (2024-01-22)
    question: Can I get occupancy metrics for a bookable service?
  phrasing_ops: 4
  slug: mews-com-services-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Source assignments API from Mews — 2 operation(s) for source assignments.
  name: Mews Source assignments API
  phrasing_intents:
  - id: sourceAssignments_getAll
    intent: List sources assigned to reservation groups
    question: Which sources are assigned to a reservation group?
  - id: sourceAssignments_getAll_2024-09-20
    intent: Get source assignments for reservations
    question: Which sources are assigned to a booking?
  phrasing_ops: 2
  slug: mews-com-source-assignments-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Sources API from Mews — 1 operation(s) for sources.
  name: Mews Sources API
  phrasing_intents:
  - id: sources_getAll
    intent: List sources reservations come from
    question: Which sources can reservations originate from?
  phrasing_ops: 1
  slug: mews-com-sources-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Tasks API from Mews — 3 operation(s) for tasks.
  name: Mews Tasks API
  phrasing_intents:
  - id: tasks_getAll
    intent: List tasks across the enterprise
    question: How do I pull every task across my enterprise?
  - id: tasks_add
    intent: Add a task to a department
    question: How do I create a new task for a department?
  - id: tasks_close
    intent: Close tasks
    question: How do I mark tasks as completed?
  phrasing_ops: 3
  slug: mews-com-tasks-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Tax environments API from Mews — 1 operation(s) for tax environments.
  name: Mews Tax environments API
  phrasing_intents:
  - id: taxEnvironments_getAll
    intent: List tax environments
    question: Which tax environments does the connector API support?
  phrasing_ops: 1
  slug: mews-com-tax-environments-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Taxations API from Mews — 1 operation(s) for taxations.
  name: Mews Taxations API
  phrasing_intents:
  - id: taxations_getAll
    intent: List supported tax environments
    question: Which tax environments and rates does the connector support?
  phrasing_ops: 1
  slug: mews-com-taxations-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Voucher codes API from Mews — 3 operation(s) for voucher codes.
  name: Mews Voucher codes API
  phrasing_intents:
  - id: voucherCodes_add
    intent: Add voucher codes to a voucher
    question: How do I load new discount codes onto a voucher?
  - id: voucherCodes_delete
    intent: Delete voucher codes
    question: How do I remove voucher codes from a voucher?
  - id: voucherCodes_getAll
    intent: List voucher codes
    question: Which codes are still active on a voucher?
  phrasing_ops: 3
  slug: mews-com-voucher-codes-api
- baseURL: https://api.mews.com/api/connector/v1
  baseurl_source: declared
  description: The Vouchers API from Mews — 4 operation(s) for vouchers.
  name: Mews Vouchers API
  phrasing_intents:
  - id: vouchers_getAll
    intent: List rate vouchers
    question: Which rate vouchers are set up for a service?
  - id: vouchers_add
    intent: Add vouchers to a service
    question: How do I add digital gift vouchers to an enterprise's services?
  - id: vouchers_update
    intent: Update existing service vouchers
    question: How do I change the details of vouchers I already added?
  - id: vouchers_delete
    intent: Delete rate vouchers
    question: How do I remove rate vouchers I no longer use?
  phrasing_ops: 4
  slug: mews-com-vouchers-api
arazzos:
- description: Create a companion guest profile and attach it to a reservation.
  name: Mews Add Companion to Reservation
  slug: mews-com-add-companion-to-reservation-workflow
- description: Create a guest profile, then book a reservation for that guest.
  name: Mews Add Customer and Add Reservation
  slug: mews-com-add-customer-add-reservation-workflow
- description: Resolve a product on a service, then attach it to a reservation.
  name: Mews Add Product to Reservation
  slug: mews-com-add-product-to-reservation-workflow
- description: Find a guest by name, then attach an identity document to their profile.
  name: Mews Attach Identity Document
  slug: mews-com-attach-identity-document-workflow
- description: Locate a cancellable reservation and cancel it, optionally posting a fee.
  name: Mews Cancel Reservation
  slug: mews-com-cancel-reservation-workflow
- description: Locate a reservation, find its guest, then charge a credit card payment.
  name: Mews Capture Credit Card Payment
  slug: mews-com-capture-credit-card-payment-workflow
- description: Locate a reservation, confirm it if needed, then start it (check in).
  name: Mews Check In Reservation
  slug: mews-com-check-in-reservation-workflow
- description: Locate a started reservation and process it (check out) closing its bills.
  name: Mews Check Out Reservation
  slug: mews-com-check-out-reservation-workflow
- description: Locate a reservation and move its interval to a new start and end.
  name: Mews Extend Reservation Stay
  slug: mews-com-extend-reservation-stay-workflow
- description: Search for a guest by name and create the profile only when none exists.
  name: Mews Find or Create Customer
  slug: mews-com-find-or-create-customer-workflow
- description: Resolve a guest's reservation, then post a point-of-sale order to it.
  name: Mews Post Room Service Order
  slug: mews-com-post-room-service-order-workflow
- description: Quote a reservation price first, then create the reservation once accepted.
  name: Mews Price then Book Reservation
  slug: mews-com-price-then-book-reservation-workflow
- description: Resolve a rate on a service, then read its price across a date range.
  name: Mews Quote Rate Pricing
  slug: mews-com-quote-rate-pricing-workflow
- description: Find or create a guest profile, then set it as a reservation's customer.
  name: Mews Reassign Reservation Guest
  slug: mews-com-reassign-reservation-guest-workflow
- description: Locate a reservation's guest account, then record an external payment.
  name: Mews Record External Payment
  slug: mews-com-record-external-payment-workflow
- description: Find a refundable payment on a reservation, then refund it.
  name: Mews Refund Payment
  slug: mews-com-refund-payment-workflow
- description: Resolve a reservation's guest account, then pull its accounting items.
  name: Mews Reservation Accounting Summary
  slug: mews-com-reservation-accounting-summary-workflow
- description: Resolve a service, check category availability, then book if space exists.
  name: Mews Service Availability to Reservation
  slug: mews-com-service-availability-to-reservation-workflow
- description: Find a guest by name, then update their contact details on the profile.
  name: Mews Update Customer Details
  slug: mews-com-update-customer-details-workflow
- description: Resolve a rate, update its price for a range, then re-read to verify.
  name: Mews Update Rate Pricing
  slug: mews-com-update-rate-pricing-workflow
artifact_total: 216
asyncapis:
- description: ''
  name: Mews Com Webhooks
  slug: mews-com-webhooks
collections:
- collection_type: postman
  name: BookingEngineApi
  slug: postman-mews-booking-engine-api
- collection_type: postman
  name: Connector API
  slug: postman-mews-connector-api
- collection_type: postman
  name: DistributorApi
  slug: postman-mews-distributor-api
- collection_type: open
  name: BookingEngineApi
  slug: open-mews-booking-engine-api
- collection_type: open
  name: BookingEngineApi Account notes API
  slug: open-mews-com-account-notes-api
- collection_type: open
  name: BookingEngineApi Account notes Accounting categories API
  slug: open-mews-com-accounting-categories-api
- collection_type: open
  name: BookingEngineApi Account notes Accounting items API
  slug: open-mews-com-accounting-items-api
- collection_type: open
  name: BookingEngineApi Account notes Accounts API
  slug: open-mews-com-accounts-api
- collection_type: open
  name: BookingEngineApi Account notes Addresses API
  slug: open-mews-com-addresses-api
- collection_type: open
  name: BookingEngineApi Account notes Age categories API
  slug: open-mews-com-age-categories-api
- collection_type: open
  name: BookingEngineApi Account notes Availability adjustments API
  slug: open-mews-com-availability-adjustments-api
- collection_type: open
  name: BookingEngineApi Account notes Availability blocks API
  slug: open-mews-com-availability-blocks-api
- collection_type: open
  name: BookingEngineApi Account notes Billing automations API
  slug: open-mews-com-billing-automations-api
- collection_type: open
  name: BookingEngineApi Account notes Bills API
  slug: open-mews-com-bills-api
- collection_type: open
  name: Account notes BookingEngineApi API
  slug: open-mews-com-bookingengineapi-api
- collection_type: open
  name: BookingEngineApi Account notes Business segments API
  slug: open-mews-com-business-segments-api
- collection_type: open
  name: BookingEngineApi Account notes Cancellation policies API
  slug: open-mews-com-cancellation-policies-api
- collection_type: open
  name: BookingEngineApi Account notes Cashier transactions API
  slug: open-mews-com-cashier-transactions-api
- collection_type: open
  name: BookingEngineApi Account notes Cashiers API
  slug: open-mews-com-cashiers-api
- collection_type: open
  name: BookingEngineApi Account notes Commands API
  slug: open-mews-com-commands-api
- collection_type: open
  name: BookingEngineApi Account notes Companies API
  slug: open-mews-com-companies-api
- collection_type: open
  name: BookingEngineApi Account notes Companionships API
  slug: open-mews-com-companionships-api
- collection_type: open
  name: BookingEngineApi Account notes Company contracts API
  slug: open-mews-com-company-contracts-api
- collection_type: open
  name: BookingEngineApi Account notes Configuration API
  slug: open-mews-com-configuration-api
- collection_type: open
  name: BookingEngineApi Account notes Counters API
  slug: open-mews-com-counters-api
- collection_type: open
  name: BookingEngineApi Account notes Countries API
  slug: open-mews-com-countries-api
- collection_type: open
  name: BookingEngineApi Account notes Credit cards API
  slug: open-mews-com-credit-cards-api
- collection_type: open
  name: BookingEngineApi Account notes Currencies API
  slug: open-mews-com-currencies-api
- collection_type: open
  name: BookingEngineApi Account notes Customers API
  slug: open-mews-com-customers-api
- collection_type: open
  name: BookingEngineApi Account notes Departments API
  slug: open-mews-com-departments-api
- collection_type: open
  name: BookingEngineApi Account notes Devices API
  slug: open-mews-com-devices-api
- collection_type: open
  name: BookingEngineApi Account notes DistributorApi API
  slug: open-mews-com-distributorapi-api
- collection_type: open
  name: BookingEngineApi Account notes Enterprises API
  slug: open-mews-com-enterprises-api
- collection_type: open
  name: BookingEngineApi Account notes Exchange rates API
  slug: open-mews-com-exchange-rates-api
- collection_type: open
  name: BookingEngineApi Account notes Exports API
  slug: open-mews-com-exports-api
- collection_type: open
  name: BookingEngineApi Account notes Identity documents API
  slug: open-mews-com-identity-documents-api
- collection_type: open
  name: BookingEngineApi Account notes Images API
  slug: open-mews-com-images-api
- collection_type: open
  name: BookingEngineApi Account notes Languages API
  slug: open-mews-com-languages-api
- collection_type: open
  name: BookingEngineApi Account notes Ledger balances API
  slug: open-mews-com-ledger-balances-api
- collection_type: open
  name: BookingEngineApi Account notes Loyalty memberships API
  slug: open-mews-com-loyalty-memberships-api
- collection_type: open
  name: BookingEngineApi Account notes Loyalty programs API
  slug: open-mews-com-loyalty-programs-api
- collection_type: open
  name: BookingEngineApi Account notes Loyalty tiers API
  slug: open-mews-com-loyalty-tiers-api
- collection_type: open
  name: BookingEngineApi Account notes Message threads API
  slug: open-mews-com-message-threads-api
- collection_type: open
  name: BookingEngineApi Account notes Messages API
  slug: open-mews-com-messages-api
- collection_type: open
  name: BookingEngineApi Account notes Order items API
  slug: open-mews-com-order-items-api
- collection_type: open
  name: BookingEngineApi Account notes Orders API
  slug: open-mews-com-orders-api
- collection_type: open
  name: BookingEngineApi Account notes Outlet bills API
  slug: open-mews-com-outlet-bills-api
- collection_type: open
  name: BookingEngineApi Account notes Outlet items API
  slug: open-mews-com-outlet-items-api
- collection_type: open
  name: BookingEngineApi Account notes Outlets API
  slug: open-mews-com-outlets-api
- collection_type: open
  name: BookingEngineApi Account notes Payment method requests API
  slug: open-mews-com-payment-method-requests-api
- collection_type: open
  name: BookingEngineApi Account notes Payment plans API
  slug: open-mews-com-payment-plans-api
- collection_type: open
  name: BookingEngineApi Account notes Payment requests API
  slug: open-mews-com-payment-requests-api
- collection_type: open
  name: BookingEngineApi Account notes Payments API
  slug: open-mews-com-payments-api
- collection_type: open
  name: BookingEngineApi Account notes Preauthorizations API
  slug: open-mews-com-preauthorizations-api
- collection_type: open
  name: BookingEngineApi Account notes Product categories API
  slug: open-mews-com-product-categories-api
- collection_type: open
  name: BookingEngineApi Account notes Product service orders API
  slug: open-mews-com-product-service-orders-api
- collection_type: open
  name: BookingEngineApi Account notes Products API
  slug: open-mews-com-products-api
- collection_type: open
  name: BookingEngineApi Account notes Rate groups API
  slug: open-mews-com-rate-groups-api
- collection_type: open
  name: BookingEngineApi Account notes Rates API
  slug: open-mews-com-rates-api
- collection_type: open
  name: BookingEngineApi Account notes Reservation groups API
  slug: open-mews-com-reservation-groups-api
- collection_type: open
  name: BookingEngineApi Account notes Reservations API
  slug: open-mews-com-reservations-api
- collection_type: open
  name: BookingEngineApi Account notes Resource access tokens API
  slug: open-mews-com-resource-access-tokens-api
- collection_type: open
  name: BookingEngineApi Account notes Resource blocks API
  slug: open-mews-com-resource-blocks-api
- collection_type: open
  name: BookingEngineApi Account notes Resource categories API
  slug: open-mews-com-resource-categories-api
- collection_type: open
  name: BookingEngineApi Account notes Resource features API
  slug: open-mews-com-resource-features-api
- collection_type: open
  name: BookingEngineApi Account notes Resources API
  slug: open-mews-com-resources-api
- collection_type: open
  name: BookingEngineApi Account notes Restrictions API
  slug: open-mews-com-restrictions-api
- collection_type: open
  name: BookingEngineApi Account notes Routing rules API
  slug: open-mews-com-routing-rules-api
- collection_type: open
  name: BookingEngineApi Account notes Rules API
  slug: open-mews-com-rules-api
- collection_type: open
  name: BookingEngineApi Account notes Service order notes API
  slug: open-mews-com-service-order-notes-api
- collection_type: open
  name: BookingEngineApi Account notes Service overbooking limits API
  slug: open-mews-com-service-overbooking-limits-api
- collection_type: open
  name: BookingEngineApi Account notes Services API
  slug: open-mews-com-services-api
- collection_type: open
  name: BookingEngineApi Account notes Source assignments API
  slug: open-mews-com-source-assignments-api
- collection_type: open
  name: BookingEngineApi Account notes Sources API
  slug: open-mews-com-sources-api
- collection_type: open
  name: BookingEngineApi Account notes Tasks API
  slug: open-mews-com-tasks-api
- collection_type: open
  name: BookingEngineApi Account notes Tax environments API
  slug: open-mews-com-tax-environments-api
- collection_type: open
  name: BookingEngineApi Account notes Taxations API
  slug: open-mews-com-taxations-api
- collection_type: open
  name: BookingEngineApi Account notes Voucher codes API
  slug: open-mews-com-voucher-codes-api
- collection_type: open
  name: BookingEngineApi Account notes Vouchers API
  slug: open-mews-com-vouchers-api
- collection_type: open
  name: Connector API
  slug: open-mews-connector-api
- collection_type: open
  name: DistributorApi
  slug: open-mews-distributor-api
common:
- group: design
  href: https://artifacts.apis.io/mews-com/rules/mews-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mews-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mews-com/rules/mews-com-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/mews-com-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/mews-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mews-com/asyncapi/mews-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mews-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mews-com/data-model/mews-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mews-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mews-com/conventions/mews-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mews-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.mews.com/en/legal/platform-documentation
- group: auth
  href: https://artifacts.apis.io/mews-com/security/mews-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mews-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mews-com/authentication/mews-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mews-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/mews-com/lifecycle/mews-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/mews-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mews-com/lifecycle/mews-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mews-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mews-com/errors/mews-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mews-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mews-com/conformance/mews-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mews-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/mews-com/overlays/mews-com-account-notes-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mews-com-account-notes-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/mews-com/llms/mews-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mews-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/mews-com/well-known/mews-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mews-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mews-com/hosts/mews-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mews-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/mews-com/integrations/mews-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/mews-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mews-com/vendors/mews-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mews-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.mews.com/en/press
- group: start
  title: ''
  type: Login
  url: https://app.mews.com/Commander/Home/SignIn
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mews.com/getting-started/llms.txt
- group: auth
  href: https://artifacts.apis.io/mews-com/security/mews-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mews-com-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.mews.com/
- group: other
  href: https://artifacts.apis.io/mews-com/capabilities/mews-com-capability-edges.yml
  title: Mews Business Capability Map
  type: CapabilityMap
  url: capabilities/mews-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mews-com/agentic-access/mews-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mews-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mews-com/security/mews-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mews-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mews-com/security/mews-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mews-com-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/mews/overview
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-add-companion-to-reservation-workflow.yml
  title: Mews Add Companion to Reservation
  type: Arazzo
  url: arazzo/mews-com-add-companion-to-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-add-customer-add-reservation-workflow.yml
  title: Mews Add Customer and Add Reservation
  type: Arazzo
  url: arazzo/mews-com-add-customer-add-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-add-product-to-reservation-workflow.yml
  title: Mews Add Product to Reservation
  type: Arazzo
  url: arazzo/mews-com-add-product-to-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-attach-identity-document-workflow.yml
  title: Mews Attach Identity Document
  type: Arazzo
  url: arazzo/mews-com-attach-identity-document-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-cancel-reservation-workflow.yml
  title: Mews Cancel Reservation
  type: Arazzo
  url: arazzo/mews-com-cancel-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-capture-credit-card-payment-workflow.yml
  title: Mews Capture Credit Card Payment
  type: Arazzo
  url: arazzo/mews-com-capture-credit-card-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-check-in-reservation-workflow.yml
  title: Mews Check In Reservation
  type: Arazzo
  url: arazzo/mews-com-check-in-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-check-out-reservation-workflow.yml
  title: Mews Check Out Reservation
  type: Arazzo
  url: arazzo/mews-com-check-out-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-extend-reservation-stay-workflow.yml
  title: Mews Extend Reservation Stay
  type: Arazzo
  url: arazzo/mews-com-extend-reservation-stay-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-find-or-create-customer-workflow.yml
  title: Mews Find or Create Customer
  type: Arazzo
  url: arazzo/mews-com-find-or-create-customer-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-post-room-service-order-workflow.yml
  title: Mews Post Room Service Order
  type: Arazzo
  url: arazzo/mews-com-post-room-service-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-price-then-book-reservation-workflow.yml
  title: Mews Price then Book Reservation
  type: Arazzo
  url: arazzo/mews-com-price-then-book-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-quote-rate-pricing-workflow.yml
  title: Mews Quote Rate Pricing
  type: Arazzo
  url: arazzo/mews-com-quote-rate-pricing-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-reassign-reservation-guest-workflow.yml
  title: Mews Reassign Reservation Guest
  type: Arazzo
  url: arazzo/mews-com-reassign-reservation-guest-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-record-external-payment-workflow.yml
  title: Mews Record External Payment
  type: Arazzo
  url: arazzo/mews-com-record-external-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-refund-payment-workflow.yml
  title: Mews Refund Payment
  type: Arazzo
  url: arazzo/mews-com-refund-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-reservation-accounting-summary-workflow.yml
  title: Mews Reservation Accounting Summary
  type: Arazzo
  url: arazzo/mews-com-reservation-accounting-summary-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-service-availability-to-reservation-workflow.yml
  title: Mews Service Availability to Reservation
  type: Arazzo
  url: arazzo/mews-com-service-availability-to-reservation-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-update-customer-details-workflow.yml
  title: Mews Update Customer Details
  type: Arazzo
  url: arazzo/mews-com-update-customer-details-workflow.yml
- group: design
  href: https://artifacts.apis.io/mews-com/arazzo/mews-com-update-rate-pricing-workflow.yml
  title: Mews Update Rate Pricing
  type: Arazzo
  url: arazzo/mews-com-update-rate-pricing-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://www.mews.com/
- group: docs
  title: Mews Open API Docs
  type: Documentation
  url: https://docs.mews.com/
- group: docs
  title: Mews Open API Product Page
  type: Documentation
  url: https://www.mews.com/en/products/api
- group: docs
  title: Getting Started — Connector API
  type: Documentation
  url: https://docs.mews.com/connector-api/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MewsSystems
- group: docs
  title: Mews Open API Docs (source)
  type: Documentation
  url: https://github.com/MewsSystems/open-api-docs
- group: other
  title: Mews Marketplace
  type: Marketplace
  url: https://www.mews.com/en/marketplace
- group: start
  title: Partner Program
  type: Signup
  url: https://www.mews.com/en/partnerships
- group: operate
  title: Mews Help Center
  type: Support
  url: https://help.mews.com/
- group: operate
  title: Mews Community
  type: Forums
  url: https://community.mews.com/
- group: company
  title: ''
  type: Blog
  url: https://www.mews.com/en/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mews.com/
- group: commercial
  title: Mews Pricing
  type: Pricing
  url: https://www.mews.com/en/pricing
- group: commercial
  title: Partner Terms
  type: TermsOfService
  url: https://www.mews.com/en/terms-conditions/partners
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mews.com/en/privacy-policy
- group: auth
  title: Mews Trust Center
  type: TrustCenter
  url: https://trust.mews.com/
- group: operate
  title: Connector API Rate Limits
  type: RateLimits
  url: https://docs.mews.com/connector-api/guidelines
- group: design
  title: Error Handling
  type: ErrorCodes
  url: https://docs.mews.com/connector-api/guidelines
- group: design
  title: Connector API Changelog
  type: Versioning
  url: https://docs.mews.com/connector-api/changelog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mews.com/connector-api/changelog
- group: build
  title: Mews Fiscalizations (.NET)
  type: SDKs
  url: https://github.com/MewsSystems/fiscalizations
- group: build
  title: Mews Flutter / Dart Packages
  type: SDKs
  url: https://github.com/MewsSystems/mews-flutter
- group: build
  title: Awesome Mews
  type: CodeExamples
  url: https://github.com/MewsSystems/awesome-mews
- group: build
  title: Mews Developer Resources
  type: Tools
  url: https://github.com/MewsSystems/developers
- group: other
  title: ''
  type: X
  url: https://x.com/mewssystems
- group: company
  title: ''
  type: Careers
  url: https://www.mews.com/en/careers
- group: commercial
  href: https://artifacts.apis.io/mews-com/plans/mews-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mews-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mews-com/rate-limits/mews-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mews-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mews-com/finops/mews-com-finops.yml
  title: ''
  type: FinOps
  url: finops/mews-com-finops.yml
- group: design
  href: https://artifacts.apis.io/mews-com/vocabulary/mews-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mews-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mews-com/rules/mews-com-rules.yml
  title: ''
  type: SpectralRules
  url: rules/mews-com-rules.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.mews.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mews.com/connector-api/operations
- group: company
  title: Mews Engineering and R&D Blog
  type: Blog
  url: https://developers.mews.com/
- group: commercial
  href: https://artifacts.apis.io/mews-com/terms/mews-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mews-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mews-com/privacy/mews-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mews-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mews-com/eligibility/mews-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mews-com-eligibility.yml
created: '2026-05-25'
description: Mews is a cloud-native hospitality operating system serving 15,000+ hotels, hostels, and vacation-rental properties across 85 countries. Founded in Prague in 2012 by Richard Valtr and Matthijs Welle and reaching unicorn status in 2024, Mews offers an integrated Property Management System, Point of Sale, Revenue Management, embedded Payments, Booking Engine, and a Marketplace of 1,000+ third-party apps. The Mews Open API surface — Connector, Booking Engine, Distributor, Channel Manager, POS, and Loyalty Partner APIs — handles 10M+ messages per day and is the integration backbone for the modern hotel tech stack.
examples:
- key_count: 2
  name: Mews Booking Engine Availability Example
  slug: mews-booking-engine-availability-example
- key_count: 2
  name: Mews Connector Reservations Getall Example
  slug: mews-connector-reservations-getall-example
features:
- Cloud-native, multi-tenant hospitality operating system covering PMS, POS, RMS, Payments, Booking Engine, and Marketplace
- Connector API exposes 197 operations across ~30 resource groups (reservations, customers, companies, accounting, bills, rates, availability, services, products, enterprises, resources, cashiers, counters, exports, loyalty, devices, customer messaging, billing automations, vouchers, restrictions, resource access tokens)
- JSON-over-HTTPS request/response model — every operation is a POST returning JSON; auth is `ClientToken` (partner) + `AccessToken` (property) + `Client` (user-agent string)
- Production environment at `https://api.mews.com`, demo environment at `https://api.mews-demo.com` with free test credentials
- Multi-property support via Portfolio Access Tokens and `ChainIds` filter — one API call can span an entire hotel chain
- Webhooks delivered as API Events (push HTTP POST) for reservation, customer, bill, payment, and resource changes
- Marketplace ecosystem with 1,000+ pre-built integrations and 20,000+ installations across Mews-powered properties
- 10M+ daily API messages in production
- Booking Engine API for custom booking widgets — availability, pricing, products, promotions, payment-card authorization, reservation group creation
- Distributor API (legacy/booking-widget surface) for hotel info, availability, vouchers, and reservation creation
- Channel Manager API for two-way integration with OTAs, GDS, and metasearch — inventory and rate push, reservation pull
- POS API for Point-of-Sale partners — outlets, items, orders, invoices, and bill posting
- Loyalty Partner API (reverse webhook) — Mews calls the loyalty provider for member lookup, earn, redeem
- Embedded Mews Payments — tokenization, automated reconciliation, multi-currency, terminal integration
- SOC 2, ISO 27001, and PCI DSS compliant
- Open-source contributions: Mews Flutter packages, Fiscalizations .NET library, gitbook-based open-api-docs
- Pricing is quote-based per property — no public price list; commercial terms negotiated with the partner success team
finops:
- has_sources: true
  method: derived
  name: Mews Finops
  primary_unit: ''
  service_category: ''
  slug: mews-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mews-com.png
json_schemas:
- name: MewsCustomer
  property_count: 20
  slug: mews-customer
- name: MewsReservation
  property_count: 30
  slug: mews-reservation
json_structures:
- name: Mews Reservation Structure
  property_count: 0
  slug: mews-com-reservation-structure
jsonld:
- class_count: 0
  name: Mews Com Context
  property_count: 8
  slug: mews-com-context
layout: provider
modified: '2026-05-25'
name: Mews
nav: Providers
network: true
overview: 'Mews publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 78 APIs, including Account notes API, Accounting categories API, Accounting items API, and 75 more. Tagged areas include Hospitality, Hotels, PMS, Property Management, and Travel.


  The Mews catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Mews'' developer surface includes authentication, getting-started guide, developer portal, documentation, signup flow, support, engineering blog, and 79 more developer resources.'
plans:
- name: Mews Plans Pricing
  plan_count: 3
  slug: mews-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Mews Rate Limits
  slug: mews-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mews — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mews-com-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Mews API Rules
  rule_count: 9
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 5
  slug: mews-com-rules
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.32
  coverage:
    artifact_dirs: 44
    catalog_earned: 73.0
    catalog_earned_first_party: 12.0
    catalog_gap: 42.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 45.5
    contract_quality: 69.3
    developer_ergonomics: 65.7
    discoverability: 71.4
    operational_transparency: 57.1
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 75
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mews-com/mews-com-2026-06-20T185312.png
security:
- kind: authentication
  name: Mews Authentication
  slug: mews-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Mews Domain Security
  slug: mews-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mews Vulnerability Disclosure
  slug: mews-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Mews Trust Center
  slug: mews-com-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 3
skills:
- name: mews-com-add-and-list-customers
  slug: mews-com-add-and-list-customers
  url: https://artifacts.apis.io/mews-com/skills/mews-com-add-and-list-customers.md
- name: mews-com-add-credit-card-payment
  slug: mews-com-add-credit-card-payment
  url: https://artifacts.apis.io/mews-com/skills/mews-com-add-credit-card-payment.md
- name: mews-com-update-merge-account
  slug: mews-com-update-merge-account
  url: https://artifacts.apis.io/mews-com/skills/mews-com-update-merge-account.md
slug: mews-com
tags:
- Hospitality
- Hotels
- PMS
- Property Management
- Travel
- Booking
- Reservations
- Cloud
- Software-as-a-Service
website: https://www.mews.com/
---
