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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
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
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 147
  human_in_the_loop: 1
  name: Gr4vy Agentic Access
  operation_count: 263
  slug: gr4vy-agentic-access
  summary_line: 263 operations · 147 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: 'Hosted, unauthenticated Model Context Protocol server over the Gr4vy documentation: search, read-only docs filesystem queries and a docs-feedback tool. It does not execute payment operations.'
  name: Gr4vy Docs MCP Server
  slug: gr4vy-docs-mcp
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage and create 3DS scenarios in sandbox.
  name: Gr4vy 3DS scenarios API
  phrasing_intents:
  - id: create_three_ds_scenario
    intent: Create a 3D Secure scenario
    question: How do I simulate a 3D Secure challenge for testing?
  - id: get_three_ds_scenario
    intent: List 3D Secure scenarios
    question: Which 3D Secure scenarios are set up for testing?
  - id: update_three_ds_scenario
    intent: Update a 3D Secure scenario
    question: Can I change the outcome of an existing 3DS scenario?
  - id: delete_three_ds_scenario
    intent: Delete a 3D Secure scenario
    question: How do I remove a 3D Secure test scenario?
  phrasing_ops: 4
  slug: gr4vy-3ds-scenarios-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: An Account Updater is a service provided by credit card issuers (such as banks and financial institutions) to merchants who accept recurring payments from customers. Its primary purpose is to help mer
  name: Gr4vy Account Updater API
  phrasing_intents:
  - id: new-account-updater-job
    intent: Start a card number update check
    question: How do I check which card numbers have changed for my stored cards?
  phrasing_ops: 1
  slug: gr4vy-account-updater-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Anti fraud service definitions describe the fields required for a anti fraud service to be configured.
  name: Gr4vy Anti Fraud Service Definitions API
  phrasing_intents:
  - id: get-anti-fraud-service-definition
    intent: Get an anti-fraud service definition
    question: What does a given anti-fraud service definition include?
  phrasing_ops: 1
  slug: gr4vy-anti-fraud-service-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, an anti-fraud service represents a configured anti-fraud service provider (`Sift`, `CyberSource`, etc). This third-party services will be used to screen transactions to determine the risk an
  name: Gr4vy Anti-Fraud Services API
  phrasing_intents:
  - id: new-anti-fraud-service
    intent: Add an anti-fraud service
    question: How do I connect an anti-fraud service to prevent chargebacks?
  - id: get-anti-fraud-service
    intent: Get an anti-fraud service
    question: What fields and settings does one of my fraud services use?
  - id: update-anti-fraud-service
    intent: Update an anti-fraud service
    question: How do I switch which fraud service is active?
  - id: delete-anti-fraud-service
    intent: Delete an anti-fraud service
    question: How do I remove an anti-fraud service and its credentials?
  phrasing_ops: 4
  slug: gr4vy-anti-fraud-services-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, an API key pair is used to sign and validate JSON Web Tokens (JWT). JWTs are used as a HTTP `bearer` token to authenticate to the API. For more information please visit our [in-depth authent
  name: Gr4vy API Key Pairs API
  phrasing_intents:
  - id: list-api-key-pairs
    intent: List active API key-pairs
    question: Which API key-pairs are currently active?
  - id: new-api-key-pair
    intent: Create an API key-pair
    question: How do I generate a new API key-pair?
  - id: update-api-key-pair
    intent: Rename an API key-pair
    question: Can I rename an existing API key-pair?
  - id: delete-api-key-pair
    intent: Delete an API key-pair
    question: How do I revoke an API key-pair?
  - id: get_api_key_pair
    intent: Get an API key pair
    question: Can I look up one API key pair by its ID?
  phrasing_ops: 5
  slug: gr4vy-api-key-pairs-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: API Logs provide an historic of 4XX and 5XX errors that happened in the API in the last 24 hours with a 250 result limit.
  name: Gr4vy API Logs API
  phrasing_intents:
  - id: list-api-logs
    intent: List API error logs
    question: Which requests to the Gr4vy API returned 4XX or 5XX errors?
  phrasing_ops: 1
  slug: gr4vy-api-logs-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Apple Pay payment processing certificates are used by Apple to encrypt Apple Pay tokens. You must register and upload an Apple Pay payment processing certificate if you wish to use Apple Pay with Gr4v
  name: Gr4vy Apple Pay Certificates API
  phrasing_intents:
  - id: list-apple-pay-certificates
    intent: List Apple Pay certificates
    question: Which Apple Pay certificates have I registered?
  - id: new-apple-pay-certificate
    intent: Start Apple Pay certificate registration
    question: How do I register a new Apple Pay certificate?
  - id: update-apple-pay-certificate
    intent: Upload an Apple Pay payment certificate
    question: How do I upload the payment processing certificate Apple sent me?
  - id: delete-apple-pay-certificate
    intent: Remove an Apple Pay certificate
    question: How do I delete an Apple Pay certificate?
  phrasing_ops: 4
  slug: gr4vy-apple-pay-certificates-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Audit Logs provide an historic record of changes made to your Gr4vy instance.
  name: Gr4vy Audit Logs API
  phrasing_intents:
  - id: list-audit-logs
    intent: List audit log entries
    question: Who changed what in my account and when?
  phrasing_ops: 1
  slug: gr4vy-audit-logs-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: 'In Gr4vy, a buyer represents your customer, the shopper who''s performing a checkout and making a purchase. A buyer can be used by you to: * Display a human readable name (`display_name`) for a buyer i'
  name: Gr4vy Buyers API
  phrasing_intents:
  - id: list-buyers
    intent: List buyers
    question: Which buyers have a given external identifier?
  - id: new-buyer
    intent: Create a buyer
    question: How do I create a buyer so I can store their payment methods?
  - id: get-buyer
    intent: Get a buyer
    question: What details are stored for one buyer?
  - id: update-buyer
    intent: Update a buyer's details
    question: Can I change a buyer's display name?
  - id: delete-buyer
    intent: Delete a buyer
    question: What happens to a buyer's stored payment methods when I delete the buyer?
  - id: list-buyer-shipping-details
    intent: List a buyer's shipping addresses
    question: Which shipping addresses are on file for a buyer?
  - id: new-buyer-shipping-detail
    intent: Add a shipping address to a buyer
    question: How do I add a shipping address to an existing buyer?
  - id: update-buyer-shipping-detail
    intent: Update a buyer's shipping address
    question: Can I edit an existing shipping address on a buyer?
  phrasing_ops: 11
  slug: gr4vy-buyers-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Query gift cards for buyers.
  name: Gr4vy Buyers - Gift cards API
  phrasing_intents:
  - id: delete_gift_card
    intent: Delete a gift card
    question: How do I remove a gift card from the system?
  - id: list_buyer_gift_cards
    intent: List a buyer's stored gift cards
    question: Which gift cards are stored for a buyer?
  phrasing_ops: 2
  slug: gr4vy-buyers-gift-cards-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Query payment methods for buyers.
  name: Gr4vy Buyers - Payment methods API
  phrasing_intents:
  - id: list_buyer_payment_methods
    intent: List a buyer's stored payment methods
    question: Which cards and wallets are saved to a buyer's account?
  phrasing_ops: 1
  slug: gr4vy-buyers-payment-methods-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage shipping details for buyers.
  name: Gr4vy Buyers - Shipping details API
  phrasing_intents:
  - id: add_buyer_shipping_details
    intent: Add a shipping address to a buyer
    question: How do I save a new shipping address for a customer?
  - id: list_buyer_shipping_details
    intent: List a buyer's shipping details
    question: Which shipping addresses are on file for a buyer?
  - id: get_buyer_shipping_details
    intent: Get one of a buyer's shipping details
    question: What address is stored for a specific shipping detail on a buyer?
  - id: update_buyer_shipping_details
    intent: Update a buyer's shipping details
    question: How do I change the phone number on a customer's saved shipping address?
  - id: delete_buyer_shipping_details
    intent: Delete a buyer's shipping details
    question: How do I remove a saved shipping address from a buyer?
  phrasing_ops: 5
  slug: gr4vy-buyers-shipping-details-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints to retrieve details of a card by utilising a BIN lookup table.
  name: Gr4vy Card Details API
  phrasing_intents:
  - id: get-card-details
    intent: Get card details for a BIN or stored card
    question: What card details can I show for a card's BIN?
  phrasing_ops: 1
  slug: gr4vy-card-details-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Card Scheme definitions provide display information to a card scheme.
  name: Gr4vy Card Scheme Definitions API
  phrasing_intents:
  - id: list-card-scheme-definitions
    intent: List card scheme definitions
    question: Which card schemes can I accept payments for?
  phrasing_ops: 1
  slug: gr4vy-card-scheme-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: A Checkout Session represents the session of a user as they progress through an online checkout.
  name: Gr4vy Checkout Sessions API
  phrasing_intents:
  - id: new-checkout-session
    intent: Create a checkout session
    question: How do I start a checkout session for a customer's cart?
  - id: get-checkout-session
    intent: Get a checkout session's details
    question: What are the details of a checkout session I already created?
  - id: delete-checkout-session
    intent: Delete a checkout session
    question: How do I delete a checkout session and its PCI data?
  - id: update-checkout-session
    intent: Update a checkout session's cart
    question: Can I change the cart items in a checkout session after it starts?
  - id: update-checkout-session-fields
    intent: Update fields on a checkout session
    question: Can I change the Secure Fields of an existing checkout session?
  - id: update_checkout_session
    intent: Update a checkout session's amount and currency
    question: Can I change the total amount or currency on an existing checkout session?
  - id: get_checkout_session
    intent: Get a checkout session's stored data
    question: What information is stored on a checkout session?
  - id: delete_checkout_session
    intent: Permanently delete a checkout session
    question: Can I permanently erase a checkout session along with its stored card data?
  phrasing_ops: 11
  slug: gr4vy-checkout-sessions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints to retrieve details of various connections such as payment services, digital wallets, and anti-fraud services.
  name: Gr4vy Connection Definitions API
  phrasing_intents:
  - id: list-connection-definitions
    intent: List connection definitions
    question: Which connection definitions are available to my app?
  phrasing_ops: 1
  slug: gr4vy-connection-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints to retrieve details of configured connections such as payment services, digital wallets, and anti-fraud services.
  name: Gr4vy Connections API
  phrasing_intents:
  - id: list-connections
    intent: List configured connections
    question: Which connections are configured in Gr4vy?
  phrasing_ops: 1
  slug: gr4vy-connections-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, a digital wallet represents a way for a buyer to pay using card details already stored on their device via a digital wallet service such as Apple Pay or Google Pay. The buyer will not have t
  name: Gr4vy Digital Wallets API
  phrasing_intents:
  - id: new-digital-wallet
    intent: Register a digital wallet provider
    question: How do I register Apple Pay or Google Pay with a merchant account?
  - id: list-digital-wallets
    intent: List registered digital wallets
    question: Which digital wallets are registered for my store?
  - id: get-digital-wallet
    intent: Get a registered digital wallet
    question: What domains and provider does a particular digital wallet use?
  - id: update-digital-wallet
    intent: Update a registered digital wallet
    question: Can I change the domains a registered digital wallet is allowed on?
  - id: delete-digital-wallet
    intent: De-register a digital wallet
    question: How do I de-register Apple Pay from a merchant account?
  - id: add-digital-wallet-domain-name
    intent: Add a domain to a digital wallet
    question: How do I let a digital wallet work on a new website domain?
  - id: delete-digital-wallet-domain-name
    intent: Remove a domain from a digital wallet
    question: How do I stop a digital wallet from working on a domain?
  - id: new-apple-pay-session
    intent: Start an Apple Pay session
    question: How do I start an Apple Pay session without the SDK?
  phrasing_ops: 10
  slug: gr4vy-digital-wallets-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Create sessions for digital wallets like Apple Pay and Google Pay.
  name: Gr4vy Digital wallets - Sessions API
  phrasing_intents:
  - id: create_google_pay_digital_wallet_session
    intent: Create a Google Pay session
    question: How do I start a Google Pay session for a checkout?
  - id: create_apple_pay_digital_wallet_session
    intent: Create an Apple Pay session
    question: How do I create an Apple Pay session from a validation URL?
  - id: create_paze_mobile_session
    intent: Create a Paze mobile checkout session
    question: How do I start a Paze mobile session for a shopper's phone?
  - id: create_paze_digital_wallet_session
    intent: Create a Paze web session
    question: How do I create a Paze session for a web checkout?
  - id: review_paze_mobile_session
    intent: Review a Paze mobile checkout session
    question: How do I get the selected card and shipping address from a Paze mobile session?
  - id: complete_paze_mobile_session
    intent: Complete a Paze mobile checkout session
    question: How do I settle a Paze mobile session with the secure payload?
  - id: create_click_to_pay_digital_wallet_session
    intent: Create a Click to Pay session
    question: How do I create a Click to Pay session for a checkout session?
  phrasing_ops: 7
  slug: gr4vy-digital-wallets-sessions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage digital wallets like Apple Pay and Google Pay.
  name: Gr4vy Digital wallets - Setup API
  phrasing_intents:
  - id: configure_digital_wallet
    intent: Register a digital wallet
    question: How do I register Apple Pay or Google Pay for my store?
  - id: list_digital_wallets
    intent: List configured digital wallets
    question: Which digital wallets like Apple Pay or Google Pay are configured for my store?
  - id: get_digital_wallet
    intent: Get a digital wallet's details
    question: What are the details of one digital wallet?
  - id: delete_digital_wallet
    intent: Delete a digital wallet
    question: How do I remove a digital wallet I no longer accept?
  - id: update_digital_wallet
    intent: Update a digital wallet
    question: Can I change the domains or display name on an existing digital wallet?
  - id: register_digital_wallet_domain
    intent: Add a domain to a digital wallet
    question: How do I add a domain to an Apple Pay digital wallet?
  - id: unregister_digital_wallet_domain
    intent: Remove a domain from a digital wallet
    question: How do I remove a domain from an Apple Pay digital wallet?
  phrasing_ops: 7
  slug: gr4vy-digital-wallets-setup-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, a rule can be created that triggers actions anywhere in the payment flow.
  name: Gr4vy Flow API
  phrasing_intents:
  - id: list-flow-rules
    intent: List the rules of a flow
    question: Which rules apply to a particular checkout flow?
  - id: new-flow-rule
    intent: Add a rule to a flow action
    question: How do I add a new rule to a checkout action?
  - id: get-flow-rule
    intent: Get a flow rule
    question: What conditions and outcome does a specific flow rule have?
  - id: update-flow-rule
    intent: Update a flow rule
    question: How do I change the outcome of an existing flow rule?
  - id: delete-flow-rule
    intent: Delete a flow rule
    question: How do I remove a rule from a flow?
  - id: list-flow-outcomes
    intent: List outcomes for a flow action
    question: What outcomes can a checkout action return?
  phrasing_ops: 6
  slug: gr4vy-flow-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Gift card service definitions describe the fields required for a gift card service to be configured.
  name: Gr4vy Gift Card Service Definitions API
  phrasing_intents:
  - id: get-gift-card-service-definition
    intent: Get a gift card service definition
    question: What does a gift card service definition contain?
  phrasing_ops: 1
  slug: gr4vy-gift-card-service-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, a gift card service represents a configured provider for processing gift cards.
  name: Gr4vy Gift Card Services API
  phrasing_intents:
  - id: new-gift-card-service
    intent: Create a gift card service
    question: How do I add a new gift card service with its own fields?
  - id: get-gift-card-service
    intent: Get a gift card service
    question: What fields does a gift card service require?
  - id: update-gift-card-service
    intent: Update a gift card service
    question: Can I deactivate a gift card service?
  - id: delete-gift-card-service
    intent: Delete a gift card service
    question: How do I remove a gift card service?
  - id: verify-gift-card-service
    intent: Verify gift card service credentials
    question: Can I test a gift card service's credentials before using it?
  phrasing_ops: 5
  slug: gr4vy-gift-card-services-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, a gift card represents a stored value card that can be used to pay for a transaction.
  name: Gr4vy Gift Cards API
  phrasing_intents:
  - id: list-buyer-gift-cards
    intent: List a buyer's stored gift cards
    question: Which gift cards does a particular buyer have stored?
  - id: list-gift-cards
    intent: List all stored gift cards
    question: What gift cards have been stored across the whole account?
  - id: store-gift-card
    intent: Vault a gift card
    question: How do I vault a gift card so it can be charged later?
  - id: get-gift-card
    intent: Get a stored gift card
    question: What are the details of a stored gift card?
  - id: delete-gift-card
    intent: Remove a stored gift card
    question: How do I remove a gift card from a buyer's vault?
  - id: check-gift-card-balances
    intent: Check balances of gift cards
    question: How do I check the balances of several gift cards at once?
  - id: activate_gift_card
    intent: Activate a physical gift card
    question: How do I activate a physical gift card through the gift card service?
  - id: issue_gift_card
    intent: Issue a virtual gift card
    question: How do I issue a new virtual gift card?
  phrasing_ops: 8
  slug: gr4vy-gift-cards-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints to retrieve the data used for the Health Dashboard.
  name: Gr4vy Health Dashboard API
  phrasing_intents:
  - id: get-health-dashboard-connections
    intent: List payment service connections
    question: Which payment services are connected to my account?
  - id: get-health-dashboard-connections-volume
    intent: List payment service volumes
    question: How much volume has each payment service processed?
  - id: get-health-dashboard-status
    intent: Get the health dashboard summary
    question: Is my account healthy right now?
  - id: get-health-dashboard-total
    intent: Get the health dashboard line chart
    question: What does the health dashboard line chart show?
  - id: get-health-dashboard-total-volume
    intent: Get total transaction volume over time
    question: How much total payment volume have I processed over a given period?
  phrasing_ops: 5
  slug: gr4vy-health-dashboard-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Retrieve Insights data.
  name: Gr4vy Insights API
  phrasing_intents:
  - id: get_metrics_explorer_module
    intent: Get a module's data for a metric
    question: How do I get the data for one module of a metric?
  - id: get_metrics_explorer_totals
    intent: Get totals for a metric
    question: How do I get the totals line chart and summary for a metric?
  phrasing_ops: 2
  slug: gr4vy-insights-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage presets for Insights.
  name: Gr4vy Insights - Presets API
  phrasing_intents:
  - id: list_metrics_explorer_presets
    intent: List saved Metrics Explorer presets
    question: What saved presets are available for a Metrics Explorer source?
  - id: create_metrics_explorer_preset
    intent: Save a new Metrics Explorer preset
    question: How do I save a custom filter as a preset in Metrics Explorer?
  - id: update_metrics_explorer_preset
    intent: Rename a Metrics Explorer preset
    question: Can I rename an existing Metrics Explorer preset?
  - id: delete_metrics_explorer_preset
    intent: Delete a Metrics Explorer preset
    question: How do I delete a saved Metrics Explorer preset?
  phrasing_ops: 4
  slug: gr4vy-insights-presets-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage 3DS profiles for merchant accounts.
  name: Gr4vy Merchant accounts - 3DS configuration API
  phrasing_intents:
  - id: create_three_ds_configuration
    intent: Create a 3D Secure configuration for a merchant
    question: How do I set up 3D Secure for a card scheme on my merchant account?
  - id: list_three_ds_configurations
    intent: List 3D Secure configurations for a merchant
    question: Which 3D Secure configurations are set up for my merchant account?
  - id: edit_three_ds_configuration
    intent: Edit a 3D Secure configuration for a merchant
    question: Can I change the merchant name on an existing 3DS configuration?
  - id: delete_three_ds_configuration
    intent: Delete a 3D Secure configuration for a merchant
    question: How do I remove a 3D Secure configuration from my merchant account?
  phrasing_ops: 4
  slug: gr4vy-merchant-accounts-3ds-configuration-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, a merchant account represents an individual merchant in an instance. Each instance has one or more merchant accounts, and each merchant account has its own connections, Flow rules, transacti
  name: Gr4vy Merchant Accounts API
  phrasing_intents:
  - id: list-merchant-accounts
    intent: List merchant accounts
    question: Which merchant accounts exist in my instance?
  - id: new-merchant-account
    intent: Create a merchant account
    question: How do I create a new merchant account?
  - id: get-merchant-account
    intent: Get a merchant account
    question: What are the details of a particular merchant account?
  - id: update-merchant-account
    intent: Update a merchant account
    question: How do I change the webhook URL on an existing merchant account?
  - id: delete-merchant-accuont
    intent: Delete a merchant account
    question: How do I delete a merchant account?
  phrasing_ops: 5
  slug: gr4vy-merchant-accounts-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints to retrieve the data used for the Metrics Explorer.
  name: Gr4vy Metrics Explorer API
  phrasing_intents:
  - id: get-metrics-explorer-module
    intent: Get one Metrics Explorer module
    question: How do I see the data for a single module in Metrics Explorer?
  - id: get-metrics-explorer-totals
    intent: Get Metrics Explorer totals
    question: How do I get the summary totals for a Metrics Explorer metric?
  phrasing_ops: 2
  slug: gr4vy-metrics-explorer-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage monitoring and alerting.
  name: Gr4vy Monitoring API
  phrasing_intents:
  - id: create_monitoring_metric
    intent: Create a monitoring metric
    question: How do I create a new monitoring metric with an alerting policy?
  - id: list_monitoring_metrics
    intent: List monitoring metrics
    question: Which monitoring metrics have been created for my account?
  - id: update_monitoring_metric
    intent: Update a monitoring metric
    question: How do I change the alerting policy on an existing metric?
  - id: get_monitoring_metric
    intent: Get a monitoring metric
    question: What alerting and incident policies does a metric have?
  - id: delete_monitoring_metric
    intent: Delete a monitoring metric
    question: How do I delete a monitoring metric?
  - id: list_monitoring_metric_incidents
    intent: List incidents for a metric
    question: Which incidents have been raised for a particular metric?
  - id: list_monitoring_incidents
    intent: List all monitoring incidents
    question: What monitoring incidents have been raised across all metrics?
  - id: get_monitoring_incident
    intent: Get a monitoring incident
    question: What happened in a specific monitoring incident?
  phrasing_ops: 9
  slug: gr4vy-monitoring-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, payment links allow a merchant to generate a link, send it to a customer via email, SMS, etc, and then have the customer pay without the need for the merchant hosting their own checkout.
  name: Gr4vy Payment Links API
  phrasing_intents:
  - id: list-payment-links
    intent: List payment links
    question: Which payment links have I created?
  - id: new-payment-link
    intent: Create a payment link
    question: How do I send a customer a link to pay a specific amount?
  - id: get-payment-link
    intent: Get a payment link
    question: What is the status of a payment link I created?
  - id: expire-payment-link
    intent: Expire a payment link
    question: How do I close a payment link so no one can pay it?
  phrasing_ops: 4
  slug: gr4vy-payment-links-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Payment Method definitions provide display information to a payment method.
  name: Gr4vy Payment Method Definitions API
  phrasing_intents:
  - id: list-payment-method-definitions
    intent: List payment method definitions
    question: Which payment methods can I accept?
  phrasing_ops: 1
  slug: gr4vy-payment-method-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: 'In Gr4vy, a payment method represents a way in which a payment can be processed, for example a card, a PayPal account, or a bank account. The payment method API can be used to: * List all the availabl'
  name: Gr4vy Payment Methods API
  phrasing_intents:
  - id: list-buyer-payment-methods
    intent: List a buyer's stored payment methods
    question: Which saved cards does a particular buyer have on file?
  - id: list-payment-methods
    intent: List all stored payment methods
    question: What payment methods are stored across all buyers?
  - id: new-payment-method
    intent: Store a vaulted card
    question: How do I store a card for future payments?
  - id: get-payment-method
    intent: Get a stored payment method
    question: What details are stored for a saved payment method?
  - id: delete-payment-method
    intent: Remove a stored payment method
    question: How do I delete a saved card?
  - id: update_payment_method
    intent: Update a stored payment method
    question: Can I change the expiry date on a saved card?
  phrasing_ops: 6
  slug: gr4vy-payment-methods-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage payment method definitions.
  name: Gr4vy Payment methods - Definitions API
  phrasing_intents:
  - id: list_payment_method_definitions
    intent: List payment method definitions
    question: Which payment methods can I accept?
  phrasing_ops: 1
  slug: gr4vy-payment-methods-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage network tokens for stored payment methods.
  name: Gr4vy Payment methods - Network tokens API
  phrasing_intents:
  - id: list_payment_method_network_tokens
    intent: List network tokens on a payment method
    question: Which network tokens are stored on a card on file?
  - id: create_payment_method_network_token
    intent: Provision a network token for a card
    question: How do I tokenize a card so I can charge it later?
  - id: create_payment_method_network_token_cryptogram
    intent: Provision a cryptogram for a network token
    question: How do I generate a cryptogram for a tokenized card?
  - id: suspend_payment_method_network_token
    intent: Suspend a network token
    question: How do I temporarily disable a tokenized card?
  - id: resume_payment_method_network_token
    intent: Resume a suspended network token
    question: How do I reactivate a suspended tokenized card?
  - id: delete_payment_method_network_token
    intent: Delete a network token
    question: How do I remove a network token from a payment method?
  phrasing_ops: 6
  slug: gr4vy-payment-methods-network-tokens-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage payment service tokens for stored payment methods.
  name: Gr4vy Payment methods - Payment service tokens API
  phrasing_intents:
  - id: list_payment_method_payment_service_tokens
    intent: List a payment method's gateway tokens
    question: Which payment service tokens are stored for a saved card?
  - id: create_payment_method_payment_service_token
    intent: Save a gateway token for a payment method
    question: How do I store a card token so I can charge it later?
  - id: delete_payment_method_payment_service_token
    intent: Delete a payment method's gateway token
    question: Can I remove a stored card token?
  phrasing_ops: 3
  slug: gr4vy-payment-methods-payment-service-tokens-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: 'In Gr4vy, a payment option represents a list of methods (card, PayPal, etc) that are available for a given locale. The payment options API can be used to: * Determine what types of payments can be pro'
  name: Gr4vy Payment Options API
  phrasing_intents:
  - id: list-payment-options
    intent: List payment options for an amount and country
    question: Which payment methods are available for a given amount and country?
  - id: post-list-payment-options
    intent: List payment options with cart items
    question: Can I list payment options when I have a cart of items?
  phrasing_ops: 2
  slug: gr4vy-payment-options-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Payment service definitions describe the fields required for a payment service to be configured.
  name: Gr4vy Payment Service Definitions API
  phrasing_intents:
  - id: list-payment-service-definitions
    intent: List payment service definitions
    question: Which payment services can I accept payments through?
  - id: get-payment-service-definition
    intent: Get a payment service definition
    question: What does a specific payment service definition contain?
  - id: create-payment-service-definition-session
    intent: Create a session for a payment service
    question: How do I start a payment session with a specific payment service?
  phrasing_ops: 3
  slug: gr4vy-payment-service-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: 'In Gr4vy, a payment service represents a configured payment provider (Stripe, PayPal, Adyen, etc) for a specific payment type (card, bitcoin, etc) The payment services API can be used to: * Provide Gr'
  name: Gr4vy Payment Services API
  phrasing_intents:
  - id: list-payment-services
    intent: List configured payment services
    question: Which payment services are configured and active?
  - id: new-payment-service
    intent: Add a payment service
    question: How do I add a new Stripe card payment service?
  - id: get-payment-service
    intent: Get a payment service
    question: What fields and countries does a payment service accept?
  - id: update-payment-service
    intent: Update a payment service
    question: Can I deactivate a payment service?
  - id: delete-payment-service
    intent: Delete a payment service
    question: How do I delete an active payment service?
  - id: create-payment-service-session
    intent: Create a session with a payment service
    question: How do I start a payment session with a payment service?
  - id: verify-payment-service
    intent: Verify payment service credentials
    question: How do I check my payment service credentials work before adding the service?
  phrasing_ops: 7
  slug: gr4vy-payment-services-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Payouts allow a merchant to send money from one of their own accounts to a third party.
  name: Gr4vy Payouts API
  phrasing_intents:
  - id: list-payouts
    intent: List payouts
    question: Which payouts have been processed for my account?
  - id: new-payout
    intent: Payout funds to a buyer
    question: How do I send funds out to a buyer?
  - id: get-single-payout
    intent: Get a payout
    question: What status is a particular payout in?
  phrasing_ops: 3
  slug: gr4vy-payouts-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage transaction refunds.
  name: Gr4vy Refunds API
  phrasing_intents:
  - id: list_transaction_refunds
    intent: List refunds on a transaction
    question: Which refunds have been issued against a particular transaction?
  - id: create_transaction_refund
    intent: Refund part of a transaction
    question: How do I refund only part of a charge?
  - id: get_transaction_refund
    intent: Get a refund on a transaction
    question: What is the status of a refund I issued on a transaction?
  - id: get_refund
    intent: Get a refund by refund ID
    question: Can I look up a refund by its refund ID?
  - id: create_full_transaction_refund
    intent: Refund all instruments on a transaction
    question: How do I refund every instrument on a charge in one request?
  phrasing_ops: 5
  slug: gr4vy-refunds-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, a report represents the configuration details to extract or dump a set of data into a downloadable CSV file. The data extracted by a report is configured via the reports API where you can sp
  name: Gr4vy Reports API
  phrasing_intents:
  - id: list-all-report-executions
    intent: List all report executions
    question: Which report executions have been run across all my reports?
  - id: get-report-execution
    intent: Get a report execution
    question: What are the details of one report execution?
  - id: new-report
    intent: Create a report
    question: How do I create a new report?
  - id: list-reports
    intent: List reports
    question: What reports have I set up?
  - id: get-report
    intent: Get a report
    question: How do I look up one report by ID?
  - id: update-report
    intent: Update a report's schedule
    question: How do I turn on or off the schedule on an existing report?
  - id: list-report-executions
    intent: List a report's executions
    question: When has a scheduled report run?
  - id: generate-download-url
    intent: Get a download link for a report run
    question: How do I download the results of a report execution?
  phrasing_ops: 8
  slug: gr4vy-reports-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage executions of reports.
  name: Gr4vy Reports - Executions API
  phrasing_intents:
  - id: list_report_executions
    intent: List a report's executions
    question: What executions have been run for a scheduled report?
  - id: create_report_execution_url
    intent: Get a download link for a report execution
    question: How do I download a report that was already generated?
  - id: list_all_report_executions
    intent: List all executed reports
    question: Which reports have been generated across all my reports?
  - id: get_report_execution
    intent: Get a generated report
    question: How do I fetch the results of a report execution?
  phrasing_ops: 4
  slug: gr4vy-reports-executions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, users can be granted access to specific types of resources and permissions to perform certain actions by being assigned one or more roles.
  name: Gr4vy Roles API
  phrasing_intents:
  - id: list-roles
    intent: List roles
    question: What roles are available to assign?
  - id: list-role-assignments
    intent: List role assignments
    question: Who has which roles assigned?
  - id: new-role-assignment
    intent: Assign a role to an assignee
    question: How do I give a user a role?
  - id: delete-role-assignment
    intent: Revoke a role assignment
    question: How do I take a role away from someone?
  phrasing_ops: 4
  slug: gr4vy-roles-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: The sessions APIs are used to facilitate user authentication for the Gr4vy dashboard.
  name: Gr4vy Sessions API
  phrasing_intents:
  - id: login
    intent: Log a user in with credentials
    question: How do I authenticate a user and get an access token?
  - id: refresh-session
    intent: Re-authenticate a user with a refresh token
    question: How do I keep a user logged in after their access token expires?
  - id: logout
    intent: End a user's session
    question: How do I log a user out and invalidate their access token?
  phrasing_ops: 3
  slug: gr4vy-sessions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints related to the Gr4vy tokenization service.
  name: Gr4vy Tokens API
  phrasing_intents:
  - id: get-payment-service-tokens
    intent: List payment service tokens for a payment method
    question: Which payment service tokens are stored for a card?
  - id: provision-payment-service-token
    intent: Tokenize a stored card against a payment service
    question: How do I tokenize a saved card so I can charge it later?
  - id: delete-payment-service-token
    intent: Delete a payment service token
    question: Can I remove a payment service token from a stored card?
  - id: approve-payment-service-token-get
    intent: Approve a payment service token (GET)
    question: Can I approve a payment service token with a GET request?
  - id: approve-payment-service-token-post
    intent: Approve a payment service token (POST)
    question: Is there a POST way to approve a payment service token?
  - id: get-network-tokens
    intent: List network tokens for a payment method
    question: Which network tokens are stored for a card?
  - id: provision-network-token
    intent: Provision a network token for a stored card
    question: How do I provision a network token for a saved card?
  - id: delete-network-token
    intent: Delete a card network token
    question: Can I remove a card network token from a tokenised card?
  phrasing_ops: 11
  slug: gr4vy-tokens-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Read Flow actions triggered for a transaction.
  name: Gr4vy Transactions - Actions API
  phrasing_intents:
  - id: list_transaction_actions
    intent: List Flow rule actions on a transaction
    question: Which Flow rule actions were triggered on a transaction?
  phrasing_ops: 1
  slug: gr4vy-transactions-actions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: 'In Gr4vy, a transaction represents a payment in any state, either before it is authorized, once it is captured, or after it has been refunded. The transactions API can be used to: - Authorize, capture'
  name: Gr4vy Transactions API
  phrasing_intents:
  - id: list-transactions
    intent: List transactions
    question: Which transactions have been captured?
  - id: new-transaction
    intent: Authorize a payment
    question: How do I take a card payment through Gr4vy?
  - id: get-transaction
    intent: Get a transaction
    question: What is the status of a transaction?
  - id: update_transaction
    intent: Manually update a transaction
    question: Can I change a transaction's status manually?
  - id: get-transaction-actions
    intent: List actions for a transaction
    question: What actions can I take on a transaction?
  - id: capture-transaction
    intent: Capture an authorized transaction
    question: How do I capture an authorization?
  - id: get-transaction-events
    intent: List events for a transaction
    question: What happened to a transaction over time?
  - id: list-transaction-refunds
    intent: List refunds on a transaction
    question: Which refunds have been issued against a transaction?
  phrasing_ops: 19
  slug: gr4vy-transactions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Read transaction capture data.
  name: Gr4vy Transactions - Captures API
  phrasing_intents:
  - id: list_transaction_captures
    intent: List captures made on a transaction
    question: Which captures have been taken from a transaction?
  - id: get_transaction_capture
    intent: Get one capture on a transaction
    question: How do I look up a single capture on a transaction?
  phrasing_ops: 2
  slug: gr4vy-transactions-captures-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Read transaction chargeback reversal data.
  name: Gr4vy Transactions - Chargeback reversals API
  phrasing_intents:
  - id: list_transaction_chargeback_reversals
    intent: List reversals of chargebacks on a transaction
    question: Has a chargeback on a transaction been reversed?
  phrasing_ops: 1
  slug: gr4vy-transactions-chargeback-reversals-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Read transaction chargeback data.
  name: Gr4vy Transactions - Chargebacks API
  phrasing_intents:
  - id: list_transaction_chargebacks
    intent: List chargebacks on a transaction
    question: What chargebacks have been filed against a transaction?
  phrasing_ops: 1
  slug: gr4vy-transactions-chargebacks-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Read transaction refund settlement data.
  name: Gr4vy Transactions - Refund settlements API
  phrasing_intents:
  - id: get_transaction_refund_settlement
    intent: Get one refund settlement on a transaction
    question: How do I see the details of a single refund settlement on a transaction?
  - id: list_transaction_refund_settlements
    intent: List refund settlements on a transaction
    question: Which refund settlements have been made on a transaction?
  phrasing_ops: 2
  slug: gr4vy-transactions-refund-settlements-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Manage transaction session data.
  name: Gr4vy Transactions - Sessions API
  phrasing_intents:
  - id: update_session
    intent: Get or update a transaction's session
    question: How do I fetch the session data for a transaction?
  phrasing_ops: 1
  slug: gr4vy-transactions-sessions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Read transaction settlement data.
  name: Gr4vy Transactions - Settlements API
  phrasing_intents:
  - id: get_transaction_settlement
    intent: Get one settlement on a transaction
    question: Which settlement was a specific transaction paid out in?
  - id: list_transaction_settlements
    intent: List settlements on a transaction
    question: What settlements has a transaction been paid out in?
  phrasing_ops: 2
  slug: gr4vy-transactions-settlements-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: In Gr4vy, a user represents an employee of the merchant with access to the dashboard.
  name: Gr4vy Users API
  phrasing_intents:
  - id: get-current-user
    intent: Get my own user profile
    question: What name and email is my user account set to?
  - id: update-current-user
    intent: Update my own user profile
    question: How do I change the name shown for my own user account?
  - id: get-user
    intent: Get another user's profile
    question: What roles and merchant accounts does a particular user have?
  - id: update-user
    intent: Update another user's profile
    question: How do I change the name of a user in the admin panel?
  - id: delete-user
    intent: Delete a user
    question: What happens to a user's sessions when I delete them?
  - id: list-users
    intent: List users
    question: Which users have a given role?
  - id: new-user
    intent: Create a user
    question: How do I add a new user to the admin panel?
  - id: set-password
    intent: Set a user's password
    question: How do I set a password so a user can log in to the dashboard?
  phrasing_ops: 9
  slug: gr4vy-users-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Vault Forwarding is a way to perform requests where, provided a template, Gr4vy will evaluate it to inject PCI data and forward it to third party services that have been vetted to receive such data.
  name: Gr4vy Vault Forward API
  phrasing_intents:
  - id: make-vault-forward
    intent: Forward card data to a PCI endpoint
    question: How do I send a card number to my own PCI endpoint through Vault Forward?
  phrasing_ops: 1
  slug: gr4vy-vault-forward-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: A Vault Forward Configuration represents a third party service that is currently enabled to send requests containing PCI data.
  name: Gr4vy Vault Forward Configurations API
  phrasing_intents:
  - id: list-vault-forward-config
    intent: List Vault Forward endpoints
    question: Which Vault Forward endpoints can I send card data to?
  - id: new-vault-forward-config
    intent: Enable a Vault Forward endpoint
    question: How do I start forwarding card data to a new Vault Forward endpoint?
  - id: get-vault-forward-config
    intent: Get a Vault Forward endpoint
    question: What are the settings of one Vault Forward configuration?
  - id: delete-vault-forward-config
    intent: Remove a Vault Forward endpoint
    question: How do I stop forwarding data to a Vault Forward endpoint?
  - id: list-vault-forward-config-authentication
    intent: List authentication methods for a Vault Forward endpoint
    question: Which authentication methods are configured on a Vault Forward endpoint?
  - id: add-vault-forward-config-authentication
    intent: Add an authentication method to a Vault Forward endpoint
    question: How do I add a new authentication method to a Vault Forward endpoint?
  - id: get-vault-forward-config-authentication
    intent: Get a Vault Forward authentication method
    question: What fields are set on a particular Vault Forward auth method?
  - id: update-vault-forward-config-authentication
    intent: Update a Vault Forward authentication method
    question: Can I change the fields on an existing Vault Forward auth method?
  phrasing_ops: 9
  slug: gr4vy-vault-forward-configurations-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Vault Forward definitions describe a third party service that has been vetted to receive requests containing PCI data.
  name: Gr4vy Vault Forward Definitions API
  phrasing_intents:
  - id: list-vault-forward-definitions
    intent: List PCI data forward definitions
    question: Which endpoints can I forward card data to for PCI compliance?
  phrasing_ops: 1
  slug: gr4vy-vault-forward-definitions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints related to the management of subscriptions for endpoints to receive webhooks.
  name: Gr4vy Webhook subscriptions API
  phrasing_intents:
  - id: list-webhook-subscriptions
    intent: List webhook subscriptions
    question: Which endpoints am I currently receiving webhooks at?
  - id: new-webhook-subscription
    intent: Subscribe an endpoint to webhooks
    question: How do I start receiving webhooks at my own endpoint?
  - id: get-webhook-subscription
    intent: Get a webhook subscription
    question: What URL and authentication does a specific webhook subscription use?
  - id: update-webhook-subscription
    intent: Update a webhook subscription
    question: How do I change the URL of an existing webhook subscription?
  - id: delete-webhook-subscription
    intent: Delete a webhook subscription
    question: How do I stop webhooks being sent to an endpoint?
  - id: rotate-webhook-subscription-secret
    intent: Rotate a webhook subscription's signing secret
    question: How do I rotate the signing secret on a webhook subscription?
  - id: update_webhook_subscription
    intent: Update a webhook subscription (legacy)
    question: Can I change an existing webhook subscription's URL or authentication?
  - id: delete_webhook_subscription
    intent: Delete a webhook subscription (legacy)
    question: Can I permanently remove a webhook subscription with the older endpoint?
  phrasing_ops: 10
  slug: gr4vy-webhook-subscriptions-api
- baseURL: https://api.{id}.gr4vy.app
  baseurl_source: declared
  description: Endpoints related to webhooks to integrate Gr4vy with payment services webhooks functionality.
  name: Gr4vy Webhooks API
  phrasing_intents:
  - id: inbound-webhook-deprecated
    intent: Receive webhook data from a payment service (deprecated)
    question: How do I connect a payment service to my account with the older inbound webhook?
  - id: inbound-webhook
    intent: Receive webhook data from a payment service
    question: How do I receive webhook data from a payment service?
  - id: inbound-webhooks
    intent: Receive webhook data from an external service
    question: How do I receive webhook data from an external service?
  phrasing_ops: 3
  slug: gr4vy-webhooks-api
artifact_total: 77
asyncapis:
- description: ''
  name: Gr4Vy Webhooks
  slug: gr4vy-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://gr4vy.com/feed/
- group: other
  href: https://artifacts.apis.io/gr4vy/capabilities/gr4vy-capability-edges.yml
  title: Gr4vy Business Capability Map
  type: CapabilityMap
  url: capabilities/gr4vy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gr4vy/agentic-access/gr4vy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gr4vy-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/gr4vy/llms/gr4vy-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gr4vy-website-llms.txt
- group: other
  href: https://artifacts.apis.io/gr4vy/overlays/gr4vy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gr4vy-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/gr4vy/security/gr4vy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gr4vy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gr4vy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.gr4vy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gr4vy.com/guides/get-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gr4vy.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gr4vy.com/guides/get-started
- group: auth
  href: https://artifacts.apis.io/gr4vy/authentication/gr4vy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gr4vy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gr4vy/scopes/gr4vy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gr4vy-scopes.yml
- group: build
  href: https://artifacts.apis.io/gr4vy/packages/gr4vy-packages.yml
  title: ''
  type: Packages
  url: packages/gr4vy-packages.yml
- group: build
  href: https://artifacts.apis.io/gr4vy/packages/gr4vy-packages.yml
  title: ''
  type: SDKs
  url: packages/gr4vy-packages.yml
- group: build
  href: https://artifacts.apis.io/gr4vy/cli/gr4vy-cli.yml
  title: ''
  type: CLI
  url: cli/gr4vy-cli.yml
- group: design
  href: https://artifacts.apis.io/gr4vy/components/gr4vy-components.yml
  title: ''
  type: Components
  url: components/gr4vy-components.yml
- group: agent
  href: https://artifacts.apis.io/gr4vy/well-known/gr4vy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gr4vy-well-known.yml
- group: other
  href: https://artifacts.apis.io/gr4vy/a2a/gr4vy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gr4vy-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gr4vy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/gr4vy/llms/gr4vy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gr4vy-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.gr4vy.com/llms.txt
- group: design
  href: https://artifacts.apis.io/gr4vy/conformance/gr4vy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gr4vy-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://gr4vy.com/regulation-and-compliance/
- group: design
  href: https://artifacts.apis.io/gr4vy/lifecycle/gr4vy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gr4vy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/gr4vy/lifecycle/gr4vy-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gr4vy-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gr4vy.com/
- group: operate
  href: https://artifacts.apis.io/gr4vy/changelog/gr4vy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gr4vy-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gr4vy.com/updates
- group: commercial
  href: https://artifacts.apis.io/gr4vy/plans/gr4vy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gr4vy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gr4vy/rate-limits/gr4vy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gr4vy-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://gr4vy.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://gr4vy.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gr4vy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gr4vy.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gr4vy.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gr4vy
- group: commercial
  href: https://artifacts.apis.io/gr4vy/terms/gr4vy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gr4vy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gr4vy/privacy/gr4vy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gr4vy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gr4vy/compliance/gr4vy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gr4vy-compliance.yml
- group: other
  href: https://artifacts.apis.io/gr4vy/eligibility/gr4vy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gr4vy-eligibility.yml
created: '2026-09-20'
description: Gr4vy is a cloud-native payment orchestration platform delivered as dedicated, per-merchant infrastructure. A single REST API and a PCI DSS Level 1 vault connect merchants and platforms to hundreds of payment services, payment methods, anti-fraud providers, digital wallets and gift-card services, with no-code Flow routing rules, network tokens, 3-D Secure, payouts, payment links, reporting and webhooks. Gr4vy publishes an OpenAPI 3.1 contract, Speakeasy-generated server SDKs in six languages, mobile and web checkout components (Embed, Secure Fields), a native CLI, a Postman collection, a docs MCP server, an A2A agent card and an Agent Skill.
finops:
- has_sources: true
  method: derived
  name: Gr4vy Finops
  primary_unit: ''
  service_category: ''
  slug: gr4vy-finops
  template: true
image: https://avatars.githubusercontent.com/u/17150969
layout: provider
mcp_servers:
- description: Gr4vy serves a hosted, unauthenticated documentation MCP server (Mintlify-hosted) on its docs host. It exposes search and read-only filesystem retrieval over the published docs plus a feedback tool; i
  name: Gr4vy
  slug: gr4vy
modified: '2026-10-06'
name: Gr4vy
nav: Providers
network: true
overview: 'Gr4vy publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including 3DS scenarios API, Account Updater API, Anti Fraud Service Definitions API, and 59 more. Tagged areas include Payments, Payment Orchestration, Fintech, Checkout, and Tokenization.


  The Gr4vy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Gr4vy''s developer surface includes documentation, API reference, getting-started guide, authentication, CLI, changelog, engineering blog, and 34 more developer resources.'
plans:
- name: Gr4vy Plans Pricing
  plan_count: 0
  slug: gr4vy-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Gr4vy Rate Limits
  slug: gr4vy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Gr4vy API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 13
  slug: gr4vy-rules
scopes:
- name: Gr4vy Scopes
  scope_count: 86
  slug: gr4vy-scopes
  summary_line: 86 scopes · password
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.78
      facet: regulatory
      mean: 19.5
      score: 44.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.94
  coverage:
    artifact_dirs: 44
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 66.3
    developer_ergonomics: 90.7
    discoverability: 80.0
    operational_transparency: 66.7
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 63.9
      derived: 0
      marker_coverage: 60.7
      total: 61
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 44.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gr4vy/gr4vy-2026-10-11T105003.png
security:
- kind: authentication
  name: Gr4vy Authentication
  slug: gr4vy-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Gr4vy Domain Security
  slug: gr4vy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: gr4vy
  slug: gr4vy-gr4vy
  url: https://artifacts.apis.io/gr4vy/skills/gr4vy-gr4vy.md
- name: gr4vy-reverse-a-payment
  slug: gr4vy-reverse-a-payment
  url: https://artifacts.apis.io/gr4vy/skills/gr4vy-reverse-a-payment.md
- name: gr4vy-subscribe-to-webhooks
  slug: gr4vy-subscribe-to-webhooks
  url: https://artifacts.apis.io/gr4vy/skills/gr4vy-subscribe-to-webhooks.md
- name: gr4vy-take-a-payment
  slug: gr4vy-take-a-payment
  url: https://artifacts.apis.io/gr4vy/skills/gr4vy-take-a-payment.md
- name: gr4vy-vault-a-buyer-payment-method
  slug: gr4vy-vault-a-buyer-payment-method
  url: https://artifacts.apis.io/gr4vy/skills/gr4vy-vault-a-buyer-payment-method.md
slug: gr4vy
tags:
- Payments
- Payment Orchestration
- Fintech
- Checkout
- Tokenization
- Vault
- Fraud Prevention
- 3D Secure
- Webhook
- Commerce
- A2A
website: https://gr4vy.com/
---
