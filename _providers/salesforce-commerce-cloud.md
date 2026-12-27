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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 234
  human_in_the_loop: 6
  name: Salesforce Commerce Cloud Agentic Access
  operation_count: 383
  slug: salesforce-commerce-cloud-agentic-access
  summary_line: 383 operations · 234 acting · 6 human-in-the-loop
api_count: 26
apis:
- description: Modern REST API family for B2C Commerce Cloud built on a unified RAML specification, organized into Shopper, Data, and Admin APIs for headless commerce. Authentication uses OAuth 2.0 via Salesforce Ac
  name: Salesforce Commerce API (SCAPI)
  slug: scapi
- description: 'Legacy REST API for B2C Commerce Cloud, organized into Shop API, Data API, and Meta API. Authentication uses OAuth 2.0 via Salesforce Account Manager. OCAPI is deprecated for new projects in favor of '
  name: Open Commerce API (OCAPI)
  slug: ocapi
- baseURL: https://<short-code>.api.commercecloud.salesforce.com
  baseurl_source: declared
  description: The Shopper API from Salesforce Commerce Cloud — 9 operation(s) for shopper.
  name: Salesforce Commerce Cloud Shopper API
  phrasing_intents:
  - id: getSlasToken
    intent: Get a shopper login access token
    question: How do I get an OAuth 2.0 access token for the Shopper Login and API Access Service?
  - id: getProducts
    intent: Get several products by ID
    question: How do I fetch product details for a list of product IDs?
  - id: getProduct
    intent: Get a product
    question: How do I get the details of one product by its ID?
  - id: productSearch
    intent: Search products
    question: How do I search products by keyword?
  - id: createBasket
    intent: Create a shopper basket
    question: How do I create an empty basket for a shopper to add items to?
  - id: getBasket
    intent: Get a shopper basket
    question: How do I view the items in a shopper's basket?
  - id: deleteBasket
    intent: Delete a shopper basket
    question: How do I clear a shopper's basket?
  - id: addItemsToBasket
    intent: Add items to a basket
    question: How do I add products to a shopper's basket?
  phrasing_ops: 10
  slug: salesforce-commerce-cloud-shopper-api
- baseURL: https://{shortCode}.api.commercecloud.salesforce.com
  baseurl_source: declared
  description: The Tenants API from Salesforce Commerce Cloud — 8 operation(s) for tenants.
  name: Salesforce Commerce Cloud Tenants API
  slug: salesforce-commerce-cloud-tenants-api
- baseURL: https://{shortCode}.api.commercecloud.salesforce.com
  baseurl_source: declared
  description: The Turnstile API from Salesforce Commerce Cloud — 2 operation(s) for turnstile.
  name: Salesforce Commerce Cloud Turnstile API
  slug: salesforce-commerce-cloud-turnstile-api
- baseURL: https://{shortCode}.api.commercecloud.salesforce.com
  baseurl_source: declared
  description: The Organizations API from Salesforce Commerce Cloud, for organizations.
  name: Salesforce Commerce Cloud Organizations API
  slug: salesforce-commerce-cloud-organizations-api
artifact_total: 140
collections:
- collection_type: open
  name: Salesforce Commerce API (SCAPI) - Subset Shopper API
  slug: open-salesforce-commerce-cloud-shopper-api
- collection_type: open
  name: Salesforce Commerce API (SCAPI) - Shopper Subset
  slug: open-salesforce-commerce-cloud
common:
- group: other
  href: https://artifacts.apis.io/salesforce-commerce-cloud/capabilities/salesforce-commerce-cloud-capability-edges.yml
  title: Salesforce Commerce Cloud Business Capability Map
  type: X-CapabilityMap
  url: capabilities/salesforce-commerce-cloud-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/salesforce-commerce-cloud/rate-limits/salesforce-commerce-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesforce-commerce-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-commerce-cloud/plans/salesforce-commerce-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesforce-commerce-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/rules/salesforce-commerce-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/salesforce-commerce-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/json-ld/salesforce-commerce-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salesforce-commerce-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/vocabulary/salesforce-commerce-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesforce-commerce-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/salesforce-commerce-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/data-model/salesforce-commerce-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesforce-commerce-cloud-data-model.yml
- group: build
  href: https://artifacts.apis.io/salesforce-commerce-cloud/cli/salesforce-commerce-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/salesforce-commerce-cloud-cli.yml
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/conventions/salesforce-commerce-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salesforce-commerce-cloud-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/lifecycle/salesforce-commerce-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salesforce-commerce-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/errors/salesforce-commerce-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesforce-commerce-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salesforce-commerce-cloud/conformance/salesforce-commerce-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesforce-commerce-cloud-conformance.yml
- group: other
  href: https://artifacts.apis.io/salesforce-commerce-cloud/overlays/salesforce-commerce-cloud-shopper-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salesforce-commerce-cloud-shopper-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/salesforce-commerce-cloud/llms/salesforce-commerce-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salesforce-commerce-cloud-llms.txt
- group: build
  href: https://artifacts.apis.io/salesforce-commerce-cloud/mcp/salesforce-commerce-cloud-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/salesforce-commerce-cloud-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/salesforce-commerce-cloud/mcp/salesforce-commerce-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/salesforce-commerce-cloud-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salesforce-commerce-cloud/well-known/salesforce-commerce-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salesforce-commerce-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/salesforce-commerce-cloud/hosts/salesforce-commerce-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salesforce-commerce-cloud-hosts.yml
- group: build
  href: https://artifacts.apis.io/salesforce-commerce-cloud/integrations/salesforce-commerce-cloud-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/salesforce-commerce-cloud-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/salesforce-commerce-cloud/vendors/salesforce-commerce-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salesforce-commerce-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/salesforce-commerce-cloud/packages/salesforce-commerce-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/salesforce-commerce-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/salesforce-commerce-cloud/packages/salesforce-commerce-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/salesforce-commerce-cloud-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.salesforce.com/
- group: auth
  title: ''
  type: Security
  url: https://admin.salesforce.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: start
  title: ''
  type: Login
  url: https://iis.digital.salesforce.com/services/auth/login
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: auth
  href: https://artifacts.apis.io/salesforce-commerce-cloud/scopes/salesforce-commerce-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesforce-commerce-cloud-scopes.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: agent
  href: https://artifacts.apis.io/salesforce-commerce-cloud/agentic-access/salesforce-commerce-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesforce-commerce-cloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-commerce-cloud/security/salesforce-commerce-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salesforce-commerce-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-commerce-cloud/security/salesforce-commerce-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesforce-commerce-cloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-commerce-cloud/authentication/salesforce-commerce-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesforce-commerce-cloud-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/commercecloud-demandware
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/products/commerce-cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs/commerce
- group: docs
  title: ''
  type: API Documentation
  url: https://developer.salesforce.com/docs/commerce/commerce-api/overview
- group: other
  title: ''
  type: API Explorer
  url: https://api-explorer.commercecloud.salesforce.com
- group: build
  title: ''
  type: PostmanCollection
  url: https://www.postman.com/salesforce-developers/salesforce-developers/documentation/1qkzgik/salesforce-commerce-b2c
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/commerce/pricing/
- group: start
  title: ''
  type: Signup
  url: https://developer.salesforce.com/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SalesforceCommerceCloud
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/s/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/SalesforceCommerceCloud/b2c-developer-tooling
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs/feed
- group: docs
  title: ''
  type: APIReference
  url: https://developer.salesforce.com/docs/commerce/commerce-api/references
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/
created: '2026-05-11'
description: 'Salesforce Commerce Cloud (formerly Demandware) is an enterprise commerce platform supporting B2C and B2B storefronts, order management, product content, and headless commerce experiences. Commerce Cloud exposes two REST API products: the legacy Open Commerce API (OCAPI) and the modern Salesforce Commerce API (SCAPI), a unified RAML-defined API family built for headless commerce. SCAPI uses OAuth 2.0 via Salesforce Account Manager and groups APIs into Shopper, Data, and Admin tiers.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salesforce-commerce-cloud.png
json_schemas:
- name: AvailabilityResult
  property_count: 3
  slug: salesforce-commerce-cloud-availability-result
- name: Basket
  property_count: 32
  slug: salesforce-commerce-cloud-basket
- name: Campaign
  property_count: 10
  slug: salesforce-commerce-cloud-campaign
- name: Catalog
  property_count: 12
  slug: salesforce-commerce-cloud-catalog
- name: CategoryProductAssignment
  property_count: 9
  slug: salesforce-commerce-cloud-category-product-assignment
- name: Category
  property_count: 17
  slug: salesforce-commerce-cloud-category
- name: CertificateRequest
  property_count: 8
  slug: salesforce-commerce-cloud-certificate-request
- name: ClientRequest
  property_count: 11
  slug: salesforce-commerce-cloud-client-request
- name: Client
  property_count: 11
  slug: salesforce-commerce-cloud-client
- name: Component
  property_count: 12
  slug: salesforce-commerce-cloud-component
- name: ConsentSubscriptionBulkRequest
  property_count: 1
  slug: salesforce-commerce-cloud-consent-subscription-bulk-request
- name: ContentFolder
  property_count: 8
  slug: salesforce-commerce-cloud-content-folder
- name: Content
  property_count: 6
  slug: salesforce-commerce-cloud-content
- name: CouponCodeRedemptionRequest
  property_count: 3
  slug: salesforce-commerce-cloud-coupon-code-redemption-request
- name: CouponCodes
  property_count: 4
  slug: salesforce-commerce-cloud-coupon-codes
- name: CouponMultiCodesRequest
  property_count: 1
  slug: salesforce-commerce-cloud-coupon-multi-codes-request
- name: CouponRedemptionSearchResult
  property_count: 6
  slug: salesforce-commerce-cloud-coupon-redemption-search-result
- name: Coupon
  property_count: 12
  slug: salesforce-commerce-cloud-coupon
- name: CreateOrderRequest
  property_count: 13
  slug: salesforce-commerce-cloud-create-order-request
- name: CustomerAddress
  property_count: 22
  slug: salesforce-commerce-cloud-customer-address
- name: CustomerGroupResult
  property_count: 4
  slug: salesforce-commerce-cloud-customer-group-result
- name: CustomerGroupSearchResult
  property_count: 6
  slug: salesforce-commerce-cloud-customer-group-search-result
- name: CustomerPaymentInstrument
  property_count: 8
  slug: salesforce-commerce-cloud-customer-payment-instrument
- name: CustomerProductListItem
  property_count: 8
  slug: salesforce-commerce-cloud-customer-product-list-item
- name: CustomerProductList
  property_count: 15
  slug: salesforce-commerce-cloud-customer-product-list
- name: Customer
  property_count: 26
  slug: salesforce-commerce-cloud-customer
- name: CustomerSearchResult
  property_count: 6
  slug: salesforce-commerce-cloud-customer-search-result
- name: DiscountRule
  property_count: 5
  slug: salesforce-commerce-cloud-discount-rule
- name: ExecutionJobStatusResult
  property_count: 10
  slug: salesforce-commerce-cloud-execution-job-status-result
- name: GiftCertificate
  property_count: 15
  slug: salesforce-commerce-cloud-gift-certificate
- name: GiftCertificateSearchResult
  property_count: 6
  slug: salesforce-commerce-cloud-gift-certificate-search-result
- name: IdentityProviderResponse
  property_count: 16
  slug: salesforce-commerce-cloud-identity-provider-response
- name: IdentityProvider
  property_count: 17
  slug: salesforce-commerce-cloud-identity-provider
- name: LoginRequest
  property_count: 8
  slug: salesforce-commerce-cloud-login-request
- name: LogpushCreateRequest
  property_count: 7
  slug: salesforce-commerce-cloud-logpush-create-request
- name: MRTRulesetPatchRequest
  property_count: 4
  slug: salesforce-commerce-cloud-mrtruleset-patch-request
- name: MtlsCertificateRequest
  property_count: 3
  slug: salesforce-commerce-cloud-mtls-certificate-request
- name: OmsCancelOrderRequest
  property_count: 2
  slug: salesforce-commerce-cloud-oms-cancel-order-request
- name: OmsMetaData
  property_count: 2
  slug: salesforce-commerce-cloud-oms-meta-data
- name: OmsStatusEventRequest
  property_count: 3
  slug: salesforce-commerce-cloud-oms-status-event-request
- name: OrderAddress
  property_count: 19
  slug: salesforce-commerce-cloud-order-address
- name: OrderLookupRequest
  property_count: 4
  slug: salesforce-commerce-cloud-order-lookup-request
- name: OrderPaymentInstrumentRequest
  property_count: 7
  slug: salesforce-commerce-cloud-order-payment-instrument-request
- name: Order
  property_count: 48
  slug: salesforce-commerce-cloud-order
- name: OrderUpdateRequest
  property_count: 0
  slug: salesforce-commerce-cloud-order-update-request
- name: Page
  property_count: 14
  slug: salesforce-commerce-cloud-page
- name: PasswordActionTemplate
  property_count: 8
  slug: salesforce-commerce-cloud-password-action-template
- name: PasswordlessLoginRequest
  property_count: 11
  slug: salesforce-commerce-cloud-passwordless-login-request
- name: PaymentConfiguration
  property_count: 3
  slug: salesforce-commerce-cloud-payment-configuration
- name: PaymentInstrumentBalanceRequest
  property_count: 3
  slug: salesforce-commerce-cloud-payment-instrument-balance-request
- name: PaymentInstrumentBalanceResponse
  property_count: 2
  slug: salesforce-commerce-cloud-payment-instrument-balance-response
- name: PaymentInstrumentUpdateRequest
  property_count: 0
  slug: salesforce-commerce-cloud-payment-instrument-update-request
- name: PaymentTransactionUpdateRequest
  property_count: 0
  slug: salesforce-commerce-cloud-payment-transaction-update-request
- name: PriceAdjustmentRequest
  property_count: 6
  slug: salesforce-commerce-cloud-price-adjustment-request
- name: PriceAdjustment
  property_count: 12
  slug: salesforce-commerce-cloud-price-adjustment
- name: PricesResult
  property_count: 10
  slug: salesforce-commerce-cloud-prices-result
- name: ProductImages
  property_count: 2
  slug: salesforce-commerce-cloud-product-images
- name: ProductOption
  property_count: 10
  slug: salesforce-commerce-cloud-product-option
- name: ProductResult
  property_count: 3
  slug: salesforce-commerce-cloud-product-result
- name: Product
  property_count: 49
  slug: salesforce-commerce-cloud-product
- name: ProductSearchResult
  property_count: 14
  slug: salesforce-commerce-cloud-product-search-result
- name: PromotionCampaignAssignmentRequest
  property_count: 11
  slug: salesforce-commerce-cloud-promotion-campaign-assignment-request
- name: PromotionCampaignAssignmentResult
  property_count: 3
  slug: salesforce-commerce-cloud-promotion-campaign-assignment-result
- name: PromotionCampaignAssignment
  property_count: 13
  slug: salesforce-commerce-cloud-promotion-campaign-assignment
- name: PromotionCampaignAssignmentUpdate
  property_count: 11
  slug: salesforce-commerce-cloud-promotion-campaign-assignment-update
- name: PromotionCompatibility
  property_count: 4
  slug: salesforce-commerce-cloud-promotion-compatibility
- name: PromotionResult
  property_count: 3
  slug: salesforce-commerce-cloud-promotion-result
- name: Promotion
  property_count: 12
  slug: salesforce-commerce-cloud-promotion
- name: PromotionSearchResult
  property_count: 6
  slug: salesforce-commerce-cloud-promotion-search-result
- name: PromotionsResult
  property_count: 2
  slug: salesforce-commerce-cloud-promotions-result
- name: PublicProductList
  property_count: 12
  slug: salesforce-commerce-cloud-public-product-list
- name: QualifierResolveRequest
  property_count: 3
  slug: salesforce-commerce-cloud-qualifier-resolve-request
- name: QualifierResolveResponse
  property_count: 4
  slug: salesforce-commerce-cloud-qualifier-resolve-response
- name: RateLimitingRulesPatchRequest
  property_count: 10
  slug: salesforce-commerce-cloud-rate-limiting-rules-patch-request
- name: RateLimitingRulesPostRequest
  property_count: 10
  slug: salesforce-commerce-cloud-rate-limiting-rules-post-request
- name: RuleRequest
  property_count: 6
  slug: salesforce-commerce-cloud-rule-request
- name: Rule
  property_count: 7
  slug: salesforce-commerce-cloud-rule
- name: SearchRequest
  property_count: 4
  slug: salesforce-commerce-cloud-search-request
- name: SessionBridgeTokenRequest
  property_count: 11
  slug: salesforce-commerce-cloud-session-bridge-token-request
- name: Shipment
  property_count: 19
  slug: salesforce-commerce-cloud-shipment
- name: ShippingMethod
  property_count: 8
  slug: salesforce-commerce-cloud-shipping-method
- name: ShopperContext
  property_count: 8
  slug: salesforce-commerce-cloud-shopper-context
- name: StoreResult
  property_count: 3
  slug: salesforce-commerce-cloud-store-result
- name: Stores
  property_count: 4
  slug: salesforce-commerce-cloud-stores
- name: SuggestionResult
  property_count: 8
  slug: salesforce-commerce-cloud-suggestion-result
- name: Tenant
  property_count: 10
  slug: salesforce-commerce-cloud-tenant
- name: TokenRequest
  property_count: 9
  slug: salesforce-commerce-cloud-token-request
- name: TokenResponse
  property_count: 12
  slug: salesforce-commerce-cloud-token-response
- name: TrustedAgentTokenRequest
  property_count: 10
  slug: salesforce-commerce-cloud-trusted-agent-token-request
- name: TurnstileWidgetCreateRequest
  property_count: 3
  slug: salesforce-commerce-cloud-turnstile-widget-create-request
- name: TurnstileWidgetEnvelope
  property_count: 1
  slug: salesforce-commerce-cloud-turnstile-widget-envelope
- name: TurnstileWidgetUpdateRequest
  property_count: 2
  slug: salesforce-commerce-cloud-turnstile-widget-update-request
- name: TurnstileWidgetsEnvelope
  property_count: 1
  slug: salesforce-commerce-cloud-turnstile-widgets-envelope
- name: UnassignedProductSearchRequest
  property_count: 6
  slug: salesforce-commerce-cloud-unassigned-product-search-request
- name: UrlMapping
  property_count: 11
  slug: salesforce-commerce-cloud-url-mapping
- name: Variant
  property_count: 12
  slug: salesforce-commerce-cloud-variant
- name: VariationAttribute
  property_count: 9
  slug: salesforce-commerce-cloud-variation-attribute
- name: VariationAttributeValue
  property_count: 7
  slug: salesforce-commerce-cloud-variation-attribute-value
jsonld:
- class_count: 120
  name: Salesforce Commerce Cloud Context
  property_count: 343
  slug: salesforce-commerce-cloud-context
layout: provider
mcp_servers:
- description: Remote MCP server at {shortCode}.api.commercecloud.salesforce.com requiring OAuth.
  name: Salesforce Commerce Cloud MCP
  slug: salesforce-commerce-cloud-mcp
modified: '2026-11-25'
name: Salesforce Commerce Cloud
nav: Providers
network: true
overview: 'Salesforce Commerce Cloud publishes 26 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Shopper API, Tenants API, Turnstile API, and 3 more. Tagged areas include Commerce, E-Commerce, Headless Commerce, Salesforce, and B2C Commerce.


  The Salesforce Commerce Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Salesforce Commerce Cloud''s developer surface includes CLI, authentication, documentation, pricing, signup flow, support, engineering blog, and 44 more developer resources.'
plans:
- name: Salesforce Commerce Cloud Plans Pricing
  plan_count: 2
  slug: salesforce-commerce-cloud-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Salesforce Commerce Cloud Rate Limits
  slug: salesforce-commerce-cloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Salesforce Commerce Cloud API Rules
  rule_count: 71
  severity_counts:
    error: 45
    hint: 0
    info: 9
    warn: 17
  slug: salesforce-commerce-cloud-rules
scopes:
- name: Salesforce Commerce Cloud Scopes
  scope_count: 52
  slug: salesforce-commerce-cloud-scopes
  summary_line: 52 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.09
  coverage:
    artifact_dirs: 37
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 71.4
    discoverability: 76.7
    operational_transparency: 40.5
  previous_composite: 64.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/salesforce-commerce-cloud/salesforce-commerce-cloud-2026-06-20T193346.png
security:
- kind: authentication
  name: Salesforce Commerce Cloud Authentication
  slug: salesforce-commerce-cloud-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Salesforce Commerce Cloud Domain Security
  slug: salesforce-commerce-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Salesforce Commerce Cloud Vulnerability Disclosure
  slug: salesforce-commerce-cloud-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 60
skills:
- name: api-client-development
  slug: api-client-development
- name: b2c-am
  slug: b2c-am
- name: b2c-bm-users-roles
  slug: b2c-bm-users-roles
- name: b2c-business-manager-extensions
  slug: b2c-business-manager-extensions
- name: b2c-cap
  slug: b2c-cap
- name: b2c-cip
  slug: b2c-cip
- name: b2c-code
  slug: b2c-code
- name: b2c-config
  slug: b2c-config
- name: b2c-content
  slug: b2c-content
- name: b2c-controllers
  slug: b2c-controllers
- name: b2c-custom-api-development
  slug: b2c-custom-api-development
- name: b2c-custom-caches
  slug: b2c-custom-caches
- name: b2c-custom-job-steps
  slug: b2c-custom-job-steps
- name: b2c-custom-objects
  slug: b2c-custom-objects
- name: b2c-debug
  slug: b2c-debug
- name: b2c-docs
  slug: b2c-docs
- name: b2c-ecdn
  slug: b2c-ecdn
- name: b2c-forms
  slug: b2c-forms
- name: b2c-hooks
  slug: b2c-hooks
- name: b2c-isml
  slug: b2c-isml
- name: b2c-job
  slug: b2c-job
- name: b2c-localization
  slug: b2c-localization
- name: b2c-logging
  slug: b2c-logging
- name: b2c-logs
  slug: b2c-logs
slug: salesforce-commerce-cloud
tags:
- Commerce
- E-Commerce
- Headless Commerce
- Salesforce
- B2C Commerce
- B2B Commerce
- Demandware
website: https://www.salesforce.com/products/commerce-cloud/
---
