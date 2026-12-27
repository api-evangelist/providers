---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 2
  name: RevenueCat Agentic Access
  operation_count: 34
  slug: revenuecat-agentic-access
  summary_line: 34 operations · 19 acting · 2 human-in-the-loop
api_count: 3
apis:
- description: RevenueCat REST API version 1.
  name: RevenueCat REST API v1
  slug: revenuecat-rest-api-v1
- description: Outbound webhooks that POST subscription lifecycle events (INITIAL_PURCHASE, RENEWAL, CANCELLATION, EXPIRATION, BILLING_ISSUE, PRODUCT_CHANGE, and more) to a customer endpoint, secured with an Authori
  name: RevenueCat Webhooks
  slug: revenuecat-webhooks
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v2 app (platform integration) management.
  name: RevenueCat Apps API
  phrasing_intents:
  - id: listApps
    intent: List the apps in a project
    question: Which apps are connected to my project?
  - id: createApp
    intent: Add an app to a project
    question: How do I connect an app store to my project?
  - id: getApp
    intent: Get an app in a project
    question: What type is a particular app in my project?
  - id: deleteApp
    intent: Remove an app from a project
    question: How do I disconnect an app from my project?
  phrasing_ops: 4
  slug: revenuecat-apps-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v2 customer management.
  name: RevenueCat Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers in a project
    question: Which customers have registered in my project?
  - id: createCustomer
    intent: Create a customer
    question: How do I register a new customer in my project?
  - id: getCustomer
    intent: Get a customer
    question: What entitlements does a particular customer hold?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer record from my project?
  phrasing_ops: 4
  slug: revenuecat-customers-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v1 promotional entitlement grant and revoke.
  name: RevenueCat Entitlements (v1) API
  phrasing_intents:
  - id: grantPromotionalEntitlement
    intent: Grant a promotional entitlement
    question: How do I give a subscriber a free trial of an entitlement?
  - id: revokePromotionalEntitlements
    intent: Revoke a subscriber's promotional entitlements
    question: How do I take away all promotional grants of an entitlement?
  phrasing_ops: 2
  slug: revenuecat-entitlements-v1-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v2 entitlement definitions.
  name: RevenueCat Entitlements (v2) API
  phrasing_intents:
  - id: listEntitlements
    intent: List entitlements in a project
    question: Which entitlements are defined in my project?
  - id: createEntitlement
    intent: Create an entitlement
    question: How do I add a new entitlement to a project?
  - id: getEntitlement
    intent: Get an entitlement
    question: What are the details of one entitlement?
  - id: deleteEntitlement
    intent: Delete an entitlement
    question: How do I remove an entitlement from a project?
  phrasing_ops: 4
  slug: revenuecat-entitlements-v2-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v1 offering fetch and override.
  name: RevenueCat Offerings (v1) API
  phrasing_intents:
  - id: getOfferings
    intent: Get the offerings shown to a subscriber
    question: Which subscriptions and offers does a particular user see?
  - id: overrideOffering
    intent: Override the offering shown to a subscriber
    question: How do I force a specific offer to show to one user?
  phrasing_ops: 2
  slug: revenuecat-offerings-v1-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v2 offering definitions.
  name: RevenueCat Offerings (v2) API
  phrasing_intents:
  - id: listOfferingsV2
    intent: List offerings in a project
    question: Which offerings are available in my project?
  - id: createOfferingV2
    intent: Create an offering
    question: How do I add a new offering to a project?
  - id: getOfferingV2
    intent: Get an offering
    question: What are the details of one offering?
  phrasing_ops: 3
  slug: revenuecat-offerings-v2-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v2 package definitions within an offering.
  name: RevenueCat Packages API
  phrasing_intents:
  - id: listPackages
    intent: List packages in an offering
    question: Which packages are available in an offering?
  - id: createPackage
    intent: Create a package in an offering
    question: How do I add a new package to an offering?
  - id: getPackage
    intent: Get a package in an offering
    question: What are the details of one package in an offering?
  - id: deletePackage
    intent: Delete a package from an offering
    question: How do I remove a package from an offering?
  phrasing_ops: 4
  slug: revenuecat-packages-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v2 product catalog management.
  name: RevenueCat Products API
  phrasing_intents:
  - id: listProducts
    intent: List a project's products
    question: What in-app products are set up in my project?
  - id: createProduct
    intent: Create an in-app product
    question: How do I add a new in-app product to a project?
  - id: getProduct
    intent: Get an in-app product
    question: How do I look up one product by its ID?
  - id: deleteProduct
    intent: Delete an in-app product
    question: How do I remove a product from a project?
  phrasing_ops: 4
  slug: revenuecat-products-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v2 project management.
  name: RevenueCat Projects API
  phrasing_intents:
  - id: listProjects
    intent: List my projects
    question: Which projects can my API key access?
  phrasing_ops: 1
  slug: revenuecat-projects-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v1 receipt validation and transaction lifecycle operations.
  name: RevenueCat Purchases API
  phrasing_intents:
  - id: createReceipt
    intent: Record a purchase by validating a receipt
    question: How do I record a purchase from an App Store receipt?
  - id: refundTransaction
    intent: Refund a Google Play transaction
    question: How do I refund a Google Play purchase?
  - id: deferSubscription
    intent: Defer a Google Play subscription renewal
    question: How do I delay the next renewal of a Google Play subscription?
  phrasing_ops: 3
  slug: revenuecat-purchases-api
- baseURL: https://api.revenuecat.com/v1
  baseurl_source: declared
  description: v1 customer (app user) records, attributes, and state.
  name: RevenueCat Subscribers API
  phrasing_intents:
  - id: getOrCreateSubscriber
    intent: Get or create a subscriber
    question: How do I get a subscriber's entitlements and subscriptions?
  - id: deleteSubscriber
    intent: Delete a subscriber
    question: Can I permanently delete a subscriber and all their data?
  - id: updateSubscriberAttributes
    intent: Set or update subscriber attributes
    question: How do I set custom attributes on a subscriber?
  phrasing_ops: 3
  slug: revenuecat-subscribers-api
artifact_total: 55
asyncapis:
- description: ''
  name: Revenuecat Webhooks
  slug: revenuecat-webhooks
collections:
- collection_type: open
  name: RevenueCat REST Apps API
  slug: open-revenuecat-apps-api
- collection_type: open
  name: RevenueCat REST Apps Customers API
  slug: open-revenuecat-customers-api
- collection_type: open
  name: RevenueCat REST Apps Entitlements (v1) API
  slug: open-revenuecat-entitlements-v1-api
- collection_type: open
  name: RevenueCat REST Apps Entitlements (v2) API
  slug: open-revenuecat-entitlements-v2-api
- collection_type: open
  name: RevenueCat REST Apps Offerings (v1) API
  slug: open-revenuecat-offerings-v1-api
- collection_type: open
  name: RevenueCat REST Apps Offerings (v2) API
  slug: open-revenuecat-offerings-v2-api
- collection_type: open
  name: RevenueCat REST Apps Packages API
  slug: open-revenuecat-packages-api
- collection_type: open
  name: RevenueCat REST Apps Products API
  slug: open-revenuecat-products-api
- collection_type: open
  name: RevenueCat REST Apps Projects API
  slug: open-revenuecat-projects-api
- collection_type: open
  name: RevenueCat REST Apps Purchases API
  slug: open-revenuecat-purchases-api
- collection_type: open
  name: RevenueCat REST Apps Subscribers API
  slug: open-revenuecat-subscribers-api
- collection_type: open
  name: RevenueCat REST API
  slug: open-revenuecat
common:
- group: agent
  href: https://artifacts.apis.io/revenuecat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/revenuecat/asyncapi/revenuecat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/revenuecat-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/revenuecat/changelog/revenuecat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/revenuecat-changelog.yml
- group: start
  href: https://artifacts.apis.io/revenuecat/sandbox/revenuecat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/revenuecat-sandbox.yml
- group: build
  href: https://artifacts.apis.io/revenuecat/packages/revenuecat-packages.yml
  title: ''
  type: SDKs
  url: packages/revenuecat-packages.yml
- group: build
  href: https://artifacts.apis.io/revenuecat/packages/revenuecat-packages.yml
  title: ''
  type: Packages
  url: packages/revenuecat-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.revenuecat.com/signup
- group: design
  href: https://artifacts.apis.io/revenuecat/rules/revenuecat-rules.yml
  title: ''
  type: Spectral
  url: rules/revenuecat-rules.yml
- group: design
  href: https://artifacts.apis.io/revenuecat/json-ld/revenuecat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revenuecat-context.jsonld
- group: design
  href: https://artifacts.apis.io/revenuecat/vocabulary/revenuecat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revenuecat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/revenuecat/data-model/revenuecat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revenuecat-data-model.yml
- group: design
  href: https://artifacts.apis.io/revenuecat/conformance/revenuecat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revenuecat-conformance.yml
- group: other
  href: https://artifacts.apis.io/revenuecat/overlays/revenuecat-apps-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/revenuecat-apps-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/revenuecat/llms/revenuecat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revenuecat-llms.txt
- group: auth
  href: https://artifacts.apis.io/revenuecat/well-known/revenuecat-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/revenuecat-app-security.txt
- group: agent
  href: https://artifacts.apis.io/revenuecat/well-known/revenuecat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revenuecat-well-known.yml
- group: other
  href: https://artifacts.apis.io/revenuecat/hosts/revenuecat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revenuecat-hosts.yml
- group: build
  href: https://artifacts.apis.io/revenuecat/integrations/revenuecat-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/revenuecat-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/revenuecat/vendors/revenuecat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revenuecat-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.revenuecat.com/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revenuecat.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.revenuecat.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revenuecat.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.revenuecat.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.revenuecat.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.revenuecat.com/docs/getting-started/installation
- group: docs
  title: ''
  type: APIReference
  url: https://www.revenuecat.com/docs/api-v2
- group: other
  href: https://artifacts.apis.io/revenuecat/capabilities/revenuecat-capability-edges.yml
  title: RevenueCat Business Capability Map
  type: CapabilityMap
  url: capabilities/revenuecat-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/revenuecat/agentic-access/revenuecat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/revenuecat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/revenuecat/security/revenuecat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revenuecat-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/revenuecat/authentication/revenuecat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revenuecat-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RevenueCat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revenuecat
- group: company
  title: ''
  type: Website
  url: https://www.revenuecat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.revenuecat.com/docs
- group: commercial
  href: https://artifacts.apis.io/revenuecat/plans/revenuecat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revenuecat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/revenuecat/rate-limits/revenuecat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/revenuecat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/revenuecat/finops/revenuecat-finops.yml
  title: ''
  type: FinOps
  url: finops/revenuecat-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.revenuecat.com/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/revenuecat/ai-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/revenuecat/play-billing-skills
created: '2026-07-01'
description: RevenueCat provides in-app subscription and purchase infrastructure for mobile and web apps. It abstracts App Store, Google Play, Amazon, Stripe, Roku, and Paddle billing behind cross-platform SDKs and a REST API, handling receipt validation, entitlements, subscriber state, offerings and paywalls, experiments, and subscription analytics. A v1 REST API manages live subscribers and purchases; a v2 REST API manages the project catalog (projects, apps, products, entitlements, offerings, packages); webhooks stream subscription lifecycle events.
finops:
- has_sources: true
  method: generated
  name: RevenueCat Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: revenuecat-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revenuecat.png
json_schemas:
- name: AppList
  property_count: 4
  slug: revenuecat-app-list
- name: App
  property_count: 5
  slug: revenuecat-app
- name: CustomerList
  property_count: 4
  slug: revenuecat-customer-list
- name: Customer
  property_count: 6
  slug: revenuecat-customer
- name: EntitlementList
  property_count: 4
  slug: revenuecat-entitlement-list
- name: Entitlement
  property_count: 6
  slug: revenuecat-entitlement
- name: OfferingListV2
  property_count: 4
  slug: revenuecat-offering-list-v2
- name: OfferingV2
  property_count: 7
  slug: revenuecat-offering-v2
- name: OfferingsResponse
  property_count: 2
  slug: revenuecat-offerings-response
- name: PackageList
  property_count: 4
  slug: revenuecat-package-list
- name: Package
  property_count: 5
  slug: revenuecat-package
- name: ProductList
  property_count: 4
  slug: revenuecat-product-list
- name: Product
  property_count: 6
  slug: revenuecat-product
- name: ProjectList
  property_count: 4
  slug: revenuecat-project-list
- name: ReceiptRequest
  property_count: 7
  slug: revenuecat-receipt-request
- name: SubscriberAttributesRequest
  property_count: 1
  slug: revenuecat-subscriber-attributes-request
- name: SubscriberResponse
  property_count: 3
  slug: revenuecat-subscriber-response
jsonld:
- class_count: 14
  name: Revenuecat Context
  property_count: 41
  slug: revenuecat-context
layout: provider
modified: '2026-07-01'
name: RevenueCat
nav: Providers
network: true
overview: 'RevenueCat publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Apps API, Customers API, Entitlements (v1) API, and 10 more. Tagged areas include Subscription, In-App Purchases, Billing, Mobile, and Entitlements.


  The RevenueCat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RevenueCat''s developer surface includes changelog, sandbox, signup flow, pricing, getting-started guide, API reference, authentication, and 34 more developer resources.'
plans:
- name: RevenueCat Plans Pricing
  plan_count: 4
  slug: revenuecat-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 7
  name: RevenueCat Rate Limits
  slug: revenuecat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: RevenueCat API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: revenuecat-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.79
  coverage:
    artifact_dirs: 34
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 57.6
    discoverability: 89.3
    operational_transparency: 57.1
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/revenuecat/revenuecat-2026-09-02T153711.png
security:
- kind: authentication
  name: RevenueCat Authentication
  slug: revenuecat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: RevenueCat Domain Security
  slug: revenuecat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: revenuecat-create-entitlement
  slug: revenuecat-create-entitlement
  url: https://artifacts.apis.io/revenuecat/skills/revenuecat-create-entitlement.md
- name: revenuecat-get-customer-details
  slug: revenuecat-get-customer-details
  url: https://artifacts.apis.io/revenuecat/skills/revenuecat-get-customer-details.md
- name: revenuecat-get-or-create-and-update-subscriber
  slug: revenuecat-get-or-create-and-update-subscriber
  url: https://artifacts.apis.io/revenuecat/skills/revenuecat-get-or-create-and-update-subscriber.md
- name: revenuecat-purchase-refund-and-defer
  slug: revenuecat-purchase-refund-and-defer
  url: https://artifacts.apis.io/revenuecat/skills/revenuecat-purchase-refund-and-defer.md
slug: revenuecat
tags:
- Subscription
- In-App Purchases
- Billing
- Mobile
- Entitlements
website: https://www.revenuecat.com/
---
