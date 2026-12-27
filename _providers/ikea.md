---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: false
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IKEA Agentic Access
  operation_count: 9
  slug: ikea-agentic-access
  summary_line: 9 operations
api_count: 4
apis:
- description: The DIRIGERA hub is IKEA's next-generation smart home gateway (replacing TRADFRI). It exposes a private, locally-served REST API on the LAN with bearer-token authentication (token obtained by pressing
  name: IKEA DIRIGERA Smart Home Hub API (Unofficial, Local)
  slug: dirigera-hub
- baseURL: https://www.ikea.com/{country}/{language}
  baseurl_source: declared
  description: Everything about Availability
  name: IKEA Availability API
  slug: ikea-availability-api
- baseURL: https://www.ikea.com/{country}/{language}
  baseurl_source: declared
  description: Everything about Categories
  name: IKEA Categories API
  slug: ikea-categories-api
- baseURL: https://www.ikea.com/{country}/{language}
  baseurl_source: declared
  description: Everything about Parts
  name: IKEA Parts API
  slug: ikea-parts-api
- baseURL: https://www.ikea.com/{country}/{language}
  baseurl_source: declared
  conformant_ops: 1
  description: Everything about Stores
  name: IKEA Stores API
  slug: ikea-stores-api
- baseURL: https://www.ikea.com/{country}/{language}
  baseurl_source: declared
  description: Everything about Products
  name: IKEA Products API
  slug: ikea-products-api
artifact_total: 82
collections:
- collection_type: open
  name: IKEA After Purchase Ordering API
  slug: open-ikea-after-purchase-ordering
- collection_type: open
  name: IKEA After Purchase Ordering Availability API
  slug: open-ikea-availability-api
- collection_type: open
  name: IKEA After Purchase Ordering Availability Categories API
  slug: open-ikea-categories-api
- collection_type: open
  name: IKEA After Purchase Ordering Availability Parts API
  slug: open-ikea-parts-api
- collection_type: open
  name: IKEA Product Catalog API
  slug: open-ikea-product-catalog
- collection_type: open
  name: IKEA After Purchase Ordering Availability Products API
  slug: open-ikea-products-api
- collection_type: open
  name: IKEA Sales Item API
  slug: open-ikea-sales-item
- collection_type: open
  name: IKEA Search API
  slug: open-ikea-search
- collection_type: open
  name: IKEA After Purchase Ordering Availability Stores API
  slug: open-ikea-stores-api
common:
- group: build
  href: https://artifacts.apis.io/ikea/packages/ikea-packages.yml
  title: ''
  type: Packages
  url: packages/ikea-packages.yml
- group: design
  href: https://artifacts.apis.io/ikea/rules/ikea-rules.yml
  title: ''
  type: Spectral
  url: rules/ikea-rules.yml
- group: design
  href: https://artifacts.apis.io/ikea/rules/ikea-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ikea-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ikea/json-ld/ikea-search-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ikea-search-context.jsonld
- group: design
  href: https://artifacts.apis.io/ikea/json-ld/ikea-sales-item-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ikea-sales-item-context.jsonld
- group: design
  href: https://artifacts.apis.io/ikea/json-ld/ikea-product-catalog-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ikea-product-catalog-context.jsonld
- group: design
  href: https://artifacts.apis.io/ikea/json-ld/ikea-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ikea-context.jsonld
- group: design
  href: https://artifacts.apis.io/ikea/json-ld/ikea-after-purchase-ordering-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ikea-after-purchase-ordering-context.jsonld
- group: design
  href: https://artifacts.apis.io/ikea/vocabulary/ikea-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ikea-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ikea/data-model/ikea-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ikea-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://bugs.ikea.com/
- group: design
  href: https://artifacts.apis.io/ikea/errors/ikea-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ikea-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ikea/conformance/ikea-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ikea-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ikea/well-known/ikea-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ikea-security.txt
- group: agent
  href: https://artifacts.apis.io/ikea/well-known/ikea-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ikea-well-known.yml
- group: other
  href: https://artifacts.apis.io/ikea/hosts/ikea-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ikea-hosts.yml
- group: build
  href: https://artifacts.apis.io/ikea/integrations/ikea-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ikea-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ikea/vendors/ikea-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ikea-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ikea.com/global/en/support/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ikea.com/global/en/legal/privacy-cookie-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ikea.com/global/en/newsroom/
- group: other
  href: https://artifacts.apis.io/ikea/capabilities/ikea-capability-edges.yml
  title: IKEA Business Capability Map
  type: CapabilityMap
  url: capabilities/ikea-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/idelsink/ikea-openapi/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/idelsink/ikea-openapi/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/ikea/agentic-access/ikea-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ikea-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ikea/security/ikea-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ikea-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ikea/security/ikea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ikea-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ikea/authentication/ikea-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ikea-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ikea.com/global/en/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IKEA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ikea
- group: company
  title: ''
  type: Website
  url: https://www.ikea.com/
- group: other
  title: ''
  type: CorporateSite
  url: https://www.inter.ikea.com/
- group: build
  title: Python ikea_api (vrslev/ikea-api-client, archived)
  type: SDKs
  url: https://pypi.org/project/ikea_api/
- group: build
  title: Community OpenAPI Specs (idelsink/ikea-openapi)
  type: SourceCode
  url: https://github.com/idelsink/ikea-openapi
- group: build
  title: IKEA 3D Assembly Dataset
  type: SourceCode
  url: https://github.com/IKEA/IKEA3DAssemblyDataset
- group: build
  title: ikea-availability-checker (Ephigenia)
  type: CodeExamples
  url: https://github.com/Ephigenia/ikea-availability-checker
- group: build
  title: ikeaStockChecker (DavisChappins)
  type: CodeExamples
  url: https://github.com/DavisChappins/ikeaStockChecker
- group: build
  title: ikeaScraper (Mirzaei81)
  type: CodeExamples
  url: https://github.com/Mirzaei81/ikeaScraper
coverage:
  checked: '2026-12-09'
  detail: All OpenAPI and MCP endpoints returned 403 (opaque) indicating authentication is required to access the API specifications.
  evidence:
  - status: 403
    url: https://api.prod.apo.ingka.com/mcp
  - status: 403
    url: https://api.test.apo.ingka.com/mcp
  reason: auth-required
  state: gated
created: '2026-05-05'
description: A Swedish multinational furniture and home goods retailer known for its affordable, ready-to-assemble products. Operates hundreds of stores worldwide and is the world's largest furniture retailer with a distinctive showroom-based shopping experience. IKEA does not publish an official public developer API or developer portal; the surfaces profiled here are community reverse-engineered specs of the IKEA storefront (Product Catalog, Search, Sales Item availability, After Purchase Ordering / spare parts) plus the local-network API of the DIRIGERA smart home hub. All artifacts are community-built and unofficial — they may change at any time and are not affiliated with, endorsed by, or supported by IKEA.
examples:
- key_count: 8
  name: IKEA After Purchase Ordering Get Part By Id Example
  slug: ikea-after-purchase-ordering-get-part-by-id-example
- key_count: 8
  name: IKEA Product Catalog Get Product By Id Example
  slug: ikea-product-catalog-get-product-by-id-example
- key_count: 5
  name: IKEA Sales Item Get Product Availability Example
  slug: ikea-sales-item-get-product-availability-example
- key_count: 3
  name: IKEA Search Find Products Example
  slug: ikea-search-find-products-example
- key_count: 3
  name: IKEA Search Find Products Paginated Example
  slug: ikea-search-find-products-paginated-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ikea.png
json_schemas:
- name: Part
  property_count: 8
  slug: ikea-after-purchase-ordering-part
- name: ProductParts
  property_count: 5
  slug: ikea-after-purchase-ordering-product-parts
- name: SearchPart
  property_count: 9
  slug: ikea-after-purchase-ordering-search-part
- name: status
  property_count: 0
  slug: ikea-after-purchase-ordering-status
- name: AvailabilityEnvelope
  property_count: 5
  slug: ikea-availability-envelope
- name: Category
  property_count: 5
  slug: ikea-category
- name: MoreProducts
  property_count: 3
  slug: ikea-more-products
- name: Part
  property_count: 8
  slug: ikea-part
- name: Category
  property_count: 5
  slug: ikea-product-catalog-category
- name: ProductDetails
  property_count: 15
  slug: ikea-product-catalog-product-details
- name: Store
  property_count: 18
  slug: ikea-product-catalog-store
- name: ProductDetails
  property_count: 15
  slug: ikea-product-details
- name: ProductListPage
  property_count: 3
  slug: ikea-product-list-page
- name: ProductParts
  property_count: 5
  slug: ikea-product-parts
- name: AvailabilityEnvelope
  property_count: 5
  slug: ikea-sales-item-availability-envelope
- name: AvailabilityError
  property_count: 3
  slug: ikea-sales-item-availability-error
- name: Availability
  property_count: 6
  slug: ikea-sales-item-availability
- name: ClassUnitKey
  property_count: 2
  slug: ikea-sales-item-class-unit-key
- name: expandOption
  property_count: 0
  slug: ikea-sales-item-expand-option
- name: ItemKey
  property_count: 2
  slug: ikea-sales-item-item-key
- name: itemType
  property_count: 0
  slug: ikea-sales-item-item-type
- name: SalesLocation
  property_count: 3
  slug: ikea-sales-item-sales-location
- name: Category
  property_count: 4
  slug: ikea-search-category
- name: CommonProperties
  property_count: 2
  slug: ikea-search-common-properties
- name: itemType
  property_count: 0
  slug: ikea-search-item-type
- name: MoreProductsEnvelope
  property_count: 1
  slug: ikea-search-more-products-envelope
- name: SearchPart
  property_count: 9
  slug: ikea-search-part
- name: ProductListPageEnvelope
  property_count: 9
  slug: ikea-search-product-list-page-envelope
- name: Product
  property_count: 31
  slug: ikea-search-product
- name: Store
  property_count: 18
  slug: ikea-store
json_structures:
- name: IKEA After Purchase Ordering Part Structure
  property_count: 8
  slug: ikea-after-purchase-ordering-part-structure
- name: IKEA After Purchase Ordering Product Parts Structure
  property_count: 5
  slug: ikea-after-purchase-ordering-product-parts-structure
- name: IKEA After Purchase Ordering Search Part Structure
  property_count: 9
  slug: ikea-after-purchase-ordering-search-part-structure
- name: IKEA After Purchase Ordering Status Structure
  property_count: 0
  slug: ikea-after-purchase-ordering-status-structure
- name: IKEA Product Catalog Category Structure
  property_count: 5
  slug: ikea-product-catalog-category-structure
- name: IKEA Product Catalog Product Details Structure
  property_count: 15
  slug: ikea-product-catalog-product-details-structure
- name: IKEA Product Catalog Store Structure
  property_count: 18
  slug: ikea-product-catalog-store-structure
- name: IKEA Sales Item Availability Envelope Structure
  property_count: 5
  slug: ikea-sales-item-availability-envelope-structure
- name: IKEA Sales Item Availability Error Structure
  property_count: 3
  slug: ikea-sales-item-availability-error-structure
- name: IKEA Sales Item Availability Structure
  property_count: 6
  slug: ikea-sales-item-availability-structure
- name: IKEA Sales Item Class Unit Key Structure
  property_count: 2
  slug: ikea-sales-item-class-unit-key-structure
- name: IKEA Sales Item Expand Option Structure
  property_count: 0
  slug: ikea-sales-item-expand-option-structure
- name: IKEA Sales Item Item Key Structure
  property_count: 2
  slug: ikea-sales-item-item-key-structure
- name: IKEA Sales Item Item Type Structure
  property_count: 0
  slug: ikea-sales-item-item-type-structure
- name: IKEA Sales Item Sales Location Structure
  property_count: 3
  slug: ikea-sales-item-sales-location-structure
- name: IKEA Search Category Structure
  property_count: 4
  slug: ikea-search-category-structure
- name: IKEA Search Common Properties Structure
  property_count: 2
  slug: ikea-search-common-properties-structure
- name: IKEA Search Item Type Structure
  property_count: 0
  slug: ikea-search-item-type-structure
- name: IKEA Search More Products Envelope Structure
  property_count: 1
  slug: ikea-search-more-products-envelope-structure
- name: IKEA Search Product List Page Envelope Structure
  property_count: 9
  slug: ikea-search-product-list-page-envelope-structure
- name: IKEA Search Product Structure
  property_count: 31
  slug: ikea-search-product-structure
jsonld:
- class_count: 4
  name: Ikea After Purchase Ordering Context
  property_count: 14
  slug: ikea-after-purchase-ordering-context
- class_count: 18
  name: Ikea Context
  property_count: 101
  slug: ikea-context
- class_count: 3
  name: Ikea Product Catalog Context
  property_count: 34
  slug: ikea-product-catalog-context
- class_count: 8
  name: Ikea Sales Item Context
  property_count: 18
  slug: ikea-sales-item-context
- class_count: 5
  name: Ikea Search Context
  property_count: 45
  slug: ikea-search-context
layout: provider
modified: '2026-05-30'
name: IKEA
nav: Providers
network: true
overview: 'IKEA publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Availability API, Categories API, Parts API, and 3 more. Tagged areas include Retail, Home Furnishings, Consumer Products, Open Source, and Community.


  The IKEA catalog on APIs.io includes 5 JSON-LD contexts and 2 Spectral governance rulesets.


  IKEA''s developer surface includes support, authentication, engineering blog, code examples, and 35 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: IKEA — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ikea-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: IKEA API Rules
  rule_count: 34
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 19
  slug: ikea-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    - against: base
      contribution: -4.26
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 42.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.45
  coverage:
    artifact_dirs: 29
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 31.8
    contract_quality: 75.4
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 14.3
  open_source:
    applies: true
    score: 0.0
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ikea/ikea-2026-10-11T105636.png
security:
- kind: authentication
  name: IKEA Authentication
  slug: ikea-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IKEA Domain Security
  slug: ikea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IKEA Vulnerability Disclosure
  slug: ikea-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ikea
tags:
- Retail
- Home Furnishings
- Consumer Products
- Open Source
- Community
- Unofficial API
- Smart Home
- B2B
- Big-Box
- Buy Back
- Click and Collect
- Delivery
- E-Commerce
- Furniture
- Home Smart
- IKEA Family
- Kitchen
- Loyalty
- Mobile App
- Planning Tools
- Sustainability
- Swedish
website: https://www.ikea.com/
---
