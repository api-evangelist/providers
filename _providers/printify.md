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
  - rate-limits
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
    auth_clarity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Printify Agentic Access
  operation_count: 33
  slug: printify-agentic-access
  summary_line: 33 operations · 17 acting
api_count: 2
apis:
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Blueprints, print providers, variants, and shipping in the Printify catalog.
  name: Printify Catalog API
  slug: printify-catalog-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Order submission, shipping calculation, production, and cancellation.
  name: Printify Orders API
  slug: printify-orders-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Products in a shop and their publishing lifecycle.
  name: Printify Products API
  slug: printify-products-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Stores connected to a Printify account.
  name: Printify Shops API
  slug: printify-shops-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Artwork uploads to the merchant Media Library.
  name: Printify Uploads API
  slug: printify-uploads-api
- baseURL: https://api.printify.com/v1
  baseurl_source: declared
  description: Event notifications delivered to merchant endpoints.
  name: Printify Webhooks API
  slug: printify-webhooks-api
- baseURL: https://api.printify.com
  baseurl_source: declared
  description: Configure custom per-buyer personalization options for a product variant, generate mockup previews, and attach a personalization to an order line item.
  name: Printify Personalization API
  slug: printify-personalization-api
- baseURL: https://api.printify.com
  baseurl_source: declared
  description: Retrieve order-scoped support requests (refunds, reprints, address changes, and other order support cases) and their current status and outcome.
  name: Printify Support Requests API
  slug: printify-support-requests-api
- baseURL: https://api.printify.com
  baseurl_source: declared
  description: V2 API endpoints for catalog and shipping information. Retrieve shipping methods and variant-specific shipping details using JSON API format.
  name: Printify V2 Catalog Blueprints API
  slug: printify-v2-catalog-blueprints-api
artifact_total: 45
asyncapis:
- description: ''
  name: Printify Webhooks
  slug: printify-webhooks
collections:
- collection_type: open
  name: Printify Catalog API
  slug: open-printify-catalog-api
- collection_type: open
  name: Printify Catalog Orders API
  slug: open-printify-orders-api
- collection_type: open
  name: Printify Catalog Products API
  slug: open-printify-products-api
- collection_type: open
  name: Printify Catalog Shops API
  slug: open-printify-shops-api
- collection_type: open
  name: Printify Catalog Uploads API
  slug: open-printify-uploads-api
- collection_type: open
  name: Printify Catalog Webhooks API
  slug: open-printify-webhooks-api
- collection_type: open
  name: Printify API
  slug: open-printify
common:
- group: design
  href: https://artifacts.apis.io/printify/asyncapi/printify-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/printify-webhooks.yml
- group: company
  title: ''
  type: Blog
  url: https://printify.com/blog/
- group: design
  href: https://artifacts.apis.io/printify/rules/printify-rules.yml
  title: ''
  type: Spectral
  url: rules/printify-rules.yml
- group: design
  href: https://artifacts.apis.io/printify/json-ld/printify-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/printify-context.jsonld
- group: design
  href: https://artifacts.apis.io/printify/vocabulary/printify-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/printify-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/printify/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/printify/data-model/printify-data-model.yml
  title: ''
  type: DataModel
  url: data-model/printify-data-model.yml
- group: design
  href: https://artifacts.apis.io/printify/errors/printify-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/printify-problem-types.yml
- group: design
  href: https://artifacts.apis.io/printify/conformance/printify-conformance.yml
  title: ''
  type: Conformance
  url: conformance/printify-conformance.yml
- group: other
  href: https://artifacts.apis.io/printify/overlays/printify-catalog-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/printify-catalog-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/printify/llms/printify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printify-llms.txt
- group: auth
  href: https://artifacts.apis.io/printify/well-known/printify-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/printify-security.txt
- group: agent
  href: https://artifacts.apis.io/printify/well-known/printify-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/printify-well-known.yml
- group: other
  href: https://artifacts.apis.io/printify/hosts/printify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/printify-hosts.yml
- group: build
  href: https://artifacts.apis.io/printify/integrations/printify-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/printify-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/printify/vendors/printify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/printify-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://printify.com/security/
- group: start
  title: ''
  type: Login
  url: https://printify.com/app/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://printify.com/pricing/
- group: other
  href: https://artifacts.apis.io/printify/capabilities/printify-capability-edges.yml
  title: Printify Business Capability Map
  type: CapabilityMap
  url: capabilities/printify-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/printify/agentic-access/printify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/printify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/printify/security/printify-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/printify-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/printify/security/printify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/printify/authentication/printify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/printify-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/printify
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/printify
- group: company
  title: ''
  type: Website
  url: https://printify.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.printify.com/developers.printify.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.printify.com/developers.printify.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.printify.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.printify.com/#getting-started
- group: start
  title: ''
  type: SignUp
  url: https://printify.com/app/register
- group: commercial
  href: https://artifacts.apis.io/printify/plans/printify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/printify-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/printify/rate-limits/printify-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/printify-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/printify/finops/printify-finops.yml
  title: ''
  type: FinOps
  url: finops/printify-finops.yml
created: '2026-06-25'
description: Printify is a print-on-demand marketplace connecting merchants with a global network of print providers. The Printify REST API lets applications manage a Printify shop on a merchant's behalf - browsing the catalog of blueprints and print providers, creating and publishing products, submitting and tracking orders, uploading artwork, and subscribing to webhooks.
finops:
- has_sources: true
  method: generated
  name: Printify Finops
  primary_unit: ''
  service_category: Ecommerce and Fulfillment
  slug: printify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/printify.png
json_schemas:
- name: Blueprint
  property_count: 6
  slug: printify-blueprint
- name: OrderCreate
  property_count: 6
  slug: printify-order-create
- name: OrderList
  property_count: 4
  slug: printify-order-list
- name: Order
  property_count: 8
  slug: printify-order
- name: PrintProvider
  property_count: 3
  slug: printify-print-provider
- name: ProductCreate
  property_count: 6
  slug: printify-product-create
- name: ProductList
  property_count: 4
  slug: printify-product-list
- name: Product
  property_count: 10
  slug: printify-product
- name: PublishRequest
  property_count: 7
  slug: printify-publish-request
- name: ShippingInfo
  property_count: 2
  slug: printify-shipping-info
- name: Shop
  property_count: 3
  slug: printify-shop
- name: Upload
  property_count: 8
  slug: printify-upload
- name: Variant
  property_count: 4
  slug: printify-variant
- name: Webhook
  property_count: 5
  slug: printify-webhook
jsonld:
- class_count: 120
  name: Printify Context
  property_count: 214
  slug: printify-context
layout: provider
modified: '2026-06-25'
name: Printify
nav: Providers
network: true
overview: 'Printify publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Catalog API, Orders API, Products API, and 6 more. Tagged areas include Print on Demand, E-Commerce, Marketplace, Fulfillment, and Merchandise.


  The Printify catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Printify''s developer surface includes engineering blog, pricing, authentication, documentation, API reference, getting-started guide, signup flow, and 28 more developer resources.'
plans:
- name: Printify Plans Pricing
  plan_count: 3
  slug: printify-plans-pricing
- name: Printify Price Estimates
  plan_count: 0
  slug: printify-price-estimates
random_paper: 5
rate_limits:
- limit_count: 4
  name: Printify Rate Limits
  slug: printify-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Printify API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 5
  slug: printify-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.13
  coverage:
    artifact_dirs: 32
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 42.4
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/printify/printify-2026-09-02T152036.png
security:
- kind: authentication
  name: Printify Authentication
  slug: printify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Printify Domain Security
  slug: printify-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Printify Vulnerability Disclosure
  slug: printify-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: printify-create-and-publish-product
  slug: printify-create-and-publish-product
  url: https://artifacts.apis.io/printify/skills/printify-create-and-publish-product.md
- name: printify-create-and-test-webhook
  slug: printify-create-and-test-webhook
  url: https://artifacts.apis.io/printify/skills/printify-create-and-test-webhook.md
- name: printify-submit-and-send-order
  slug: printify-submit-and-send-order
  url: https://artifacts.apis.io/printify/skills/printify-submit-and-send-order.md
- name: printify-upload-image-workflow
  slug: printify-upload-image-workflow
  url: https://artifacts.apis.io/printify/skills/printify-upload-image-workflow.md
slug: printify
tags:
- Print on Demand
- E-Commerce
- Marketplace
- Fulfillment
- Merchandise
website: https://printify.com/
---
