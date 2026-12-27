---
access_model:
  confidence: medium
  label: Paid · Partner onboarding (sandbox available)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - authentication
  - documentation
  trial: true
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Tyro Payments Agentic Access
  operation_count: 57
  slug: tyro-agentic-access
  summary_line: 57 operations · 25 acting
api_count: 14
apis:
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Bookings API from Tyro Payments — 2 operation(s) for bookings.
  name: Tyro Payments Bookings API
  phrasing_intents:
  - id: create-booking-request
    intent: Create a booking
    question: How do I create a booking in the POS from my app?
  - id: get-booking
    intent: Get a booking
    question: What are the details of a booking I created?
  - id: patch-booking
    intent: Update a booking
    question: Can I change the number of guests on an existing booking?
  phrasing_ops: 3
  slug: tyro-bookings-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Connections API from Tyro Payments — 1 operation(s) for connections.
  name: Tyro Payments Connections API
  phrasing_intents:
  - id: create-embedded-payments-connection
    intent: Connect to an Embedded Payments reader
    question: How do I connect my app to an Embedded Payments reader?
  phrasing_ops: 1
  slug: tyro-connections-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Loyalty API from Tyro Payments — 1 operation(s) for loyalty.
  name: Tyro Payments Loyalty API
  phrasing_intents:
  - id: get-loyalty-activity-by-id
    intent: Get a loyalty activity
    question: Can I look up one loyalty activity by its ID?
  phrasing_ops: 1
  slug: tyro-loyalty-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Member API from Tyro Payments — 1 operation(s) for member.
  name: Tyro Payments Member API
  phrasing_intents:
  - id: get-payment-by-id
    intent: Register a member for loyalty
    question: How do I register a member so I get loyalty notifications for their payments?
  - id: deregister-member
    intent: Deregister a member from loyalty
    question: How do I stop receiving loyalty notifications for a member?
  phrasing_ops: 2
  slug: tyro-member-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Menus API from Tyro Payments — 2 operation(s) for menus.
  name: Tyro Payments Menus API
  phrasing_intents:
  - id: request-latest-menu
    intent: Start generating the latest menu
    question: How do I kick off the latest menu generation for a location?
  - id: fetch-latest-menu
    intent: Fetch the latest published menu
    question: How do I download the latest published menu for a location?
  phrasing_ops: 2
  slug: tyro-menus-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Onboarding API from Tyro Payments — 1 operation(s) for onboarding.
  name: Tyro Payments Onboarding API
  phrasing_intents:
  - id: get-merchant-onboarding-request-by-reference
    intent: Review a merchant's loyalty onboarding request
    question: What business and location details are on a merchant's loyalty onboarding request?
  - id: submit-merchant-onboarding-decision
    intent: Approve or reject a merchant's loyalty onboarding request
    question: How does a loyalty partner accept a merchant's loyalty onboarding request?
  phrasing_ops: 2
  slug: tyro-onboarding-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Orders API from Tyro Payments — 2 operation(s) for orders.
  name: Tyro Payments Orders API
  phrasing_intents:
  - id: create-order
    intent: Create a food order for a POS
    question: How do I send an order from my app to a restaurant's POS?
  - id: get-order
    intent: Get an order's details
    question: What is the status of a specific order?
  - id: update-order
    intent: Update an order's status
    question: How do I mark an order as fulfilled?
  phrasing_ops: 3
  slug: tyro-orders-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Pay Methods API from Tyro Payments — 2 operation(s) for pay methods.
  name: Tyro Payments Pay Methods API
  phrasing_intents:
  - id: list-pay-methods
    intent: List a customer's pay methods
    question: Which pay methods are saved for a customer?
  - id: get-pay-method
    intent: Retrieve a pay method
    question: How do I look up one saved pay method?
  - id: delete-pay-method
    intent: Remove a saved pay method
    question: How do I remove a card from a customer's account?
  phrasing_ops: 3
  slug: tyro-pay-methods-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Pay Refunds API from Tyro Payments — 2 operation(s) for pay refunds.
  name: Tyro Payments Pay Refunds API
  phrasing_intents:
  - id: create-refund-request
    intent: Refund a Pay Request
    question: How do I refund a Pay Request?
  - id: list-all-refunds
    intent: List refund requests
    question: Which refund requests have been made on my Pay Requests?
  - id: get-refund-request
    intent: Get a refund request
    question: What is the status of a refund request?
  phrasing_ops: 3
  slug: tyro-pay-refunds-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Payments API from Tyro Payments — 1 operation(s) for payments.
  name: Tyro Payments API
  phrasing_intents:
  - id: create-test-payment
    intent: Create a test payment for integration testing
    question: How do I create a fake payment to test my integration?
  phrasing_ops: 1
  slug: tyro-payments-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Readers API from Tyro Payments — 2 operation(s) for readers.
  name: Tyro Payments Readers API
  phrasing_intents:
  - id: list-reader
    intent: List Tap-to-Pay readers
    question: Which Tap-to-Pay readers does my merchant have?
  - id: create-reader
    intent: Register a Tap-to-Pay reader
    question: How do I register a new Tap-to-Pay reader?
  - id: get-reader
    intent: Get a Tap-to-Pay reader
    question: What are the details of one Tap-to-Pay reader?
  phrasing_ops: 3
  slug: tyro-readers-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Referrals API from Tyro Payments — 2 operation(s) for referrals.
  name: Tyro Payments Referrals API
  phrasing_intents:
  - id: create-referral-request
    intent: Create a referral
    question: How do I create a referral for a new lead?
  - id: get-referral
    intent: Get a referral
    question: What are the details of a referral I created?
  phrasing_ops: 2
  slug: tyro-referrals-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Refunds API from Tyro Payments — 1 operation(s) for refunds.
  name: Tyro Payments Refunds API
  phrasing_intents:
  - id: search-and-refund
    intent: Refund a transaction
    question: How do I refund a customer's payment without their card?
  phrasing_ops: 1
  slug: tyro-refunds-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Registered Card API from Tyro Payments — 1 operation(s) for registered card.
  name: Tyro Payments Registered Card API
  phrasing_intents:
  - id: get-loyalty-card-by-id
    intent: Get a registered loyalty card
    question: How do I look up a member's registered card?
  - id: deregister-member-card
    intent: Remove a registered loyalty card
    question: How do I remove a member's registered card?
  phrasing_ops: 2
  slug: tyro-registered-card-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Reporting API from Tyro Payments — 2 operation(s) for reporting.
  name: Tyro Payments Reporting API
  phrasing_intents:
  - id: get-reporting-settlements
    intent: Get a merchant's settlements for a date
    question: How do I pull the BECs-cleared settlements for one merchant on a specific day?
  - id: get-reporting-transactions
    intent: Get a merchant's transactions for a terminal day
    question: What card transactions did a merchant take on a terminal business day?
  phrasing_ops: 2
  slug: tyro-reporting-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Sales API from Tyro Payments — 2 operation(s) for sales.
  name: Tyro Payments Sales API
  phrasing_intents:
  - id: list-sales-1.1
    intent: List a location's sales
    question: How do I see all the sales at one of my locations?
  - id: get-sale-1.1
    intent: Get a sale's details
    question: How do I look up one sale by its ID?
  - id: update-sale-1.1
    intent: Update a sale
    question: How do I change the status of a sale?
  phrasing_ops: 3
  slug: tyro-sales-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Tables API from Tyro Payments — 2 operation(s) for tables.
  name: Tyro Payments Tables API
  phrasing_intents:
  - id: create-table-request
    intent: Create a table
    question: How do I add a new table to a location?
  - id: list-tables
    intent: List tables at a location
    question: Which tables are set up at a venue location?
  - id: get-table
    intent: Get a table's details
    question: What are the details of a specific table?
  - id: patch-table
    intent: Update a table
    question: Can I move an existing table to a different section?
  - id: delete-table
    intent: Delete a table
    question: Can I delete a table that still has open sales?
  phrasing_ops: 5
  slug: tyro-tables-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Transactions API from Tyro Payments — 2 operation(s) for transactions.
  name: Tyro Payments Transactions API
  phrasing_intents:
  - id: get-embedded-payments-transaction
    intent: Get an embedded payments transaction
    question: Can I fetch a single embedded payments transaction by id?
  - id: list-embedded-payments-transactions
    intent: List Tap to Pay transactions
    question: Which Tap to Pay transactions have been processed at a location?
  phrasing_ops: 2
  slug: tyro-transactions-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Locations API from Tyro Payments, for locations.
  name: Tyro Payments Locations API
  phrasing_intents:
  - id: list-embedded-payments-locations
    intent: List Tap to Pay locations for a merchant
    question: Which Tap to Pay locations are attached to my merchant?
  - id: get-online-status
    intent: Check a POS's online or offline status
    question: Is my point-of-sale terminal online right now?
  phrasing_ops: 2
  slug: tyro-locations-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Merchants API from Tyro Payments, for merchants.
  name: Tyro Payments Merchants API
  phrasing_intents:
  - id: authorise-embedded-payments-mid-test
    intent: Authorise a merchant for Tap-to-Pay testing
    question: How do I authorise a merchant for Tap-to-Pay sandbox testing?
  - id: list-embedded-payments-merchants
    intent: List merchants with Tap-to-Pay access
    question: Which merchants can my Tap-to-Pay device connect to?
  - id: fetch-embedded-payments-merchant
    intent: Get a Tap-to-Pay merchant
    question: What details are stored for a Tap-to-Pay merchant?
  - id: list-pay-terminal-merchants
    intent: List merchants with pay terminals
    question: Which merchants have pay terminals I can use?
  - id: fetch-pay-terminal-merchant
    intent: Get a pay terminal merchant
    question: What are the details of a pay terminal merchant?
  - id: authorise-pay-terminal-mid-test
    intent: Authorise a merchant for pay terminal testing
    question: How do I authorise a merchant for pay terminal sandbox testing?
  - id: list-pay-terminal-merchants-terminals
    intent: List terminals for a merchant
    question: Which pay terminals does a merchant have?
  phrasing_ops: 7
  slug: tyro-merchants-api
- baseURL: https://api.tyro.com/connect
  baseurl_source: declared
  description: The Pay Requests API from Tyro Payments, for pay requests.
  name: Tyro Payments Pay Requests API
  phrasing_intents:
  - id: create-pay-request
    intent: Create a pay request from my server
    question: How do I create a pay request on my server once I know the total?
  - id: get-pay-request
    intent: Retrieve a pay request
    question: How do I fetch a pay request by its ID?
  - id: patch-pay-request
    intent: Update or execute a pay request
    question: How do I change the amount of a pay request?
  - id: create-pay-terminal-request
    intent: Create a pay request on a terminal
    question: How do I create a pay request that starts on a terminal?
  - id: get-pay-terminal-request
    intent: Retrieve a terminal pay request
    question: How do I fetch a pay request that was created on a terminal?
  - id: answer-pay-terminal-prompt
    intent: Answer a prompt on a terminal
    question: How do I answer a decision prompt that a terminal is waiting on?
  - id: cancel-pay-terminal-request
    intent: Cancel a terminal pay request
    question: How do I cancel a pay request that's still pending on a terminal?
  phrasing_ops: 7
  slug: tyro-pay-requests-api
artifact_total: 88
asyncapis:
- description: ''
  name: Tyro Webhooks
  slug: tyro-webhooks
collections:
- collection_type: open
  name: Booking API
  slug: open-tyro-connect-booking
- collection_type: open
  name: Location API
  slug: open-tyro-connect-locations
- collection_type: open
  name: Loyalty Data API
  slug: open-tyro-connect-loyalty
- collection_type: open
  name: Menu API
  slug: open-tyro-connect-menu
- collection_type: open
  name: Ordering API for App Partners
  slug: open-tyro-connect-ordering
- collection_type: open
  name: Pay API
  slug: open-tyro-connect-pay
- collection_type: open
  name: Referrals API
  slug: open-tyro-connect-referrals
- collection_type: open
  name: Refunds API
  slug: open-tyro-connect-refunds
- collection_type: open
  name: Reporting API
  slug: open-tyro-connect-reporting
- collection_type: open
  name: Sales Data API
  slug: open-tyro-connect-sales
- collection_type: open
  name: Table API
  slug: open-tyro-connect-tables
- collection_type: open
  name: Embedded Payments API
  slug: open-tyro-pos-embedded-payments
- collection_type: open
  name: Pay Terminal API
  slug: open-tyro-pos-pay-terminal
common:
- group: commercial
  href: https://artifacts.apis.io/tyro/finops/tyro-finops.yml
  title: ''
  type: FinOps
  url: finops/tyro-finops.yml
- group: design
  href: https://artifacts.apis.io/tyro/rules/tyro-rules.yml
  title: ''
  type: Spectral
  url: rules/tyro-rules.yml
- group: design
  href: https://artifacts.apis.io/tyro/json-ld/tyro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tyro-context.jsonld
- group: design
  href: https://artifacts.apis.io/tyro/vocabulary/tyro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tyro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tyro/errors/tyro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tyro-problem-types.yml
- group: other
  href: https://artifacts.apis.io/tyro/hosts/tyro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tyro-hosts.yml
- group: build
  href: https://artifacts.apis.io/tyro/integrations/tyro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tyro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tyro/vendors/tyro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tyro-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/tyro/plans/tyro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tyro-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tyro/capabilities/tyro-capability-edges.yml
  title: Tyro Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/tyro-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-pay-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-pay-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-pos-pay-terminal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-pos-pay-terminal-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-pos-embedded-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-pos-embedded-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-booking-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-booking-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-ordering-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-ordering-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-menu-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-menu-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-tables-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-tables-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-sales-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-sales-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-reporting-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-loyalty-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-loyalty-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-refunds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-refunds-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-locations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-locations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tyro/overlays/tyro-connect-referrals-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tyro-connect-referrals-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tyro/agentic-access/tyro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tyro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tyro/security/tyro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tyro/authentication/tyro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tyro-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tyro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tyro.com/resources/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.connect.tyro.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connect.tyro.com/app/authentication
- group: auth
  title: ''
  type: Authentication
  url: https://docs.connect.tyro.com/app/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://docs.connect.tyro.com/app/webhooks
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tyro
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tyro.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tyro.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.tyro.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.tyro.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tyro.com/legal/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tyro.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.tyro.com/security/
- group: other
  href: https://artifacts.apis.io/tyro/well-known/tyro-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/tyro-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/tyro/well-known/tyro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tyro-well-known.yml
- group: design
  href: https://artifacts.apis.io/tyro/conventions/tyro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tyro-conventions.yml
- group: design
  href: https://artifacts.apis.io/tyro/errors/tyro-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tyro-error-codes.yml
- group: build
  href: https://artifacts.apis.io/tyro/errors/tyro-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/tyro-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/tyro/sandbox/tyro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tyro-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tyro/lifecycle/tyro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tyro-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tyro/changelog/tyro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tyro-changelog.yml
- group: design
  href: https://artifacts.apis.io/tyro/components/tyro-components.yml
  title: ''
  type: Components
  url: components/tyro-components.yml
- group: design
  href: https://artifacts.apis.io/tyro/data-model/tyro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tyro-data-model.yml
- group: design
  href: https://artifacts.apis.io/tyro/conformance/tyro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tyro-conformance.yml
- group: design
  href: https://artifacts.apis.io/tyro/asyncapi/tyro-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tyro-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tyro/mcp/tyro-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tyro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tyro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tyro/llms/tyro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tyro-llms.txt
- group: other
  href: https://artifacts.apis.io/tyro/privacy/tyro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tyro-privacy-policy.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec at https://api.tyro.com/connect/openapi.json requires OAuth authentication, blocking unauthenticated access.
  evidence:
  - status: 403
    url: https://api.tyro.com/connect/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-24'
description: 'Tyro Payments is an ASX-listed Australian payments company and one of the country''s largest merchant acquirers outside the major banks, holding its own banking licence. Founded in 2003, Tyro provides EFTPOS terminals, in-person and online card acceptance, and integrated payments for more than 70,000 Australian merchants across hospitality, retail and health. Its developer surface, Tyro Connect, is a genuinely API-first platform: a REST API family (served from https://api.tyro.com/connect and secured with OpenID Connect / OAuth 2.0) that links Point of Sale software, ordering, booking, loyalty and reporting apps to Tyro merchants, alongside Tyro.js, mobile SDKs and Tap to Pay (SoftPOS) for card-present and online payments. Home market is Australia.'
finops:
- has_sources: true
  method: derived
  name: Tyro Payments Finops
  primary_unit: transaction
  service_category: ''
  slug: tyro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Booking
  property_count: 12
  slug: tyro-booking
- name: Connection Response
  property_count: 7
  slug: tyro-create-connection-response
- name: Request body to create a test payment
  property_count: 7
  slug: tyro-create-test-payment
- name: Request body to deregister a member's card
  property_count: 1
  slug: tyro-deregister-member-card-request
- name: Request body to deregister a member
  property_count: 1
  slug: tyro-deregister-member-request
- name: Embedded Payments Transaction Response
  property_count: 17
  slug: tyro-embedded-payments-transaction-response
- name: Existing Order
  property_count: 14
  slug: tyro-existing-order
- name: Get order
  property_count: 15
  slug: tyro-get-order
- name: Online/Offline status response
  property_count: 3
  slug: tyro-heartbeat-response
- name: Line Item
  property_count: 18
  slug: tyro-line-item
- name: List Refunds Response
  property_count: 1
  slug: tyro-list-refunds-response
- name: Location
  property_count: 3
  slug: tyro-location
- name: Loyalty Activity object
  property_count: 5
  slug: tyro-loyalty-activity
- name: Loyalty Card object
  property_count: 5
  slug: tyro-loyalty-card
- name: Menu
  property_count: 4
  slug: tyro-menu
- name: Merchant
  property_count: 4
  slug: tyro-merchant-object
- name: Request body to submit a merchant onboarding decision
  property_count: 3
  slug: tyro-merchant-onboarding-decision-request
- name: Merchant onboarding request response
  property_count: 6
  slug: tyro-merchant-onboarding-request-response
- name: Merchant
  property_count: 4
  slug: tyro-merchant
- name: Money Positive Amount
  property_count: 2
  slug: tyro-money-positive
- name: Money Positive Amount With Description
  property_count: 3
  slug: tyro-money-positive-with-description
- name: New booking request
  property_count: 10
  slug: tyro-new-booking-request
- name: New Order
  property_count: 13
  slug: tyro-new-order
- name: New Pay Request
  property_count: 5
  slug: tyro-new-pay-request-2
- name: New Pay Request
  property_count: 9
  slug: tyro-new-pay-request
- name: Create Refund Request
  property_count: 2
  slug: tyro-new-refund-request
- name: New table request
  property_count: 3
  slug: tyro-new-table-request
- name: Pay Method
  property_count: 3
  slug: tyro-pay-method
- name: Pay Methods Response
  property_count: 1
  slug: tyro-pay-methods-response
- name: Pay Request Response
  property_count: 11
  slug: tyro-pay-request-response-2
- name: Pay Request Response
  property_count: 13
  slug: tyro-pay-request-response
- name: Reader
  property_count: 5
  slug: tyro-reader-object
- name: Refund Request Response
  property_count: 6
  slug: tyro-refund-request-response
- name: register-member-request
  property_count: 2
  slug: tyro-register-member-request
- name: Settlements Response
  property_count: 3
  slug: tyro-reporting-settlements-response
- name: Transactions Report
  property_count: 4
  slug: tyro-reporting-transactions-response
- name: Sale
  property_count: 23
  slug: tyro-sale
- name: Table
  property_count: 5
  slug: tyro-table
- name: Update booking request
  property_count: 10
  slug: tyro-update-booking-request
- name: Update Pay Request
  property_count: 0
  slug: tyro-update-pay-request
- name: Update table request
  property_count: 2
  slug: tyro-update-table-request
jsonld:
- class_count: 61
  name: Tyro Context
  property_count: 148
  slug: tyro-context
layout: provider
modified: '2026-09-16'
name: Tyro Payments
nav: Providers
network: true
overview: 'Tyro Payments publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Bookings API, Connections API, Loyalty API, and 18 more. Tagged areas include Payments, Australia, Merchant Acquiring, Payment Gateway, and In-Person Payments.


  The Tyro Payments catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tyro Payments'' developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, support, sandbox, and 49 more developer resources.'
plans:
- name: Tyro Payments Plans Pricing
  plan_count: 11
  slug: tyro-plans-pricing
- name: Tyro Payments Price Estimates
  plan_count: 0
  slug: tyro-price-estimates
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Tyro Payments API Rules
  rule_count: 59
  severity_counts:
    error: 37
    hint: 0
    info: 6
    warn: 16
  slug: tyro-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.55
      facet: regulatory
      mean: 19.5
      score: 23.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.12
  coverage:
    artifact_dirs: 42
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 35.6
    contract_quality: 75.9
    developer_ergonomics: 48.3
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tyro/tyro-2026-08-17T082516.png
security:
- kind: authentication
  name: Tyro Payments Authentication
  slug: tyro-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Tyro Payments Domain Security
  slug: tyro-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: accept-an-online-card-payment-and-refund-it
  slug: tyro-accept-online-payment
  url: https://artifacts.apis.io/tyro/skills/tyro-accept-online-payment.md
- name: take-an-in-store-payment-on-a-tyro-eftpos-terminal
  slug: tyro-pay-at-terminal
  url: https://artifacts.apis.io/tyro/skills/tyro-pay-at-terminal.md
- name: send-an-order-into-a-merchant-pos-and-track-its-lifecycle
  slug: tyro-send-order-to-pos
  url: https://artifacts.apis.io/tyro/skills/tyro-send-order-to-pos.md
- name: onboard-a-merchant-device-for-tap-to-pay-embedded-payments
  slug: tyro-tap-to-pay-onboard
  url: https://artifacts.apis.io/tyro/skills/tyro-tap-to-pay-onboard.md
slug: tyro
tags:
- Payments
- Australia
- Merchant Acquiring
- Payment Gateway
- In-Person Payments
- EFTPOS
- Point-of-Sale
- Online Payments
- Tap to Pay
website: https://www.tyro.com/
---
