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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: You can query the Checkout resource to return abandoned checkouts. A checkout is considered abandoned when a customer leaves the checkout after the first page without completing their purchase
  name: Beeketing Abandoned Checkout API
  slug: beeketing-abandoned-checkout-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Balance API from Beeketing — 2 operation(s) for balance.
  name: Beeketing Balance API
  slug: beeketing-balance-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Collect resource connects a product to a custom collection. </br></br>Collects are meant for managing the relationship between products and custom collections. For every product in a custom collec
  name: Beeketing Collect API
  slug: beeketing-collect-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Custom Collection API from Beeketing — 3 operation(s) for custom collection.
  name: Beeketing Custom Collection API
  slug: beeketing-custom-collection-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Customer Address API from Beeketing — 4 operation(s) for customer address.
  name: Beeketing Customer Address API
  slug: beeketing-customer-address-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Customer API from Beeketing — 4 operation(s) for customer.
  name: Beeketing Customer API
  slug: beeketing-customer-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: You can use the domain resource to view
  name: Beeketing Domain API
  slug: beeketing-domain-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The DraftOrder API from Beeketing — 2 operation(s) for draftorder.
  name: Beeketing Draft Order API
  slug: beeketing-draftorder-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: You can use the Fulfillment resource to view, create, modify, or delete an order's fulfillment. </br></br>A fulfillment represents a group of one or more items in an order
  name: Beeketing Fulfillment API
  slug: beeketing-fulfillment-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The FulfillmentService API from Beeketing — 2 operation(s) for fulfillmentservice.
  name: Beeketing Fulfillment Service API
  slug: beeketing-fulfillmentservice-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Metafield API from Beeketing — 3 operation(s) for metafield.
  name: Beeketing Metafield API
  slug: beeketing-metafield-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: An order is a customer's completed request to purchase one or more products from a shop. An order is created when a customer completes the checkout process, during which time they provide an email add
  name: Beeketing Order API
  slug: beeketing-order-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Page API from Beeketing — 3 operation(s) for page.
  name: Beeketing Page API
  slug: beeketing-page-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Payment Simulator API from Beeketing — 4 operation(s) for payment simulator.
  name: Beeketing Payment Simulator API
  slug: beeketing-payment-simulator-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: PhubOrderApi
  name: Beeketing Phub Order API
  slug: beeketing-phuborderapi-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The PriceRule API from Beeketing — 3 operation(s) for pricerule.
  name: Beeketing Price Rule API
  slug: beeketing-pricerule-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Product resource lets you update and create products in a merchant's store. You can use product variants with the Product resource to create or update different versions of the same product. You c
  name: Beeketing Product API
  slug: beeketing-product-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Product Image API from Beeketing — 3 operation(s) for product image.
  name: Beeketing Product Image API
  slug: beeketing-product-image-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: A variant can be added to a Product resource to represent one version of a product with several options. The Product resource will have a variant for every possible combination of its options. Each pr
  name: Beeketing Product Variant API
  slug: beeketing-product-variant-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Redirect API from Beeketing — 2 operation(s) for redirect.
  name: Beeketing Redirect API
  slug: beeketing-redirect-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: There are two major parts to a refund:</br>- A record of money returned to the customer</br>- The line items included in the refund, along with restocking instructions</br></br>Before you create a ref
  name: Beeketing Refund API
  slug: beeketing-refund-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The ScriptTag API from Beeketing — 2 operation(s) for scripttag.
  name: Beeketing Script Tag API
  slug: beeketing-scripttag-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Shop API from Beeketing — 1 operation(s) for shop.
  name: Beeketing Shop API
  slug: beeketing-shop-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The SmartCollection API from Beeketing — 3 operation(s) for smartcollection.
  name: Beeketing Smart Collection API
  slug: beeketing-smartcollection-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: There are two major parts to a refund:</br>- A record of money returned to the customer</br>- The line items included in the refund, along with restocking instructions</br></br>Before you create a ref
  name: Beeketing Transaction API
  slug: beeketing-transaction-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Webhook API from Beeketing — 2 operation(s) for webhook.
  name: Beeketing Webhook API
  slug: beeketing-webhook-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Discount Code API from Beeketing — 3 operation(s) for discount code.
  name: Beeketing Discount Code API
  slug: beeketing-discount-code-api
artifact_total: 41
asyncapis:
- description: ''
  name: Beeketing Webhooks
  slug: beeketing-webhooks
common:
- group: other
  href: https://artifacts.apis.io/beeketing/capabilities/beeketing-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/beeketing-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://opencommercegroup.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.shopbase.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.shopbase.com
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.shopbase.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.shopbase.com/build-an-app/making-your-first-request.md
- group: operate
  title: ''
  type: Support
  url: https://help.shopbase.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.shopbase.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beeketing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shopbase.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://accounts.shopbase.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://accounts.shopbase.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shopbase.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shopbase.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.shopbasestatus.com
- group: auth
  href: https://artifacts.apis.io/beeketing/authentication/beeketing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beeketing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beeketing/scopes/beeketing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beeketing-scopes.yml
- group: design
  href: https://artifacts.apis.io/beeketing/asyncapi/beeketing-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beeketing-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/beeketing/rate-limits/beeketing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beeketing-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/beeketing/errors/beeketing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beeketing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beeketing/conventions/beeketing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beeketing-conventions.yml
- group: design
  href: https://artifacts.apis.io/beeketing/lifecycle/beeketing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beeketing-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/beeketing/sandbox/beeketing-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/beeketing-sandbox.yml
- group: design
  href: https://artifacts.apis.io/beeketing/components/beeketing-components.yml
  title: ''
  type: Components
  url: components/beeketing-components.yml
- group: design
  href: https://artifacts.apis.io/beeketing/conformance/beeketing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beeketing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/beeketing/security/beeketing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beeketing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/beeketing/llms/beeketing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beeketing-llms.txt
- group: docs
  href: https://artifacts.apis.io/beeketing/openapi/_original/beeketing-shopbase-admin-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/beeketing-shopbase-admin-openapi.json
- group: other
  href: https://artifacts.apis.io/beeketing/overlays/beeketing-shopbase-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beeketing-shopbase-admin-overlay.yaml
- group: design
  href: https://artifacts.apis.io/beeketing/data-model/beeketing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beeketing-data-model.yml
- group: build
  href: https://artifacts.apis.io/beeketing/packages/beeketing-packages.yml
  title: ''
  type: Packages
  url: packages/beeketing-packages.yml
- group: build
  href: https://artifacts.apis.io/beeketing/cli/beeketing-cli.yml
  title: ''
  type: CLI
  url: cli/beeketing-cli.yml
- group: commercial
  href: https://artifacts.apis.io/beeketing/plans/beeketing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beeketing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beeketing/changelog/beeketing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beeketing-changelog.yml
- group: agent
  href: https://artifacts.apis.io/beeketing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.shopbase.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://ideas.shopbase.com/
created: '2026-07-17'
description: 'Beeketing began as a Vietnam-founded e-commerce marketing startup (backed by 500 Global) that built conversion-optimization apps for Shopify and other online stores, and evolved into OpenCommerce Group — the operator of ShopBase, a cross-border commerce platform serving 100,000+ merchants across 195 countries alongside PrintBase and PlusBase. The developer surface is the ShopBase Developer Platform: a Shopify-style REST Admin API (plus a GraphQL Admin API) for building public and private apps, themes, and payment gateways. It is secured with OAuth 2.0 authorization-code flow (public apps) or HTTP Basic auth (private apps), scoped with granular access scopes, and supports webhooks, leaky-bucket rate limiting, an app/theme store, and a Storefront SDK. A machine-readable contract is published: a Swagger 2.0 document of 97 paths, 153 operations and 268 definitions, served at https://api-doc.shopbase.com/public-swagger.json and rendered with ReDoc.'
finops:
- has_sources: true
  method: derived
  name: Beeketing Finops
  primary_unit: store
  service_category: ''
  slug: beeketing-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beeketing.png
layout: provider
modified: '2026-09-16'
name: Beeketing
nav: Providers
network: true
overview: 'Beeketing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Abandoned Checkout API, Balance API, Collect API, and 24 more. Tagged areas include Company, E-Commerce, Cross-Border Commerce, Marketing, and Shopify Apps.


  The Beeketing catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Beeketing''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Beeketing Plans Pricing
  plan_count: 7
  slug: beeketing-plans-pricing
- name: Beeketing Price Estimates
  plan_count: 0
  slug: beeketing-price-estimates
random_paper: 6
rate_limits:
- limit_count: 2
  name: Beeketing Rate Limits
  slug: beeketing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Beeketing API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 14
  slug: beeketing-rules
scopes:
- name: Beeketing Scopes
  scope_count: 24
  slug: beeketing-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.32
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 59.4
    developer_ergonomics: 73.2
    discoverability: 73.2
    operational_transparency: 59.5
  previous_composite: 62.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/beeketing/beeketing-2026-07-25T202630.png
security:
- kind: authentication
  name: Beeketing Authentication
  slug: beeketing-authentication
  summary_line: oauth2/http/apiKey · 5 schemes
- kind: domain-security
  name: Beeketing Domain Security
  slug: beeketing-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: beeketing-fulfill-an-order
  slug: beeketing-fulfill-an-order
- name: beeketing-manage-webhooks
  slug: beeketing-manage-webhooks
- name: beeketing-recover-abandoned-checkouts
  slug: beeketing-recover-abandoned-checkouts
- name: beeketing-refund-an-order
  slug: beeketing-refund-an-order
- name: beeketing-sync-product-catalog
  slug: beeketing-sync-product-catalog
slug: beeketing
tags:
- Company
- E-Commerce
- Cross-Border Commerce
- Marketing
- Shopify Apps
- REST API
- OAuth
- Webhook
- Themes
- Payments
- Authentication
website: https://opencommercegroup.com
---
