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
    agent_skills: partial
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Appcharge Agentic Access
  operation_count: 63
  slug: appcharge-agentic-access
  summary_line: 63 operations · 43 acting
api_count: 2
apis:
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Assets API from Appcharge — 2 operation(s) for assets.
  name: Appcharge Assets API
  phrasing_intents:
  - id: postComponentsV1Asset
    intent: Create an asset in the Assets Library
    question: How do I add a new asset to the Assets Library?
  - id: getComponentsV1Asset
    intent: List assets in the Assets Library
    question: What assets are in my Assets Library?
  - id: deleteComponentsV1AssetName
    intent: Delete an asset from the Assets Library
    question: How do I remove an asset from the Assets Library?
  - id: getComponentsV1AssetName
    intent: Get an asset by name
    question: How do I look up one asset by name?
  - id: putComponentsV1AssetName
    intent: Update an asset in the Assets Library
    question: Can I change the image of an existing asset?
  phrasing_ops: 5
  slug: appcharge-assets-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Authentication API from Appcharge — 2 operation(s) for authentication.
  name: Appcharge Authentication API
  phrasing_intents:
  - id: authenticate-player
    intent: Authenticate a player logging in to my web store
    question: What does Appcharge send to my server when a player logs in to my web store?
  - id: game-authentication-endpoint
    intent: Start a Game Redirect Login session
    question: How does Game Redirect Login start an authentication session in my game?
  phrasing_ops: 2
  slug: appcharge-authentication-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Badges API from Appcharge — 2 operation(s) for badges.
  name: Appcharge Badges API
  phrasing_intents:
  - id: postComponentsV1Badge
    intent: Create a badge
    question: How do I add a new badge to my account?
  - id: getComponentsV1Badge
    intent: List all badges
    question: What badges are defined in my Appcharge account?
  - id: deleteComponentsV1BadgeExternalid
    intent: Delete a badge by external ID
    question: How do I remove a badge I no longer use?
  - id: getComponentsV1BadgeExternalid
    intent: Get a badge by external ID
    question: How do I look up one badge by the external ID I assigned?
  - id: putComponentsV1BadgeExternalid
    intent: Update a badge by external ID
    question: How do I change the details of a badge I already created?
  phrasing_ops: 5
  slug: appcharge-badges-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Coupons API from Appcharge — 2 operation(s) for coupons.
  name: Appcharge Coupons API
  phrasing_intents:
  - id: postCouponsCoupon
    intent: Create a discount coupon
    question: How do I create a coupon that gives players a percentage discount?
  - id: getCouponsCouponCouponname
    intent: Get a coupon
    question: What discount and expiry does a particular coupon have?
  - id: patchCouponsCouponCouponname
    intent: Update a coupon
    question: Can I extend the expiry of a coupon that is about to expire?
  phrasing_ops: 3
  slug: appcharge-coupons-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The General API from Appcharge — 9 operation(s) for general.
  name: Appcharge General API
  phrasing_intents:
  - id: cancelCheckoutSession
    intent: Cancel a checkout session
    question: How do I cancel a checkout session a player abandoned?
  - id: createCheckoutSession
    intent: Start a checkout session
    question: How do I start a checkout session for a player?
  - id: getTransactions
    intent: Get financial transaction data
    question: What transactions happened between two dates?
  - id: createPricePoint
    intent: Create a price point
    question: How do I create a price point in USD cents?
  - id: getAllPricePoints
    intent: List all price points
    question: What price points are available in USD cents?
  - id: deletePricePoint
    intent: Delete a price point
    question: How do I remove a price point?
  - id: getPricePoint
    intent: Get a price point
    question: What localized prices are set for a given base price?
  - id: updatePricePoint
    intent: Update a price point
    question: How do I change the base price of an existing price point?
  phrasing_ops: 12
  slug: appcharge-general-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Localization API from Appcharge — 1 operation(s) for localization.
  name: Appcharge Localization API
  phrasing_intents:
  - id: get-translations
    intent: List translatable fields and their translations
    question: Which fields can I translate for my offers?
  - id: set-translations
    intent: Set translations for an offer
    question: How do I add a translated title and subtitle to an offer?
  phrasing_ops: 2
  slug: appcharge-localization-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Offer Designs API from Appcharge — 2 operation(s) for offer designs.
  name: Appcharge Offer Designs API
  phrasing_intents:
  - id: postComponentsV1OfferDesign
    intent: Create a post-purchase popup design
    question: How do I create a popup that shows after a player buys an in-game offer?
  - id: get-offer-designs
    intent: List offer designs
    question: Which offer designs are available to show in my game?
  - id: deleteComponentsV1OfferDesignExternalid
    intent: Delete a post-purchase popup design
    question: How do I remove a popup design I no longer use?
  - id: putComponentsV1OfferDesignExternalid
    intent: Update a post-purchase popup design
    question: Can I change the background image of an existing popup design?
  phrasing_ops: 4
  slug: appcharge-offer-designs-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Offers API from Appcharge — 5 operation(s) for offers.
  name: Appcharge Offers API
  phrasing_intents:
  - id: create-offer
    intent: Create an in-app purchase offer
    question: How do I add a new in-app offer for my game?
  - id: delete-offer
    intent: Delete an in-app offer
    question: How do I remove an offer I no longer sell?
  - id: get-all-offers
    intent: List all in-app offers
    question: Which offers are currently live in my game?
  - id: update-popup-by-Id
    intent: Update a popup offer
    question: How do I change the triggers on a popup offer?
  - id: update-offer-by-Id
    intent: Update a store offer
    question: How do I deactivate a store offer without deleting it?
  phrasing_ops: 5
  slug: appcharge-offers-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Orders API from Appcharge — 1 operation(s) for orders.
  name: Appcharge Orders API
  phrasing_intents:
  - id: grant-award
    intent: Handle the grant award callback after a purchase
    question: What does my server need to return when Appcharge calls the grant award callback?
  phrasing_ops: 1
  slug: appcharge-orders-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Personalization API from Appcharge — 1 operation(s) for personalization.
  name: Appcharge Personalization API
  phrasing_intents:
  - id: personalize-webstore
    intent: Sync player data to personalize the web store
    question: How does Appcharge notify my server to personalize the web store for a logged-in player?
  phrasing_ops: 1
  slug: appcharge-personalization-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Popups API from Appcharge — 1 operation(s) for popups.
  name: Appcharge Popups API
  phrasing_intents:
  - id: create-post-purchase-popup
    intent: Create a post-purchase popup
    question: How do I show a daily bonus popup to players after they buy?
  phrasing_ops: 1
  slug: appcharge-popups-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Portal Content API from Appcharge — 4 operation(s) for portal content.
  name: Appcharge Portal Content API
  phrasing_intents:
  - id: create-content
    intent: Create a portal content item
    question: How do I add a news post to my game's portal?
  - id: get-content
    intent: List all portal content items
    question: What content is currently set up on my game's web store portal?
  - id: delete-content
    intent: Delete a portal content item
    question: How do I remove a portal article I no longer need?
  - id: get-content-by-id
    intent: Get a portal content item
    question: How do I view one portal article by its ID?
  - id: update-content
    intent: Update a portal content item
    question: Can I change the body text of an existing portal article?
  - id: get-content-translations
    intent: List translations of a content item
    question: Which languages has a portal article been translated into?
  - id: upsert-content-translation
    intent: Translate a portal article into a language
    question: How do I translate a portal article into Spanish?
  phrasing_ops: 7
  slug: appcharge-portal-content-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Products API from Appcharge — 2 operation(s) for products.
  name: Appcharge Products API
  phrasing_intents:
  - id: postComponentsV1Product
    intent: Create a product
    question: How do I create a new product with an image and font color?
  - id: getComponentsV1Product
    intent: List all products
    question: What products have I created in Appcharge?
  - id: deleteComponentsV1ProductExternalid
    intent: Delete a product
    question: How do I delete a product I no longer sell?
  - id: getComponentsV1ProductExternalid
    intent: Get a product
    question: How do I look up one product by its external ID?
  - id: putComponentsV1ProductExternalid
    intent: Update a product
    question: Can I change a product's image or font color?
  phrasing_ops: 5
  slug: appcharge-products-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Promo Codes API from Appcharge — 3 operation(s) for promo codes.
  name: Appcharge Promo Codes API
  phrasing_intents:
  - id: postCouponsCouponCouponnamePromoCodes
    intent: Create promo codes for a coupon
    question: How do I generate a batch of promo codes for a coupon?
  - id: getCouponsCouponCouponnamePromoCodes
    intent: List a coupon's promo codes
    question: How do I see all the promo codes issued for a coupon?
  - id: patchCouponsCouponCouponnamePromoCodesSetActivation
    intent: Activate or deactivate promo codes
    question: How do I turn a batch of promo codes on or off?
  - id: getCouponsCouponCouponnamePromoCodePromocodename
    intent: Get a promo code
    question: How do I look up one promo code for a coupon?
  phrasing_ops: 4
  slug: appcharge-promo-codes-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Rolling Offers API from Appcharge — 2 operation(s) for rolling offers.
  name: Appcharge Rolling Offers API
  phrasing_intents:
  - id: createRollingOffer
    intent: Create a rolling offer
    question: How do I create a rotating offer of products for my game?
  - id: updateRollingOffer
    intent: Update a rolling offer
    question: How do I change the products in an existing rolling offer?
  phrasing_ops: 2
  slug: appcharge-rolling-offers-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Store Refresh Popups API from Appcharge — 2 operation(s) for store refresh popups.
  name: Appcharge Store Refresh Popups API
  phrasing_intents:
  - id: createStoreRefreshPopup
    intent: Create a Store Refresh popup
    question: How do I show a popup when a player refreshes the web store?
  - id: updateStoreRefreshPopup
    intent: Update a Store Refresh popup
    question: Can I change the products shown in a Store Refresh popup?
  phrasing_ops: 2
  slug: appcharge-store-refresh-popups-api
- baseURL: https://api.appcharge.com
  baseurl_source: declared
  description: The Triggered Popups API from Appcharge — 2 operation(s) for triggered popups.
  name: Appcharge Triggered Popups API
  phrasing_intents:
  - id: getStoreRefreshPopup
    intent: Get store refresh popups
    question: How do I fetch the store refresh popup for a specific offer?
  - id: deleteStoreRefreshPopup
    intent: Delete a store refresh popup
    question: How do I remove a store refresh popup?
  phrasing_ops: 2
  slug: appcharge-triggered-popups-api
artifact_total: 123
asyncapis:
- description: Appcharge sends real-time, structured webhook events (Events V2) to a publisher-registered HTTPS endpoint for order lifecycle, web store and game portal interactions, logins, and disputes. Each reques
  name: Appcharge Events (V2) Webhooks
  slug: appcharge-events-asyncapi
- description: ''
  name: Appcharge Webhooks
  slug: appcharge-webhooks
collections:
- collection_type: postman
  name: Appcharge Assets API
  slug: postman-appcharge-assets-api
- collection_type: postman
  name: Appcharge Assets Authentication API
  slug: postman-appcharge-authentication-api
- collection_type: postman
  name: Appcharge Assets Badges API
  slug: postman-appcharge-badges-api
- collection_type: postman
  name: Appcharge Assets Coupons API
  slug: postman-appcharge-coupons-api
- collection_type: postman
  name: Appcharge Assets General API
  slug: postman-appcharge-general-api
- collection_type: postman
  name: Appcharge Assets Localization API
  slug: postman-appcharge-localization-api
- collection_type: postman
  name: Appcharge Assets Offer Designs API
  slug: postman-appcharge-offer-designs-api
- collection_type: postman
  name: Appcharge Assets Offers API
  slug: postman-appcharge-offers-api
- collection_type: postman
  name: Appcharge Assets Orders API
  slug: postman-appcharge-orders-api
- collection_type: postman
  name: Appcharge Assets Personalization API
  slug: postman-appcharge-personalization-api
- collection_type: postman
  name: Appcharge Assets Popups API
  slug: postman-appcharge-popups-api
- collection_type: postman
  name: Appcharge Assets Portal Content API
  slug: postman-appcharge-portal-content-api
- collection_type: postman
  name: Appcharge Assets Products API
  slug: postman-appcharge-products-api
- collection_type: postman
  name: Appcharge Assets Promo Codes API
  slug: postman-appcharge-promo-codes-api
- collection_type: postman
  name: Appcharge Assets Rolling Offers API
  slug: postman-appcharge-rolling-offers-api
- collection_type: postman
  name: Appcharge Assets Store Refresh Popups API
  slug: postman-appcharge-store-refresh-popups-api
- collection_type: postman
  name: Appcharge Assets Triggered Popups API
  slug: postman-appcharge-triggered-popups-api
- collection_type: open
  name: Appcharge Assets API
  slug: open-appcharge-assets-api
- collection_type: open
  name: Appcharge Assets Authentication API
  slug: open-appcharge-authentication-api
- collection_type: open
  name: Appcharge Assets Badges API
  slug: open-appcharge-badges-api
- collection_type: open
  name: Appcharge Assets Coupons API
  slug: open-appcharge-coupons-api
- collection_type: open
  name: Appcharge Assets General API
  slug: open-appcharge-general-api
- collection_type: open
  name: Appcharge Assets Localization API
  slug: open-appcharge-localization-api
- collection_type: open
  name: Appcharge Assets Offer Designs API
  slug: open-appcharge-offer-designs-api
- collection_type: open
  name: Appcharge Assets Offers API
  slug: open-appcharge-offers-api
- collection_type: open
  name: Appcharge Assets Orders API
  slug: open-appcharge-orders-api
- collection_type: open
  name: Appcharge Assets Personalization API
  slug: open-appcharge-personalization-api
- collection_type: open
  name: Appcharge Assets Popups API
  slug: open-appcharge-popups-api
- collection_type: open
  name: Appcharge Assets Portal Content API
  slug: open-appcharge-portal-content-api
- collection_type: open
  name: Appcharge Assets Products API
  slug: open-appcharge-products-api
- collection_type: open
  name: Appcharge Assets Promo Codes API
  slug: open-appcharge-promo-codes-api
- collection_type: open
  name: Appcharge Assets Rolling Offers API
  slug: open-appcharge-rolling-offers-api
- collection_type: open
  name: Appcharge Assets Store Refresh Popups API
  slug: open-appcharge-store-refresh-popups-api
- collection_type: open
  name: Appcharge Assets Triggered Popups API
  slug: open-appcharge-triggered-popups-api
common:
- group: design
  href: https://artifacts.apis.io/appcharge/rules/appcharge-rules.yml
  title: ''
  type: Spectral
  url: rules/appcharge-rules.yml
- group: design
  href: https://artifacts.apis.io/appcharge/json-ld/appcharge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/appcharge-context.jsonld
- group: design
  href: https://artifacts.apis.io/appcharge/vocabulary/appcharge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/appcharge-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/appcharge/asyncapi/appcharge-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/appcharge-webhooks.yml
- group: other
  href: https://artifacts.apis.io/appcharge/a2a/appcharge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/appcharge-a2a.yml
- group: other
  href: https://artifacts.apis.io/appcharge/hosts/appcharge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appcharge-hosts.yml
- group: build
  href: https://artifacts.apis.io/appcharge/integrations/appcharge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/appcharge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/appcharge/vendors/appcharge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appcharge-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.appcharge.com/sdks/payment-links/android/setup
- group: operate
  href: https://artifacts.apis.io/appcharge/rate-limits/appcharge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appcharge-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/appcharge/capabilities/appcharge-capability-edges.yml
  title: Appcharge Business Capability Map
  type: CapabilityMap
  url: capabilities/appcharge-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/appcharge/overview
- group: other
  href: https://artifacts.apis.io/appcharge/privacy/appcharge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appcharge-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/appcharge/deprecation/appcharge-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/appcharge-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/appcharge/compliance/appcharge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/appcharge-compliance.yml
- group: company
  title: ''
  type: Website
  url: https://appcharge.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.appcharge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appcharge.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.appcharge.com/api-reference/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.appcharge.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.appcharge.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Appcharge
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.appcharge.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appcharge.com/tc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appcharge.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/appcharge/authentication/appcharge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appcharge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appcharge/scopes/appcharge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/appcharge-scopes.yml
- group: design
  href: https://artifacts.apis.io/appcharge/conventions/appcharge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appcharge-conventions.yml
- group: design
  href: https://artifacts.apis.io/appcharge/errors/appcharge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appcharge-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/appcharge/rate-limits/appcharge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appcharge-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/appcharge/lifecycle/appcharge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appcharge-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://appcharge.instatus.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.appcharge.com/api-reference/versioning-policy
- group: operate
  href: https://artifacts.apis.io/appcharge/changelog/appcharge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appcharge-changelog.yml
- group: start
  href: https://artifacts.apis.io/appcharge/sandbox/appcharge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/appcharge-sandbox.yml
- group: build
  href: https://artifacts.apis.io/appcharge/packages/appcharge-packages.yml
  title: ''
  type: Packages
  url: packages/appcharge-packages.yml
- group: build
  href: https://artifacts.apis.io/appcharge/packages/appcharge-packages.yml
  title: ''
  type: SDKs
  url: packages/appcharge-packages.yml
- group: design
  href: https://artifacts.apis.io/appcharge/components/appcharge-components.yml
  title: ''
  type: Components
  url: components/appcharge-components.yml
- group: design
  href: https://artifacts.apis.io/appcharge/data-model/appcharge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appcharge-data-model.yml
- group: agent
  href: https://artifacts.apis.io/appcharge/mcp/appcharge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/appcharge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/appcharge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/appcharge/llms/appcharge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appcharge-llms.txt
- group: other
  href: https://artifacts.apis.io/appcharge/overlays/appcharge-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appcharge-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/appcharge/well-known/appcharge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appcharge-well-known.yml
- group: docs
  href: https://artifacts.apis.io/appcharge/asyncapi/appcharge-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/appcharge-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/appcharge/asyncapi/appcharge-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/appcharge-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/appcharge/conformance/appcharge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appcharge-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.appcharge.com/merchant-of-record/security/about-security-at-appcharge
- group: auth
  href: https://artifacts.apis.io/appcharge/security/appcharge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/appcharge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/appcharge/security/appcharge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appcharge-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.appcharge.com/merchant-of-record/security/about-security-at-appcharge
- group: auth
  href: https://artifacts.apis.io/appcharge/security/appcharge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appcharge-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/appcharge/agentic-access/appcharge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appcharge-agentic-access.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appcharge/appcharge-skills
coverage:
  checked: '2026-12-13'
  detail: Provider documentation is public but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec could be found.
  evidence:
  - status: 200
    url: https://docs.appcharge.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Appcharge is a monetization and payments platform (merchant of record) for mobile game publishers. It lets studios sell in-game offers direct-to-consumer outside the app stores through a hosted web store, a mobile Checkout SDK, and Payment Links — covering checkout sessions, price localization, coupons and promo codes, refunds, web-store offers (bundles, daily bonuses, rolling/special offers, progress bars, reward calendars, triggered popups), offer components, game-portal content, media assets, translations, financial and analytics reporting, and player personalization/authentication callbacks. The REST API authenticates with an x-publisher-token API-key header; webhooks and Appcharge-to-publisher callbacks are HMAC-SHA256 signed with a replay window; and a hosted MCP server exposes agent access over OAuth 2.0 (authorization_code + PKCE).
image: https://appcharge.com/sharing-whatsapp.png
json_schemas:
- name: AssetResponse
  property_count: 6
  slug: appcharge-asset-response
- name: AssetUpdate
  property_count: 4
  slug: appcharge-asset-update
- name: Upload via File
  property_count: 3
  slug: appcharge-asset-upload-via-file
- name: Upload via URL
  property_count: 3
  slug: appcharge-asset-upload-via-url
- name: CheckoutSessionRequest
  property_count: 9
  slug: appcharge-checkout-session-request
- name: CheckoutSessionResponse
  property_count: 4
  slug: appcharge-checkout-session-response
- name: ContentItem
  property_count: 17
  slug: appcharge-content-item
- name: CouponResponse
  property_count: 9
  slug: appcharge-coupon-response
- name: CreateContentRequest
  property_count: 14
  slug: appcharge-create-content-request
- name: CreateCouponRequest
  property_count: 9
  slug: appcharge-create-coupon-request
- name: CreateOfferDto
  property_count: 14
  slug: appcharge-create-offer-dto
- name: CreatePopupDto
  property_count: 13
  slug: appcharge-create-popup-dto
- name: CreatePromoCodesRequest
  property_count: 1
  slug: appcharge-create-promo-codes-request
- name: CreateRollingOfferDto
  property_count: 10
  slug: appcharge-create-rolling-offer-dto
- name: CreateStoreRefreshPopupDto
  property_count: 19
  slug: appcharge-create-store-refresh-popup-dto
- name: Emblem Badge
  property_count: 5
  slug: appcharge-emblem-badge-response
- name: Emblem Badge
  property_count: 4
  slug: appcharge-emblem-badge-update
- name: GetAllAssetsResponse
  property_count: 1
  slug: appcharge-get-all-assets-response
- name: GetAllBadgesResponse
  property_count: 1
  slug: appcharge-get-all-badges-response
- name: GetAllOfferDesignsResponse
  property_count: 0
  slug: appcharge-get-all-offer-designs-response
- name: GetAllProductResponse
  property_count: 1
  slug: appcharge-get-all-product-response
- name: GetContentResponse
  property_count: 1
  slug: appcharge-get-content-response
- name: GetContentTranslationsResponse
  property_count: 1
  slug: appcharge-get-content-translations-response
- name: GetOffersResponse
  property_count: 3
  slug: appcharge-get-offers-response
- name: ListPromoCodesResponse
  property_count: 6
  slug: appcharge-list-promo-codes-response
- name: LocalizedPricePointLookupResponse
  property_count: 2
  slug: appcharge-localized-price-point-lookup-response
- name: OfferDtoResponse
  property_count: 18
  slug: appcharge-offer-dto-response
- name: PlayerOrderReportRequest
  property_count: 37
  slug: appcharge-player-order-report-request
- name: PlayerOrderReportSuccess
  property_count: 1
  slug: appcharge-player-order-report-success
- name: PopupDtoResponse
  property_count: 18
  slug: appcharge-popup-dto-response
- name: Post Purchase Popup Design
  property_count: 6
  slug: appcharge-post-purchase-popup-design-create
- name: Post Purchase Popup Design
  property_count: 8
  slug: appcharge-post-purchase-popup-design-response
- name: Post Purchase Popup Design
  property_count: 6
  slug: appcharge-post-purchase-popup-design-update
- name: PricePointDetailed
  property_count: 3
  slug: appcharge-price-point-detailed
- name: PricePoint
  property_count: 3
  slug: appcharge-price-point
- name: ProductCreate
  property_count: 10
  slug: appcharge-product-create
- name: ProductResponse
  property_count: 12
  slug: appcharge-product-response
- name: ProductUpdate
  property_count: 9
  slug: appcharge-product-update
- name: PromoCodeActivationRequest
  property_count: 2
  slug: appcharge-promo-code-activation-request
- name: PromoCodeActivationResponse
  property_count: 1
  slug: appcharge-promo-code-activation-response
- name: PromoCodeResponse
  property_count: 6
  slug: appcharge-promo-code-response
- name: PromoCodesResponse
  property_count: 1
  slug: appcharge-promo-codes-response
- name: Ribbon Badge
  property_count: 7
  slug: appcharge-ribbon-badge-create
- name: Ribbon Badge
  property_count: 8
  slug: appcharge-ribbon-badge-response
- name: Ribbon Badge
  property_count: 7
  slug: appcharge-ribbon-badge-update
- name: RollingOfferDtoResponse
  property_count: 12
  slug: appcharge-rolling-offer-dto-response
- name: StoreRefreshPopupDtoResponse
  property_count: 20
  slug: appcharge-store-refresh-popup-dto-response
- name: Transaction
  property_count: 8
  slug: appcharge-transaction
- name: TranslationRequest
  property_count: 7
  slug: appcharge-translation-request
- name: TranslationResponse
  property_count: 7
  slug: appcharge-translation-response
- name: UpdateContentRequest
  property_count: 14
  slug: appcharge-update-content-request
- name: UpdateCouponRequest
  property_count: 7
  slug: appcharge-update-coupon-request
- name: UpdateOfferDto
  property_count: 13
  slug: appcharge-update-offer-dto
- name: UpdateRollingOfferDto
  property_count: 10
  slug: appcharge-update-rolling-offer-dto
- name: UpdateStoreRefreshPopupDto
  property_count: 18
  slug: appcharge-update-store-refresh-popup-dto
- name: UpsertContentTranslationRequest
  property_count: 6
  slug: appcharge-upsert-content-translation-request
jsonld:
- class_count: 90
  name: Appcharge Context
  property_count: 201
  slug: appcharge-context
layout: provider
mcp_servers:
- description: Appcharge ships an official hosted MCP server. It is declared in the public appcharge-skills repo (.mcp.json) and advertised by the Claude/Cursor plugin manifests. The endpoint is live (returns 401 "M
  name: Appcharge MCP Server
  slug: appcharge
modified: '2026-07-18'
name: Appcharge
nav: Providers
network: true
overview: 'Appcharge publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Assets API, Authentication API, Badges API, and 14 more. Tagged areas include Company, Payments, Monetization, Merchant of Record, and Mobile Games.


  The Appcharge catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Appcharge''s developer surface includes getting-started guide, documentation, API reference, support, engineering blog, signup flow, authentication, and 47 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 1
  name: Appcharge Rate Limits
  slug: appcharge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Appcharge API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 6
    warn: 9
  slug: appcharge-rules
scopes:
- name: Appcharge Scopes
  scope_count: 2
  slug: appcharge-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 19.5
      score: 46.8
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 64.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.88
  coverage:
    artifact_dirs: 49
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 80.8
    developer_ergonomics: 77.9
    discoverability: 75.0
    operational_transparency: 71.4
  previous_composite: 72.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 46.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/appcharge/appcharge-2026-07-25T200716.png
security:
- kind: authentication
  name: Appcharge Authentication
  slug: appcharge-authentication
  summary_line: apiKey/oauth2/mutualTLS/hmac-signature · 4 schemes
- kind: domain-security
  name: Appcharge Domain Security
  slug: appcharge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Appcharge Vulnerability Disclosure
  slug: appcharge-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Appcharge Trust Center
  slug: appcharge-trust-center
  summary_line: PCI DSS Level 1, SOC 2 Type II
skill_count: 4
skills:
- name: authenticate-player-callback
  slug: appcharge-authenticate-player-callback
  url: https://artifacts.apis.io/appcharge/skills/appcharge-authenticate-player-callback.md
- name: grant-award-callback
  slug: appcharge-grant-award-callback
  url: https://artifacts.apis.io/appcharge/skills/appcharge-grant-award-callback.md
- name: initiate-game-auth-callback
  slug: appcharge-initiate-game-auth-callback
  url: https://artifacts.apis.io/appcharge/skills/appcharge-initiate-game-auth-callback.md
- name: personalize-webstore-callback
  slug: appcharge-personalize-webstore-callback
  url: https://artifacts.apis.io/appcharge/skills/appcharge-personalize-webstore-callback.md
slug: appcharge
tags:
- Company
- Payments
- Monetization
- Merchant of Record
- Mobile Games
- Gaming
- Checkout
- In-Game Purchases
- Web Store
- E-Commerce
website: https://appcharge.com/
---
