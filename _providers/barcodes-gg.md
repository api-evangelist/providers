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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Barcodes.GG Agentic Access
  operation_count: 19
  slug: barcodes-gg-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- baseURL: https://barcodes.gg/api
  baseurl_source: declared
  description: Usage of the calling token.
  name: Barcodes.GG Account API
  phrasing_intents:
  - id: getTokenUsage
    intent: Check my API token's usage
    question: How many requests has my API token used and how many remain?
  phrasing_ops: 1
  slug: barcodes-gg-account-api
- baseURL: https://barcodes.gg/api
  baseurl_source: declared
  description: Barcode to product, and style code to barcodes (v2).
  name: Barcodes.GG Barcodes API
  phrasing_intents:
  - id: lookupBarcode
    intent: Look up a product by barcode
    question: What product and size does a given UPC or EAN barcode belong to?
  - id: lookupBarcodesBySku
    intent: List barcodes for a style code
    question: Which barcodes are held for a style code, with their sizes?
  phrasing_ops: 2
  slug: barcodes-gg-barcodes-api
- baseURL: https://barcodes.gg/api
  baseurl_source: declared
  description: Product images. No token needed.
  name: Barcodes.GG Images API
  phrasing_intents:
  - id: getImageByUid
    intent: Get a product image by unique ID
    question: How do I fetch the image of one exact product variant from its unique ID?
  - id: getImageByStyleCode
    intent: Get a product image by style code
    question: How do I get the image stored for a style code?
  phrasing_ops: 2
  slug: barcodes-gg-images-api
- baseURL: https://barcodes.gg/api
  baseurl_source: declared
  description: Unversioned v1 endpoints that remain available. They do not add the v2 response metadata to error responses.
  name: Barcodes.GG Legacy v1 API
  phrasing_intents:
  - id: lookupBarcodeV1
    intent: Look up a product by barcode (v1)
    question: How do I resolve a UPC or EAN to a product and size with the v1 API?
  - id: lookupBarcodesBySkuV1
    intent: List barcodes for a style code (v1)
    question: How do I get every barcode stored for a style code with the v1 API?
  - id: searchProductsV1
    intent: Search products (v1)
    question: How do I search products by text with the v1 API?
  - id: lookupProductBySkuV1
    intent: Get a product by style code (v1)
    question: How do I fetch the first product stored under a style code with the v1 API?
  - id: listLatestProductsV1
    intent: List latest products (v1)
    question: How do I list products added in the last 7 days with the v1 API?
  - id: getProductDetailsV1
    intent: Get product details with the size run (v1)
    question: How do I get a product's full size run with EAN and UPC for each size using v1?
  phrasing_ops: 6
  slug: barcodes-gg-legacy-v1-api
- baseURL: https://barcodes.gg/api
  baseurl_source: declared
  description: Product search, lookup, details and release lists (v2).
  name: Barcodes.GG Products API
  phrasing_intents:
  - id: searchProducts
    intent: Search products by name or style code
    question: How do I find a sneaker by its style code?
  - id: searchProductsBulk
    intent: Look up many style codes at once
    question: Can I resolve a batch of style codes in one call?
  - id: lookupProductBySku
    intent: Get all variants for a style code
    question: What sizes and colours are stored under a style code?
  - id: lookupProductByUid
    intent: Get one product variant by unique ID
    question: How do I fetch a single product variant when I have its unique ID?
  - id: getProductDetails
    intent: Get a product with its full size run
    question: What sizes and barcodes does a product come in?
  - id: listUpcomingProducts
    intent: List products coming out soon
    question: Which sneakers are releasing in the coming months?
  - id: listLatestProducts
    intent: List products recently added to the database
    question: What's the newest product in the database?
  - id: getProductAlternatives
    intent: Map a product across StockX and GOAT
    question: What StockX and GOAT SKU and slug does a product have?
  phrasing_ops: 8
  slug: barcodes-gg-products-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/barcodes-gg/finops/barcodes-gg-finops.yml
  title: ''
  type: FinOps
  url: finops/barcodes-gg-finops.yml
- group: build
  href: https://artifacts.apis.io/barcodes-gg/integrations/barcodes-gg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/barcodes-gg-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/barcodes-gg/agentic-access/barcodes-gg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/barcodes-gg-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/barcodes-gg/plans/barcodes-gg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/barcodes-gg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/barcodes-gg/rules/barcodes-gg-rules.yml
  title: ''
  type: Spectral
  url: rules/barcodes-gg-rules.yml
- group: design
  href: https://artifacts.apis.io/barcodes-gg/json-ld/barcodes-gg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/barcodes-gg-context.jsonld
- group: design
  href: https://artifacts.apis.io/barcodes-gg/vocabulary/barcodes-gg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/barcodes-gg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/barcodes-gg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/barcodes-gg/data-model/barcodes-gg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/barcodes-gg-data-model.yml
- group: auth
  href: https://artifacts.apis.io/barcodes-gg/authentication/barcodes-gg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/barcodes-gg-authentication.yml
- group: design
  href: https://artifacts.apis.io/barcodes-gg/errors/barcodes-gg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/barcodes-gg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/barcodes-gg/conformance/barcodes-gg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/barcodes-gg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/barcodes-gg/llms/barcodes-gg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/barcodes-gg-llms.txt
- group: other
  href: https://artifacts.apis.io/barcodes-gg/hosts/barcodes-gg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/barcodes-gg-hosts.yml
- group: build
  href: https://artifacts.apis.io/barcodes-gg/packages/barcodes-gg-packages.yml
  title: ''
  type: SDKs
  url: packages/barcodes-gg-packages.yml
- group: build
  href: https://artifacts.apis.io/barcodes-gg/packages/barcodes-gg-packages.yml
  title: ''
  type: Packages
  url: packages/barcodes-gg-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://barcodes.gg/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://barcodes.gg/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://barcodes.gg/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://barcodes.gg/auth/login
- group: company
  title: ''
  type: Blog
  url: https://barcodes.gg/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://barcodes.gg/blog/getting-started-barcodes-gg-api
- group: docs
  title: ''
  type: APIReference
  url: https://barcodes.gg/llms.txt
- group: auth
  href: https://artifacts.apis.io/barcodes-gg/security/barcodes-gg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barcodes-gg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://barcodes.gg/barcode-lookup-api
- group: docs
  title: ''
  type: Documentation
  url: https://barcodes.gg/guide/docs/introduction
- group: commercial
  href: https://artifacts.apis.io/barcodes-gg/terms/barcodes-gg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barcodes-gg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barcodes-gg/privacy/barcodes-gg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barcodes-gg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barcodes-gg/eligibility/barcodes-gg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barcodes-gg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/barcodes-gg/ai-preferences/barcodes-gg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/barcodes-gg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/barcodes-gg/data-license/barcodes-gg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/barcodes-gg-data-license.yml
created: '2026-10-21'
description: Barcodes.GG provides a sneaker and streetwear barcode lookup API that translates UPC, EAN, or style codes into detailed product information such as model, colorway, size, release date, retail price, and images. The service powers developers and retailers with access to over 3 million barcodes covering more than 1.5 million products. Plans start at €19 per month with a free trial, and the API is designed for production use, offering clean, normalized data through simple GET requests.
finops:
- has_sources: true
  method: derived
  name: Barcodes.GG Finops
  primary_unit: subscription
  service_category: ''
  slug: barcodes-gg-finops
  template: false
image: https://barcodes.gg/og/pages/barcode-lookup-api.png?v=7d6ad42c84d3
json_schemas:
- name: Barcode
  property_count: 4
  slug: barcodes-gg-barcode
- name: Error
  property_count: 5
  slug: barcodes-gg-error
- name: ProductDetails
  property_count: 30
  slug: barcodes-gg-product-details
- name: Product
  property_count: 18
  slug: barcodes-gg-product
- name: SkuBarcode
  property_count: 4
  slug: barcodes-gg-sku-barcode
- name: Usage
  property_count: 5
  slug: barcodes-gg-usage
jsonld:
- class_count: 11
  name: Barcodes Gg Context
  property_count: 76
  slug: barcodes-gg-context
layout: provider
modified: '2026-10-21'
name: Barcodes.GG
nav: Providers
network: true
overview: 'Barcodes.GG publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Barcodes API, Images API, and 2 more. Tagged areas include Company, Barcodes, Sneaker, and Streetwear.


  The Barcodes.GG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Barcodes.GG''s developer surface includes authentication, support, engineering blog, getting-started guide, API reference, documentation, and 25 more developer resources.'
plans:
- name: Barcodes.GG Plans Pricing
  plan_count: 8
  slug: barcodes-gg-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Barcodes.GG API Rules
  rule_count: 74
  severity_counts:
    error: 67
    hint: 0
    info: 4
    warn: 3
  slug: barcodes-gg-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.06
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 55.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/barcodes-gg/barcodes-gg-2026-11-03T121541.png
security:
- kind: authentication
  name: Barcodes.GG Authentication
  slug: barcodes-gg-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Barcodes.GG Domain Security
  slug: barcodes-gg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: barcodes-gg-search-and-detail
  slug: barcodes-gg-search-and-detail
  url: https://artifacts.apis.io/barcodes-gg/skills/barcodes-gg-search-and-detail.md
slug: barcodes-gg
tags:
- Company
- Barcodes
- Sneaker
- Streetwear
website: https://barcodes.gg/barcode-lookup-api
---
