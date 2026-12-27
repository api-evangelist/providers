---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Prodigi Agentic Access
  operation_count: 10
  slug: prodigi-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 2
apis:
- baseURL: https://api.prodigi.com/v4.0
  baseurl_source: declared
  description: Create, retrieve, list, and act on print orders.
  name: Prodigi Orders API
  slug: prodigi-orders-api
- baseURL: https://api.prodigi.com/v4.0
  baseurl_source: declared
  description: Query the product catalogue by SKU.
  name: Prodigi Products API
  slug: prodigi-products-api
- baseURL: https://api.prodigi.com/v4.0
  baseurl_source: declared
  description: Request pricing and shipping breakdowns before ordering.
  name: Prodigi Quotes API
  slug: prodigi-quotes-api
- baseURL: https://api.prodigi.com/v5
  baseurl_source: declared
  description: Upload or import artwork, check print suitability, and generate transformations and mockups.
  name: Prodigi Assets API
  slug: prodigi-assets-api
- baseURL: https://api.prodigi.com/v5
  baseurl_source: declared
  description: List account invoices and download their documents. Read-only.
  name: Prodigi Billing API
  slug: prodigi-billing-api
- baseURL: https://api.prodigi.com/v5
  baseurl_source: declared
  description: Browse Prodigi's printable range, SKUs, sizes, print areas, and attributes. Read-only; use Quotes for costs.
  name: Prodigi Catalogue API
  slug: prodigi-catalogue-api
- baseURL: https://api.prodigi.com/v5
  baseurl_source: declared
  description: Manage your account profile, order pause window, email preferences, tax identifiers, and branding sets.
  name: Prodigi Configuration API
  slug: prodigi-configuration-api
- baseURL: https://api.prodigi.com/v5
  baseurl_source: declared
  description: Manage connected stores, synced products and orders, catalogue mappings, automatic fulfilment, and listings.
  name: Prodigi Sales Channels API
  slug: prodigi-sales-channels-api
- baseURL: https://api.prodigi.com/v5
  baseurl_source: declared
  description: Read shipment and tracking details. Find shipment IDs through `/orders/{orderId}/shipments`.
  name: Prodigi Shipments API
  slug: prodigi-shipments-api
- baseURL: https://api.prodigi.com/v5
  baseurl_source: declared
  description: Receive signed event updates at your HTTPS endpoint. Save the signing secret and test delivery with `:ping`. See `WebhookPayload` for signature verification. Return `2xx` within 15 seconds. Failed del
  name: Prodigi Webhooks API
  slug: prodigi-webhooks-api
artifact_total: 67
asyncapis:
- description: ''
  name: Prodigi Webhooks
  slug: prodigi-webhooks
collections:
- collection_type: open
  name: Prodigi Print Orders API
  slug: open-prodigi-orders-api
- collection_type: open
  name: Prodigi Print Orders Products API
  slug: open-prodigi-products-api
- collection_type: open
  name: Prodigi Print Orders Quotes API
  slug: open-prodigi-quotes-api
- collection_type: open
  name: Prodigi Print API
  slug: open-prodigi
common:
- group: design
  href: https://artifacts.apis.io/prodigi/asyncapi/prodigi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prodigi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prodigi/rules/prodigi-rules.yml
  title: ''
  type: Spectral
  url: rules/prodigi-rules.yml
- group: design
  href: https://artifacts.apis.io/prodigi/json-ld/prodigi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prodigi-context.jsonld
- group: design
  href: https://artifacts.apis.io/prodigi/vocabulary/prodigi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prodigi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prodigi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prodigi/data-model/prodigi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prodigi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/prodigi/changelog/prodigi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prodigi-changelog.yml
- group: design
  href: https://artifacts.apis.io/prodigi/conventions/prodigi-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/prodigi-conventions.yml
- group: design
  href: https://artifacts.apis.io/prodigi/conventions/prodigi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prodigi-conventions.yml
- group: operate
  href: https://artifacts.apis.io/prodigi/lifecycle/prodigi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/prodigi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prodigi/lifecycle/prodigi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prodigi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prodigi/errors/prodigi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prodigi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prodigi/conformance/prodigi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prodigi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prodigi/llms/prodigi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prodigi-llms.txt
- group: agent
  href: https://artifacts.apis.io/prodigi/well-known/prodigi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prodigi-well-known.yml
- group: other
  href: https://artifacts.apis.io/prodigi/hosts/prodigi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prodigi-hosts.yml
- group: build
  href: https://artifacts.apis.io/prodigi/integrations/prodigi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/prodigi-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/prodigi/packages/prodigi-packages.yml
  title: ''
  type: SDKs
  url: packages/prodigi-packages.yml
- group: build
  href: https://artifacts.apis.io/prodigi/packages/prodigi-packages.yml
  title: ''
  type: Packages
  url: packages/prodigi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prodigi.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.prodigi.com/wix-print-on-demand/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prodigi.com/privacy-and-cookie-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.prodigi.com/getting-started/
- group: other
  href: https://artifacts.apis.io/prodigi/capabilities/prodigi-capability-edges.yml
  title: Prodigi Business Capability Map
  type: CapabilityMap
  url: capabilities/prodigi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prodigi/agentic-access/prodigi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prodigi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prodigi/security/prodigi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodigi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prodigi/authentication/prodigi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prodigi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Prodigi-Group
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prodigi
- group: company
  title: ''
  type: Website
  url: https://www.prodigi.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.prodigi.com/print-api/docs/
- group: commercial
  href: https://artifacts.apis.io/prodigi/plans/prodigi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prodigi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prodigi/rate-limits/prodigi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prodigi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prodigi/finops/prodigi-finops.yml
  title: ''
  type: FinOps
  url: finops/prodigi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.prodigi.com/blog/
created: '2026-06-25'
description: Prodigi is a global print-on-demand and dropshipping platform that connects merchants to a worldwide network of print labs. The Prodigi Print API (v4.0) lets developers create and manage print orders, fetch real-time quotes, and query the product catalogue, with print and shipping fulfilled at wholesale prices direct from the manufacturer.
finops:
- has_sources: true
  method: generated
  name: Prodigi Finops
  primary_unit: ''
  service_category: Print and Fulfillment
  slug: prodigi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prodigi.png
json_schemas:
- name: ActionOutcomeResponse
  property_count: 2
  slug: prodigi-action-outcome-response
- name: AssetCreateRequest
  property_count: 4
  slug: prodigi-asset-create-request
- name: AssetCreateResponse
  property_count: 3
  slug: prodigi-asset-create-response
- name: AssetListResponse
  property_count: 4
  slug: prodigi-asset-list-response
- name: AssetTransformationCreateRequest
  property_count: 3
  slug: prodigi-asset-transformation-create-request
- name: AssetTransformationListResponse
  property_count: 4
  slug: prodigi-asset-transformation-list-response
- name: BrandingCreateRequest
  property_count: 3
  slug: prodigi-branding-create-request
- name: BrandingListResponse
  property_count: 4
  slug: prodigi-branding-list-response
- name: BrandingUpdateRequest
  property_count: 3
  slug: prodigi-branding-update-request
- name: CatalogueAttributeListResponse
  property_count: 4
  slug: prodigi-catalogue-attribute-list-response
- name: CatalogueCategoryListResponse
  property_count: 4
  slug: prodigi-catalogue-category-list-response
- name: CatalogueProductListResponse
  property_count: 4
  slug: prodigi-catalogue-product-list-response
- name: CatalogueSearchResponse
  property_count: 4
  slug: prodigi-catalogue-search-response
- name: CatalogueVariantListResponse
  property_count: 4
  slug: prodigi-catalogue-variant-list-response
- name: CatalogueVariantSpineResponse
  property_count: 1
  slug: prodigi-catalogue-variant-spine-response
- name: CreateOrderRequest
  property_count: 8
  slug: prodigi-create-order-request
- name: InvoiceDownloadLinksRequest
  property_count: 1
  slug: prodigi-invoice-download-links-request
- name: InvoiceDownloadLinksResponse
  property_count: 1
  slug: prodigi-invoice-download-links-response
- name: InvoiceListResponse
  property_count: 4
  slug: prodigi-invoice-list-response
- name: ListingCreateRequest
  property_count: 5
  slug: prodigi-listing-create-request
- name: ListingListResponse
  property_count: 4
  slug: prodigi-listing-list-response
- name: ListingUpdateRequest
  property_count: 3
  slug: prodigi-listing-update-request
- name: MerchantSettingsResponse
  property_count: 1
  slug: prodigi-merchant-settings-response
- name: MerchantSettingsUpdateRequest
  property_count: 3
  slug: prodigi-merchant-settings-update-request
- name: MockupListResponse
  property_count: 4
  slug: prodigi-mockup-list-response
- name: OrderActionsResponse
  property_count: 5
  slug: prodigi-order-actions-response
- name: OrderListResponse
  property_count: 2
  slug: prodigi-order-list-response
- name: ProductDetailsResponse
  property_count: 2
  slug: prodigi-product-details-response
- name: ProductMappingCreateRequest
  property_count: 4
  slug: prodigi-product-mapping-create-request
- name: ProductMappingListResponse
  property_count: 4
  slug: prodigi-product-mapping-list-response
- name: QuoteRequest
  property_count: 4
  slug: prodigi-quote-request
- name: QuoteResponse
  property_count: 2
  slug: prodigi-quote-response
- name: Recipient
  property_count: 4
  slug: prodigi-recipient
- name: ShipmentResponse
  property_count: 1
  slug: prodigi-shipment-response
- name: ShippingMethod
  property_count: 0
  slug: prodigi-shipping-method
- name: TaxNumberRequest
  property_count: 1
  slug: prodigi-tax-number-request
- name: UpstreamProductListResponse
  property_count: 4
  slug: prodigi-upstream-product-list-response
- name: WebhookCreateRequest
  property_count: 3
  slug: prodigi-webhook-create-request
- name: WebhookCreatedResponse
  property_count: 1
  slug: prodigi-webhook-created-response
- name: WebhookListResponse
  property_count: 4
  slug: prodigi-webhook-list-response
- name: WebhookPingResponse
  property_count: 1
  slug: prodigi-webhook-ping-response
- name: WebhookResponse
  property_count: 1
  slug: prodigi-webhook-response
- name: WebhookUpdateRequest
  property_count: 3
  slug: prodigi-webhook-update-request
jsonld:
- class_count: 120
  name: Prodigi Context
  property_count: 156
  slug: prodigi-context
layout: provider
modified: '2026-06-25'
name: Prodigi
nav: Providers
network: true
overview: 'Prodigi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Orders API, Products API, Quotes API, and 7 more. Tagged areas include Print on Demand, Printing, Dropshipping, Fulfillment, and E-Commerce.


  The Prodigi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Prodigi''s developer surface includes changelog, support, getting-started guide, authentication, documentation, engineering blog, and 29 more developer resources.'
plans:
- name: Prodigi Plans Pricing
  plan_count: 2
  slug: prodigi-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Prodigi Rate Limits
  slug: prodigi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Prodigi API Rules
  rule_count: 62
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 16
  slug: prodigi-rules
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.11
  coverage:
    artifact_dirs: 35
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 83.3
    developer_ergonomics: 56.4
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 70.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prodigi/prodigi-2026-09-02T152115.png
security:
- kind: authentication
  name: Prodigi Authentication
  slug: prodigi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Prodigi Domain Security
  slug: prodigi-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-order
  slug: prodigi-get-order
  url: https://artifacts.apis.io/prodigi/skills/prodigi-get-order.md
slug: prodigi
tags:
- Print on Demand
- Printing
- Dropshipping
- Fulfillment
- E-Commerce
website: https://www.prodigi.com
---
