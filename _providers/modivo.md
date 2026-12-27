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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: The GraphQL endpoint that powers the MODIVO storefront and mobile applications, exposed at https://modivo.pl/graphql with introspection left open to anonymous callers. The schema carries 770 types, 11
  name: MODIVO Storefront GraphQL API
  slug: modivo-storefront-graphql-api
- description: MODIVO's third-party marketplace runs on a Mirakl tenant at modivo.mirakl.net. Sellers automate offers, stock, prices, orders and tracking numbers through the standard Mirakl Marketplace Seller API on
  name: MODIVO Marketplace Seller API (Mirakl)
  slug: modivo-marketplace-seller-api-mirakl
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface which provides product renders information for products.
  name: MODIVO Catalog Product Render List V1 API
  slug: modivo-catalogproductrenderlistv1-api
- baseURL: https://eobuwie.com.pl/rest/all
  baseurl_source: contract
  description: The chatbotOrderRestApiOrderRestApiServiceV1 API from MODIVO — 2 operation(s) for chatbotorderrestapiorderrestapiservicev1.
  name: MODIVO Chatbot Order Rest API Order Rest API Service V1 API
  slug: modivo-chatbotorderrestapiorderrestapiservicev1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface for managing guest payment information
  name: MODIVO Checkout Guest Payment Information Management V1 API
  slug: modivo-checkoutguestpaymentinformationmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface for managing guest shipping address information
  name: MODIVO Checkout Guest Shipping Information Management V1 API
  slug: modivo-checkoutguestshippinginformationmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface for guest quote totals calculation
  name: MODIVO Checkout Guest Totals Information Management V1 API
  slug: modivo-checkoutguesttotalsinformationmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface for managing customers accounts.
  name: MODIVO Customer Account Management V1 API
  slug: modivo-customeraccountmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Country information acquirer interface
  name: MODIVO Directory Country Information Acquirer V1 API
  slug: modivo-directorycountryinformationacquirerv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Currency information acquirer interface
  name: MODIVO Directory Currency Information Acquirer V1 API
  slug: modivo-directorycurrencyinformationacquirerv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface HttpServiceInterface
  name: MODIVO Eob JWT HTTP Service V1 API
  slug: modivo-eobjwthttpservicev1-api
- baseURL: https://eobuwie.com.pl/rest/all
  baseurl_source: contract
  description: The eobMyReturnsWebhookWebhookV1 API from MODIVO — 1 operation(s) for eobmyreturnswebhookwebhookv1.
  name: MODIVO Eob My Returns Webhook V1 API
  slug: modivo-eobmyreturnswebhookwebhookv1-api
- baseURL: https://eobuwie.com.pl/rest/all
  baseurl_source: contract
  description: The eobPlaceOrderOrderManagementV1 API from MODIVO — 1 operation(s) for eobplaceorderordermanagementv1.
  name: MODIVO Eob Place Order Management V1 API
  slug: modivo-eobplaceorderordermanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: The eobTrustmateIntegrationDisplayApiV1 API from MODIVO — 1 operation(s) for eobtrustmateintegrationdisplayapiv1.
  name: MODIVO Eob Trustmate Integration Display API V1 API
  slug: modivo-eobtrustmateintegrationdisplayapiv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface GuestCartRepositoryInterface
  name: MODIVO Gift Message Guest Cart Repository V1 API
  slug: modivo-giftmessageguestcartrepositoryv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface GuestItemRepositoryInterface
  name: MODIVO Gift Message Guest Item Repository V1 API
  slug: modivo-giftmessageguestitemrepositoryv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface providing token generation for Admins
  name: MODIVO Integration Admin Token Service V1 API
  slug: modivo-integrationadmintokenservicev1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface providing token generation for Customers
  name: MODIVO Integration Customer Token Service V1 API
  slug: modivo-integrationcustomertokenservicev1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: 'Get Pickup Locations filtered by provided Search Request. Pickup Location entities are Immutable object and can not be changed after creation. All modification of Pickup Location must be done through '
  name: MODIVO Inventory In Store Pickup API Get Pickup Locations V1 API
  slug: modivo-inventoryinstorepickupapigetpickuplocationsv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: The marketplacePlaceOrderOrderManagementV1 API from MODIVO — 1 operation(s) for marketplaceplaceorderordermanagementv1.
  name: MODIVO Marketplace Place Order Management V1 API
  slug: modivo-marketplaceplaceorderordermanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: The modivoMyReturnsWebhookWebhookV1 API from MODIVO — 1 operation(s) for modivomyreturnswebhookwebhookv1.
  name: MODIVO My Returns Webhook V1 API
  slug: modivo-modivomyreturnswebhookwebhookv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: The paymentServicesPaypalCompleteOrderV1 API from MODIVO — 1 operation(s) for paymentservicespaypalcompleteorderv1.
  name: MODIVO Payment Services Paypal Complete Order V1 API
  slug: modivo-paymentservicespaypalcompleteorderv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: The paymentServicesPaypalPaymentConfigRequestV1 API from MODIVO — 5 operation(s) for paymentservicespaypalpaymentconfigrequestv1.
  name: MODIVO Payment Services Paypal Payment Config Request V1 API
  slug: modivo-paymentservicespaypalpaymentconfigrequestv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: An interface for the REST WebAPI request to create an order
  name: MODIVO Payment Services Paypal Payment Order Request V1 API
  slug: modivo-paymentservicespaypalpaymentorderrequestv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: An interface for the REST WebAPI to get payment sdk urls
  name: MODIVO Payment Services Paypal Payment SDK Request V1 API
  slug: modivo-paymentservicespaypalpaymentsdkrequestv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface AuthInterface
  name: MODIVO Pay Pal Braintree Auth V1 API
  slug: modivo-paypalbraintreeauthv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Billing address management interface for guest carts.
  name: MODIVO Quote Guest Billing Address Management V1 API
  slug: modivo-quoteguestbillingaddressmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Cart Item repository interface for guest carts.
  name: MODIVO Quote Guest Cart Item Repository V1 API
  slug: modivo-quoteguestcartitemrepositoryv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Cart Management interface for guest carts.
  name: MODIVO Quote Guest Cart Management V1 API
  slug: modivo-quoteguestcartmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Cart Repository interface for guest carts.
  name: MODIVO Quote Guest Cart Repository V1 API
  slug: modivo-quoteguestcartrepositoryv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Bundled API to collect totals for cart based on shipping/payment methods and additional data.
  name: MODIVO Quote Guest Cart Total Management V1 API
  slug: modivo-quoteguestcarttotalmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Cart totals repository interface for guest carts.
  name: MODIVO Quote Guest Cart Total Repository V1 API
  slug: modivo-quoteguestcarttotalrepositoryv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Coupon management interface for guest carts.
  name: MODIVO Quote Guest Coupon Management V1 API
  slug: modivo-quoteguestcouponmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Payment method management interface for guest carts.
  name: MODIVO Quote Guest Payment Method Management V1 API
  slug: modivo-quoteguestpaymentmethodmanagementv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Interface GuestShipmentEstimationInterface
  name: MODIVO Quote Guest Shipment Estimation V1 API
  slug: modivo-quoteguestshipmentestimationv1-api
- baseURL: https://modivo.pl/rest/all
  baseurl_source: declared
  description: Shipping method management interface for guest carts.
  name: MODIVO Quote Guest Shipping Method Management V1 API
  slug: modivo-quoteguestshippingmethodmanagementv1-api
- baseURL: https://modivo.pl/graphql
  baseurl_source: declared
  description: Search API for all requests
  name: MODIVO search V1 API
  slug: modivo-search-v1-api
artifact_total: 49
asyncapis:
- description: ''
  name: Modivo Webhooks
  slug: modivo-webhooks
collections:
- collection_type: open
  name: MODIVO Commerce REST API
  slug: open-modivo-commerce-rest-api
- collection_type: open
  name: eobuwie Commerce REST API
  slug: open-modivo-eobuwie-commerce-rest-api
common:
- group: other
  href: https://artifacts.apis.io/modivo/capabilities/modivo-capability-edges.yml
  title: MODIVO Business Capability Map
  type: CapabilityMap
  url: capabilities/modivo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/modivo/overlays/modivo-commerce-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modivo-commerce-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/modivo/overlays/modivo-eobuwie-commerce-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modivo-eobuwie-commerce-rest-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://modivo.pl/
- group: other
  title: ''
  type: Company
  url: https://modivoplatform.com/en
- group: operate
  title: ''
  type: Support
  url: https://modivo.pl/b/centrum-pomocy
- group: operate
  title: ''
  type: HelpCenter
  url: https://modivo.pl/b/centrum-pomocy
- group: start
  title: ''
  type: SignUp
  url: https://modivo.pl/login
- group: start
  title: ''
  type: Login
  url: https://modivo.pl/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modivo.pl/b/regulamin-sklepu
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modivo.pl/b/regulamin_prywatnosci
- group: company
  title: ''
  type: Blog
  url: https://advertising.modivo.com/news
- group: other
  title: ''
  type: Advertising
  url: https://advertising.modivo.com/
- group: company
  title: ''
  type: Careers
  url: https://praca.modivo.pl/technologia-i-produkt
- group: company
  title: ''
  type: InvestorRelations
  url: https://modivoplatform.com/en/investors
- group: auth
  href: https://artifacts.apis.io/modivo/authentication/modivo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modivo-authentication.yml
- group: design
  href: https://artifacts.apis.io/modivo/conventions/modivo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modivo-conventions.yml
- group: design
  href: https://artifacts.apis.io/modivo/conformance/modivo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modivo-conformance.yml
- group: design
  href: https://artifacts.apis.io/modivo/errors/modivo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modivo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modivo/data-model/modivo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modivo-data-model.yml
- group: design
  href: https://artifacts.apis.io/modivo/lifecycle/modivo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modivo-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/modivo/packages/modivo-packages.yml
  title: ''
  type: Packages
  url: packages/modivo-packages.yml
- group: commercial
  href: https://artifacts.apis.io/modivo/plans/modivo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modivo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/modivo/rate-limits/modivo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modivo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/modivo/asyncapi/modivo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/modivo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/modivo/llms/modivo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modivo-llms.txt
- group: agent
  href: https://artifacts.apis.io/modivo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/modivo/security/modivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modivo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/modivo/terms/modivo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modivo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modivo/privacy/modivo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modivo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modivo/eligibility/modivo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modivo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modivo/ai-preferences/modivo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modivo-ai-preferences.yml
created: '2026-07-17'
description: 'MODIVO is a Polish multibrand fashion and lifestyle retailer that operates one of the largest fashion e-commerce platforms in Central and Eastern Europe, selling clothing, footwear, accessories, beauty and home products from more than a thousand brands across Poland, the Czech Republic, Slovakia, Romania, Hungary, Ukraine, the Baltics and Western Europe. MODIVO S.A. is the listed parent of the former CCC Group (renamed MODIVO S.A. in February 2026) and the group behind the eobuwie.pl, CCC, HalfPrice, worldbox and DeeZee retail brands; the MODIVO storefront company itself is the former eobuwie.pl S.A., a consumer-technology investment of SoftBank Vision Fund. MODIVO does not run a developer portal, but its storefront is an Adobe Commerce (Magento 2.4) deployment that serves two live, publicly readable machine contracts from its own domain: a self-describing Swagger 2.0 REST schema at https://modivo.pl/rest/all/schema?services=all and an openly introspectable GraphQL endpoint
  at https://modivo.pl/graphql. Third-party sellers integrate through a Mirakl-hosted marketplace tenant, and brands buy sponsored placements through MODIVO Ads, the group''s retail-media platform spanning MODIVO and eobuwie.'
finops:
- has_sources: true
  method: derived
  name: MODIVO Finops
  primary_unit: ''
  service_category: ''
  slug: modivo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/modivo.png
layout: provider
modified: '2026-09-16'
name: MODIVO
nav: Providers
network: true
overview: 'MODIVO publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Catalog Product Render List V1 API, Chatbot Order Rest API Order Rest API Service V1 API, Checkout Guest Payment Information Management V1 API, and 34 more. Tagged areas include Company, Consumer, Fashion, E-Commerce, and Retail.


  The MODIVO catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MODIVO''s developer surface includes support, signup flow, engineering blog, authentication, and 28 more developer resources.'
plans:
- name: MODIVO Plans Pricing
  plan_count: 0
  slug: modivo-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: MODIVO Rate Limits
  slug: modivo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: MODIVO API Rules
  rule_count: 52
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 10
  slug: modivo-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 19.5
      score: 17.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.52
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 58.4
    developer_ergonomics: 29.7
    discoverability: 78.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - poland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/modivo/modivo-2026-08-07T184029.png
security:
- kind: authentication
  name: MODIVO Authentication
  slug: modivo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MODIVO Domain Security
  slug: modivo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: modivo-catalog-search-graphql
  slug: modivo-catalog-search-graphql
  url: https://artifacts.apis.io/modivo/skills/modivo-catalog-search-graphql.md
- name: modivo-customer-orders-and-returns
  slug: modivo-customer-orders-and-returns
  url: https://artifacts.apis.io/modivo/skills/modivo-customer-orders-and-returns.md
- name: modivo-guest-checkout
  slug: modivo-guest-checkout
  url: https://artifacts.apis.io/modivo/skills/modivo-guest-checkout.md
slug: modivo
tags:
- Company
- Consumer
- Fashion
- E-Commerce
- Retail
- Marketplace
- Retail Media
- Commerce
- Checkout
- Catalog
- GraphQL
- Adobe Commerce
- Magento
- Poland
- Central Europe
website: https://modivo.pl/
---
