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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 19.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Canto Agentic Access
  operation_count: 75
  slug: canto-agentic-access
  summary_line: 75 operations · 50 acting
api_count: 1
apis:
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: Perform bulk products operation on a Product Catalog These endpoints allow you to add or remove products that are associated with a specific product catalog in bulk.
  name: Canto Bulk Products Catalogs API
  slug: canto-bulk-products-catalogs-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: Perform bulk products operation on a Product Channel Template These endpoints allow you to add or remove products that are associated with a specific channel template in bulk.
  name: Canto Bulk Products Channel Templates API
  slug: canto-bulk-products-channel-templates-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The dimensions API from Canto — 2 operation(s) for dimensions.
  name: Canto Dimensions API
  slug: canto-dimensions-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: 'API endpoints for filtering product attributes. Allows filtering and retrieving product attributes based on various criteria including: - Exact value matches - Partial text matches - Multiple value ma'
  name: Canto Filter API
  slug: canto-filter-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: 'API endpoints for configuring how CSV imports should be processed. This includes: - Mapping CSV headers to product attributes - Configuring how product variations should be handled - Setting up catego'
  name: Canto Import Settings API
  slug: canto-import-settings-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: API endpoint for importing products from a CSV file. Supports multipart form data uploads with import configuration.
  name: Canto Imports API
  slug: canto-imports-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The options API from Canto — 2 operation(s) for options.
  name: Canto Options API
  slug: canto-options-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The product_catalog_products API from Canto — 2 operation(s) for product_catalog_products.
  name: Canto Product Catalog Products API
  slug: canto-product-catalog-products-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The product_catalogs API from Canto — 2 operation(s) for product_catalogs.
  name: Canto Product Catalogs API
  slug: canto-product-catalogs-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The product_categories API from Canto — 2 operation(s) for product_categories.
  name: Canto Product Categories API
  slug: canto-product-categories-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: Manage products associated with product channel templates.
  name: Canto Product Channel Template Products API
  slug: canto-product-channel-template-products-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: Product Channel Templates define the structure and configuration for importing and exporting product data into and out of Canto PIM.
  name: Canto Product Channel Templates API
  slug: canto-product-channel-templates-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The product_custom_attributes API from Canto — 2 operation(s) for product_custom_attributes.
  name: Canto Product Custom Attributes API
  slug: canto-product-custom-attributes-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: Product Share Links allow you to create shareable links for products that can be accessed outside the PIM system. These links can have custom names and optionally expire.
  name: Canto Product Share Links API
  slug: canto-product-share-links-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The product_types API from Canto — 2 operation(s) for product_types.
  name: Canto Product Types API
  slug: canto-product-types-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The products API from Canto — 4 operation(s) for products.
  name: Canto Products API
  slug: canto-products-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The variants API from Canto — 4 operation(s) for variants.
  name: Canto Variants API
  slug: canto-variants-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: The webhook_events API from Canto — 2 operation(s) for webhook_events.
  name: Canto Webhook Events API
  slug: canto-webhook-events-api
- baseURL: https://api.canto.com/
  baseurl_source: declared
  description: Webhooks are used to notify your application when certain events occur within the system. They can be configured to send a POST request to a specified URL when a specific event happens. Available reso
  name: Canto Webhooks API
  slug: canto-webhooks-api
artifact_total: 70
collections:
- collection_type: open
  name: Canto PIM bulk_products_catalogs API
  slug: open-canto-bulk-products-catalogs-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs bulk_products_channel_templates API
  slug: open-canto-bulk-products-channel-templates-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs dimensions API
  slug: open-canto-dimensions-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs filter API
  slug: open-canto-filter-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs import_settings API
  slug: open-canto-import-settings-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs imports API
  slug: open-canto-imports-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs options API
  slug: open-canto-options-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_catalog_products API
  slug: open-canto-product-catalog-products-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_catalogs API
  slug: open-canto-product-catalogs-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_categories API
  slug: open-canto-product-categories-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_channel_template_products API
  slug: open-canto-product-channel-template-products-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_channel_templates API
  slug: open-canto-product-channel-templates-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_custom_attributes API
  slug: open-canto-product-custom-attributes-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_share_links API
  slug: open-canto-product-share-links-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs product_types API
  slug: open-canto-product-types-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs products API
  slug: open-canto-products-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs variants API
  slug: open-canto-variants-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs webhook_events API
  slug: open-canto-webhook-events-api
- collection_type: open
  name: Canto PIM bulk_products_catalogs webhooks API
  slug: open-canto-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/canto/capabilities/canto-capability-edges.yml
  title: Canto Business Capability Map
  type: CapabilityMap
  url: capabilities/canto-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/canto/agentic-access/canto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/canto-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/canto/security/canto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/canto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/canto/security/canto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/canto/authentication/canto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/canto-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.canto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.canto.com/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/canto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/canto
- group: company
  title: ''
  type: Blog
  url: https://www.canto.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.canto.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.saashub.com/canto-status
- group: other
  title: ''
  type: X
  url: https://x.com/canto
- group: commercial
  href: https://artifacts.apis.io/canto/plans/canto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/canto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/canto/rate-limits/canto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/canto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/canto/finops/canto-finops.yml
  title: ''
  type: FinOps
  url: finops/canto-finops.yml
created: '2026-06-13'
description: Canto is a digital asset management (DAM) platform offering a fully documented REST API for organizing, tagging, distributing, and sharing brand assets including images, videos, and documents across teams and channels. The API uses OAuth 2.0 for authentication and provides endpoints for asset search, metadata management, folder and album operations, automated workflows, and asset distribution.
examples:
- key_count: 1
  name: Canto Get_Api_V1_Product_Channel_Templates 200 Response
  slug: canto-get_api_v1_product_channel_templates-200-response
- key_count: 8
  name: Canto Get_Api_V1_Product_Channel_Templates_Id 200 Response
  slug: canto-get_api_v1_product_channel_templates_id-200-response
- key_count: 2
  name: Canto Get_Api_V1_Products_Product_Id_Variants 200 Response
  slug: canto-get_api_v1_products_product_id_variants-200-response
- key_count: 4
  name: Canto Get_Api_V1_Products_Product_Id_Variants_Id 200 Response
  slug: canto-get_api_v1_products_product_id_variants_id-200-response
- key_count: 4
  name: Canto Patch_Api_V1_Products_Product_Id_Variants_Id 200 Response
  slug: canto-patch_api_v1_products_product_id_variants_id-200-response
- key_count: 3
  name: Canto Post_Api_V1_Bulk_Products_Catalogs Request
  slug: canto-post_api_v1_bulk_products_catalogs-request
- key_count: 3
  name: Canto Post_Api_V1_Bulk_Products_Channel_Templates Request
  slug: canto-post_api_v1_bulk_products_channel_templates-request
- key_count: 1
  name: Canto Post_Api_V1_Product_Catalogs_Product_Catalog_Id_Products Request
  slug: canto-post_api_v1_product_catalogs_product_catalog_id_products-request
- key_count: 8
  name: Canto Post_Api_V1_Product_Channel_Templates 201 Response
  slug: canto-post_api_v1_product_channel_templates-201-response
- key_count: 3
  name: Canto Post_Api_V1_Product_Channel_Templates Request
  slug: canto-post_api_v1_product_channel_templates-request
- key_count: 4
  name: Canto Post_Api_V1_Products_Product_Id_Variants 200 Response
  slug: canto-post_api_v1_products_product_id_variants-200-response
- key_count: 8
  name: Canto Put_Api_V1_Product_Channel_Templates_Id 200 Response
  slug: canto-put_api_v1_product_channel_templates_id-200-response
- key_count: 2
  name: Canto Put_Api_V1_Product_Channel_Templates_Id Request
  slug: canto-put_api_v1_product_channel_templates_id-request
- key_count: 4
  name: Canto Put_Api_V1_Products_Product_Id_Variants_Id 200 Response
  slug: canto-put_api_v1_products_product_id_variants_id-200-response
finops:
- has_sources: false
  method: generated
  name: Canto Finops
  primary_unit: ''
  service_category: ''
  slug: canto-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/canto.png
json_schemas:
- name: catalog
  property_count: 9
  slug: canto-catalog
- name: category
  property_count: 3
  slug: canto-category
- name: custom_attribute_mapping
  property_count: 3
  slug: canto-custom-attribute-mapping
- name: dimension
  property_count: 3
  slug: canto-dimension
- name: product_channel_template_summary
  property_count: 7
  slug: canto-product-channel-template-summary
- name: product_channel_template
  property_count: 8
  slug: canto-product-channel-template
- name: product_channel_templates_response
  property_count: 1
  slug: canto-product-channel-templates-response
- name: product_share_link_properties
  property_count: 7
  slug: canto-product-share-link-properties
- name: webhook_properties
  property_count: 5
  slug: canto-webhook-properties
jsonld:
- class_count: 27
  name: Canto Context
  property_count: 10
  slug: canto-context
layout: provider
modified: '2026-06-13'
name: Canto
nav: Providers
network: true
overview: 'Canto publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Bulk Products Catalogs API, Bulk Products Channel Templates API, Dimensions API, and 16 more. Tagged areas include Digital Asset Management, Brand Assets, Image, Video, and Documents.


  The Canto catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Canto''s developer surface includes authentication, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Canto Plans Pricing
  plan_count: 4
  slug: canto-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Canto Rate Limits
  slug: canto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Canto — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: canto-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 18.4
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.3
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 63.5
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/canto/canto-2026-06-20T173928.png
security:
- kind: authentication
  name: Canto Authentication
  slug: canto-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Canto Domain Security
  slug: canto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Canto Trust Center
  slug: canto-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: canto
tags:
- Digital Asset Management
- Brand Assets
- Image
- Video
- Documents
- Media Library
- Asset Distribution
website: https://www.canto.com/
---
