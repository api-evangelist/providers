---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Gopuff Agentic Access
  operation_count: 6
  slug: gopuff-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: Storefronts Powered by Gopuff is a customizable Shopify theme integrated with Gopuff's catalog and delivery APIs that enables brands to launch a white-labeled DTC website with built-in 15-minute deliv
  name: Powered by Gopuff Storefronts API
  slug: storefronts-api
- baseURL: https://fulfillment-api-eus.partners.gopuff.com/shopify/v1
  baseurl_source: declared
  description: Look up real-time product availability at the Gopuff MFC servicing a given customer location.
  name: Gopuff Availability API
  slug: gopuff-availability-api
- baseURL: https://fulfillment-api-eus.partners.gopuff.com/shopify/v1
  baseurl_source: declared
  description: Route completed Shopify checkouts to Gopuff for picking, packing, and last-mile delivery from the nearest MFC.
  name: Gopuff Orders API
  slug: gopuff-orders-api
- baseURL: https://fulfillment-api-eus.partners.gopuff.com/shopify/v1
  baseurl_source: declared
  description: Return Gopuff Instant Delivery carrier rates for a Shopify checkout, alongside the merchant's standard shipping options.
  name: Gopuff Rates API
  slug: gopuff-rates-api
- baseURL: https://fulfillment-api-eus.partners.gopuff.com/shopify/v1
  baseurl_source: declared
  description: Manage the binding between a partner Shopify shop and the Powered by Gopuff partnership.
  name: Gopuff Shops API
  slug: gopuff-shops-api
- baseURL: https://fulfillment-api-eus.partners.gopuff.com/shopify/v1
  baseurl_source: declared
  description: Check whether a consumer address or IP location falls inside a Gopuff micro-fulfillment center (MFC) delivery zone.
  name: Gopuff Zones API
  slug: gopuff-zones-api
artifact_total: 30
collections:
- collection_type: open
  name: Powered by Gopuff Fulfillment Availability API
  slug: open-gopuff-availability-api
- collection_type: open
  name: Powered by Gopuff Fulfillment API
  slug: open-gopuff-fulfillment
- collection_type: open
  name: Powered by Gopuff Fulfillment Availability Orders API
  slug: open-gopuff-orders-api
- collection_type: open
  name: Powered by Gopuff Fulfillment Availability Rates API
  slug: open-gopuff-rates-api
- collection_type: open
  name: Powered by Gopuff Fulfillment Availability Shops API
  slug: open-gopuff-shops-api
- collection_type: open
  name: Powered by Gopuff Fulfillment Availability Zones API
  slug: open-gopuff-zones-api
common:
- group: other
  href: https://artifacts.apis.io/gopuff/capabilities/gopuff-capability-edges.yml
  title: Gopuff Business Capability Map
  type: CapabilityMap
  url: capabilities/gopuff-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gopuff/agentic-access/gopuff-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gopuff-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gopuff/security/gopuff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gopuff-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gopuff/authentication/gopuff-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gopuff-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.gopuff.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.gopuff.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.gopuff.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.gopuff.com/go/careers
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.gopuff.com/
- group: start
  title: ''
  type: PartnerPortal
  url: https://poweredby.gopuff.com/
- group: docs
  title: ''
  type: PartnerDocumentation
  url: https://docs.poweredbygopuff.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devportaldocs.poweredbygopuff.com/
- group: other
  title: ''
  type: ShopifyApp
  url: https://apps.shopify.com/powered-by-gopuff
- group: start
  title: ''
  type: DeliveryPartnerSignUp
  url: https://deliver.gopuff.com/signup
- group: start
  title: ''
  type: DeliveryPartnerPayPortal
  url: https://driver-pay.gopuff.com/
- group: company
  title: ''
  type: DeliveryPartnerScheduling
  url: https://driver-scheduling-manager-ui.delivery-tech.gopuff.com/
- group: other
  title: ''
  type: DriverApp
  url: https://www.gopuff.com/go/apps
- group: other
  title: ''
  type: GooglePlayDriverApp
  url: https://play.google.com/store/apps/details?id=com.gopuff.godrive2.live
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gopuff
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gopuff
- group: design
  href: https://artifacts.apis.io/gopuff/json-ld/gopuff-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gopuff-context.jsonld
- group: docs
  href: https://artifacts.apis.io/gopuff/json-schema/gopuff-delivery-zone-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gopuff-delivery-zone-schema.json
- group: docs
  href: https://artifacts.apis.io/gopuff/json-schema/gopuff-product-availability-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gopuff-product-availability-schema.json
- group: docs
  href: https://artifacts.apis.io/gopuff/json-schema/gopuff-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/gopuff-order-schema.json
- group: design
  href: https://artifacts.apis.io/gopuff/vocabulary/gopuff-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gopuff-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gopuff/rules/gopuff-fulfillment-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/gopuff-fulfillment-rules.yml
- group: commercial
  href: https://artifacts.apis.io/gopuff/plans/gopuff-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gopuff-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/gopuff/rate-limits/gopuff-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gopuff-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gopuff/finops/gopuff-finops.yml
  title: ''
  type: FinOps
  url: finops/gopuff-finops.yml
created: '2026-05-22'
description: Gopuff is a private quick-commerce company headquartered in Philadelphia that operates its own network of micro-fulfillment centers to deliver everyday essentials — snacks, beverages, household goods, fresh items, alcohol, and over-the-counter medicines — to consumers in roughly 15 to 30 minutes. Beyond its direct-to-consumer mobile app and website, Gopuff exposes its instant-delivery infrastructure to brands and retailers through the Powered by Gopuff platform, which offers a Shopify Fulfillment app, a white-labeled Storefronts theme, and a partner Developer Portal backed by HTTP APIs (e.g. fulfillment-api-eus.partners.gopuff.com). Gopuff also operates a Delivery Partner program with its own driver pay portal, scheduling UI, and ID-scanning flow (alcohol delivery uses the Microblink BlinkID SDK).
examples:
- key_count: 2
  name: Gopuff Availability Example
  slug: gopuff-availability-example
- key_count: 2
  name: Gopuff Carrier Rate Example
  slug: gopuff-carrier-rate-example
- key_count: 2
  name: Gopuff Create Order Example
  slug: gopuff-create-order-example
- key_count: 2
  name: Gopuff Get Order Example
  slug: gopuff-get-order-example
- key_count: 2
  name: Gopuff Zone Check Example
  slug: gopuff-zone-check-example
finops:
- has_sources: true
  method: generated
  name: Gopuff Finops
  primary_unit: ''
  service_category: Last-Mile Delivery
  slug: gopuff-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gopuff.png
json_schemas:
- name: Gopuff Delivery Zone Check
  property_count: 5
  slug: gopuff-delivery-zone
- name: Gopuff Order
  property_count: 11
  slug: gopuff-order
- name: Gopuff Product Availability
  property_count: 2
  slug: gopuff-product-availability
json_structures:
- name: Gopuff Order Structure
  property_count: 11
  slug: gopuff-order-structure
jsonld:
- class_count: 0
  name: Gopuff Context
  property_count: 7
  slug: gopuff-context
layout: provider
modified: '2026-05-23'
name: Gopuff
nav: Providers
network: true
overview: 'Gopuff publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Availability API, Orders API, Rates API, and 3 more. Tagged areas include Quick Commerce, Instant Delivery, Last Mile Delivery, Grocery, and Fulfillment.


  The Gopuff catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Gopuff''s developer surface includes authentication, engineering blog, and 27 more developer resources.'
plans:
- name: Gopuff Plans Pricing
  plan_count: 1
  slug: gopuff-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Gopuff Rate Limits
  slug: gopuff-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Gopuff — fulfillment rules
  rule_count: 8
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 1
  slug: gopuff-fulfillment-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gopuff — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: gopuff-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 62.5
    developer_ergonomics: 37.2
    discoverability: 67.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gopuff/gopuff-2026-06-20T182249.png
security:
- kind: authentication
  name: Gopuff Authentication
  slug: gopuff-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Gopuff Domain Security
  slug: gopuff-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gopuff
tags:
- Quick Commerce
- Instant Delivery
- Last Mile Delivery
- Grocery
- Fulfillment
- Retail
- Logistics
website: https://www.gopuff.com
---
