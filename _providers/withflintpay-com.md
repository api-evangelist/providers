---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 448
  human_in_the_loop: 14
  name: Flint Pay Agentic Access
  operation_count: 802
  slug: withflintpay-com-agentic-access
  summary_line: 802 operations · 448 acting · 14 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Analytics and reporting.
  name: Flint Pay Analytics API
  slug: withflintpay-com-analytics-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: API key management.
  name: Flint Pay API Keys API
  slug: withflintpay-com-api-keys-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Product bundles.
  name: Flint Pay Bundles API
  slug: withflintpay-com-bundles-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Reusable product and bundle categories.
  name: Flint Pay Categories API
  slug: withflintpay-com-categories-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Checkout sessions and buyer-facing checkout delivery options.
  name: Flint Pay Checkout Sessions API
  slug: withflintpay-com-checkout-sessions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Browser-approved CLI sessions using OAuth device authorization, rotating refresh tokens, and grant revocation.
  name: Flint Pay Cli OAUTH API
  slug: withflintpay-com-cli-oauth-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Correct an issued invoice without moving money. A credit note credits specific invoice lines, and allocating it draws down the invoice balance.
  name: Flint Pay Credit Notes API
  slug: withflintpay-com-credit-notes-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Checkout and customer account hostnames, DNS records, and provisioning status.
  name: Flint Pay Custom Domains API
  slug: withflintpay-com-custom-domains-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Customer-session endpoints for a customer to manage their own account, commerce data, and sign-out.
  name: Flint Pay Customer Account API
  slug: withflintpay-com-customer-account-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Customer-session endpoints for a customer to browse loyalty programs and rewards, join or leave a program, and read their points history.
  name: Flint Pay Customer Account Loyalty API
  slug: withflintpay-com-customer-account-loyalty-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Customer-session endpoints for a customer to read and change their own subscriptions, including previews of plan, quantity, and renewal changes.
  name: Flint Pay Customer Account Subscriptions API
  slug: withflintpay-com-customer-account-subscriptions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Server-side, customer-scoped credentials for customer accounts you build.
  name: Flint Pay Customer Sessions API
  slug: withflintpay-com-customer-sessions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Nested customer exemption records, including jurisdiction coverage and merchant-only evidence references.
  name: Flint Pay Customer Tax Exemptions API
  slug: withflintpay-com-customer-tax-exemptions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Customers.
  name: Flint Pay Customers API
  slug: withflintpay-com-customers-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Versioned delivery profiles, methods, geographic zones, location sets, and rate callbacks.
  name: Flint Pay Delivery Configuration API
  slug: withflintpay-com-delivery-configuration-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Exact display-only delivery evaluation without checkout creation or selection authority.
  name: Flint Pay Delivery Previews API
  slug: withflintpay-com-delivery-previews-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Persisted checkout delivery evaluations and merchant diagnostics.
  name: Flint Pay Delivery Quotes API
  slug: withflintpay-com-delivery-quotes-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Permanent emergency fences for compromised or unsafe delivery dependencies.
  name: Flint Pay Delivery Revocations API
  slug: withflintpay-com-delivery-revocations-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Buyer-selected delivery options, their economics, and lifecycle history.
  name: Flint Pay Delivery Selections API
  slug: withflintpay-com-delivery-selections-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Demo and test-drive sessions.
  name: Flint Pay Demo Sessions API
  slug: withflintpay-com-demo-sessions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Developer request logs and diagnostics.
  name: Flint Pay Developer Logs API
  slug: withflintpay-com-developer-logs-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Point-of-sale and terminal devices.
  name: Flint Pay Devices API
  slug: withflintpay-com-devices-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Payment disputes.
  name: Flint Pay Disputes API
  slug: withflintpay-com-disputes-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Upload images and complete files before attaching their canonical URLs.
  name: Flint Pay Files API
  slug: withflintpay-com-files-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Fulfillments, shipments, packages, and their unified timelines.
  name: Flint Pay Fulfillment API
  slug: withflintpay-com-fulfillment-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Issue merchant gift cards, record funding, reserve and redeem value, and reconcile immutable financial activity without requiring Flint orders.
  name: Flint Pay Gift Cards API
  slug: withflintpay-com-gift-cards-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Draft imports, entry validation, and asynchronous results.
  name: Flint Pay Imports API
  slug: withflintpay-com-imports-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Location-aware inventory, allocation policies, routing, and reservations.
  name: Flint Pay Inventory API
  slug: withflintpay-com-inventory-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Invoices and invoice payments.
  name: Flint Pay Invoices API
  slug: withflintpay-com-invoices-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: License keys issued to buyers of digital products.
  name: Flint Pay License Keys API
  slug: withflintpay-com-license-keys-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Environment-scoped merchant Locations, geography, and inventory allocation status.
  name: Flint Pay Locations API
  slug: withflintpay-com-locations-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Enroll customers and read their loyalty balances.
  name: Flint Pay Loyalty Accounts API
  slug: withflintpay-com-loyalty-accounts-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Configure how customers earn points.
  name: Flint Pay Loyalty Programs API
  slug: withflintpay-com-loyalty-programs-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Manage the discounts customers can redeem with points.
  name: Flint Pay Loyalty Rewards API
  slug: withflintpay-com-loyalty-rewards-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Post and read signed changes to loyalty points.
  name: Flint Pay Loyalty Transactions API
  slug: withflintpay-com-loyalty-transactions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Merchant account session launch surfaces.
  name: Flint Pay Merchant Account Sessions API
  slug: withflintpay-com-merchant-account-sessions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Current Flint merchant billing balances and subscription invoices.
  name: Flint Pay Merchant Billing API
  slug: withflintpay-com-merchant-billing-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: A platform's requests to create merchants for owners, who confirm them with a code Flint emails them.
  name: Flint Pay Merchant Signups API
  slug: withflintpay-com-merchant-signups-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Merchant profile and account data.
  name: Flint Pay Merchants API
  slug: withflintpay-com-merchants-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: API metadata.
  name: Flint Pay Meta API
  slug: withflintpay-com-meta-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Catalog modifiers and modifier sets.
  name: Flint Pay Modifiers API
  slug: withflintpay-com-modifiers-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Balances, payouts, payout settings, and money movement capabilities.
  name: Flint Pay Money Movement API
  slug: withflintpay-com-money-movement-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Merchant email addresses for account alerts and new-order notifications.
  name: Flint Pay Notification Contacts API
  slug: withflintpay-com-notification-contacts-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: OAuth token, revocation, and discovery endpoints for partner apps, the Flint CLI, and workload identities.
  name: Flint Pay OAuth API
  slug: withflintpay-com-oauth-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Merchant onboarding and document collection.
  name: Flint Pay Onboarding API
  slug: withflintpay-com-onboarding-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Orders, line items, payments, and related actions.
  name: Flint Pay Orders API
  slug: withflintpay-com-orders-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Partner apps installed on your account.
  name: Flint Pay Partner App Installs API
  slug: withflintpay-com-partner-app-installs-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Partner app registration and install management.
  name: Flint Pay Partner Apps API
  slug: withflintpay-com-partner-apps-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Partner OAuth authorization and install preview.
  name: Flint Pay Partner OAUTH API
  slug: withflintpay-com-partner-oauth-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Payment intents and payment collection.
  name: Flint Pay Payment Intents API
  slug: withflintpay-com-payment-intents-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Payment links.
  name: Flint Pay Payment Links API
  slug: withflintpay-com-payment-links-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Apple Pay and Google Pay domain registrations.
  name: Flint Pay Payment Method Domains API
  slug: withflintpay-com-payment-method-domains-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Saved payment methods.
  name: Flint Pay Payment Methods API
  slug: withflintpay-com-payment-methods-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Payment funds divided between collecting merchants and sellers, with their reversals.
  name: Flint Pay Payment Splits API
  slug: withflintpay-com-payment-splits-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Platform fees your partner apps charge, their balances, and their ledger.
  name: Flint Pay Platform Fees API
  slug: withflintpay-com-platform-fees-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Merchant-only variant prices for customers and segments.
  name: Flint Pay Price Lists API
  slug: withflintpay-com-price-lists-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Products and variants.
  name: Flint Pay Products API
  slug: withflintpay-com-products-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Reusable automatic and code-gated discounts with eligibility and stacking rules.
  name: Flint Pay Promotions API
  slug: withflintpay-com-promotions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Card readers and Tap to Pay phones that take in-person payments at a location.
  name: Flint Pay Readers API
  slug: withflintpay-com-readers-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Refunds.
  name: Flint Pay Refunds API
  slug: withflintpay-com-refunds-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Remembered email identities that let checkout offer a code, without authorizing saved cards.
  name: Flint Pay Remembered Buyers API
  slug: withflintpay-com-remembered-buyers-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Asynchronous merchant reports and authenticated CSV downloads.
  name: Flint Pay Reports API
  slug: withflintpay-com-reports-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Return merchandise dispositions.
  name: Flint Pay Return Dispositions API
  slug: withflintpay-com-return-dispositions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Return merchandise inspections.
  name: Flint Pay Return Inspections API
  slug: withflintpay-com-return-inspections-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Versioned Return eligibility and automation policies.
  name: Flint Pay Return Policies API
  slug: withflintpay-com-return-policies-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Buyer and merchant Return reason vocabulary.
  name: Flint Pay Return Reasons API
  slug: withflintpay-com-return-reasons-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Return merchandise receipts.
  name: Flint Pay Return Receipts API
  slug: withflintpay-com-return-receipts-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Return refunds, exchanges, replacements, and linked effects.
  name: Flint Pay Return Resolutions API
  slug: withflintpay-com-return-resolutions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Customer Return requests, decisions, progress, and completion.
  name: Flint Pay Returns API
  slug: withflintpay-com-returns-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Risk assessments, reviews, rules, lists, and fraud warnings.
  name: Flint Pay Risk API
  slug: withflintpay-com-risk-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Developer sandboxes and sandbox-bound test keys.
  name: Flint Pay Sandboxes API
  slug: withflintpay-com-sandboxes-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Merchant settings.
  name: Flint Pay Settings API
  slug: withflintpay-com-settings-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Shops.
  name: Flint Pay Shops API
  slug: withflintpay-com-shops-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Recurring catalog offers.
  name: Flint Pay Subscription Offers API
  slug: withflintpay-com-subscription-offers-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Subscription plans.
  name: Flint Pay Subscription Plans API
  slug: withflintpay-com-subscription-plans-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Subscriptions.
  name: Flint Pay Subscriptions API
  slug: withflintpay-com-subscriptions-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Versioned signed HTTPS endpoints for your own tax engine, with activation, signing secrets, connection checks, and test deliveries.
  name: Flint Pay Tax Calculation Callbacks API
  slug: withflintpay-com-tax-calculation-callbacks-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: The environment's automatic sales tax connection, seller disclosure, and setup status.
  name: Flint Pay Tax Connection API
  slug: withflintpay-com-tax-connection-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Where the seller is registered to collect tax. Covers US states and DC, Canadian federal GST/HST and provincial tax, EU non-Union OSS, UK VAT, and Australian and New Zealand GST.
  name: Flint Pay Tax Registrations API
  slug: withflintpay-com-tax-registrations-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Sandbox clocks that move customers and their subscriptions through time.
  name: Flint Pay Test Clocks API
  slug: withflintpay-com-test-clocks-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Individual event admissions, ticket lookup and attendance records.
  name: Flint Pay Tickets API
  slug: withflintpay-com-tickets-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Webhook endpoints, events, deliveries, and test events.
  name: Flint Pay Webhooks API
  slug: withflintpay-com-webhooks-api
- baseURL: https://api.withflintpay.com
  baseurl_source: declared
  description: Workload identity policies for external identity providers.
  name: Flint Pay Workload Identities API
  slug: withflintpay-com-workload-identities-api
artifact_total: 92
asyncapis:
- description: ''
  name: Withflintpay Com Webhooks
  slug: withflintpay-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/withflintpay-com/capabilities/withflintpay-com-capability-edges.yml
  title: Flint Pay Business Capability Map
  type: CapabilityMap
  url: capabilities/withflintpay-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.withflintpay.com/docs/guides/api-agent-onboarding
- group: agent
  href: https://artifacts.apis.io/withflintpay-com/agentic-access/withflintpay-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/withflintpay-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/withflintpay-com/rate-limits/withflintpay-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/withflintpay-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/rules/withflintpay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/withflintpay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/json-ld/withflintpay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withflintpay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/withflintpay-com/vocabulary/withflintpay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withflintpay-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/asyncapi/withflintpay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/withflintpay-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/data-model/withflintpay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withflintpay-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/conventions/withflintpay-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/withflintpay-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/conventions/withflintpay-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/withflintpay-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://withflintpay.com/security
- group: auth
  href: https://artifacts.apis.io/withflintpay-com/authentication/withflintpay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withflintpay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/errors/withflintpay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/withflintpay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/withflintpay-com/conformance/withflintpay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withflintpay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withflintpay-com/llms/withflintpay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withflintpay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/withflintpay-com/well-known/withflintpay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withflintpay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/withflintpay-com/hosts/withflintpay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withflintpay-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withflintpay.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://help.withflintpay.com
- group: start
  title: ''
  type: SignUp
  url: https://app.withflintpay.com/sign-up?ref=home-next-nav
- group: auth
  title: ''
  type: Security
  url: https://withflintpay.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withflintpay.com/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.withflintpay.com/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.withflintpay.com`
- group: auth
  href: https://artifacts.apis.io/withflintpay-com/security/withflintpay-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/withflintpay-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/withflintpay-com/security/withflintpay-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/withflintpay-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/withflintpay-com/security/withflintpay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withflintpay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withflintpay.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.withflintpay.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.withflintpay.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://withflintpay.com/pricing
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://developers.withflintpay.com/mcp
  - status: null
    url: https://developers.staging.withflintpay.com/mcp
  - status: 200
    url: https://withflintpay.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-09'
description: Flint Pay provides a commerce and payments API for US businesses and software platforms, enabling hosted checkout, subscriptions, gift cards, pre‑orders, wholesale, and invoicing. Payments are processed via Stripe or directly through Flint, with features like idempotent order creation, webhooks, SDKs, and a sandbox for testing.
image: https://withflintpay.com/og/home.png
jsonld:
- class_count: 120
  name: Withflintpay Com Context
  property_count: 457
  slug: withflintpay-com-context
layout: provider
modified: '2026-12-09'
name: Flint Pay
nav: Providers
network: true
overview: 'Flint Pay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 83 APIs, including Analytics API, API Keys API, Bundles API, and 80 more. Tagged areas include Payments, Commerce API, Subscription, Gift Cards, and Invoices.


  The Flint Pay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Flint Pay''s developer surface includes getting-started guide, authentication, support, signup flow, changelog, documentation, API reference, and 25 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 21
  name: Flint Pay Rate Limits
  slug: withflintpay-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Flint Pay API Rules
  rule_count: 70
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 15
  slug: withflintpay-com-rules
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 56.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.91
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 83
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: Flint Pay Authentication
  slug: withflintpay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flint Pay Domain Security
  slug: withflintpay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Flint Pay Vulnerability Disclosure
  slug: withflintpay-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Flint Pay Trust Center
  slug: withflintpay-com-trust-center
  summary_line: SOC 2
slug: withflintpay-com
tags:
- Payments
- Commerce API
- Subscription
- Gift Cards
- Invoices
- Tax
- Returns
- Embedded Payments
website: https://withflintpay.com
---
