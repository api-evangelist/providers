---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    error_semantics: false
    event_surface_described: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ItsaCheckmate Agentic Access
  operation_count: 6
  slug: itsacheckmate-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 4
apis:
- baseURL: https://sandbox-api.itsacheckmate.com
  baseurl_source: declared
  description: Location activation and location detail retrieval.
  name: ItsaCheckmate Locations API
  slug: itsacheckmate-locations-api
- baseURL: https://sandbox-api.itsacheckmate.com
  baseurl_source: declared
  description: Menu retrieval per ordering platform.
  name: ItsaCheckmate Menus API
  slug: itsacheckmate-menus-api
- baseURL: https://sandbox-api.itsacheckmate.com
  baseurl_source: declared
  description: Standard and group order submission into the POS.
  name: ItsaCheckmate Orders API
  slug: itsacheckmate-orders-api
- baseURL: https://sandbox-api.itsacheckmate.com
  baseurl_source: declared
  description: Token issuance, refresh, and introspection.
  name: ItsaCheckmate O Auth API
  slug: itsacheckmate-oauth-api
artifact_total: 60
collections:
- collection_type: open
  name: ItsaCheckmate Marketplace for Developers Locations API
  slug: open-itsacheckmate-locations-api
- collection_type: open
  name: ItsaCheckmate Marketplace for Developers API
  slug: open-itsacheckmate-marketplace-api
- collection_type: open
  name: ItsaCheckmate Marketplace for Developers Locations Menus API
  slug: open-itsacheckmate-menus-api
- collection_type: open
  name: ItsaCheckmate Marketplace for Developers Locations OAuth API
  slug: open-itsacheckmate-oauth-api
- collection_type: open
  name: ItsaCheckmate Marketplace for Developers Locations Orders API
  slug: open-itsacheckmate-orders-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/itsacheckmate/overview
- group: agent
  href: https://artifacts.apis.io/itsacheckmate/agentic-access/itsacheckmate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itsacheckmate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/itsacheckmate/security/itsacheckmate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itsacheckmate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/itsacheckmate/authentication/itsacheckmate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itsacheckmate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.itsacheckmate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.itsacheckmate.com/solutions/marketplace-for-developers
- group: docs
  title: ''
  type: APIReference
  url: https://openapi-itsacheckmate.readme.io/reference/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://support.itsacheckmate.com/hc/en-us/articles/8105450179867-Checkmate-Pricing
- group: operate
  title: ''
  type: Support
  url: https://support.itsacheckmate.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.itsacheckmate.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itsacheckmate
- group: agent
  title: ''
  type: LlmsText
  url: https://openapi-itsacheckmate.readme.io/llms.txt
- group: design
  href: https://artifacts.apis.io/itsacheckmate/rules/itsacheckmate-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/itsacheckmate-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/itsacheckmate/vocabulary/itsacheckmate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itsacheckmate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/itsacheckmate/json-ld/itsacheckmate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itsacheckmate-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/itsacheckmate/plans/itsacheckmate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itsacheckmate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/itsacheckmate/rate-limits/itsacheckmate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/itsacheckmate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/itsacheckmate/finops/itsacheckmate-finops.yml
  title: ''
  type: FinOps
  url: finops/itsacheckmate-finops.yml
created: '2026-06-02'
description: ItsaCheckmate (Checkmate) is restaurant middleware that connects point-of-sale systems to delivery marketplaces and ordering channels, providing two-way integration, menu management, and consolidated reporting across 50+ POS systems and 100+ ordering platforms for tens of thousands of restaurant locations. Through its Marketplace for Developers, Checkmate offers a self-service open REST API that lets technology partners build a single integration to read and write menus, orders, and locations across many POS systems. The API uses OAuth-style token authentication with short-lived, scoped access and refresh tokens, ready-to-use Postman collections, and an llms.txt index for AI agents.
examples:
- key_count: 3
  name: Marketplace Api Activation Result Example
  slug: marketplace-api-activation-result-example
- key_count: 5
  name: Marketplace Api Address Example
  slug: marketplace-api-address-example
- key_count: 2
  name: Marketplace Api Customer Example
  slug: marketplace-api-customer-example
- key_count: 6
  name: Marketplace Api Location Example
  slug: marketplace-api-location-example
- key_count: 3
  name: Marketplace Api Menu Category Example
  slug: marketplace-api-menu-category-example
- key_count: 3
  name: Marketplace Api Menu Example
  slug: marketplace-api-menu-example
- key_count: 5
  name: Marketplace Api Menu Item Example
  slug: marketplace-api-menu-item-example
- key_count: 4
  name: Marketplace Api Order Confirmation Example
  slug: marketplace-api-order-confirmation-example
- key_count: 7
  name: Marketplace Api Order Example
  slug: marketplace-api-order-example
- key_count: 4
  name: Marketplace Api Order Item Example
  slug: marketplace-api-order-item-example
- key_count: 3
  name: Marketplace Api Order Totals Example
  slug: marketplace-api-order-totals-example
- key_count: 4
  name: Marketplace Api Token Info Example
  slug: marketplace-api-token-info-example
- key_count: 6
  name: Marketplace Api Token Request Example
  slug: marketplace-api-token-request-example
- key_count: 5
  name: Marketplace Api Token Response Example
  slug: marketplace-api-token-response-example
finops:
- has_sources: true
  method: generated
  name: ItsaCheckmate Finops
  primary_unit: ''
  service_category: Restaurant Technology + Order Integration
  slug: itsacheckmate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/itsacheckmate.png
json_schemas:
- name: ActivationResult
  property_count: 3
  slug: marketplace-api-activation-result
- name: Address
  property_count: 5
  slug: marketplace-api-address
- name: Customer
  property_count: 2
  slug: marketplace-api-customer
- name: Location
  property_count: 6
  slug: marketplace-api-location
- name: MenuCategory
  property_count: 3
  slug: marketplace-api-menu-category
- name: MenuItem
  property_count: 5
  slug: marketplace-api-menu-item
- name: Menu
  property_count: 3
  slug: marketplace-api-menu
- name: OrderConfirmation
  property_count: 4
  slug: marketplace-api-order-confirmation
- name: OrderItem
  property_count: 4
  slug: marketplace-api-order-item
- name: Order
  property_count: 7
  slug: marketplace-api-order
- name: OrderTotals
  property_count: 3
  slug: marketplace-api-order-totals
- name: TokenInfo
  property_count: 4
  slug: marketplace-api-token-info
- name: TokenRequest
  property_count: 6
  slug: marketplace-api-token-request
- name: TokenResponse
  property_count: 5
  slug: marketplace-api-token-response
json_structures:
- name: Marketplace Api Activation Result Structure
  property_count: 3
  slug: marketplace-api-activation-result-structure
- name: Marketplace Api Address Structure
  property_count: 5
  slug: marketplace-api-address-structure
- name: Marketplace Api Customer Structure
  property_count: 2
  slug: marketplace-api-customer-structure
- name: Marketplace Api Location Structure
  property_count: 6
  slug: marketplace-api-location-structure
- name: Marketplace Api Menu Category Structure
  property_count: 3
  slug: marketplace-api-menu-category-structure
- name: Marketplace Api Menu Item Structure
  property_count: 5
  slug: marketplace-api-menu-item-structure
- name: Marketplace Api Menu Structure
  property_count: 3
  slug: marketplace-api-menu-structure
- name: Marketplace Api Order Confirmation Structure
  property_count: 4
  slug: marketplace-api-order-confirmation-structure
- name: Marketplace Api Order Item Structure
  property_count: 4
  slug: marketplace-api-order-item-structure
- name: Marketplace Api Order Structure
  property_count: 7
  slug: marketplace-api-order-structure
- name: Marketplace Api Order Totals Structure
  property_count: 3
  slug: marketplace-api-order-totals-structure
- name: Marketplace Api Token Info Structure
  property_count: 4
  slug: marketplace-api-token-info-structure
- name: Marketplace Api Token Request Structure
  property_count: 6
  slug: marketplace-api-token-request-structure
- name: Marketplace Api Token Response Structure
  property_count: 5
  slug: marketplace-api-token-response-structure
jsonld:
- class_count: 25
  name: Itsacheckmate Context
  property_count: 35
  slug: itsacheckmate-context
layout: provider
modified: '2026-06-02'
name: ItsaCheckmate
nav: Providers
network: true
overview: 'ItsaCheckmate is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Locations API, Menus API, Orders API, and 1 more. Tagged areas include Restaurant, Point-of-Sale, Online Ordering, Delivery, and Menus.


  The ItsaCheckmate catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ItsaCheckmate''s developer surface includes authentication, documentation, API reference, pricing, support, engineering blog, and 12 more developer resources.'
plans:
- name: ItsaCheckmate Plans Pricing
  plan_count: 3
  slug: itsacheckmate-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: ItsaCheckmate Rate Limits
  slug: itsacheckmate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ItsaCheckmate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: itsacheckmate-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ItsaCheckmate API Rules
  rule_count: 38
  severity_counts:
    error: 10
    hint: 0
    info: 10
    warn: 18
  slug: itsacheckmate-spectral-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.66
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 23.6
    developer_ergonomics: 39.5
    discoverability: 78.6
    operational_transparency: 14.3
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/itsacheckmate/itsacheckmate-2026-06-20T183633.png
security:
- kind: authentication
  name: ItsaCheckmate Authentication
  slug: itsacheckmate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ItsaCheckmate Domain Security
  slug: itsacheckmate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: itsacheckmate
tags:
- Restaurant
- Point-of-Sale
- Online Ordering
- Delivery
- Menus
- Order
- Integration
website: https://www.itsacheckmate.com/
---
