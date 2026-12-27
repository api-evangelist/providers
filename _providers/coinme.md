---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Coinme Agentic Access
  operation_count: 39
  slug: coinme-agentic-access
  summary_line: 39 operations · 19 acting
api_count: 1
apis:
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The AuthLinkResult API from Coinme — 1 operation(s) for authlinkresult.
  name: Coinme AuthLinkResult API
  phrasing_intents:
  - id: instant-link-finish
    intent: Get the result of an Instant Link auth
    question: How do I get the result of an authentication I finished through an Instant Link?
  phrasing_ops: 1
  slug: coinme-authlinkresult-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Authorize API from Coinme — 1 operation(s) for authorize.
  name: Coinme Authorize API
  phrasing_intents:
  - id: initiate-authorize
    intent: Get an authorization token
    question: How do I get an auth token to call the Coinme CaaS API?
  phrasing_ops: 1
  slug: coinme-authorize-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Businessonboarding API from Coinme — 1 operation(s) for businessonboarding.
  name: Coinme Businessonboarding API
  phrasing_intents:
  - id: initiate-business-onboarding
    intent: Start onboarding a business account
    question: How do I create a business account for a partner client?
  phrasing_ops: 1
  slug: coinme-businessonboarding-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Cryptoassetbalance API from Coinme — 1 operation(s) for cryptoassetbalance.
  name: Coinme Cryptoassetbalance API
  phrasing_intents:
  - id: get-crypto-asset-balance
    intent: Get a customer's crypto balances and values
    question: How much of each crypto asset does a customer hold, valued in USD?
  phrasing_ops: 1
  slug: coinme-cryptoassetbalance-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The CryptoChains API from Coinme — 1 operation(s) for cryptochains.
  name: Coinme CryptoChains API
  phrasing_intents:
  - id: get-supported-crypto-chains
    intent: List supported crypto currencies and their chains
    question: Which cryptocurrencies and blockchain networks can I use through Coinme?
  phrasing_ops: 1
  slug: coinme-cryptochains-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Cryptoquote API from Coinme — 4 operation(s) for cryptoquote.
  name: Coinme Cryptoquote API
  phrasing_intents:
  - id: initiate-transactional-quote
    intent: Get a buy or sell quote with an expiry
    question: How much will I get for selling a set amount of crypto?
  - id: get-transactional-quote
    intent: Get a transactional quote by ID
    question: What are the details of a transactional quote I already requested?
  - id: initiate-informative-quote
    intent: Get an informative quote without an expiry
    question: Can I show a crypto price without starting a transaction?
  - id: initiate-sell-all-transaction
    intent: Sell all of a customer's crypto at once
    question: How do I sell everything a customer holds in a given crypto?
  phrasing_ops: 4
  slug: coinme-cryptoquote-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Customeronboarding API from Coinme — 1 operation(s) for customeronboarding.
  name: Coinme Customeronboarding API
  phrasing_intents:
  - id: customer-onboarding
    intent: Start KYC onboarding for a new customer
    question: How do I verify a new customer's identity and create their account?
  phrasing_ops: 1
  slug: coinme-customeronboarding-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Historiccryptodata API from Coinme — 1 operation(s) for historiccryptodata.
  name: Coinme Historiccryptodata API
  phrasing_intents:
  - id: get-historical-crypto-market-data
    intent: Get historical crypto prices
    question: Can I pull daily BTC prices in USD over the last year?
  phrasing_ops: 1
  slug: coinme-historiccryptodata-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Identity API from Coinme — 1 operation(s) for identity.
  name: Coinme Identity API
  phrasing_intents:
  - id: identity
    intent: Pre-fill a user's identity for KYC
    question: How do I pre-fill a customer's personal information for KYC with just their phone number and last four SSN digits?
  phrasing_ops: 1
  slug: coinme-identity-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Locationlicensing API from Coinme — 1 operation(s) for locationlicensing.
  name: Coinme Locationlicensing API
  phrasing_intents:
  - id: get-locations
    intent: List states where Coinme is licensed
    question: In which states is Coinme licensed to operate?
  phrasing_ops: 1
  slug: coinme-locationlicensing-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Locations API from Coinme — 1 operation(s) for locations.
  name: Coinme Locations API
  phrasing_intents:
  - id: get-cash-ramp-locations
    intent: Find nearby cash ramp locations
    question: Which Coinme cash ramp locations are closest to me?
  phrasing_ops: 1
  slug: coinme-locations-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The MobileAuthFinish API from Coinme — 1 operation(s) for mobileauthfinish.
  name: Coinme MobileAuthFinish API
  phrasing_intents:
  - id: mobile-auth-finish
    intent: Finish a mobile authentication session
    question: How do I complete a mobile auth session after the user finishes on their phone?
  phrasing_ops: 1
  slug: coinme-mobileauthfinish-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Order Template API from Coinme — 4 operation(s) for order template.
  name: Coinme Order Template API
  phrasing_intents:
  - id: generate-order-template
    intent: Create a buy order template
    question: How do I generate a barcode for a customer to buy crypto?
  - id: get-order-template
    intent: List a customer's order templates
    question: What order templates have I created for a customer?
  - id: get-order-templates-count
    intent: Count a customer's order templates
    question: How many order templates exist for a customer?
  - id: delete-order-template
    intent: Delete an order template
    question: Can I invalidate a customer's order template?
  phrasing_ops: 4
  slug: coinme-order-template-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Quote And Transaction API from Coinme — 1 operation(s) for quote and transaction.
  name: Coinme Quote And Transaction API
  phrasing_intents:
  - id: initiate-buy-or-sell-without-quote
    intent: Buy or sell crypto without a quote
    question: Can I start a buy or sell order without the user approving a quote first?
  phrasing_ops: 1
  slug: coinme-quote-and-transaction-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Send API from Coinme — 1 operation(s) for send.
  name: Coinme Send API
  phrasing_intents:
  - id: send
    intent: Send crypto to an external wallet
    question: How do I send Bitcoin from my account to an external wallet?
  phrasing_ops: 1
  slug: coinme-send-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The SendAuthSms API from Coinme — 1 operation(s) for sendauthsms.
  name: Coinme SendAuthSms API
  phrasing_intents:
  - id: initiate-instant-link
    intent: Send an Instant Link SMS
    question: How do I start the Instant Link flow for a user?
  phrasing_ops: 1
  slug: coinme-sendauthsms-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Services API from Coinme — 1 operation(s) for services.
  name: Coinme Services API
  phrasing_intents:
  - id: regenerate-order-template
    intent: Generate a new order template from an existing one
    question: Can I get a fresh order template with the same settings as an existing one?
  phrasing_ops: 1
  slug: coinme-services-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The SmsAuth API from Coinme — 1 operation(s) for smsauth.
  name: Coinme SmsAuth API
  phrasing_intents:
  - id: get-instant-link-by-id
    intent: Get an SMS authentication link
    question: How do I fetch an SMS auth link by its ID?
  phrasing_ops: 1
  slug: coinme-smsauth-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Submit Blockchain Id API from Coinme — 1 operation(s) for submit blockchain id.
  name: Coinme Submit Blockchain Id API
  phrasing_intents:
  - id: put_submit-blockchain-id
    intent: Submit a sell transaction's blockchain ID
    question: How do I tell Coinme the on-chain hash of a sell transaction?
  phrasing_ops: 1
  slug: coinme-submit-blockchain-id-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Transaction API from Coinme — 1 operation(s) for transaction.
  name: Coinme Transaction API
  phrasing_intents:
  - id: initiate-buy-sell-transaction
    intent: Buy or sell crypto with a quote
    question: How do I buy or sell crypto using a quote from Coinme?
  phrasing_ops: 1
  slug: coinme-transaction-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Transactionlimits API from Coinme — 1 operation(s) for transactionlimits.
  name: Coinme Transactionlimits API
  phrasing_intents:
  - id: get-transaction-limits
    intent: Get a customer's transaction limits
    question: How much can a customer buy or sell in a given fiat currency?
  phrasing_ops: 1
  slug: coinme-transactionlimits-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Transactions API from Coinme — 1 operation(s) for transactions.
  name: Coinme Transactions API
  phrasing_intents:
  - id: get-specific-transaction
    intent: Get a partner transaction
    question: How do I look up one transaction by its partner transaction ID?
  phrasing_ops: 1
  slug: coinme-transactions-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Verify API from Coinme — 1 operation(s) for verify.
  name: Coinme Verify API
  phrasing_intents:
  - id: verify
    intent: Verify a customer's identity
    question: How do I confirm a customer's SSN and phone number against their identity?
  phrasing_ops: 1
  slug: coinme-verify-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Wallets API from Coinme — 2 operation(s) for wallets.
  name: Coinme Wallets API
  phrasing_intents:
  - id: get_wallets
    intent: List a customer's wallets
    question: Which wallets does a customer have?
  - id: get_walletsestimateFee
    intent: Estimate a send fee
    question: How much will a send cost?
  phrasing_ops: 2
  slug: coinme-wallets-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Widget API from Coinme — 1 operation(s) for widget.
  name: Coinme Widget API
  phrasing_intents:
  - id: get_transactionhistory-1
    intent: List a customer's widget transactions
    question: What has a customer bought or sold through the partner widget?
  phrasing_ops: 1
  slug: coinme-widget-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Mobile Auth API from Coinme, for mobile auth.
  name: Coinme Mobile Auth API
  phrasing_intents:
  - id: mobile-auth
    intent: Start mobile authentication for partners
    question: How does a partner start the mobile authentication flow for a new user?
  phrasing_ops: 1
  slug: coinme-mobile-auth-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Payment Methods API from Coinme, for payment methods.
  name: Coinme Payment Methods API
  phrasing_intents:
  - id: add-new-payment-method
    intent: Add a card as a payment method
    question: How do I let a customer add a debit card?
  - id: get-all-payment-methods
    intent: List a customer's payment methods
    question: Which cards and bank accounts are linked to a customer?
  - id: get-payment-method
    intent: Get a payment method
    question: What are the details of one payment method?
  - id: delete-payment-method
    intent: Remove a payment method
    question: How do I remove a card from a customer?
  - id: get_paymentmethods-status
    intent: Check a customer's payment method limits
    question: Has a customer hit their card limit?
  phrasing_ops: 5
  slug: coinme-payment-methods-api
- baseURL: https://caas.coinme.com/services
  baseurl_source: declared
  description: The Transaction History API from Coinme, for transaction history.
  name: Coinme Transaction History API
  phrasing_intents:
  - id: get-transaction-history
    intent: Get a customer's transaction history
    question: What has a customer bought or sold over a time period?
  phrasing_ops: 1
  slug: coinme-transaction-history-api
arazzos:
- description: Authorize as a partner, KYC-onboard an end user, create an executable buy quote, and execute it against the quote. Operation ids are verified against openapi/coinme-caas-openapi.json.
  name: Coinme — onboard a customer and buy crypto
  slug: coinme-onboard-and-buy
artifact_total: 95
asyncapis:
- description: ''
  name: Coinme Webhooks
  slug: coinme-webhooks
collections:
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult API
  slug: postman-coinme-authlinkresult-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Authorize API
  slug: postman-coinme-authorize-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Businessonboarding API
  slug: postman-coinme-businessonboarding-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Cryptoassetbalance API
  slug: postman-coinme-cryptoassetbalance-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult CryptoChains API
  slug: postman-coinme-cryptochains-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Cryptoquote API
  slug: postman-coinme-cryptoquote-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Customeronboarding API
  slug: postman-coinme-customeronboarding-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Historiccryptodata API
  slug: postman-coinme-historiccryptodata-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Identity API
  slug: postman-coinme-identity-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Locationlicensing API
  slug: postman-coinme-locationlicensing-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Locations API
  slug: postman-coinme-locations-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult MobileAuth API
  slug: postman-coinme-mobileauth-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult MobileAuthFinish API
  slug: postman-coinme-mobileauthfinish-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Order Template API
  slug: postman-coinme-order-template-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Paymentmethods API
  slug: postman-coinme-paymentmethods-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Quote And Transaction API
  slug: postman-coinme-quote-and-transaction-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Send API
  slug: postman-coinme-send-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult SendAuthSms API
  slug: postman-coinme-sendauthsms-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Services API
  slug: postman-coinme-services-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult SmsAuth API
  slug: postman-coinme-smsauth-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Submit Blockchain Id API
  slug: postman-coinme-submit-blockchain-id-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Transaction API
  slug: postman-coinme-transaction-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Transactionhistory API
  slug: postman-coinme-transactionhistory-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Transactionlimits API
  slug: postman-coinme-transactionlimits-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Transactions API
  slug: postman-coinme-transactions-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Verify API
  slug: postman-coinme-verify-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Wallets API
  slug: postman-coinme-wallets-api
- collection_type: postman
  name: Coinme Crypto-as-a-Service AuthLinkResult Widget API
  slug: postman-coinme-widget-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult API
  slug: open-coinme-authlinkresult-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Authorize API
  slug: open-coinme-authorize-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Businessonboarding API
  slug: open-coinme-businessonboarding-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Cryptoassetbalance API
  slug: open-coinme-cryptoassetbalance-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult CryptoChains API
  slug: open-coinme-cryptochains-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Cryptoquote API
  slug: open-coinme-cryptoquote-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Customeronboarding API
  slug: open-coinme-customeronboarding-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Historiccryptodata API
  slug: open-coinme-historiccryptodata-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Identity API
  slug: open-coinme-identity-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Locationlicensing API
  slug: open-coinme-locationlicensing-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Locations API
  slug: open-coinme-locations-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult MobileAuth API
  slug: open-coinme-mobileauth-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult MobileAuthFinish API
  slug: open-coinme-mobileauthfinish-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Order Template API
  slug: open-coinme-order-template-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Paymentmethods API
  slug: open-coinme-paymentmethods-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Quote And Transaction API
  slug: open-coinme-quote-and-transaction-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Send API
  slug: open-coinme-send-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult SendAuthSms API
  slug: open-coinme-sendauthsms-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Services API
  slug: open-coinme-services-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult SmsAuth API
  slug: open-coinme-smsauth-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Submit Blockchain Id API
  slug: open-coinme-submit-blockchain-id-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Transaction API
  slug: open-coinme-transaction-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Transactionhistory API
  slug: open-coinme-transactionhistory-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Transactionlimits API
  slug: open-coinme-transactionlimits-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Transactions API
  slug: open-coinme-transactions-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Verify API
  slug: open-coinme-verify-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Wallets API
  slug: open-coinme-wallets-api
- collection_type: open
  name: Coinme Crypto-as-a-Service AuthLinkResult Widget API
  slug: open-coinme-widget-api
common:
- group: commercial
  href: https://artifacts.apis.io/coinme/plans/coinme-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinme-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coinme/rules/coinme-rules.yml
  title: ''
  type: Spectral
  url: rules/coinme-rules.yml
- group: design
  href: https://artifacts.apis.io/coinme/vocabulary/coinme-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinme-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/coinme/hosts/coinme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinme-hosts.yml
- group: build
  href: https://artifacts.apis.io/coinme/integrations/coinme-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coinme-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coinme/vendors/coinme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinme-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://coinme.com/news/
- group: other
  href: https://artifacts.apis.io/coinme/capabilities/coinme-capability-edges.yml
  title: Coinme Business Capability Map
  type: CapabilityMap
  url: capabilities/coinme-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://coinme.com/feed/
- group: other
  href: https://artifacts.apis.io/coinme/overlays/coinme-caas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinme-caas-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/coinme/overview
- group: company
  title: ''
  type: Website
  url: https://coinme.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coinme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinme.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coinme.com/reference/initiate-authorize
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coinme.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://coinme.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.coinme.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://help.coinme.com/en/articles/10707822-coinme-pricing-fees
- group: start
  title: ''
  type: SignUp
  url: https://account.coinme.com/login
- group: start
  title: ''
  type: Login
  url: https://auth.coinme.com/oauth/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.coinme.com/en/articles/9039676-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.coinme.com/en/articles/9039704-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinme.com/
- group: auth
  href: https://artifacts.apis.io/coinme/authentication/coinme-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinme-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coinme/scopes/coinme-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coinme-scopes.yml
- group: design
  href: https://artifacts.apis.io/coinme/conventions/coinme-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinme-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinme/errors/coinme-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinme-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coinme/lifecycle/coinme-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinme-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinme/asyncapi/coinme-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coinme-webhooks.yml
- group: build
  href: https://artifacts.apis.io/coinme/packages/coinme-packages.yml
  title: ''
  type: Packages
  url: packages/coinme-packages.yml
- group: build
  href: https://artifacts.apis.io/coinme/packages/coinme-packages.yml
  title: ''
  type: SDKs
  url: packages/coinme-packages.yml
- group: design
  href: https://artifacts.apis.io/coinme/components/coinme-components.yml
  title: ''
  type: Components
  url: components/coinme-components.yml
- group: design
  href: https://artifacts.apis.io/coinme/data-model/coinme-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinme-data-model.yml
- group: start
  href: https://artifacts.apis.io/coinme/sandbox/coinme-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coinme-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coinme/conformance/coinme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinme-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://help.coinme.com/en/articles/9039706-licensing
- group: agent
  href: https://artifacts.apis.io/coinme/well-known/coinme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinme-well-known.yml
- group: agent
  href: https://artifacts.apis.io/coinme/mcp/coinme-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coinme-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coinme/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/coinme/agentic-access/coinme-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinme-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coinme/security/coinme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinme-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coinme/llms/coinme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinme-llms.txt
- group: commercial
  href: https://artifacts.apis.io/coinme/terms/coinme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinme/privacy/coinme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coinme/eligibility/coinme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coinme/ai-preferences/coinme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coinme-ai-preferences.yml
created: '2026-07-17'
description: 'Coinme is a Seattle-based regulated cryptocurrency company that offers Crypto-as-a-Service (CaaS): modular API infrastructure that lets platforms embed crypto without building it from scratch. Its Crypto-as-a-Service API covers KYC/AML customer and business onboarding, executable and informational buy/sell quotes, buy/sell and sell-all transactions, custodial and external-wallet sends, crypto asset balances, cash on/off-ramp via barcode order templates at physical locations, transaction history and limits, supported chains, and location licensing. It ships an embeddable Widget, a PCI-scope-reducing Vault SDK for secure card capture, and a Risk Engine SDK for real-time fraud signals, plus HMAC-signed webhook notifications. Coinme is backed by Pantera Capital.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinme.png
layout: provider
modified: '2026-10-06'
name: Coinme
nav: Providers
network: true
overview: 'Coinme publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including AuthLinkResult API, Authorize API, Businessonboarding API, and 25 more. Tagged areas include Company, Cryptocurrency, Payments, Bitcoin, and Wallets.


  The Coinme catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coinme''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 40 more developer resources.'
plans:
- name: Coinme Plans Pricing
  plan_count: 4
  slug: coinme-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Coinme API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 6
  slug: coinme-rules
scopes:
- name: Coinme Scopes
  scope_count: 3
  slug: coinme-scopes
  summary_line: 3 scopes · authorization_code/refresh_token/client_credentials/device_code
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 19.5
      score: 39.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.52
  coverage:
    artifact_dirs: 46
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 75.5
    contract_governance: 35.6
    contract_quality: 60.0
    developer_ergonomics: 73.7
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 39.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/coinme/coinme-2026-07-25T210029.png
security:
- kind: authentication
  name: Coinme Authentication
  slug: coinme-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Coinme Domain Security
  slug: coinme-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: cash-on-ramp-with-a-barcode-order-template
  slug: coinme-cash-onramp
  url: https://artifacts.apis.io/coinme/skills/coinme-cash-onramp.md
- name: onboard-a-customer-and-buy-crypto
  slug: coinme-onboard-and-buy
  url: https://artifacts.apis.io/coinme/skills/coinme-onboard-and-buy.md
- name: sell-crypto-and-withdraw-to-an-external-wallet
  slug: coinme-sell-and-withdraw
  url: https://artifacts.apis.io/coinme/skills/coinme-sell-and-withdraw.md
slug: coinme
tags:
- Company
- Cryptocurrency
- Payments
- Bitcoin
- Wallets
- KYC
- Onboarding
- Fintech
- Crypto-as-a-Service
- On-Ramp
- Off-Ramp
website: https://coinme.com/
---
