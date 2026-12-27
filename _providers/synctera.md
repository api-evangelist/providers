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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 0
  name: Synctera Agentic Access
  operation_count: 174
  slug: synctera-agentic-access
  summary_line: 174 operations · 93 acting
api_count: 1
apis:
- description: Outbound HTTP webhook delivery for customer, account, card, transaction, and payment events.
  name: Synctera Webhooks
  slug: webhooks
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Request to create and manage accounts
  name: Synctera Accounts API
  slug: synctera-accounts-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Create and manage payments
  name: Synctera ACH API
  slug: synctera-ach-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Create a credit application.
  name: Synctera Applications API
  slug: synctera-applications-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: 'A legal entity (corporation, partnership, etc.) that is relevant to the Synctera platform in some way: a business customer or some other organization that has an ownership share in such a business cus'
  name: Synctera Businesses API
  slug: synctera-businesses-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to generate simulated transactions
  name: Synctera Card Transaction Simulations API
  slug: synctera-card-transaction-simulations-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to generate simulated webhooks
  name: Synctera Card Webhook Simulations API
  slug: synctera-card-webhook-simulations-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to issue and manage cards
  name: Synctera Cards API
  slug: synctera-cards-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to create and manage customers
  name: Synctera Customers API
  slug: synctera-customers-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The Digital Wallet Tokens API from Synctera — 4 operation(s) for digital wallet tokens.
  name: Synctera Digital Wallet Tokens API
  slug: synctera-digital-wallet-tokens-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The disclosures resource is used to track the status of disclosures and ensure that all parties have been shown the necessary disclosures to meet regulatory obligations.
  name: Synctera Disclosures API
  slug: synctera-disclosures-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The Documents (alpha) API from Synctera — 3 operation(s) for documents (alpha).
  name: Synctera Documents (alpha) API
  slug: synctera-documents-alpha-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The External Account resource is used for managing links to accounts that operate outside of the Synctera ecosystem.
  name: Synctera External Accounts API
  slug: synctera-external-accounts-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Push and pull from cards
  name: Synctera External Cards (alpha) API
  slug: synctera-external-cards-alpha-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The internal account resource is used for managing links to internal accounts where the funds are managed by integrators.
  name: Synctera Internal Accounts API
  slug: synctera-internal-accounts-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to initiate customer verification.
  name: Synctera KYC/KYB Verifications API
  slug: synctera-kyc-kyb-verifications-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to initiate customer verification.
  name: Synctera KYC Verification API
  slug: synctera-kyc-verification-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to manage monitoring subscriptions and alerts for customers.
  name: Synctera Monitoring API
  slug: synctera-monitoring-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: 'A natural person (individual human) that is relevant to the Synctera platform in some way: e.g. a personal customer or a director/officer/owner of a business.'
  name: Synctera Persons API
  slug: synctera-persons-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to create and manage reconciliation
  name: Synctera Reconciliations API
  slug: synctera-reconciliations-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Represents the relationships between parties. A relationship can exist between personal customers, business customers, or non-customer persons/organizations.
  name: Synctera Relationships API
  slug: synctera-relationships-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The Remote Check Deposit (beta) API from Synctera — 2 operation(s) for remote check deposit (beta).
  name: Synctera Remote Check Deposit (beta) API
  slug: synctera-remote-check-deposit-beta-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The Sandbox Wipe (alpha) API from Synctera — 1 operation(s) for sandbox wipe (alpha).
  name: Synctera Sandbox Wipe (alpha) API
  slug: synctera-sandbox-wipe-alpha-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The Statements API from Synctera — 2 operation(s) for statements.
  name: Synctera Statements API
  slug: synctera-statements-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Create and manage transactions
  name: Synctera Transactions API
  slug: synctera-transactions-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Request to enroll, renew, or cancel watchlist monitors
  name: Synctera Watchlist API
  slug: synctera-watchlist-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Requests to create and manage webhooks
  name: Synctera Webhooks API
  slug: synctera-webhooks-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: Create and manage wire transfers
  name: Synctera Wires (alpha) API
  slug: synctera-wires-alpha-api
- baseURL: https://api.synctera.com
  baseurl_source: declared
  description: The Payment Schedules API from Synctera — 3 operation(s) for payment schedules.
  name: Synctera Payment Schedules API
  slug: synctera-payment-schedules-api
artifact_total: 523
collections:
- collection_type: open
  name: Synctera Accounts API
  slug: open-synctera-accounts-api
- collection_type: open
  name: Synctera Accounts ACH API
  slug: open-synctera-ach-api
- collection_type: open
  name: Synctera Accounts Applications API
  slug: open-synctera-applications-api
- collection_type: open
  name: Synctera Accounts Businesses API
  slug: open-synctera-businesses-api
- collection_type: open
  name: Synctera Accounts Card Transaction Simulations API
  slug: open-synctera-card-transaction-simulations-api
- collection_type: open
  name: Synctera Accounts Card Webhook Simulations API
  slug: open-synctera-card-webhook-simulations-api
- collection_type: open
  name: Synctera Accounts Cards API
  slug: open-synctera-cards-api
- collection_type: open
  name: Synctera Accounts Customers API
  slug: open-synctera-customers-api
- collection_type: open
  name: Synctera Accounts Digital Wallet Tokens API
  slug: open-synctera-digital-wallet-tokens-api
- collection_type: open
  name: Synctera Accounts Disclosures API
  slug: open-synctera-disclosures-api
- collection_type: open
  name: Synctera Accounts Documents (alpha) API
  slug: open-synctera-documents-alpha-api
- collection_type: open
  name: Synctera Accounts External Accounts API
  slug: open-synctera-external-accounts-api
- collection_type: open
  name: Synctera Accounts External Cards (alpha) API
  slug: open-synctera-external-cards-alpha-api
- collection_type: open
  name: Synctera Accounts Internal Accounts API
  slug: open-synctera-internal-accounts-api
- collection_type: open
  name: Synctera Accounts KYC/KYB Verifications API
  slug: open-synctera-kyc-kyb-verifications-api
- collection_type: open
  name: Synctera Accounts KYC Verification API
  slug: open-synctera-kyc-verification-api
- collection_type: open
  name: Synctera Accounts Monitoring API
  slug: open-synctera-monitoring-api
- collection_type: open
  name: Synctera Accounts PaymentSchedules API
  slug: open-synctera-paymentschedules-api
- collection_type: open
  name: Synctera Accounts Persons API
  slug: open-synctera-persons-api
- collection_type: open
  name: Synctera Accounts Reconciliations API
  slug: open-synctera-reconciliations-api
- collection_type: open
  name: Synctera Accounts Relationships API
  slug: open-synctera-relationships-api
- collection_type: open
  name: Synctera Accounts Remote Check Deposit (beta) API
  slug: open-synctera-remote-check-deposit-beta-api
- collection_type: open
  name: Synctera Accounts Sandbox Wipe (alpha) API
  slug: open-synctera-sandbox-wipe-alpha-api
- collection_type: open
  name: Synctera Accounts Statements API
  slug: open-synctera-statements-api
- collection_type: open
  name: Synctera Accounts Transactions API
  slug: open-synctera-transactions-api
- collection_type: open
  name: Synctera Accounts Watchlist API
  slug: open-synctera-watchlist-api
- collection_type: open
  name: Synctera Accounts Webhooks API
  slug: open-synctera-webhooks-api
- collection_type: open
  name: Synctera Accounts Wires (alpha) API
  slug: open-synctera-wires-alpha-api
- collection_type: open
  name: Synctera API
  slug: open-synctera
common:
- group: company
  title: ''
  type: Blog
  url: https://www.synctera.com/blog
- group: other
  href: https://artifacts.apis.io/synctera/capabilities/synctera-capability-edges.yml
  title: Synctera Business Capability Map
  type: CapabilityMap
  url: capabilities/synctera-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/synctera/agentic-access/synctera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synctera-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synctera/security/synctera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synctera-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/synctera/authentication/synctera-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synctera-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/synctera
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/synctera
- group: company
  title: ''
  type: Website
  url: https://synctera.com/
- group: commercial
  href: https://artifacts.apis.io/synctera/plans/synctera-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synctera-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synctera/rate-limits/synctera-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synctera-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/synctera/finops/synctera-finops.yml
  title: ''
  type: FinOps
  url: finops/synctera-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.synctera.com/llms.txt
created: '2026-05-08'
description: Synctera is a Banking-as-a-Service platform connecting fintechs to a network of sponsor banks. Provides REST APIs for personal/business customers, accounts, cards, internal transfers, payment schedules, ACH payments, mRDC, KYC/KYB verification, document verification, and disclosures.
finops:
- has_sources: true
  method: generated
  name: Synctera Finops
  primary_unit: ''
  service_category: FinTech
  slug: synctera-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synctera.png
json_schemas:
- name: account_access_status
  property_count: 0
  slug: synctera-account-access-status
- name: account_base
  property_count: 25
  slug: synctera-account-base
- name: account_creation
  property_count: 2
  slug: synctera-account-creation
- name: account_depository
  property_count: 6
  slug: synctera-account-depository
- name: account_generic_response
  property_count: 39
  slug: synctera-account-generic-response
- name: account_id_query_schema
  property_count: 0
  slug: synctera-account-id-query-schema
- name: account_id
  property_count: 0
  slug: synctera-account-id
- name: Identifiers for the account
  property_count: 2
  slug: synctera-account-identifiers
- name: account_line_of_credit
  property_count: 6
  slug: synctera-account-line-of-credit
- name: account_list
  property_count: 1
  slug: synctera-account-list
- name: account_product_list
  property_count: 1
  slug: synctera-account-product-list
- name: account_product
  property_count: 0
  slug: synctera-account-product
- name: account_range_id
  property_count: 0
  slug: synctera-account-range-id
- name: account_range_response_list
  property_count: 1
  slug: synctera-account-range-response-list
- name: account_range_response
  property_count: 0
  slug: synctera-account-range-response
- name: account_range
  property_count: 11
  slug: synctera-account-range
- name: account_range_update_request
  property_count: 4
  slug: synctera-account-range-update-request
- name: account_relationship_type
  property_count: 0
  slug: synctera-account-relationship-type
- name: Routing information for the account
  property_count: 6
  slug: synctera-account-routing
- name: account
  property_count: 0
  slug: synctera-account
- name: Account Summary
  property_count: 12
  slug: synctera-account-summary
- name: account_template_response
  property_count: 6
  slug: synctera-account-template-response
- name: account_template
  property_count: 6
  slug: synctera-account-template
- name: Account to Account Transfer Request
  property_count: 16
  slug: synctera-account-to-account-transfer-request
- name: Account Type
  property_count: 0
  slug: synctera-account-type
- name: Information about the account verification process
  property_count: 0
  slug: synctera-account-verification
- name: accrual_payout_schedule
  property_count: 0
  slug: synctera-accrual-payout-schedule
- name: ach_instruction
  property_count: 2
  slug: synctera-ach-instruction
- name: ach_request_hold_data
  property_count: 2
  slug: synctera-ach-request-hold-data
- name: Identifiers for the account
  property_count: 1
  slug: synctera-add-accounts-request-account-identifiers
- name: Identifiers for the bank
  property_count: 4
  slug: synctera-add-accounts-request-routing-identifiers
- name: add_accounts_request
  property_count: 11
  slug: synctera-add-accounts-request
- name: add_vendor_account_failure
  property_count: 5
  slug: synctera-add-vendor-account-failure
- name: add_vendor_accounts_error_reason
  property_count: 0
  slug: synctera-add-vendor-accounts-error-reason
- name: add_vendor_accounts_request
  property_count: 8
  slug: synctera-add-vendor-accounts-request
- name: add_vendor_accounts_response
  property_count: 3
  slug: synctera-add-vendor-accounts-response
- name: additional_data
  property_count: 1
  slug: synctera-additional-data
- name: additional_owner_data
  property_count: 1
  slug: synctera-additional-owner-data
- name: address
  property_count: 6
  slug: synctera-address
- name: address1
  property_count: 6
  slug: synctera-address1
- name: Address
  property_count: 6
  slug: synctera-address2
- name: adhoc_verification_request
  property_count: 2
  slug: synctera-adhoc-verification-request
- name: adhoc_verification_response
  property_count: 4
  slug: synctera-adhoc-verification-response
- name: alias_list
  property_count: 1
  slug: synctera-alias-list
- name: Account Alias
  property_count: 7
  slug: synctera-alias
- name: apple_digital_wallet_provision_request
  property_count: 5
  slug: synctera-apple-digital-wallet-provision-request
- name: apple_digital_wallet_provision_response
  property_count: 6
  slug: synctera-apple-digital-wallet-provision-response
- name: application_list_response
  property_count: 1
  slug: synctera-application-list-response
- name: application_list
  property_count: 1
  slug: synctera-application-list
- name: Credit application details
  property_count: 2
  slug: synctera-application-patch
- name: application_request
  property_count: 22
  slug: synctera-application-request
- name: Credit application details
  property_count: 7
  slug: synctera-application-response
- name: application_response1
  property_count: 6
  slug: synctera-application-response1
- name: Credit application details
  property_count: 4
  slug: synctera-application
- name: Application Status
  property_count: 0
  slug: synctera-application-status
- name: Application Type
  property_count: 0
  slug: synctera-application-type
- name: Type of Credit Application
  property_count: 0
  slug: synctera-application-type1
- name: application_update_request
  property_count: 2
  slug: synctera-application-update-request
- name: auth_request_model
  property_count: 10
  slug: synctera-auth-request-model
- name: authorization_advice_model
  property_count: 4
  slug: synctera-authorization-advice-model
- name: balance_ceiling
  property_count: 3
  slug: synctera-balance-ceiling
- name: balance_floor
  property_count: 3
  slug: synctera-balance-floor
- name: balance_inquiry_request_model
  property_count: 6
  slug: synctera-balance-inquiry-request-model
- name: balance
  property_count: 2
  slug: synctera-balance
- name: balance_type
  property_count: 0
  slug: synctera-balance-type
- name: ban_status
  property_count: 0
  slug: synctera-ban-status
- name: bank_debit_network_response
  property_count: 2
  slug: synctera-bank-debit-network-response
- name: Information about account verification
  property_count: 4
  slug: synctera-base-account-verification
- name: base_card
  property_count: 19
  slug: synctera-base-card
- name: base_disclosure
  property_count: 10
  slug: synctera-base-disclosure
- name: base_master_disclosure
  property_count: 6
  slug: synctera-base-master-disclosure
- name: base_person
  property_count: 16
  slug: synctera-base-person
- name: base_person1
  property_count: 19
  slug: synctera-base-person1
- name: base
  property_count: 18
  slug: synctera-base
- name: base_statement
  property_count: 7
  slug: synctera-base-statement
- name: base_template_fields
  property_count: 3
  slug: synctera-base-template-fields
- name: billing_address
  property_count: 5
  slug: synctera-billing-address
- name: billing_period
  property_count: 2
  slug: synctera-billing-period
- name: bin_and_debit_network_list
  property_count: 1
  slug: synctera-bin-and-debit-network-list
- name: bin_and_debit_network
  property_count: 3
  slug: synctera-bin-and-debit-network
- name: bin_id
  property_count: 0
  slug: synctera-bin-id
- name: bin_network_mapping_response
  property_count: 0
  slug: synctera-bin-network-mapping-response
- name: bin_network_mapping
  property_count: 8
  slug: synctera-bin-network-mapping
- name: bin_response_list
  property_count: 1
  slug: synctera-bin-response-list
- name: bin_response
  property_count: 0
  slug: synctera-bin-response
- name: bin
  property_count: 23
  slug: synctera-bin
- name: bin_status
  property_count: 0
  slug: synctera-bin-status
- name: bin_update_request
  property_count: 8
  slug: synctera-bin-update-request
- name: brand_product_code
  property_count: 0
  slug: synctera-brand-product-code
- name: business_business_owner_relationship
  property_count: 0
  slug: synctera-business-business-owner-relationship
- name: business_id
  property_count: 0
  slug: synctera-business-id
- name: business_id1
  property_count: 0
  slug: synctera-business-id1
- name: business_id2
  property_count: 0
  slug: synctera-business-id2
- name: business_id3
  property_count: 0
  slug: synctera-business-id3
- name: business_id4
  property_count: 0
  slug: synctera-business-id4
- name: business_id5
  property_count: 0
  slug: synctera-business-id5
- name: business_list
  property_count: 1
  slug: synctera-business-list
- name: business
  property_count: 0
  slug: synctera-business
- name: Business
  property_count: 14
  slug: synctera-business1
- name: calculation_method
  property_count: 0
  slug: synctera-calculation-method
- name: card_acceptor_model
  property_count: 9
  slug: synctera-card-acceptor-model
- name: card_activation_request
  property_count: 2
  slug: synctera-card-activation-request
- name: card_brand
  property_count: 0
  slug: synctera-card-brand
- name: card_category
  property_count: 0
  slug: synctera-card-category
- name: card_change
  property_count: 8
  slug: synctera-card-change
- name: card_change_state
  property_count: 0
  slug: synctera-card-change-state
- name: card_changes_list
  property_count: 1
  slug: synctera-card-changes-list
- name: card_edit_request
  property_count: 6
  slug: synctera-card-edit-request
- name: card_format
  property_count: 1
  slug: synctera-card-format
- name: card_fulfillment_status
  property_count: 0
  slug: synctera-card-fulfillment-status
- name: card_id
  property_count: 0
  slug: synctera-card-id
- name: card_image_details_list
  property_count: 1
  slug: synctera-card-image-details-list
- name: card_image_details
  property_count: 6
  slug: synctera-card-image-details
- name: card_image_id
  property_count: 0
  slug: synctera-card-image-id
- name: card_image_mode
  property_count: 0
  slug: synctera-card-image-mode
- name: card_image_rejection_reason
  property_count: 0
  slug: synctera-card-image-rejection-reason
- name: card_image_status
  property_count: 0
  slug: synctera-card-image-status
- name: card_issuance_request
  property_count: 0
  slug: synctera-card-issuance-request
- name: card_list_response
  property_count: 1
  slug: synctera-card-list-response
- name: card_metadata
  property_count: 0
  slug: synctera-card-metadata
- name: card_options
  property_count: 4
  slug: synctera-card-options
- name: card_pin
  property_count: 1
  slug: synctera-card-pin
- name: card_pin_status
  property_count: 0
  slug: synctera-card-pin-status
- name: card_product_id
  property_count: 0
  slug: synctera-card-product-id
- name: card_product_internal
  property_count: 6
  slug: synctera-card-product-internal
- name: card_product_list_response
  property_count: 1
  slug: synctera-card-product-list-response
- name: card_product_response
  property_count: 0
  slug: synctera-card-product-response
- name: card_product
  property_count: 17
  slug: synctera-card-product
- name: card_product_type
  property_count: 0
  slug: synctera-card-product-type
- name: card_product_update_request
  property_count: 1
  slug: synctera-card-product-update-request
- name: card_program_id
  property_count: 0
  slug: synctera-card-program-id
- name: card_program_response_list
  property_count: 1
  slug: synctera-card-program-response-list
- name: card_program_response
  property_count: 0
  slug: synctera-card-program-response
- name: card_program
  property_count: 12
  slug: synctera-card-program
- name: card_program_update_request
  property_count: 6
  slug: synctera-card-program-update-request
- name: card_response
  property_count: 0
  slug: synctera-card-response
- name: Status
  property_count: 3
  slug: synctera-card-status-object
- name: card_status_reason_code
  property_count: 0
  slug: synctera-card-status-reason-code
- name: card_status_reason_memo
  property_count: 0
  slug: synctera-card-status-reason-memo
- name: card_status_request
  property_count: 0
  slug: synctera-card-status-request
- name: card_status
  property_count: 0
  slug: synctera-card-status
- name: card_widget_url_response
  property_count: 1
  slug: synctera-card-widget-url-response
- name: change_channel
  property_count: 0
  slug: synctera-change-channel
- name: change_type
  property_count: 0
  slug: synctera-change-type
- name: clearing_model
  property_count: 7
  slug: synctera-clearing-model
- name: Client Token
  property_count: 1
  slug: synctera-client-token
- name: contest_ach
  property_count: 1
  slug: synctera-contest-ach
- name: country_code
  property_count: 0
  slug: synctera-country-code
- name: create_card_image_request
  property_count: 2
  slug: synctera-create-card-image-request
- name: create_gateway_request
  property_count: 4
  slug: synctera-create-gateway-request
- name: create_webhook_request
  property_count: 0
  slug: synctera-create-webhook-request
- name: currency_code
  property_count: 0
  slug: synctera-currency-code
- name: custom_headers
  property_count: 3
  slug: synctera-custom-headers
- name: customer_alias_list
  property_count: 1
  slug: synctera-customer-alias-list
- name: Customer Alias
  property_count: 6
  slug: synctera-customer-alias
- name: customer_id
  property_count: 0
  slug: synctera-customer-id
- name: customer_id1
  property_count: 0
  slug: synctera-customer-id1
- name: customer_in_body
  property_count: 0
  slug: synctera-customer-in-body
- name: customer_kyc_status
  property_count: 0
  slug: synctera-customer-kyc-status
- name: customer_list
  property_count: 1
  slug: synctera-customer-list
- name: Customer
  property_count: 4
  slug: synctera-customer
- name: Customer Type
  property_count: 0
  slug: synctera-customer-type
- name: customer_verification_result_list
  property_count: 1
  slug: synctera-customer-verification-result-list
- name: CustomerVerificationResult
  property_count: 7
  slug: synctera-customer-verification-result
- name: PersonVerification
  property_count: 4
  slug: synctera-customer-verification
- name: customer_verify_response
  property_count: 2
  slug: synctera-customer-verify-response
- name: dc_sign
  property_count: 0
  slug: synctera-dc-sign
- name: debit_network_create_request
  property_count: 0
  slug: synctera-debit-network-create-request
- name: debit_network_id
  property_count: 0
  slug: synctera-debit-network-id
- name: debit_network_response_list
  property_count: 1
  slug: synctera-debit-network-response-list
- name: debit_network_response
  property_count: 0
  slug: synctera-debit-network-response
- name: debit_network
  property_count: 7
  slug: synctera-debit-network
- name: Deleted Object
  property_count: 2
  slug: synctera-delete-response
- name: Remote Check Deposit feedback
  property_count: 1
  slug: synctera-deposit-feedback
- name: deposit_list
  property_count: 1
  slug: synctera-deposit-list
- name: Remote Check Deposit
  property_count: 17
  slug: synctera-deposit
- name: detail
  property_count: 4
  slug: synctera-detail
- name: details
  property_count: 0
  slug: synctera-details
- name: device_type
  property_count: 0
  slug: synctera-device-type
- name: digital_wallet_token_address_verification
  property_count: 1
  slug: synctera-digital-wallet-token-address-verification
- name: digital_wallet_token_edit_request
  property_count: 1
  slug: synctera-digital-wallet-token-edit-request
- name: digital_wallet_token_id
  property_count: 0
  slug: synctera-digital-wallet-token-id
- name: digital_wallet_token_response
  property_count: 9
  slug: synctera-digital-wallet-token-response
- name: digital_wallet_token_state
  property_count: 0
  slug: synctera-digital-wallet-token-state
- name: digital_wallet_tokenization
  property_count: 1
  slug: synctera-digital-wallet-tokenization
- name: disclosure_list
  property_count: 1
  slug: synctera-disclosure-list
- name: List of Customer Disclosures
  property_count: 1
  slug: synctera-disclosure-response
- name: disclosure
  property_count: 0
  slug: synctera-disclosure
- name: disclosure_type
  property_count: 0
  slug: synctera-disclosure-type
- name: Disclosure
  property_count: 7
  slug: synctera-disclosure1
- name: dishonor_ach
  property_count: 2
  slug: synctera-dishonor-ach
- name: document_creation
  property_count: 7
  slug: synctera-document-creation
- name: document_list
  property_count: 1
  slug: synctera-document-list
- name: document
  property_count: 10
  slug: synctera-document
- name: emboss_name
  property_count: 2
  slug: synctera-emboss-name
- name: employment_list
  property_count: 1
  slug: synctera-employment-list
- name: Customer employment record
  property_count: 9
  slug: synctera-employment
- name: encryption
  property_count: 0
  slug: synctera-encryption
- name: enhanced_transaction
  property_count: 0
  slug: synctera-enhanced-transaction
- name: environment
  property_count: 0
  slug: synctera-environment
- name: Standard error response (RFC 7807 problem report)
  property_count: 4
  slug: synctera-error
- name: event_list
  property_count: 1
  slug: synctera-event-list
- name: event_resend
  property_count: 2
  slug: synctera-event-resend
- name: Webhook event
  property_count: 10
  slug: synctera-event
- name: Webhook event trigger
  property_count: 10
  slug: synctera-event-trigger
- name: event_type_explicit
  property_count: 0
  slug: synctera-event-type-explicit
- name: event_type
  property_count: 0
  slug: synctera-event-type
- name: event_type_wildcard
  property_count: 0
  slug: synctera-event-type-wildcard
- name: event_type1
  property_count: 0
  slug: synctera-event-type1
- name: ext_account_customer_type
  property_count: 0
  slug: synctera-ext-account-customer-type
- name: external_account_access_token
  property_count: 7
  slug: synctera-external-account-access-token
- name: External Account Balance
  property_count: 4
  slug: synctera-external-account-balance
- name: external_account_link_token
  property_count: 15
  slug: synctera-external-account-link-token
- name: External account
  property_count: 16
  slug: synctera-external-account
- name: external_account_transaction
  property_count: 11
  slug: synctera-external-account-transaction
- name: external_account_vendor_data
  property_count: 2
  slug: synctera-external-account-vendor-data
- name: external_account_vendor_values
  property_count: 0
  slug: synctera-external-account-vendor-values
- name: external_accounts_list
  property_count: 1
  slug: synctera-external-accounts-list
- name: external_accounts_transaction_list
  property_count: 1
  slug: synctera-external-accounts-transaction-list
- name: external_card_id
  property_count: 0
  slug: synctera-external-card-id
- name: external_card_list_response
  property_count: 1
  slug: synctera-external-card-list-response
- name: external_card_request
  property_count: 3
  slug: synctera-external-card-request
- name: external_card_response
  property_count: 10
  slug: synctera-external-card-response
- name: external_card_verifications
  property_count: 8
  slug: synctera-external-card-verifications
- name: external_data
  property_count: 0
  slug: synctera-external-data
- name: external_payment_date
  property_count: 3
  slug: synctera-external-payment-date
- name: fee
  property_count: 5
  slug: synctera-fee
- name: Financial Institution
  property_count: 3
  slug: synctera-financial-institution
- name: financial_request_model
  property_count: 8
  slug: synctera-financial-request-model
- name: Information specific to Finicity verification
  property_count: 0
  slug: synctera-finicity-account-verification
- name: form
  property_count: 0
  slug: synctera-form
- name: fulfillment_details
  property_count: 3
  slug: synctera-fulfillment-details
- name: funding_source_response_list
  property_count: 1
  slug: synctera-funding-source-response-list
- name: funding_source_response
  property_count: 0
  slug: synctera-funding-source-response
- name: funding_source
  property_count: 3
  slug: synctera-funding-source
- name: gateway_custom_headers
  property_count: 0
  slug: synctera-gateway-custom-headers
- name: gateway_id
  property_count: 0
  slug: synctera-gateway-id
- name: gateway_list_response
  property_count: 1
  slug: synctera-gateway-list-response
- name: gateway_response
  property_count: 7
  slug: synctera-gateway-response
- name: get_viral_loop_waitlists
  property_count: 1
  slug: synctera-get-viral-loop-waitlists
- name: google_digital_wallet_provision_request
  property_count: 4
  slug: synctera-google-digital-wallet-provision-request
- name: google_digital_wallet_provision_response
  property_count: 4
  slug: synctera-google-digital-wallet-provision-response
- name: Hold Cancel Request
  property_count: 6
  slug: synctera-hold-cancel-request
- name: Hold Create Request
  property_count: 22
  slug: synctera-hold-create-request
- name: hold_data
  property_count: 2
  slug: synctera-hold-data
- name: Hold Decline Request
  property_count: 6
  slug: synctera-hold-decline-request
- name: Hold Modify Request
  property_count: 10
  slug: synctera-hold-modify-request
- name: Hold Patch Request
  property_count: 7
  slug: synctera-hold-patch-request
- name: hold_posting_request
  property_count: 8
  slug: synctera-hold-posting-request
- name: id_list_query_schema
  property_count: 0
  slug: synctera-id-list-query-schema
- name: id
  property_count: 0
  slug: synctera-id
- name: in_app_provisioning
  property_count: 2
  slug: synctera-in-app-provisioning
- name: Reconciliation Ingestion Status Values
  property_count: 0
  slug: synctera-ingestion-status
- name: interest
  property_count: 6
  slug: synctera-interest
- name: internal_account_patch
  property_count: 1
  slug: synctera-internal-account-patch
- name: internal_account
  property_count: 11
  slug: synctera-internal-account
- name: internal_accounts_list
  property_count: 1
  slug: synctera-internal-accounts-list
- name: internal_transfer_instruction
  property_count: 2
  slug: synctera-internal-transfer-instruction
- name: internal_transfer_response
  property_count: 1
  slug: synctera-internal-transfer-response
- name: internal_transfer
  property_count: 11
  slug: synctera-internal-transfer
- name: is_customer
  property_count: 0
  slug: synctera-is-customer
- name: Information specific to Manual verification
  property_count: 0
  slug: synctera-manual-account-verification
- name: manual_entry
  property_count: 2
  slug: synctera-manual-entry
- name: master_disclosure_list
  property_count: 1
  slug: synctera-master-disclosure-list
- name: master_disclosure
  property_count: 0
  slug: synctera-master-disclosure
- name: metadata
  property_count: 0
  slug: synctera-metadata
- name: minimum_payment_rate_or_amount
  property_count: 3
  slug: synctera-minimum-payment-rate-or-amount
- name: minimum_payment
  property_count: 0
  slug: synctera-minimum-payment
- name: minimum_payment_type
  property_count: 0
  slug: synctera-minimum-payment-type
- name: monitoring_alert_list
  property_count: 1
  slug: synctera-monitoring-alert-list
- name: monitoring_alert
  property_count: 10
  slug: synctera-monitoring-alert
- name: monitoring_status
  property_count: 0
  slug: synctera-monitoring-status
- name: monitoring_subscription_list
  property_count: 1
  slug: synctera-monitoring-subscription-list
- name: monitoring_subscription
  property_count: 6
  slug: synctera-monitoring-subscription
- name: network_fee_model
  property_count: 3
  slug: synctera-network-fee-model
- name: original_credit_request_model
  property_count: 8
  slug: synctera-original-credit-request-model
- name: original_credit_sender_data
  property_count: 11
  slug: synctera-original-credit-sender-data
- name: originating_account_id
  property_count: 0
  slug: synctera-originating-account-id
- name: outgoing_ach_list
  property_count: 1
  slug: synctera-outgoing-ach-list
- name: outgoing_ach_patch
  property_count: 2
  slug: synctera-outgoing-ach-patch
- name: Send ACH requests
  property_count: 16
  slug: synctera-outgoing-ach-request
- name: outgoing_ach
  property_count: 16
  slug: synctera-outgoing-ach
- name: Paginated List response
  property_count: 1
  slug: synctera-paginated-response
- name: patch_account_product
  property_count: 0
  slug: synctera-patch-account-product
- name: Identifiers for the account
  property_count: 1
  slug: synctera-patch-accounts-request-account-identifiers
- name: Identifiers for the bank
  property_count: 2
  slug: synctera-patch-accounts-request-routing-identifiers
- name: patch_ban_status
  property_count: 1
  slug: synctera-patch-ban-status
- name: patch_business_business_owner_relationship
  property_count: 8
  slug: synctera-patch-business-business-owner-relationship
- name: patch_business
  property_count: 0
  slug: synctera-patch-business
- name: Customer
  property_count: 11
  slug: synctera-patch-customer
- name: patch_document
  property_count: 2
  slug: synctera-patch-document
- name: patch_external_account
  property_count: 6
  slug: synctera-patch-external-account
- name: patch_interest
  property_count: 6
  slug: synctera-patch-interest
- name: patch_payment_schedule
  property_count: 1
  slug: synctera-patch-payment-schedule
- name: patch_person_business_owner_relationship
  property_count: 8
  slug: synctera-patch-person-business-owner-relationship
- name: patch_person_business_relationship
  property_count: 8
  slug: synctera-patch-person-business-relationship
- name: patch_person
  property_count: 0
  slug: synctera-patch-person
- name: patch_relationship_in
  property_count: 0
  slug: synctera-patch-relationship-in
- name: payment_date
  property_count: 2
  slug: synctera-payment-date
- name: payment_error_details
  property_count: 2
  slug: synctera-payment-error-details
- name: payment_instruction
  property_count: 0
  slug: synctera-payment-instruction
- name: payment_list
  property_count: 1
  slug: synctera-payment-list
- name: payment_schedule_list
  property_count: 1
  slug: synctera-payment-schedule-list
- name: payment_schedule
  property_count: 7
  slug: synctera-payment-schedule
- name: payment_schedule_status
  property_count: 0
  slug: synctera-payment-schedule-status
- name: payment
  property_count: 9
  slug: synctera-payment
- name: payment_status
  property_count: 0
  slug: synctera-payment-status
- name: Pending transaction data
  property_count: 27
  slug: synctera-pending-transaction-data
- name: A pending transaction history data
  property_count: 26
  slug: synctera-pending-transaction-history-data
- name: A pending transaction history
  property_count: 12
  slug: synctera-pending-transaction-history
- name: A pending transaction
  property_count: 12
  slug: synctera-pending-transaction
- name: Pending Transactions Response
  property_count: 2
  slug: synctera-pending-transactions
- name: person_business_owner_relationship
  property_count: 0
  slug: synctera-person-business-owner-relationship
- name: person_business_relationship
  property_count: 0
  slug: synctera-person-business-relationship
- name: person_id
  property_count: 0
  slug: synctera-person-id
- name: person_list
  property_count: 1
  slug: synctera-person-list
- name: person
  property_count: 0
  slug: synctera-person
- name: Person
  property_count: 7
  slug: synctera-person1
- name: physical_card_format
  property_count: 0
  slug: synctera-physical-card-format
- name: physical_card_issuance_request
  property_count: 0
  slug: synctera-physical-card-issuance-request
- name: physical_card_plus_status
  property_count: 0
  slug: synctera-physical-card-plus-status
- name: physical_card_response
  property_count: 1
  slug: synctera-physical-card-response
- name: physical_card_response_status
  property_count: 3
  slug: synctera-physical-card-response-status
- name: Physical Card
  property_count: 2
  slug: synctera-physical-card
- name: ping_response
  property_count: 1
  slug: synctera-ping-response
- name: Information specific to Plaid verification
  property_count: 0
  slug: synctera-plaid-account-verification
- name: posted_transaction_data
  property_count: 9
  slug: synctera-posted-transaction-data
- name: A posted transaction
  property_count: 16
  slug: synctera-posted-transaction
- name: Posted Transactions Response
  property_count: 2
  slug: synctera-posted-transactions
- name: prefill_request
  property_count: 2
  slug: synctera-prefill-request
- name: processor
  property_count: 0
  slug: synctera-processor
- name: Prospect
  property_count: 5
  slug: synctera-prospect-editable
- name: Customer
  property_count: 4
  slug: synctera-prospect
- name: prospect_status
  property_count: 0
  slug: synctera-prospect-status
- name: Prospect
  property_count: 15
  slug: synctera-prospect1
- name: Prospects List
  property_count: 1
  slug: synctera-prospects-list
- name: provider_type
  property_count: 0
  slug: synctera-provider-type
- name: provisioning_app_version
  property_count: 0
  slug: synctera-provisioning-app-version
- name: provisioning_controls
  property_count: 3
  slug: synctera-provisioning-controls
- name: push_tokenize_request_data
  property_count: 6
  slug: synctera-push-tokenize-request-data
- name: quickstart_t10_response
  property_count: 2
  slug: synctera-quickstart-t10-response
- name: quickstart_t10
  property_count: 2
  slug: synctera-quickstart-t10
- name: rate_details
  property_count: 4
  slug: synctera-rate-details
- name: rates
  property_count: 0
  slug: synctera-rates
- name: Raw response from providers.
  property_count: 2
  slug: synctera-raw-response
- name: recipient_name
  property_count: 3
  slug: synctera-recipient-name
- name: Reconciliation Input
  property_count: 2
  slug: synctera-reconciliation-input
- name: reconciliation_list
  property_count: 1
  slug: synctera-reconciliation-list
- name: Reconciliation
  property_count: 3
  slug: synctera-reconciliation
- name: related_resource_type
  property_count: 0
  slug: synctera-related-resource-type
- name: relationship_in
  property_count: 0
  slug: synctera-relationship-in
- name: relationship_list
  property_count: 1
  slug: synctera-relationship-list
- name: Relationship Role
  property_count: 0
  slug: synctera-relationship-role
- name: Account Relationship
  property_count: 5
  slug: synctera-relationship
- name: Relationship
  property_count: 2
  slug: synctera-relationship1
- name: relationships_list
  property_count: 1
  slug: synctera-relationships-list
- name: resend_response
  property_count: 1
  slug: synctera-resend-response
- name: Response history
  property_count: 4
  slug: synctera-response-history-item
- name: return_ach
  property_count: 1
  slug: synctera-return-ach
- name: reversal_model
  property_count: 5
  slug: synctera-reversal-model
- name: risk_data
  property_count: 1
  slug: synctera-risk-data
- name: risk_info
  property_count: 0
  slug: synctera-risk-info
- name: risk_rating_list
  property_count: 1
  slug: synctera-risk-rating-list
- name: Customer Risk Rating
  property_count: 6
  slug: synctera-risk-rating
- name: Saving Summary
  property_count: 1
  slug: synctera-savings-summary
- name: schedule_config
  property_count: 5
  slug: synctera-schedule-config
- name: shipping
  property_count: 6
  slug: synctera-shipping
- name: simulate_card_fulfillment
  property_count: 1
  slug: synctera-simulate-card-fulfillment
- name: simulation_response_model
  property_count: 0
  slug: synctera-simulation-response-model
- name: single_use_token_request
  property_count: 2
  slug: synctera-single-use-token-request
- name: single_use_token_response
  property_count: 3
  slug: synctera-single-use-token-response
- name: socure_event_body
  property_count: 3
  slug: synctera-socure-event-body
- name: socure_global_watchlist
  property_count: 2
  slug: synctera-socure-global-watchlist
- name: socure_match_list
  property_count: 0
  slug: synctera-socure-match-list
- name: socure_match
  property_count: 5
  slug: synctera-socure-match
- name: socure_matches
  property_count: 0
  slug: synctera-socure-matches
- name: socure_reason_code
  property_count: 0
  slug: synctera-socure-reason-code
- name: socure_watchlist_result
  property_count: 2
  slug: synctera-socure-watchlist-result
- name: spending_limit_with_time
  property_count: 2
  slug: synctera-spending-limit-with-time
- name: spending_limits
  property_count: 6
  slug: synctera-spending-limits
- name: ssn_source
  property_count: 0
  slug: synctera-ssn-source
- name: Statement List
  property_count: 1
  slug: synctera-statement-list
- name: Depository Statement
  property_count: 1
  slug: synctera-statement
- name: Statement
  property_count: 6
  slug: synctera-statement-summary
- name: Account Status
  property_count: 0
  slug: synctera-status
- name: status1
  property_count: 0
  slug: synctera-status1
- name: template_fields_depository
  property_count: 10
  slug: synctera-template-fields-depository
- name: template_fields_generic_response
  property_count: 18
  slug: synctera-template-fields-generic-response
- name: template_fields_line_of_credit
  property_count: 5
  slug: synctera-template-fields-line-of-credit
- name: template_fields
  property_count: 0
  slug: synctera-template-fields
- name: template_list
  property_count: 1
  slug: synctera-template-list
- name: token_list_response
  property_count: 0
  slug: synctera-token-list-response
- name: token_list
  property_count: 1
  slug: synctera-token-list
- name: transaction_data
  property_count: 4
  slug: synctera-transaction-data
- name: Direct Post Request
  property_count: 21
  slug: synctera-transaction-direct-post-request
- name: transaction_line
  property_count: 6
  slug: synctera-transaction-line
- name: transaction_line1
  property_count: 19
  slug: synctera-transaction-line1
- name: transaction_options
  property_count: 10
  slug: synctera-transaction-options
- name: Transaction Reverse Request
  property_count: 6
  slug: synctera-transaction-reverse-request
- name: A posted transaction
  property_count: 8
  slug: synctera-transaction
- name: Transaction Update Meta Request
  property_count: 2
  slug: synctera-transaction-update-meta-request
- name: transfer_list_response
  property_count: 1
  slug: synctera-transfer-list-response
- name: transfer_request
  property_count: 5
  slug: synctera-transfer-request
- name: transfer_response
  property_count: 11
  slug: synctera-transfer-response
- name: transfer_type
  property_count: 0
  slug: synctera-transfer-type
- name: txn_enhancer
  property_count: 0
  slug: synctera-txn-enhancer
- name: update_card_image_request
  property_count: 3
  slug: synctera-update-card-image-request
- name: update_gateway_request
  property_count: 4
  slug: synctera-update-gateway-request
- name: Change Status
  property_count: 1
  slug: synctera-update-transfer
- name: user_data
  property_count: 0
  slug: synctera-user-data
- name: Vendor Info
  property_count: 0
  slug: synctera-vendor-info
- name: Vendor Info
  property_count: 0
  slug: synctera-vendor-info1
- name: vendor_json
  property_count: 3
  slug: synctera-vendor-json
- name: vendor_xml
  property_count: 3
  slug: synctera-vendor-xml
- name: verification_list
  property_count: 1
  slug: synctera-verification-list
- name: verification_request
  property_count: 5
  slug: synctera-verification-request
- name: verification_result
  property_count: 0
  slug: synctera-verification-result
- name: verification
  property_count: 11
  slug: synctera-verification
- name: verification_status
  property_count: 0
  slug: synctera-verification-status
- name: verification_type
  property_count: 0
  slug: synctera-verification-type
- name: verification_type1
  property_count: 0
  slug: synctera-verification-type1
- name: verification_vendor_info_detail
  property_count: 2
  slug: synctera-verification-vendor-info-detail
- name: verification_vendor_info
  property_count: 0
  slug: synctera-verification-vendor-info
- name: verification_vendor_json
  property_count: 4
  slug: synctera-verification-vendor-json
- name: verification_vendor_xml
  property_count: 4
  slug: synctera-verification-vendor-xml
- name: verify_response
  property_count: 2
  slug: synctera-verify-response
- name: version
  property_count: 0
  slug: synctera-version
- name: viral_loop_waitlists
  property_count: 7
  slug: synctera-viral-loop-waitlists
- name: virtual_card_issuance_request
  property_count: 0
  slug: synctera-virtual-card-issuance-request
- name: virtual_card_plus_status
  property_count: 0
  slug: synctera-virtual-card-plus-status
- name: virtual_card_response
  property_count: 0
  slug: synctera-virtual-card-response
- name: virtual_card_response_status
  property_count: 0
  slug: synctera-virtual-card-response-status
- name: Virtual Card
  property_count: 0
  slug: synctera-virtual-card
- name: Waitlist Analytics List
  property_count: 1
  slug: synctera-waitlist-analytics-list
- name: Waitlist Analytics
  property_count: 6
  slug: synctera-waitlist-analytics
- name: Waitlist
  property_count: 4
  slug: synctera-waitlist-editable
- name: Waitlist
  property_count: 8
  slug: synctera-waitlist
- name: Waitlist List
  property_count: 1
  slug: synctera-waitlists-list
- name: wallet_provider_card_on_file
  property_count: 2
  slug: synctera-wallet-provider-card-on-file
- name: watchlist_alert_list
  property_count: 1
  slug: synctera-watchlist-alert-list
- name: watchlist_alert
  property_count: 9
  slug: synctera-watchlist-alert
- name: watchlist_subscription_list
  property_count: 1
  slug: synctera-watchlist-subscription-list
- name: watchlist_subscription
  property_count: 8
  slug: synctera-watchlist-subscription
- name: watchlist_suppress
  property_count: 3
  slug: synctera-watchlist-suppress
- name: webhook_config
  property_count: 4
  slug: synctera-webhook-config
- name: webhook_event
  property_count: 0
  slug: synctera-webhook-event
- name: webhook_list
  property_count: 1
  slug: synctera-webhook-list
- name: webhook_request
  property_count: 5
  slug: synctera-webhook-request
- name: webhook_response
  property_count: 2
  slug: synctera-webhook-response
- name: Webhook
  property_count: 7
  slug: synctera-webhook
- name: widget_type
  property_count: 0
  slug: synctera-widget-type
- name: Wire List
  property_count: 1
  slug: synctera-wire-list
- name: Wire payment request payload
  property_count: 8
  slug: synctera-wire-request
- name: Wire
  property_count: 13
  slug: synctera-wire
- name: withdrawal_request_model
  property_count: 6
  slug: synctera-withdrawal-request-model
- name: workspace_list
  property_count: 1
  slug: synctera-workspace-list
- name: Workspace access for given user
  property_count: 7
  slug: synctera-workspace
json_structures:
- name: Synctera Structure
  property_count: 0
  slug: synctera-structure
layout: provider
modified: '2026-10-06'
name: Synctera
nav: Providers
network: true
overview: 'Synctera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, ACH API, Applications API, and 26 more. Tagged areas include Fintech, Banking as a Service, Banking, Payments, and Card Issuing.


  The Synctera catalog on APIs.io includes 1 Spectral governance ruleset.


  Synctera''s developer surface includes engineering blog, authentication, and 10 more developer resources.'
plans:
- name: Synctera Plans Pricing
  plan_count: 2
  slug: synctera-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Synctera Rate Limits
  slug: synctera-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Synctera — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: synctera-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.7
  coverage:
    artifact_dirs: 22
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 62.9
    developer_ergonomics: 14.0
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/synctera/synctera-2026-06-20T194825.png
security:
- kind: authentication
  name: Synctera Authentication
  slug: synctera-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Synctera Domain Security
  slug: synctera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synctera
tags:
- Fintech
- Banking as a Service
- Banking
- Payments
- Card Issuing
- KYC
- Embedded Finance
website: https://synctera.com/
---
