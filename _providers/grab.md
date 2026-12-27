---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Grab Agentic Access
  operation_count: 12
  slug: grab-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 2
apis:
- description: Grab ID is Grab's OAuth 2.0 / OpenID Connect identity provider. Partner applications use the Login With Grab flow to authenticate Grab consumers and obtain ID and access tokens scoped to a specific Gr
  name: Login With Grab (Grab ID) API
  slug: grab-id
- description: The GrabMart API supports grocery, convenience, and retail merchants integrating with Grab's on-demand marketplace — including catalog ingestion, store-level inventory, order acknowledgement, and fulf
  name: GrabMart API
  slug: grabmart
- description: GrabExpress is Grab's on-demand same-city courier API for ecommerce, retail, and SaaS partners. Partners create delivery requests, fetch quotes, track couriers in real time, and receive webhook update
  name: GrabExpress API
  slug: grab-express
- description: The Farefeed API exposes ride pricing and supply information to ecosystem partners (e.g. mapping, navigation, planning apps) so they can render Grab fare estimates inline.
  name: Farefeed (Partner Ride Pricing) API
  slug: farefeed
- description: Partner Apps Integration lets third-party applications surface services inside the Grab consumer app via a partner-app framework — covering deep links, in-app activation, and event callbacks.
  name: Partner Apps Integration API
  slug: partner-apps
- description: The Grab For Business Partner API supports corporate travel, expense, and HR platforms that need to provision corporate Grab accounts, set ride policies, and pull employee trip and receipt data for ex
  name: Grab For Business Partner API
  slug: grab-for-business
- description: GrabGifts Integration enables partner platforms to issue and redeem Grab e-gift vouchers — used for employee rewards, customer incentives, and loyalty programs across SEA.
  name: GrabGifts Integration API
  slug: grabgifts
- description: GrabDefence exposes Grab's internal fraud, abuse, and risk evaluation platform as an API for partners — covering device risk scoring, account integrity checks, and transaction risk signals.
  name: GrabDefence Risk Evaluation API
  slug: grab-defence
- description: GrabPay QR exposes both merchant-presented (MPM) and consumer-presented (CPM) QR payment flows for in-store merchants accepting GrabPay across SEA.
  name: GrabPay QR API
  slug: grabpay-qr
- description: The One-Time Charge API supports online merchants charging GrabPay wallets via a redirect or app-to-app handoff checkout flow, with payment success and failure webhook notifications.
  name: GrabPay One-Time Charge API
  slug: grabpay-one-time-charge
- description: Tokenisation lets partner merchants store a customer's GrabPay payment instrument as a reusable token for recurring and one-click checkouts, with PCI-scope reduction.
  name: GrabPay Tokenisation API
  slug: grabpay-tokenisation
- description: The Grab POS API integrates physical point-of-sale terminals with GrabPay for in-store payment acceptance, including transaction lifecycle, refund, and reconciliation flows.
  name: Grab POS API
  slug: grab-pos
- description: The Points Earning and GrabRewards Tier APIs let ecosystem partners award GrabRewards points for qualifying activity and check a user's loyalty tier for tier-based offers.
  name: GrabRewards (Points Earning & Tier) APIs
  slug: grab-rewards
- description: Grab Kios Digital Products API powers digital-goods commerce for Grab Kios agents in Indonesia — covering top-ups for mobile credit, data packages, gaming credits, and digital vouchers.
  name: Grab Kios Digital Products API
  slug: grab-kios-digital-products
- description: The Biller Gateway API lets Grab Kios agents accept bill payments for electricity, water, multifinance, and other Indonesian billers, with inquiry, payment, and reversal operations.
  name: Grab Kios Biller Gateway API
  slug: grab-kios-biller-gateway
- baseURL: https://api.grab.com
  baseurl_source: declared
  description: The GrabExpress API from Grab — 3 operation(s) for grabexpress.
  name: Grab GrabExpress API
  phrasing_intents:
  - id: getDeliveryQuote
    intent: Get a GrabExpress delivery quote
    question: How much will it cost to deliver a package from point A to B?
  - id: createDelivery
    intent: Create a GrabExpress delivery order
    question: How do I book a courier to deliver a package?
  - id: getDelivery
    intent: Get a GrabExpress delivery's status
    question: Has my delivery been picked up yet?
  - id: cancelDelivery
    intent: Cancel a GrabExpress delivery
    question: How do I cancel a delivery I no longer need?
  phrasing_ops: 4
  slug: grab-grabexpress-api
- baseURL: https://api.grab.com
  baseurl_source: declared
  conformant_ops: 0
  description: The GrabID API from Grab — 4 operation(s) for grabid.
  name: Grab GrabID API
  phrasing_intents:
  - id: getOpenidConfiguration
    intent: Get the OpenID Connect discovery document
    question: Where is the OpenID Connect discovery document for GrabID?
  - id: authorize
    intent: Start the authorization code flow
    question: How do I begin the authorization code grant to get an ID token?
  - id: token
    intent: Exchange credentials for an access token
    question: How do I exchange an authorization code for an access token?
  - id: tokenInfo
    intent: Verify and decode an ID token
    question: How do I verify an ID token I received from a user?
  phrasing_ops: 4
  slug: grab-grabid-api
- baseURL: https://api.grab.com
  baseurl_source: declared
  description: The GrabPay API from Grab — 4 operation(s) for grabpay.
  name: Grab GrabPay API
  phrasing_intents:
  - id: chargeInit
    intent: Initiate a one-time GrabPay charge
    question: How do I start a one-time payment for a partner transaction?
  - id: chargeComplete
    intent: Complete a previously initiated charge
    question: How do I finalize a charge I started earlier?
  - id: getChargeStatus
    intent: Check a GrabPay charge's status
    question: Has a GrabPay charge been paid yet?
  - id: refund
    intent: Refund a GrabPay charge
    question: How do I refund a GrabPay charge?
  phrasing_ops: 4
  slug: grab-grabpay-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The accept-reject-order API from Grab, for accept-reject-order.
  name: Grab Accept Reject Order API
  slug: grab-accept-reject-order-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The cancel-order API from Grab, for cancel-order.
  name: Grab Cancel Order API
  slug: grab-cancel-order-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The check-order-cancelable API from Grab, for check-order-cancelable.
  name: Grab Check Order Cancelable API
  slug: grab-check-order-cancelable-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The create-campaign API from Grab, for create-campaign.
  name: Grab Create Campaign API
  slug: grab-create-campaign-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The create-self-serve-journey API from Grab, for create-self-serve-journey.
  name: Grab Create Self Serve Journey API
  slug: grab-create-self-serve-journey-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The delete-campaign API from Grab, for delete-campaign.
  name: Grab Delete Campaign API
  slug: grab-delete-campaign-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The edit-order API from Grab, for edit-order.
  name: Grab Edit Order API
  slug: grab-edit-order-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The generate-sto-qr-code API from Grab, for generate-sto-qr-code.
  name: Grab Generate Sto Qr Code API
  slug: grab-generate-sto-qr-code-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The get-dinein-voucher API from Grab, for get-dinein-voucher.
  name: Grab Get Dinein Voucher API
  slug: grab-get-dinein-voucher-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The get-oauth-grab API from Grab, for get-oauth-grab.
  name: Grab Get OAUTH Grab API
  slug: grab-get-oauth-grab-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The get-store-hour API from Grab, for get-store-hour.
  name: Grab Get Store Hour API
  slug: grab-get-store-hour-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The get-store-status API from Grab, for get-store-status.
  name: Grab Get Store Status API
  slug: grab-get-store-status-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The list-campaign API from Grab, for list-campaign.
  name: Grab List Campaign API
  slug: grab-list-campaign-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The list-orders API from Grab, for list-orders.
  name: Grab List Orders API
  slug: grab-list-orders-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The mark-order-ready API from Grab, for mark-order-ready.
  name: Grab Mark Order Ready API
  slug: grab-mark-order-ready-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The notify-membership-webview API from Grab, for notify-membership-webview.
  name: Grab Notify Membership Webview API
  slug: grab-notify-membership-webview-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The pause-store API from Grab, for pause-store.
  name: Grab Pause Store API
  slug: grab-pause-store-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The redeem-dinein-voucher API from Grab, for redeem-dinein-voucher.
  name: Grab Redeem Dinein Voucher API
  slug: grab-redeem-dinein-voucher-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The refund-order API from Grab, for refund-order.
  name: Grab Refund Order API
  slug: grab-refund-order-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The sync-pos-order API from Grab, for sync-pos-order.
  name: Grab Sync Pos Order API
  slug: grab-sync-pos-order-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The trace-menu-sync API from Grab, for trace-menu-sync.
  name: Grab Trace Menu Sync API
  slug: grab-trace-menu-sync-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-campaign API from Grab, for update-campaign.
  name: Grab Update Campaign API
  slug: grab-update-campaign-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-delivery-state API from Grab, for update-delivery-state.
  name: Grab Update Delivery State API
  slug: grab-update-delivery-state-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-menu-notification API from Grab, for update-menu-notification.
  name: Grab Update Menu Notification API
  slug: grab-update-menu-notification-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-menu-record API from Grab, for update-menu-record.
  name: Grab Update Menu Record API
  slug: grab-update-menu-record-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-order-ready-time API from Grab, for update-order-ready-time.
  name: Grab Update Order Ready Time API
  slug: grab-update-order-ready-time-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-store-delivery-hour API from Grab, for update-store-delivery-hour.
  name: Grab Update Store Delivery Hour API
  slug: grab-update-store-delivery-hour-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-store-dine-in-hour API from Grab, for update-store-dine-in-hour.
  name: Grab Update Store Dine In Hour API
  slug: grab-update-store-dine-in-hour-api
- baseURL: https://partner-api.grab.com/grabfood-sandbox
  baseurl_source: declared
  description: The update-store-special-hour API from Grab, for update-store-special-hour.
  name: Grab Update Store Special Hour API
  slug: grab-update-store-special-hour-api
artifact_total: 102
asyncapis:
- description: ''
  name: Grab Webhooks
  slug: grab-webhooks
collections:
- collection_type: open
  name: Grab Partner APIs (GrabID, GrabPay, ) GrabExpress API
  slug: open-grab-grabexpress-api
- collection_type: open
  name: Grab Partner APIs (, GrabPay, ) GrabExpress GrabID API
  slug: open-grab-grabid-api
- collection_type: open
  name: Grab Partner APIs (GrabID, , ) GrabExpress GrabPay API
  slug: open-grab-grabpay-api
- collection_type: open
  name: Grab Partner APIs (GrabID, GrabPay, GrabExpress)
  slug: open-grab
common:
- group: agent
  href: https://artifacts.apis.io/grab/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/grab/asyncapi/grab-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/grab-webhooks.yml
- group: operate
  title: ''
  type: Support
  url: https://help.grab.com/
- group: design
  href: https://artifacts.apis.io/grab/rules/grab-rules.yml
  title: ''
  type: Spectral
  url: rules/grab-rules.yml
- group: design
  href: https://artifacts.apis.io/grab/json-ld/grab-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/grab-context.jsonld
- group: design
  href: https://artifacts.apis.io/grab/vocabulary/grab-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/grab-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/grab/data-model/grab-data-model.yml
  title: ''
  type: DataModel
  url: data-model/grab-data-model.yml
- group: design
  href: https://artifacts.apis.io/grab/errors/grab-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/grab-problem-types.yml
- group: design
  href: https://artifacts.apis.io/grab/conformance/grab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grab-conformance.yml
- group: other
  href: https://artifacts.apis.io/grab/overlays/grab-grabexpress-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/grab-grabexpress-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/grab/llms/grab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grab-llms.txt
- group: auth
  href: https://artifacts.apis.io/grab/well-known/grab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/grab-security.txt
- group: agent
  href: https://artifacts.apis.io/grab/well-known/grab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grab-well-known.yml
- group: other
  href: https://artifacts.apis.io/grab/hosts/grab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grab-hosts.yml
- group: build
  href: https://artifacts.apis.io/grab/integrations/grab-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/grab-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/grab/vendors/grab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/grab-vendors.yml
- group: build
  href: https://artifacts.apis.io/grab/packages/grab-packages.yml
  title: ''
  type: SDKs
  url: packages/grab-packages.yml
- group: build
  href: https://artifacts.apis.io/grab/packages/grab-packages.yml
  title: ''
  type: Packages
  url: packages/grab-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grab.com/sg/terms-policies/
- group: start
  title: ''
  type: SignUp
  url: https://www.grab.com/sg/sign-up-grabhitch/
- group: auth
  title: ''
  type: Security
  url: https://www.grab.com/sg/consumer/finance/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grab.com/sg/terms-policies/privacy-notice/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.grab.com/sg/transport-onboarding-programs/
- group: commercial
  href: https://artifacts.apis.io/grab/plans/grab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grab/rate-limits/grab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grab-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/grab/finops/grab-finops.yml
  title: ''
  type: FinOps
  url: finops/grab-finops.yml
- group: other
  href: https://artifacts.apis.io/grab/capabilities/grab-capability-edges.yml
  title: Grab Business Capability Map
  type: CapabilityMap
  url: capabilities/grab-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/grab/agentic-access/grab-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/grab-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/grab/security/grab-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grab-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grab/security/grab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grab-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/grab/authentication/grab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grab-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.grab.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.grab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.grab.com/docs
- group: other
  title: ''
  type: GrabPay
  url: https://www.grab.com/sg/pay/
- group: other
  title: ''
  type: GrabForBusiness
  url: https://business.grab.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.grab.com/sg/press/
- group: other
  title: ''
  type: Sustainability
  url: https://www.grab.com/sg/sustainability/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.grab.com/
- group: company
  title: ''
  type: Careers
  url: https://grab.careers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/grab
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grabapp/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.grab.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.grab.com/sg/blog/feed/
created: '2026-05-23'
description: Grab is Southeast Asia's leading on-demand superapp, offering ride-hailing (GrabCar / GrabBike / GrabTaxi), food delivery (GrabFood), package delivery (GrabExpress), grocery and retail (GrabMart), digital payments (GrabPay), financial services (GrabFin), and a B2B / enterprise business unit (Grab for Business). Grab exposes a partner-grade developer platform at developer.grab.com covering ride pricing (Farefeed), delivery (Express, GrabFood, GrabMart), payments (GrabPay QR, One-Time Charge, Tokenisation, Grab POS), identity (Login with Grab), loyalty (GrabRewards / Points / GrabGifts), corporate accounts (Grab for Business), and digital products / bill payments via Grab Kios. The platform is OAuth 2.0 based with partner-issued client credentials.
finops:
- has_sources: false
  method: generated
  name: Grab Finops
  primary_unit: ''
  service_category: API
  slug: grab-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grab.png
json_schemas:
- name: AcceptOrderRequest
  property_count: 2
  slug: grab-accept-order-request
- name: Batch Update Item
  property_count: 3
  slug: grab-batch-update-menu-item
- name: Batch Update Menu Record Response
  property_count: 3
  slug: grab-batch-update-menu-response
- name: CancelOrderRequest
  property_count: 3
  slug: grab-cancel-order-request
- name: CancelOrderResponse
  property_count: 2
  slug: grab-cancel-order-response
- name: CheckOrderCancelableResponse
  property_count: 5
  slug: grab-check-order-cancelable-response
- name: CreateCampaignRequest
  property_count: 6
  slug: grab-create-campaign-request
- name: CreateCampaignResponse
  property_count: 1
  slug: grab-create-campaign-response
- name: Create self-serve journey
  property_count: 1
  slug: grab-create-self-serve-journey-request
- name: Create self-serve journey
  property_count: 1
  slug: grab-create-self-serve-journey-response
- name: DeliveryContact
  property_count: 2
  slug: grab-delivery-contact
- name: EditOrderV2Response
  property_count: 23
  slug: grab-edit-order-v2-response
- name: GenerateSTOQRCodeResponse
  property_count: 1
  slug: grab-generate-stoqrcode-response
- name: GetDineInVoucherResponse
  property_count: 6
  slug: grab-get-dine-in-voucher-response
- name: OauthResponse
  property_count: 3
  slug: grab-grab-oauth-response
- name: ListCampaignResponse
  property_count: 2
  slug: grab-list-campaign-response
- name: ListOrdersResponse
  property_count: 2
  slug: grab-list-orders-response
- name: MarkOrderRequest
  property_count: 2
  slug: grab-mark-order-request
- name: MenuSyncSuccess
  property_count: 5
  slug: grab-menu-sync-response
- name: NewOrderTimeRequest
  property_count: 2
  slug: grab-new-order-time-request
- name: Register Membership Request
  property_count: 4
  slug: grab-notify-membership-webview-request
- name: OrderDeliveryRequest
  property_count: 3
  slug: grab-order-delivery-request
- name: PauseStoreRequest
  property_count: 3
  slug: grab-pause-store-request
- name: RedeemDineInVoucherRequest
  property_count: 2
  slug: grab-redeem-dine-in-voucher-request
- name: RedeemDineInVoucherResponse
  property_count: 6
  slug: grab-redeem-dine-in-voucher-response
- name: RefundOrderRequest
  property_count: 4
  slug: grab-refund-order-request
- name: StoreHourResponse
  property_count: 3
  slug: grab-store-hour-response
- name: StoreStatusResponse
  property_count: 3
  slug: grab-store-status-response
- name: SyncPOSOrderRequest
  property_count: 2
  slug: grab-sync-posorder-request
- name: SyncPOSOrderResponse
  property_count: 2
  slug: grab-sync-posorder-response
- name: CreateCampaignRequest
  property_count: 6
  slug: grab-update-campaign-request
- name: UpdateDeliveryHourRequest
  property_count: 2
  slug: grab-update-delivery-hour-request
- name: UpdateStoreDeliveryHourResponse
  property_count: 4
  slug: grab-update-delivery-hour-response
- name: UpdateDineInHourRequest
  property_count: 1
  slug: grab-update-dine-in-hour-request
- name: UpdateStoreDineInHourResponse
  property_count: 1
  slug: grab-update-dine-in-hour-response
- name: UpdateMenuNotifRequest
  property_count: 1
  slug: grab-update-menu-notif-request
- name: update_menu_request
  property_count: 0
  slug: grab-update-menu-request
- name: UpdateSpecialHourRequest
  property_count: 1
  slug: grab-update-special-hour-request
- name: UpdateStoreSpecialHourResponse
  property_count: 4
  slug: grab-update-special-hour-response
jsonld:
- class_count: 118
  name: Grab Context
  property_count: 222
  slug: grab-context
layout: provider
modified: '2026-05-23'
name: Grab
nav: Providers
network: true
overview: 'Grab publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including GrabExpress API, GrabID API, GrabPay API, and 44 more. Tagged areas include Ride Hailing, Food Delivery, Last Mile Delivery, Digital Payments, and Super App.


  The Grab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Grab''s developer surface includes support, signup flow, getting-started guide, authentication, documentation, GitHub presence, engineering blog, and 37 more developer resources.'
plans:
- name: Grab Plans Pricing
  plan_count: 1
  slug: grab-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Grab Rate Limits
  slug: grab-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Grab API Rules
  rule_count: 66
  severity_counts:
    error: 44
    hint: 0
    info: 7
    warn: 15
  slug: grab-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 19.5
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.07
  coverage:
    artifact_dirs: 33
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 48.3
    discoverability: 85.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.6
      total: 32
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/grab/grab-2026-06-20T182311.png
security:
- kind: authentication
  name: Grab Authentication
  slug: grab-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Grab Domain Security
  slug: grab-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Grab Vulnerability Disclosure
  slug: grab-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: grab-charge-payment
  slug: grab-charge-payment
  url: https://artifacts.apis.io/grab/skills/grab-charge-payment.md
- name: grab-create-delivery
  slug: grab-create-delivery
  url: https://artifacts.apis.io/grab/skills/grab-create-delivery.md
slug: grab
tags:
- Ride Hailing
- Food Delivery
- Last Mile Delivery
- Digital Payments
- Super App
- Southeast Asia
- Identity
- Loyalty
- QR Payments
- OAuth
- Mobility
- Authentication
website: https://www.grab.com/
---
