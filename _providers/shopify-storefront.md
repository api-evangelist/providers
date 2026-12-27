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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Shopify Storefront API Agentic Access
  operation_count: 1
  slug: shopify-storefront-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Hydrogen is Shopify's opinionated React-based framework for building headless storefronts powered by the Storefront API. Hydrogen provides components, hooks, and utilities optimized for commerce inclu
  name: Shopify Hydrogen
  slug: shopify-hydrogen
- description: The Shopify JavaScript Buy SDK is a lightweight library that enables developers to integrate Shopify's storefront capabilities into any website or application. The SDK wraps the Storefront API and pro
  name: Shopify Buy SDK
  slug: shopify-buy-sdk
- baseURL: https://{store_name}.myshopify.com/api/2024-10/graphql.json
  baseurl_source: declared
  description: The Graph QL API from Shopify Storefront API — 1 operation(s) for graph ql.
  name: Shopify Storefront API Graph QL API
  slug: shopify-storefront-graph-ql-api
artifact_total: 20
collections:
- collection_type: open
  name: Shopify Storefront GraphQL API
  slug: open-shopify-storefront-graphql-api
- collection_type: open
  name: Shopify Storefront API
  slug: open-shopify-storefront
common:
- group: commercial
  href: https://artifacts.apis.io/shopify-storefront/plans/shopify-storefront-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopify-storefront-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shopify-storefront/rate-limits/shopify-storefront-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopify-storefront-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopify-storefront/finops/shopify-storefront-finops.yml
  title: ''
  type: FinOps
  url: finops/shopify-storefront-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.shopify.dev/
- group: agent
  href: https://artifacts.apis.io/shopify-storefront/agentic-access/shopify-storefront-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shopify-storefront-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shopify-storefront/security/shopify-storefront-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopify-storefront-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shopify-storefront/authentication/shopify-storefront-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopify-storefront-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shopify
- group: build
  title: ''
  type: Integrations
  url: https://shopify.dev/docs/apps/build
- group: agent
  title: ''
  type: LlmsText
  url: https://shopify.dev/llms.txt
created: '2026-05-02'
description: The Shopify Storefront API is a GraphQL API that enables developers to build custom headless storefronts, purchasing flows, and commerce experiences using Shopify as a backend. The API provides programmatic access to products, collections, carts, checkout, customer accounts, and contextual pricing. It is designed for headless commerce architectures and powers the Shopify Hydrogen framework.
examples:
- key_count: 4
  name: Shopify Storefront API Create Cart Example
  slug: shopify-storefront-create-cart-example
- key_count: 4
  name: Shopify Storefront API Query Products Example
  slug: shopify-storefront-query-products-example
finops:
- has_sources: true
  method: generated
  name: Shopify Storefront API Finops
  primary_unit: ''
  service_category: Commerce
  slug: shopify-storefront-finops
  template: false
graphqls:
- description: The Shopify Storefront API is a GraphQL API for building headless commerce experiences. It provides access to products, collections, cart, checkout, customer accounts, and contextual pricing. All requ
  name: Shopify Storefront API GraphQL API
  slug: shopify-storefront-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopify-storefront.png
json_schemas:
- name: Shopify Storefront Cart
  property_count: 10
  slug: shopify-storefront-cart
- name: Shopify Storefront Product
  property_count: 16
  slug: shopify-storefront-product
json_structures:
- name: Shopify Storefront API Cart Structure
  property_count: 0
  slug: shopify-storefront-cart-structure
jsonld:
- class_count: 43
  name: Shopify Storefront Context
  property_count: 1
  slug: shopify-storefront-context
layout: provider
modified: '2026-05-19'
name: Shopify Storefront API
nav: Providers
network: true
overview: 'Shopify Storefront API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Graph QL API, and 2 more. Tagged areas include Commerce, E-Commerce, Headless, GraphQL, and Storefront.


  The Shopify Storefront API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shopify Storefront API''s developer surface includes authentication and 9 more developer resources.'
plans:
- name: Shopify Storefront API Plans Pricing
  plan_count: 5
  slug: shopify-storefront-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Shopify Storefront API Rate Limits
  slug: shopify-storefront-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Shopify Storefront API — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: shopify-storefront-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Shopify Storefront API API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 2
  slug: shopify-storefront-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.12
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 67.9
    developer_ergonomics: 46.5
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shopify-storefront/shopify-storefront-2026-06-20T193831.png
security:
- kind: authentication
  name: Shopify Storefront API Authentication
  slug: shopify-storefront-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shopify Storefront API Domain Security
  slug: shopify-storefront-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shopify-storefront
tags:
- Commerce
- E-Commerce
- Headless
- GraphQL
- Storefront
- Product
- Cart
- Checkout
website: https://www.shopify.dev/
---
