---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 68
  human_in_the_loop: 0
  name: OpenWrench Agentic Access
  operation_count: 191
  slug: openwrench-agentic-access
  summary_line: 191 operations · 68 acting
api_count: 3
apis:
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Asset Meters API from OpenWrench, for asset meters.
  name: OpenWrench Asset Meters API
  slug: openwrench-asset-meters-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Asset Models API from OpenWrench, for asset models.
  name: OpenWrench Asset Models API
  slug: openwrench-asset-models-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Buyer Companies API from OpenWrench, for buyer companies.
  name: OpenWrench Buyer Companies API
  slug: openwrench-buyer-companies-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Currency Exchange API from OpenWrench, for currency exchange.
  name: OpenWrench Currency Exchange API
  slug: openwrench-currency-exchange-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Individual equipment held per stock location
  name: OpenWrench Equipment Per Stock Location API
  slug: openwrench-equipment-per-stock-location-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Facilities the API key's contact can act at
  name: OpenWrench Facilities API
  slug: openwrench-facilities-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Me API from OpenWrench, for me.
  name: OpenWrench Me API
  slug: openwrench-me-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Part stocking records per stock location
  name: OpenWrench Parts Per Stock Location API
  slug: openwrench-parts-per-stock-location-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Planned Maintenance API from OpenWrench, for planned maintenance.
  name: OpenWrench Planned Maintenance API
  slug: openwrench-planned-maintenance-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Line items on purchase orders
  name: OpenWrench Purchase Order Line Items API
  slug: openwrench-purchase-order-line-items-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Line items on purchase requests
  name: OpenWrench Purchase Request Line Items API
  slug: openwrench-purchase-request-line-items-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Site Survey Walkthroughs API from OpenWrench, for site survey walkthroughs.
  name: OpenWrench Site Survey Walkthroughs API
  slug: openwrench-site-survey-walkthroughs-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Stock Location Inventory API from OpenWrench, for stock location inventory.
  name: OpenWrench Stock Location Inventory API
  slug: openwrench-stock-location-inventory-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Warehouses and mobile stock locations
  name: OpenWrench Stock Locations API
  slug: openwrench-stock-locations-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Supplier Network API from OpenWrench, for supplier network.
  name: OpenWrench Supplier Network API
  slug: openwrench-supplier-network-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The User Provisioning API from OpenWrench, for user provisioning.
  name: OpenWrench User Provisioning API
  slug: openwrench-user-provisioning-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Users API from OpenWrench, for users.
  name: OpenWrench Users API
  slug: openwrench-users-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Work Order Notes API from OpenWrench, for work order notes.
  name: OpenWrench Work Order Notes API
  slug: openwrench-work-order-notes-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Parts and equipment used on work orders
  name: OpenWrench Work Order Parts and Equipment API
  slug: openwrench-work-order-parts-and-equipment-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Read the asset label catalog and replace the labels applied to an asset.
  name: OpenWrench Asset Labels API
  slug: openwrench-asset-labels-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Asset Types API from OpenWrench, for asset types.
  name: OpenWrench Asset Types API
  slug: openwrench-asset-types-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Assets API from OpenWrench, for assets.
  name: OpenWrench Assets API
  slug: openwrench-assets-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Supplier equipment type catalog
  name: OpenWrench Equipment Types API
  slug: openwrench-equipment-types-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Files API from OpenWrench, for files.
  name: OpenWrench Files API
  slug: openwrench-files-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Invoices API from OpenWrench, for invoices.
  name: OpenWrench Invoices API
  slug: openwrench-invoices-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Locations API from OpenWrench, for locations.
  name: OpenWrench Locations API
  slug: openwrench-locations-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Supplier part catalog
  name: OpenWrench Parts API
  slug: openwrench-parts-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Ping API from OpenWrench, for ping.
  name: OpenWrench Ping API
  slug: openwrench-ping-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Proposals API from OpenWrench, for proposals.
  name: OpenWrench Proposals API
  slug: openwrench-proposals-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Receipts recorded against purchase order line items
  name: OpenWrench Purchase Order Receipts API
  slug: openwrench-purchase-order-receipts-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Supplier inventory purchase orders
  name: OpenWrench Purchase Orders API
  slug: openwrench-purchase-orders-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Supplier inventory purchase requests
  name: OpenWrench Purchase Requests API
  slug: openwrench-purchase-requests-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Regions API from OpenWrench, for regions.
  name: OpenWrench Regions API
  slug: openwrench-regions-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Service Calls API from OpenWrench, for service calls.
  name: OpenWrench Service Calls API
  slug: openwrench-service-calls-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Part/equipment vendors
  name: OpenWrench Vendors API
  slug: openwrench-vendors-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Read your work order label catalog and replace the labels applied to a work order.
  name: OpenWrench Work Order Labels API
  slug: openwrench-work-order-labels-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: The Work Orders API from OpenWrench, for work orders.
  name: OpenWrench Work Orders API
  slug: openwrench-work-orders-api
- baseURL: https://api.useopenwrench.com/api/external
  baseurl_source: declared
  description: Technician drive and work time logged in WrenchMode
  name: OpenWrench Wrench Mode API
  slug: openwrench-wrenchmode-api
artifact_total: 68
asyncapis:
- description: ''
  name: Openwrench Webhooks
  slug: openwrench-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/openwrench/well-known/openwrench-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openwrench-support-security.txt
- group: build
  href: https://artifacts.apis.io/openwrench/mcp/openwrench-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/openwrench-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/openwrench/mcp/openwrench-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openwrench-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openwrench/agentic-access/openwrench-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openwrench-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/openwrench/rate-limits/openwrench-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openwrench-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/openwrench/rules/openwrench-rules.yml
  title: ''
  type: Spectral
  url: rules/openwrench-rules.yml
- group: design
  href: https://artifacts.apis.io/openwrench/json-ld/openwrench-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openwrench-context.jsonld
- group: design
  href: https://artifacts.apis.io/openwrench/vocabulary/openwrench-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openwrench-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/openwrench/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/openwrench/asyncapi/openwrench-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openwrench-webhooks.yml
- group: design
  href: https://artifacts.apis.io/openwrench/data-model/openwrench-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openwrench-data-model.yml
- group: design
  href: https://artifacts.apis.io/openwrench/conventions/openwrench-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openwrench-conventions.yml
- group: design
  href: https://artifacts.apis.io/openwrench/errors/openwrench-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openwrench-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openwrench/conformance/openwrench-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openwrench-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openwrench/llms/openwrench-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openwrench-llms.txt
- group: other
  href: https://artifacts.apis.io/openwrench/a2a/openwrench-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openwrench-a2a.yml
- group: agent
  href: https://artifacts.apis.io/openwrench/well-known/openwrench-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openwrench-well-known.yml
- group: other
  href: https://artifacts.apis.io/openwrench/hosts/openwrench-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openwrench-hosts.yml
- group: build
  href: https://artifacts.apis.io/openwrench/integrations/openwrench-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openwrench-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openwrench/vendors/openwrench-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openwrench-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://api-docs.useopenwrench.com/buyer-api/webhooks
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.useopenwrench.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/openwrench/authentication/openwrench-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openwrench-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.useopenwrench.com
- group: auth
  href: https://artifacts.apis.io/openwrench/security/openwrench-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwrench-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.useopenwrench.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.useopenwrench.com/login
- group: operate
  title: ''
  type: Support
  url: https://support.useopenwrench.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useopenwrench.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useopenwrench.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.useopenwrench.com/contact
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.useopenwrench.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.useopenwrench.com/buyer-api/introduction
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.useopenwrench.com/privacy
created: '2026-12-23'
description: OpenWrench is facility maintenance and management software for multi-location brands and chains (restaurants, retail, grocery, convenience, fitness, healthcare), tracking work orders, vendors, assets, invoices and planned maintenance across every location, with a companion workspace for the service providers who do the work. Its External API exposes a Buyer API for facility operators, a Supplier API for service providers (work orders, service calls, quotes, invoices, WrenchMode time tracking, purchasing and inventory) and a partner Internal Teams API, all authenticated with an X-API-KEY plus OW-KEY header pair, plus work-order webhooks. Backed by Y Combinator.
image: https://www.useopenwrench.com/social-card.png
json_schemas:
- name: AssetMeterReadingListResponse
  property_count: 4
  slug: openwrench-asset-meter-reading-list-response
- name: BuyerSupplierRelationshipListResponse
  property_count: 4
  slug: openwrench-buyer-supplier-relationship-list-response
- name: EquipmentPerStockLocationListResponse
  property_count: 4
  slug: openwrench-equipment-per-stock-location-list-response
- name: InvoiceForDownloadListResponse
  property_count: 4
  slug: openwrench-invoice-for-download-list-response
- name: Note
  property_count: 24
  slug: openwrench-note
- name: PlannedMaintenanceScheduleListResponse
  property_count: 4
  slug: openwrench-planned-maintenance-schedule-list-response
- name: SupplierPurchaseOrderCreateRequest
  property_count: 19
  slug: openwrench-supplier-purchase-order-create-request
- name: SupplierPurchaseOrderIncomingLineItem
  property_count: 20
  slug: openwrench-supplier-purchase-order-incoming-line-item
- name: SupplierPurchaseOrderLineItemBulkItem
  property_count: 19
  slug: openwrench-supplier-purchase-order-line-item-bulk-item
- name: SupplierPurchaseOrderLineItemListResponse
  property_count: 4
  slug: openwrench-supplier-purchase-order-line-item-list-response
- name: SupplierPurchaseOrderReceiptListResponse
  property_count: 4
  slug: openwrench-supplier-purchase-order-receipt-list-response
- name: SupplierPurchaseOrderReceiptUpdateRequest
  property_count: 20
  slug: openwrench-supplier-purchase-order-receipt-update-request
- name: SupplierPurchaseRequestLineItemListResponse
  property_count: 4
  slug: openwrench-supplier-purchase-request-line-item-list-response
- name: WorkOrderLabelMappingListResponse
  property_count: 4
  slug: openwrench-work-order-label-mapping-list-response
- name: WrenchHubUserAnalyticsListResponse
  property_count: 4
  slug: openwrench-wrench-hub-user-analytics-list-response
- name: WrenchModeEventListResponse
  property_count: 4
  slug: openwrench-wrench-mode-event-list-response
jsonld:
- class_count: 120
  name: Openwrench Context
  property_count: 698
  slug: openwrench-context
layout: provider
mcp_servers:
- description: Remote MCP server at api-docs.useopenwrench.com over streamable HTTP; 3 tools listed.
  name: OpenWrench Docs MCP
  slug: openwrench-docs-mcp
modified: '2026-12-23'
name: OpenWrench
nav: Providers
network: true
overview: 'OpenWrench publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Asset Meters API, Asset Models API, Buyer Companies API, and 35 more. Tagged areas include Company, Facilities Management, Work Orders, Maintenance, and Field Service Management.


  The OpenWrench catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenWrench''s developer surface includes API reference, authentication, engineering blog, support, documentation, getting-started guide, and 28 more developer resources.'
plans:
- name: OpenWrench Plans Pricing
  plan_count: 0
  slug: openwrench-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: OpenWrench Rate Limits
  slug: openwrench-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: OpenWrench API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 12
  slug: openwrench-rules
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.65
  coverage:
    artifact_dirs: 25
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 48.3
    discoverability: 90.0
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 38
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OpenWrench Authentication
  slug: openwrench-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OpenWrench Domain Security
  slug: openwrench-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: openwrench-buyer-webhook-work-order-sync
  slug: openwrench-buyer-webhook-work-order-sync
  url: https://artifacts.apis.io/openwrench/skills/openwrench-buyer-webhook-work-order-sync.md
- name: openwrench-create-and-retrieve-work-order
  slug: openwrench-create-and-retrieve-work-order
  url: https://artifacts.apis.io/openwrench/skills/openwrench-create-and-retrieve-work-order.md
- name: openwrench-publish-draft-invoice
  slug: openwrench-publish-draft-invoice
  url: https://artifacts.apis.io/openwrench/skills/openwrench-publish-draft-invoice.md
- name: openwrench-submit-proposal
  slug: openwrench-submit-proposal
  url: https://artifacts.apis.io/openwrench/skills/openwrench-submit-proposal.md
- name: openwrench-supplier-work-order-lifecycle
  slug: openwrench-supplier-work-order-lifecycle
  url: https://artifacts.apis.io/openwrench/skills/openwrench-supplier-work-order-lifecycle.md
slug: openwrench
tags:
- Company
- Facilities Management
- Work Orders
- Maintenance
- Field Service Management
- Asset Management
- Procurement
- Invoicing
- Webhook
website: https://www.useopenwrench.com
---
