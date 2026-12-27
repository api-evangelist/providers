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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 1
  name: Rainforest Agentic Access
  operation_count: 83
  slug: rainforest-agentic-access
  summary_line: 83 operations · 54 acting · 1 human-in-the-loop
api_count: 7
apis:
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for ACH return functions.
  name: Rainforest ACH Returns API
  phrasing_intents:
  - id: get_ach_return
    intent: Get an ACH return
    question: What happened on an ACH return?
  - id: update_ach_return_metadata
    intent: Update metadata on an ACH return
    question: How do I store a reference number on an ACH return?
  - id: simulate_payin_ach_return
    intent: Simulate an ACH return on a payin
    question: Can I test how a payin handles an ACH return?
  phrasing_ops: 3
  slug: rainforest-ach-returns-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for api key functions.
  name: Rainforest API Keys API
  phrasing_intents:
  - id: create_api_key
    intent: Create an API key
    question: How do I generate a new API key for my platform?
  - id: list_api_keys
    intent: List API keys
    question: Which API keys have been issued for my account?
  - id: get_api_key
    intent: Get an API key's details
    question: What are the details of a specific API key?
  - id: delete_api_key
    intent: Delete an API key
    question: How do I permanently invalidate an API key?
  - id: disable_api_key
    intent: Disable an API key
    question: How do I temporarily disable an API key without deleting it?
  - id: enable_api_key
    intent: Enable a disabled API key
    question: How do I reactivate an API key I disabled earlier?
  phrasing_ops: 6
  slug: rainforest-api-keys-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for billing profile functions.
  name: Rainforest Billing Profiles API
  phrasing_intents:
  - id: create_billing_profile
    intent: Create a billing profile
    question: How do I set up a new billing profile for my platform?
  - id: list_billing_profiles
    intent: List billing profiles
    question: Which billing profiles exist on my platform?
  - id: get_billing_profile
    intent: Get a billing profile
    question: What are the rates and fees in a billing profile?
  - id: deactivate_billing_profile
    intent: Deactivate a billing profile
    question: How do I deactivate a billing profile that no merchant uses?
  - id: update_merchant_billing_profile
    intent: Assign a billing profile to a merchant
    question: How do I change the billing profile on a merchant?
  phrasing_ops: 5
  slug: rainforest-billing-profiles-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for BIN lookup functions.
  name: Rainforest BIN Lookups API
  phrasing_intents:
  - id: create_bin_lookup
    intent: Look up a card's BIN details
    question: How do I find out which card brand and country a BIN belongs to?
  phrasing_ops: 1
  slug: rainforest-bin-lookups-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for chargeback functions.
  name: Rainforest Chargebacks API
  phrasing_intents:
  - id: get_chargeback
    intent: Get a chargeback
    question: What evidence has been submitted in a chargeback?
  - id: accept_chargeback
    intent: Accept a chargeback as a loss
    question: How do I admit a chargeback was my fault?
  - id: submit_chargeback
    intent: Respond to a chargeback with evidence
    question: How do I fight a chargeback by submitting evidence?
  - id: update_chargeback_evidence
    intent: Update a chargeback's evidence
    question: Can I change the response on evidence I already submitted?
  - id: update_chargeback_metadata
    intent: Update a chargeback's metadata
    question: Can I store notes on a chargeback?
  - id: simulate_payin_chargeback
    intent: Simulate a chargeback on a payin
    question: Can I test how a chargeback affects a payin?
  - id: simulate_chargeback
    intent: Simulate a chargeback status change
    question: Can I test what happens when a chargeback is decided?
  phrasing_ops: 7
  slug: rainforest-chargebacks-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for deposit method config functions.
  name: Rainforest Deposit Method Configs API
  phrasing_intents:
  - id: create_deposit_method_config
    intent: Create a deposit method config
    question: How do I store a deposit method configuration before collecting the account number?
  phrasing_ops: 1
  slug: rainforest-deposit-method-configs-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for deposit method functions.
  name: Rainforest Deposit Methods API
  phrasing_intents:
  - id: get_deposit_method
    intent: Get a deposit method
    question: What bank account and routing number is a deposit method set up with?
  - id: create_deposit_method_payin
    intent: Pay in to a deposit method
    question: How do I pay money into a merchant's deposit method?
  - id: create_deposit_method
    intent: Create a deposit method
    question: How do I set up a bank account as a merchant's deposit method?
  phrasing_ops: 3
  slug: rainforest-deposit-methods-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for deposit functions.
  name: Rainforest Deposits API
  phrasing_intents:
  - id: list_deposits
    intent: List a merchant's deposits
    question: Which deposits have been processed for a merchant?
  - id: get_deposit
    intent: Get a deposit's details
    question: What are the details of a specific deposit?
  - id: get_deposit_activity
    intent: List the activity within a deposit
    question: What payins, refunds and chargebacks made up a deposit?
  - id: simulate_deposit_status
    intent: Simulate a deposit status change
    question: Can I test what happens when a deposit status changes in sandbox?
  - id: simulate_merchant_deposit
    intent: Simulate a merchant deposit
    question: Can I simulate a deposit being processed for a merchant?
  phrasing_ops: 5
  slug: rainforest-deposits-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for device functions.
  name: Rainforest Devices API
  phrasing_intents:
  - id: create_device_registration
    intent: Register a payment device
    question: How do I register a new payment device for a merchant?
  - id: list_device_registrations
    intent: List registered payment devices
    question: Which payment devices have I registered for processing?
  - id: get_device_registration
    intent: Get a registered device
    question: What details are stored for one registered payment device?
  - id: delete_device_registration
    intent: Deregister a payment device
    question: How do I deregister a payment device so it can be re-registered?
  - id: create_device_payin
    intent: Present a payin on a registered device
    question: How do I present a payin on a registered device?
  - id: create_device_payment_method
    intent: Create a payment method on a registered device
    question: How do I create a payment method on a registered device?
  - id: cancel_device_presented
    intent: Cancel a payin or payment method on a device
    question: How do I cancel a payin or payment method that is currently presented on a device?
  - id: simulate_on_device
    intent: Simulate a device interaction in sandbox
    question: How do I move a virtual device past the presenting status in sandbox?
  phrasing_ops: 8
  slug: rainforest-devices-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for file upload config functions.
  name: Rainforest File Upload Configs API
  phrasing_intents:
  - id: create_file_upload_config
    intent: Create a file upload configuration
    question: How do I configure a file upload for a chargeback?
  - id: get_file_upload_config
    intent: Get a file upload configuration
    question: What type and merchant does a file upload config have?
  phrasing_ops: 2
  slug: rainforest-file-upload-configs-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for file upload functions.
  name: Rainforest File Uploads API
  phrasing_intents:
  - id: get_file_upload
    intent: Get a file upload
    question: How do I check the status of a file upload?
  phrasing_ops: 1
  slug: rainforest-file-uploads-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for forwarding sensitive data to 3rd parties.
  name: Rainforest Forward Requests API
  phrasing_intents:
  - id: forward_payment_method
    intent: Forward a payment method to a 3rd party
    question: How do I send a customer's saved card details to a 3rd-party processor?
  phrasing_ops: 1
  slug: rainforest-forward-requests-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for health functions.
  name: Rainforest Health API
  phrasing_intents:
  - id: get_health
    intent: Check the status of the Rainforest API
    question: Is the Rainforest API up and responding?
  phrasing_ops: 1
  slug: rainforest-health-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for merchant application functions.
  name: Rainforest Merchant Applications API
  phrasing_intents:
  - id: list_merchant_applications
    intent: List a merchant's applications
    question: Which applications has a merchant submitted?
  - id: get_merchant_application
    intent: Get a merchant application
    question: What are the details of one merchant application?
  - id: update_merchant_application
    intent: Update a merchant application
    question: Can I change a merchant's business name or email on an application?
  - id: verify_merchant_application
    intent: Run real-time verifications on an application
    question: Can I trigger real-time underwriting verifications on a merchant application?
  - id: submit_merchant_application
    intent: Submit a merchant application
    question: How do I submit a merchant application for approval?
  - id: simulate_merchant_application
    intent: Simulate an application decision in sandbox
    question: Can I simulate a declined application in sandbox?
  phrasing_ops: 6
  slug: rainforest-merchant-applications-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for merchant functions.
  name: Rainforest Merchants API
  phrasing_intents:
  - id: create_merchant
    intent: Create a merchant with an application
    question: How do I onboard a new merchant with a merchant application?
  - id: list_merchants
    intent: List merchants
    question: Which merchants are onboarding or have been deactivated?
  - id: get_merchant
    intent: Get a merchant's details
    question: What are the details of a specific merchant?
  - id: update_merchant
    intent: Update a merchant's payout delays and billing
    question: How do I change how many days it takes for card payments to settle?
  - id: cancel_merchant
    intent: Cancel a pending merchant
    question: Can I cancel a merchant application that is still pending?
  - id: update_merchant_billing_profile
    intent: Change a merchant's billing profile
    question: How do I assign a different billing profile to a merchant?
  phrasing_ops: 6
  slug: rainforest-merchants-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for payin configs functions.
  name: Rainforest Payin Configs API
  phrasing_intents:
  - id: create_payin_config
    intent: Create a payin configuration
    question: How do I set up a payin config for a card or ACH payment?
  - id: get_payin_config
    intent: Get a payin configuration
    question: What amount and currency does a payin config hold?
  phrasing_ops: 2
  slug: rainforest-payin-configs-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for payin functions.
  name: Rainforest Payins API
  phrasing_intents:
  - id: list_payins
    intent: List payins
    question: Which payins have been authorized or failed?
  - id: create_payin
    intent: Create and process a payin
    question: How do I process a card or ACH payment through a payin config?
  - id: get_payin
    intent: Get a payin
    question: What are the details of a specific payin?
  - id: update_payin_metadata
    intent: Update a payin's metadata
    question: Can I attach custom metadata to a payin?
  - id: capture_payin
    intent: Capture an authorized payin
    question: How do I capture the funds from an authorized payin?
  - id: void_or_refund_payin
    intent: Void or refund a payin
    question: Can I void a payin that is still processing?
  phrasing_ops: 6
  slug: rainforest-payins-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for payment method configs functions.
  name: Rainforest Payment Method Configs API
  phrasing_intents:
  - id: create_payment_method_config
    intent: Create a payment method config
    question: How do I store a card or ACH payment method before collecting the card number?
  - id: get_payment_method_config
    intent: Get a payment method config
    question: What billing contact is stored on a payment method config?
  phrasing_ops: 2
  slug: rainforest-payment-method-configs-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for payment method domain functions.
  name: Rainforest Payment Method Domains API
  phrasing_intents:
  - id: list_payment_method_domains
    intent: List domains registered for Apple Pay
    question: Which domains have I registered for Apple Pay payment processing?
  - id: create_payment_method_domain
    intent: Register a domain for Apple Pay
    question: How do I register a domain so Apple Pay works on my site?
  - id: get_payment_method_domain
    intent: Get a registered payment method domain
    question: What status is a registered Apple Pay domain in?
  - id: delete_payment_method_domain
    intent: Remove a registered payment method domain
    question: How do I stop Apple Pay from working on a domain?
  - id: verify_payment_method_domain
    intent: Verify a registered payment method domain
    question: How do I verify a domain I registered for Apple Pay?
  phrasing_ops: 5
  slug: rainforest-payment-method-domains-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for payment method functions.
  name: Rainforest Payment Methods API
  phrasing_intents:
  - id: list_payment_methods
    intent: List saved payment methods
    question: Which saved cards and bank accounts are on file for a merchant?
  - id: create_payment_method
    intent: Save a card or bank account
    question: How do I save a customer's card for future payments?
  - id: get_payment_method
    intent: Get a saved payment method
    question: What card number and expiry does a saved payment method show?
  - id: update_payment_method
    intent: Update a saved payment method
    question: Can I change the billing contact on a saved card?
  - id: create_payment_method_payin
    intent: Pay a customer with a saved card
    question: How do I charge a customer's saved card?
  - id: deactivate_payment_method
    intent: Deactivate a saved payment method
    question: How do I stop a saved card from being charged?
  phrasing_ops: 6
  slug: rainforest-payment-methods-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for payment functions.
  name: Rainforest Payments API
  phrasing_intents:
  - id: list_payments
    intent: List payments
    question: How do I see all payments, including refunds and chargebacks?
  phrasing_ops: 1
  slug: rainforest-payments-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for refund functions.
  name: Rainforest Refunds API
  phrasing_intents:
  - id: get_refund
    intent: Get a refund
    question: Can I look up a refund by its ID?
  - id: update_refund_metadata
    intent: Update a refund's metadata
    question: Can I store extra notes on a refund?
  - id: void_refund
    intent: Void a refund
    question: Can I cancel a refund that hasn't gone through?
  phrasing_ops: 3
  slug: rainforest-refunds-api
- baseURL: https://api.rainforestpay.com
  baseurl_source: declared
  description: Resources for session functions.
  name: Rainforest Sessions API
  phrasing_intents:
  - id: create_session
    intent: Create a temporary session for third-party permissions
    question: How do I delegate temporary access to a third-party app?
  - id: delete_session
    intent: Delete a temporary session
    question: How do I permanently invalidate a session?
  phrasing_ops: 2
  slug: rainforest-sessions-api
arazzos:
- description: Create a payin config with an idempotency key, process the payin, and confirm its status.
  name: Rainforest — configure and process a payin
  slug: rainforest-collect-payment
- description: Create a merchant, submit its application, and confirm it reaches ACTIVE.
  name: Rainforest — onboard a merchant
  slug: rainforest-onboard-merchant
artifact_total: 84
asyncapis:
- description: ''
  name: Rainforest Webhooks
  slug: rainforest-webhooks
collections:
- collection_type: postman
  name: Authentication ACH Returns API
  slug: postman-rainforest-ach-returns-api
- collection_type: postman
  name: Authentication ACH Returns API Keys API
  slug: postman-rainforest-api-keys-api
- collection_type: postman
  name: Authentication ACH Returns Billing Profiles API
  slug: postman-rainforest-billing-profiles-api
- collection_type: postman
  name: Authentication ACH Returns BIN Lookups API
  slug: postman-rainforest-bin-lookups-api
- collection_type: postman
  name: Authentication ACH Returns Chargebacks API
  slug: postman-rainforest-chargebacks-api
- collection_type: postman
  name: Authentication ACH Returns Deposit Method Configs API
  slug: postman-rainforest-deposit-method-configs-api
- collection_type: postman
  name: Authentication ACH Returns Deposit Methods API
  slug: postman-rainforest-deposit-methods-api
- collection_type: postman
  name: Authentication ACH Returns Deposits API
  slug: postman-rainforest-deposits-api
- collection_type: postman
  name: Authentication ACH Returns Devices API
  slug: postman-rainforest-devices-api
- collection_type: postman
  name: Authentication ACH Returns File Upload Configs API
  slug: postman-rainforest-file-upload-configs-api
- collection_type: postman
  name: Authentication ACH Returns File Uploads API
  slug: postman-rainforest-file-uploads-api
- collection_type: postman
  name: Authentication ACH Returns Forward Requests API
  slug: postman-rainforest-forward-requests-api
- collection_type: postman
  name: Authentication ACH Returns Health API
  slug: postman-rainforest-health-api
- collection_type: postman
  name: Authentication ACH Returns Merchant Applications API
  slug: postman-rainforest-merchant-applications-api
- collection_type: postman
  name: Authentication ACH Returns Merchants API
  slug: postman-rainforest-merchants-api
- collection_type: postman
  name: Authentication ACH Returns Payin Configs API
  slug: postman-rainforest-payin-configs-api
- collection_type: postman
  name: Authentication ACH Returns Payins API
  slug: postman-rainforest-payins-api
- collection_type: postman
  name: Authentication ACH Returns Payment Method Configs API
  slug: postman-rainforest-payment-method-configs-api
- collection_type: postman
  name: Authentication ACH Returns Payment Method Domains API
  slug: postman-rainforest-payment-method-domains-api
- collection_type: postman
  name: Authentication ACH Returns Payment Methods API
  slug: postman-rainforest-payment-methods-api
- collection_type: postman
  name: Authentication ACH Returns Payments API
  slug: postman-rainforest-payments-api
- collection_type: postman
  name: Authentication ACH Returns Refunds API
  slug: postman-rainforest-refunds-api
- collection_type: postman
  name: Authentication ACH Returns Sessions API
  slug: postman-rainforest-sessions-api
- collection_type: open
  name: Authentication ACH Returns API
  slug: open-rainforest-ach-returns-api
- collection_type: open
  name: Authentication ACH Returns API Keys API
  slug: open-rainforest-api-keys-api
- collection_type: open
  name: Authentication ACH Returns Billing Profiles API
  slug: open-rainforest-billing-profiles-api
- collection_type: open
  name: Authentication ACH Returns BIN Lookups API
  slug: open-rainforest-bin-lookups-api
- collection_type: open
  name: Authentication ACH Returns Chargebacks API
  slug: open-rainforest-chargebacks-api
- collection_type: open
  name: Authentication ACH Returns Deposit Method Configs API
  slug: open-rainforest-deposit-method-configs-api
- collection_type: open
  name: Authentication ACH Returns Deposit Methods API
  slug: open-rainforest-deposit-methods-api
- collection_type: open
  name: Authentication ACH Returns Deposits API
  slug: open-rainforest-deposits-api
- collection_type: open
  name: Authentication ACH Returns Devices API
  slug: open-rainforest-devices-api
- collection_type: open
  name: Authentication ACH Returns File Upload Configs API
  slug: open-rainforest-file-upload-configs-api
- collection_type: open
  name: Authentication ACH Returns File Uploads API
  slug: open-rainforest-file-uploads-api
- collection_type: open
  name: Authentication ACH Returns Forward Requests API
  slug: open-rainforest-forward-requests-api
- collection_type: open
  name: Authentication ACH Returns Health API
  slug: open-rainforest-health-api
- collection_type: open
  name: Authentication ACH Returns Merchant Applications API
  slug: open-rainforest-merchant-applications-api
- collection_type: open
  name: Authentication ACH Returns Merchants API
  slug: open-rainforest-merchants-api
- collection_type: open
  name: Authentication ACH Returns Payin Configs API
  slug: open-rainforest-payin-configs-api
- collection_type: open
  name: Authentication ACH Returns Payins API
  slug: open-rainforest-payins-api
- collection_type: open
  name: Authentication ACH Returns Payment Method Configs API
  slug: open-rainforest-payment-method-configs-api
- collection_type: open
  name: Authentication ACH Returns Payment Method Domains API
  slug: open-rainforest-payment-method-domains-api
- collection_type: open
  name: Authentication ACH Returns Payment Methods API
  slug: open-rainforest-payment-methods-api
- collection_type: open
  name: Authentication ACH Returns Payments API
  slug: open-rainforest-payments-api
- collection_type: open
  name: Authentication ACH Returns Refunds API
  slug: open-rainforest-refunds-api
- collection_type: open
  name: Authentication ACH Returns Sessions API
  slug: open-rainforest-sessions-api
common:
- group: commercial
  href: https://artifacts.apis.io/rainforest/plans/rainforest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rainforest-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/rainforest/capabilities/rainforest-capability-edges.yml
  title: Rainforest Business Capability Map
  type: CapabilityMap
  url: capabilities/rainforest-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/rainforest/overview
- group: commercial
  href: https://artifacts.apis.io/rainforest/terms/rainforest-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rainforest-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/rainforest/deprecation/rainforest-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/rainforest-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/rainforest/compliance/rainforest-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rainforest-compliance.yml
- group: other
  href: https://artifacts.apis.io/rainforest/eligibility/rainforest-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rainforest-eligibility.yml
- group: company
  title: ''
  type: Website
  url: https://www.rainforestpay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.rainforestpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rainforestpay.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.rainforestpay.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.rainforestpay.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.rainforestpay.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rainforestpay
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rainforestpay.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.sandbox.rainforestpay.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rainforestpay.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rainforestpay.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rainforestpay.com/
- group: operate
  href: https://artifacts.apis.io/rainforest/changelog/rainforest-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rainforest-changelog.yml
- group: other
  title: ''
  type: Glossary
  url: https://www.rainforestpay.com/glossary
- group: auth
  href: https://artifacts.apis.io/rainforest/authentication/rainforest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rainforest-authentication.yml
- group: agent
  href: https://artifacts.apis.io/rainforest/agentic-access/rainforest-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rainforest-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rainforest/security/rainforest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainforest-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rainforest/security/rainforest-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rainforest-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rainforestpay.com/data-security-compliance
- group: design
  href: https://artifacts.apis.io/rainforest/conformance/rainforest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rainforest-conformance.yml
- group: build
  href: https://artifacts.apis.io/rainforest/packages/rainforest-packages.yml
  title: ''
  type: Packages
  url: packages/rainforest-packages.yml
- group: build
  href: https://artifacts.apis.io/rainforest/packages/rainforest-packages.yml
  title: ''
  type: SDKs
  url: packages/rainforest-packages.yml
- group: agent
  href: https://artifacts.apis.io/rainforest/mcp/rainforest-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rainforest-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rainforest/llms/rainforest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rainforest-llms.txt
- group: design
  href: https://artifacts.apis.io/rainforest/errors/rainforest-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rainforest-problem-types.yml
- group: build
  href: https://artifacts.apis.io/rainforest/errors/rainforest-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/rainforest-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/rainforest/lifecycle/rainforest-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rainforest-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.rainforestpay.com/docs/api-version-upgrades
- group: start
  href: https://artifacts.apis.io/rainforest/sandbox/rainforest-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rainforest-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rainforest/conventions/rainforest-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rainforest-conventions.yml
- group: design
  href: https://artifacts.apis.io/rainforest/conventions/rainforest-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rainforest-conventions.yml
- group: design
  href: https://artifacts.apis.io/rainforest/components/rainforest-components.yml
  title: ''
  type: Components
  url: components/rainforest-components.yml
- group: design
  href: https://artifacts.apis.io/rainforest/data-model/rainforest-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rainforest-data-model.yml
- group: design
  href: https://artifacts.apis.io/rainforest/asyncapi/rainforest-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rainforest-webhooks.yml
- group: other
  href: https://artifacts.apis.io/rainforest/overlays/rainforest-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rainforest-payments-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/rainforest/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rainforest/arazzo/rainforest-collect-payment.yml
  title: Collect a payment (payin)
  type: Arazzo
  url: arazzo/rainforest-collect-payment.yml
- group: design
  href: https://artifacts.apis.io/rainforest/arazzo/rainforest-onboard-merchant.yml
  title: Onboard a merchant
  type: Arazzo
  url: arazzo/rainforest-onboard-merchant.yml
created: '2026-07-17'
description: Rainforest is a payfac-as-a-service (payment-facilitator-as-a-service) provider that lets vertical SaaS platforms embed payments and monetize them as revenue. Platforms integrate via embeddable, PCI-scope-reducing Components (loaded from a JavaScript bundle and configured in Component Studio) or a direct server-to-server REST API, and Rainforest handles merchant onboarding (KYC/KYB), card and ACH processing, payouts/deposits, chargebacks, disputes, and PCI compliance. The API is organized into Authentication/API keys, Merchants and merchant applications, Payments (payins, payment methods, refunds, chargebacks, ACH returns, devices), Deposits, File Uploads, Forward Requests, and Health, versioned by date (current 2024-10-16) and secured with HTTP Bearer API keys plus short-lived Component session tokens. Rainforest is PCI DSS Level 1 certified and hosted on AWS. Backed by Accel, Matrix Partners, and Y Combinator.
finops:
- has_sources: true
  method: derived
  name: Rainforest Finops
  primary_unit: item
  service_category: ''
  slug: rainforest-finops
  template: false
image: https://cdn.prod.website-files.com/682cdc7097ff49cf0ef60212/6848e7d5a49cad06f0ce0ffa_favicon%202.png
layout: provider
modified: '2026-07-20'
name: Rainforest
nav: Providers
network: true
overview: 'Rainforest publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including ACH Returns API, API Keys API, Billing Profiles API, and 20 more. Tagged areas include Company, Payments, Embedded Payments, Payment Facilitator, and Payment Processing.


  The Rainforest catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rainforest''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 38 more developer resources.'
plans:
- name: Rainforest Plans Pricing
  plan_count: 14
  slug: rainforest-plans-pricing
- name: Rainforest Price Estimates
  plan_count: 0
  slug: rainforest-price-estimates
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Rainforest API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 13
  slug: rainforest-rules
score:
  band: strong
  composite: 63.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 19.5
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.28
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 64.5
    developer_ergonomics: 58.7
    discoverability: 78.6
    operational_transparency: 52.4
  previous_composite: 63.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 78.3
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rainforest/rainforest-2026-08-17T081441.png
security:
- kind: authentication
  name: Rainforest Authentication
  slug: rainforest-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rainforest Domain Security
  slug: rainforest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rainforest Trust Center
  slug: rainforest-trust-center
  summary_line: PCI DSS Level 1 Service Provider
skill_count: 4
skills:
- name: Collect a payment (payin) with Rainforest
  slug: rainforest-collect-payment
  url: https://artifacts.apis.io/rainforest/skills/rainforest-collect-payment.md
- name: Respond to a chargeback with Rainforest
  slug: rainforest-handle-chargeback
  url: https://artifacts.apis.io/rainforest/skills/rainforest-handle-chargeback.md
- name: Onboard a merchant with Rainforest
  slug: rainforest-onboard-merchant
  url: https://artifacts.apis.io/rainforest/skills/rainforest-onboard-merchant.md
- name: Void or refund a payin with Rainforest
  slug: rainforest-refund-payin
  url: https://artifacts.apis.io/rainforest/skills/rainforest-refund-payin.md
slug: rainforest
tags:
- Company
- Payments
- Embedded Payments
- Payment Facilitator
- Payment Processing
- Vertical SaaS
- Fintech
- ACH
website: https://www.rainforestpay.com/
---
