---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 1
  name: Shift4 Agentic Access
  operation_count: 72
  slug: shift4-agentic-access
  summary_line: 72 operations · 58 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The 3D Secure API from Shift4 — 2 operation(s) for 3d secure.
  name: Shift4 3D Secure API
  phrasing_intents:
  - id: 3dsecurestandalone
    intent: Run 3D Secure without authorizing
    question: How do I confirm a cardholder's identity with 3D Secure before settling?
  - id: 3dsecurecompletion
    intent: Send the 3D Secure fingerprint result
    question: How do I send the device fingerprint result from 3D Secure?
  phrasing_ops: 2
  slug: shift4-3d-secure-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The ACH API from Shift4 — 5 operation(s) for ach.
  name: Shift4 ACH API
  phrasing_intents:
  - id: achverify
    intent: Verify an ACH bank account
    question: How do I verify a bank account before sending an ACH sale?
  - id: achsale
    intent: Process an ACH sale
    question: How do I take an ACH payment for a cardholder's account?
  - id: achrefund
    intent: Refund an ACH payment
    question: How do I refund a cardholder's ACH payment?
  - id: achplaidlinktokencreate
    intent: Create a Plaid Link token for ACH
    question: How do I get a Plaid Link token to let a customer connect their bank account?
  - id: achplaidpublictokenexchange
    intent: Exchange a Plaid public token for ACH
    question: How do I turn a Plaid public token into an ACH bank account?
  phrasing_ops: 5
  slug: shift4-ach-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Batches API from Shift4 — 1 operation(s) for batches.
  name: Shift4 Batches API
  phrasing_intents:
  - id: batchessubmit
    intent: Close a batch
    question: How do I close a batch so it can be settled?
  phrasing_ops: 1
  slug: shift4-batches-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Cards API from Shift4 — 2 operation(s) for cards.
  name: Shift4 Cards API
  phrasing_intents:
  - id: cardsverify
    intent: Verify card details with the processor
    question: Can I check that a card is valid by going online to the processor?
  - id: cardsidentify
    intent: Identify a card's type
    question: How can I find out what type of card a customer is using?
  phrasing_ops: 2
  slug: shift4-cards-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Checkout Sessions API from Shift4 — 2 operation(s) for checkout sessions.
  name: Shift4 Checkout Sessions API
  phrasing_intents:
  - id: checkoutsessionslist
    intent: List checkout sessions
    question: Which payment link checkout sessions were created last week?
  - id: checkoutsessionsretrieve
    intent: Retrieve a checkout session
    question: What is the status of a specific checkout session?
  phrasing_ops: 2
  slug: shift4-checkout-sessions-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Credentials API from Shift4 — 1 operation(s) for credentials.
  name: Shift4 Credentials API
  phrasing_intents:
  - id: accesstokenexchange
    intent: Exchange a credential for an access token
    question: How do I get an access token from a client GUID and auth token?
  phrasing_ops: 1
  slug: shift4-credentials-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The DCC API from Shift4 — 1 operation(s) for dcc.
  name: Shift4 DCC API
  phrasing_intents:
  - id: dccratelookup
    intent: Look up a dynamic currency conversion rate
    question: What cross-currency conversion rate can I offer a cardholder during a sale?
  phrasing_ops: 1
  slug: shift4-dcc-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Devices API from Shift4 — 13 operation(s) for devices.
  name: Shift4 Devices API
  phrasing_intents:
  - id: devicessignatures
    intent: Prompt a customer to sign on the PIN pad
    question: How do I get a customer to sign for a payment on a UTG or Commerce Engine PIN pad?
  - id: devicespromptconfirmation
    intent: Prompt a customer to confirm a transaction
    question: Can I show a confirmation message on the PIN pad before a payment?
  - id: devicestermsandconditions
    intent: Show terms and conditions on a PIN pad
    question: Can I show terms and conditions on a PIN pad for the customer to accept or decline?
  - id: deviceslineitems
    intent: Display line items on the PIN pad
    question: Can I show the line items of a sale on the PIN pad?
  - id: devicesdeletelineitems
    intent: Clear line items from a PIN pad
    question: How do I remove the itemized line items from a UTG PIN pad?
  - id: devicesinfo
    intent: Get status of a PIN pad
    question: Is my PIN pad online and what encryption keys does it hold?
  - id: devicesinitializereaders
    intent: Initialize card readers before a sale
    question: How do I make the card reader ready before an authorization?
  - id: devicesreset
    intent: Reset a PIN pad to idle
    question: How do I cancel a pending PIN pad transaction and go back to idle?
  phrasing_ops: 14
  slug: shift4-devices-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Gift Cards API from Shift4 — 9 operation(s) for gift cards.
  name: Shift4 Gift Cards API
  phrasing_intents:
  - id: activate
    intent: Activate a gift card or load funds
    question: How do I activate a new gift card so customers can spend its balance?
  - id: allocate
    intent: Allocate a new gift card under a program
    question: How do I generate a new gift card under a specific program ID?
  - id: deactivate
    intent: Deactivate a gift card
    question: How do I stop a gift card from being used to process transactions?
  - id: cashout
    intent: Cash out a gift card balance (deprecated)
    question: Is there an older cashout endpoint that removes a gift card's balance so it can be returned as cash?
  - id: cashback
    intent: Cash back a gift card balance as cash
    question: How do I return a gift card's remaining balance to the customer as cash?
  - id: reactivate
    intent: Reactivate a deactivated gift card
    question: Can I turn a deactivated gift card back on?
  - id: reload
    intent: Add funds to an active gift card
    question: How do I load additional funds onto a gift card that is already active?
  - id: balance
    intent: Check a gift card's balance
    question: How much money is left on a gift card?
  phrasing_ops: 9
  slug: shift4-gift-cards-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Merchants API from Shift4 — 1 operation(s) for merchants.
  name: Shift4 Merchants API
  phrasing_intents:
  - id: merchantsmerchant
    intent: Get merchant information
    question: How do I look up the details of my merchant account?
  phrasing_ops: 1
  slug: shift4-merchants-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Mode API from Shift4 — 2 operation(s) for mode.
  name: Shift4 Mode API
  phrasing_intents:
  - id: modeoffline
    intent: Put the payment terminal into offline mode
    question: How do I put the terminal into offline mode so it can keep processing while the network is down?
  - id: modeonline
    intent: Bring the terminal back online
    question: How do I bring the terminal back online after a network outage?
  phrasing_ops: 2
  slug: shift4-mode-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The OCT API from Shift4 — 2 operation(s) for oct.
  name: Shift4 OCT API
  phrasing_intents:
  - id: octpayout
    intent: Process an OCT payout
    question: How do I send a payout from a merchant's bank account to a recipient's account?
  - id: octupdaterecipient
    intent: Change a recipient's email address
    question: How do I change the email address on an OCT recipient?
  phrasing_ops: 2
  slug: shift4-oct-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Payment Links API from Shift4 — 4 operation(s) for payment links.
  name: Shift4 Payment Links API
  phrasing_intents:
  - id: paymentslinkcreate
    intent: Create a payment link
    question: How do I send a customer a link to pay for a product?
  - id: paymentslinklist
    intent: List payment links
    question: Which payment links have I created?
  - id: paymentslinkretrieve
    intent: Retrieve a payment link
    question: What does a specific payment link contain?
  - id: paymentslinkupdate
    intent: Update a payment link
    question: How do I change the items on a payment link?
  phrasing_ops: 4
  slug: shift4-payment-links-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The QR Payments API from Shift4 — 4 operation(s) for qr payments.
  name: Shift4 QR Payments API
  phrasing_intents:
  - id: getqrcode
    intent: Get a QR code for a payment
    question: How do I generate a QR code for a customer to pay a specific amount?
  - id: getqrdetails
    intent: Get details of a payment QR code
    question: What are the details of a payment QR code I already generated?
  - id: getqrpaymentstatus
    intent: Check the status of a QR payment
    question: Has the customer paid the amount shown on my QR code?
  - id: cancelqrpayment
    intent: Cancel a QR code payment
    question: How do I stop a QR code from being paid?
  phrasing_ops: 4
  slug: shift4-qr-payments-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Reports API from Shift4 — 1 operation(s) for reports.
  name: Shift4 Reports API
  phrasing_intents:
  - id: reportsbatchtotals
    intent: Get daily batch totals
    question: How do I get the totals report for a business date?
  phrasing_ops: 1
  slug: shift4-reports-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Risk API from Shift4 — 1 operation(s) for risk.
  name: Shift4 Risk API
  phrasing_intents:
  - id: riskassess
    intent: Risk-assess a transaction before paying
    question: How do I check the risk level of a card transaction before charging it?
  phrasing_ops: 1
  slug: shift4-risk-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Rule API from Shift4 — 1 operation(s) for rule.
  name: Shift4 Rule API
  phrasing_intents:
  - id: ruleverify
    intent: Check surcharge eligibility
    question: Is a card eligible for a surcharge according to payment rules?
  phrasing_ops: 1
  slug: shift4-rule-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Tokens API from Shift4 — 5 operation(s) for tokens.
  name: Shift4 Tokens API
  phrasing_intents:
  - id: tokensadd
    intent: Add a card to the token vault
    question: How do I store a card in the Global Token Vault for future payments?
  - id: tokensduplicate
    intent: Duplicate a card token
    question: Can I generate a new token from an existing card token?
  - id: tokensdelete
    intent: Delete a card token from the vault
    question: Can I permanently remove a card token from the vault?
  - id: tokensuniversaltoken
    intent: Get the universal token for a card
    question: What universal token is already stored for a card?
  - id: tokens4words
    intent: Generate four words for a card
    question: Can I get a four-word reference for cardholder data?
  phrasing_ops: 5
  slug: shift4-tokens-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Transactions API from Shift4 — 8 operation(s) for transactions.
  name: Shift4 Transactions API
  phrasing_intents:
  - id: transactionsauthorization
    intent: Authorize a card payment before capturing
    question: How do I get processor approval for a card authorization on a specific invoice?
  - id: transactionscapture
    intent: Capture an existing authorization
    question: How do I close out an authorization so the funds move into the merchant's account?
  - id: transactionssale
    intent: Authorize and capture in one step
    question: Can I approve a card payment and capture the funds in a single request?
  - id: refund
    intent: Refund a transaction
    question: How do I refund a customer's card transaction?
  - id: getinvoice
    intent: Check a transaction's status
    question: Has a transaction been approved or declined?
  - id: void
    intent: Void a transaction
    question: How do I reverse a transaction before it settles?
  - id: manualauthorization
    intent: Authorize a card payment without processor approval
    question: How do I authorize a card payment when I don't have processor approval, like during an outage?
  - id: manualsale
    intent: Authorize and capture a sale without processor approval
    question: Can I authorize and capture a sale without processor approval?
  phrasing_ops: 9
  slug: shift4-transactions-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Updater API from Shift4 — 2 operation(s) for updater.
  name: Shift4 Updater API
  phrasing_intents:
  - id: updaterrequest
    intent: Request a card account update
    question: How do I push updated card account details for a list of tokens?
  - id: updaterstatus
    intent: Check an account update request
    question: Has my account update request finished processing?
  phrasing_ops: 2
  slug: shift4-updater-api
- baseURL: https://api.shift4api.net/api/rest/v1
  baseurl_source: declared
  description: The Pay Pal API from Shift4 — 3 operation(s) for pay pal.
  name: Shift4 Pay Pal API
  phrasing_intents:
  - id: paypalinitiate
    intent: Start a PayPal payment
    question: How do I start a PayPal transaction for a customer?
  - id: paypalsale
    intent: Authorize and capture a PayPal payment
    question: How do I capture a PayPal payment after it's authorized?
  - id: paypalrefund
    intent: Refund a settled PayPal transaction
    question: How do I refund a PayPal payment that already settled?
  phrasing_ops: 3
  slug: shift4-pay-pal-api
artifact_total: 32
asyncapis:
- description: ''
  name: Shift4 Webhooks
  slug: shift4-webhooks
collections:
- collection_type: open
  name: Shift4 Payment API
  slug: open-shift4-payment-api
common:
- group: other
  href: https://artifacts.apis.io/shift4/capabilities/shift4-capability-edges.yml
  title: Shift4 Business Capability Map
  type: CapabilityMap
  url: capabilities/shift4-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shift4/skills/shift4-authorize-and-capture.md
  title: ''
  type: AgentSkill
  url: skills/shift4-authorize-and-capture.md
- group: build
  title: ''
  type: SDKs
  url: https://docs.shift4.com/sdks/ios
- group: agent
  href: https://artifacts.apis.io/shift4/agentic-access/shift4-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shift4-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shift4/security/shift4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shift4-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shift4/authentication/shift4-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shift4-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.shift4.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.shift4.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shift4.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shift4.com/apis/payments-platform-rest/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shift4.com/guides/quickstart
- group: build
  title: ''
  type: PostmanCollection
  url: https://docs.shift4.com/tools/postman
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.shift4.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://docs.shift4.com/guides/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shift4.com
- group: build
  title: ''
  type: JavaScriptLibrary
  url: https://dev.shift4.com/docs/js/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shift4developer
- group: build
  href: https://artifacts.apis.io/shift4/packages/shift4-packages.yml
  title: ''
  type: Packages
  url: packages/shift4-packages.yml
- group: build
  href: https://artifacts.apis.io/shift4/packages/shift4-packages.yml
  title: ''
  type: SDKs
  url: packages/shift4-packages.yml
- group: agent
  href: https://artifacts.apis.io/shift4/well-known/shift4-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shift4-well-known.yml
- group: agent
  href: https://artifacts.apis.io/shift4/mcp/shift4-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shift4-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shift4/llms/shift4-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shift4-llms.txt
- group: other
  href: https://artifacts.apis.io/shift4/overlays/shift4-payment-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shift4-payment-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/shift4/conformance/shift4-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shift4-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.shift4.com/pdf/S4P-PCI-DSS-Roles-and-Responsibilities.pdf
- group: design
  href: https://artifacts.apis.io/shift4/errors/shift4-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/shift4-error-codes.yml
- group: build
  href: https://artifacts.apis.io/shift4/errors/shift4-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/shift4-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/shift4/lifecycle/shift4-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shift4-lifecycle.yml
- group: operate
  title: ''
  type: DeprecationPolicy
  url: https://docs.shift4.com/guides/deprecated/legacy-card-tokens
- group: start
  href: https://artifacts.apis.io/shift4/sandbox/shift4-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shift4-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shift4/conventions/shift4-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shift4-conventions.yml
- group: design
  href: https://artifacts.apis.io/shift4/conventions/shift4-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shift4-conventions.yml
- group: operate
  href: https://artifacts.apis.io/shift4/changelog/shift4-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shift4-changelog.yml
- group: design
  href: https://artifacts.apis.io/shift4/data-model/shift4-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shift4-data-model.yml
- group: design
  href: https://artifacts.apis.io/shift4/asyncapi/shift4-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shift4-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shift4/components/shift4-components.yml
  title: ''
  type: Components
  url: components/shift4-components.yml
- group: agent
  href: https://artifacts.apis.io/shift4/skills/_index.yml
  title: ''
  type: AgentSkills
  url: skills/_index.yml
created: '2026-07-24'
description: 'Shift4 (NYSE: FOUR) is a US-based integrated payments and commerce technology company headquartered in Center Valley, Pennsylvania, and a Fortune 1000 business serving restaurants, hospitality, retail, gaming, stadiums, e-commerce, and nonprofit verticals. It operates as an end-to-end acquirer-processor, owning the full stack from its own gateway and card acquiring through in-person SkyTab POS hardware, online checkout, and alternative payment methods, and has expanded internationally through acquisitions including Finaro (Credorax), Global Blue, and others. Its public developer surface is genuinely API-native: a Redocly-powered developer portal at docs.shift4.com publishes the Shift4 Payment API, a single downloadable OpenAPI 3.1 definition (v1.7.57, 70 paths) covering card transactions, tokenization, gift cards, devices/terminals, ACH, QR and PayPal alternative payments, 3D Secure, payment links, checkout sessions, OCT payouts, and reporting, authenticated with a header AccessToken
  (API key) plus HMAC-SHA256 request signing and backed by webhook event notifications, a sandbox, SDKs, and a published Postman collection.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: MCP server; 11 tools listed.
  name: Shift4 MCP Server
  slug: shift4-mcp-yml
modified: '2026-07-24'
name: Shift4
nav: Providers
network: true
overview: 'Shift4 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including 3D Secure API, ACH API, Batches API, and 18 more. Tagged areas include Payments, United States, Payment Processing, Payment Gateway, and Acquiring.


  The Shift4 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Shift4''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, support, sandbox, and 30 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Shift4 API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 8
  slug: shift4-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 19.5
      score: 25.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.36
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 3.2
    contract_governance: 31.8
    contract_quality: 62.5
    developer_ergonomics: 73.8
    discoverability: 71.7
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 48.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shift4/shift4-2026-08-17T081829.png
security:
- kind: authentication
  name: Shift4 Authentication
  slug: shift4-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Shift4 Domain Security
  slug: shift4-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Authorize and capture a card payment
  slug: shift4-authorize-and-capture
  url: https://artifacts.apis.io/shift4/skills/shift4-authorize-and-capture.md
- name: Create and reconcile a payment link
  slug: shift4-create-payment-link
  url: https://artifacts.apis.io/shift4/skills/shift4-create-payment-link.md
- name: Make a sale and refund it
  slug: shift4-sale-and-refund
  url: https://artifacts.apis.io/shift4/skills/shift4-sale-and-refund.md
- name: Tokenize a card for card-on-file
  slug: shift4-tokenize-card-on-file
  url: https://artifacts.apis.io/shift4/skills/shift4-tokenize-card-on-file.md
slug: shift4
tags:
- Payments
- United States
- Payment Processing
- Payment Gateway
- Acquiring
- Payment Terminals
- Tokenization
- ACH
- 3D Secure
- Gift Cards
- Payment Links
- Card Present
website: https://www.shift4.com
---
