---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Organizely Agentic Access
  operation_count: 27
  slug: organizely-agentic-access
  summary_line: 27 operations · 1 acting
api_count: 1
apis:
- description: Read-only remote Model Context Protocol server that lets Claude, Codex and other MCP clients query an organization's live Organizely data (catalog, inventory, warehouse bins, orders, purchasing, forec
  name: Organizely MCP Server
  slug: organizely-mcp
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only merchant-defined adjustment-reason labels — resolves an adjustment's `reasonId` to its display label.
  name: Organizely Adjustment Reasons API
  slug: organizely-adjustment-reasons-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: 'Read-only bills of materials: what goes into each item you build, one line per component or untracked part, with the quantity one built unit takes.'
  name: Organizely Bills of Materials API
  slug: organizely-bills-of-materials-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only lookup of the merchant's own custom fields, for both record types — resolves a purchase order's `customFields[]` entries to their full definition (label, type, pick-list options, display ord
  name: Organizely Custom Field Definitions API
  slug: organizely-custom-field-definitions-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only multi-line stock-adjustment documents (signed deltas + a canonical reason).
  name: Organizely Inventory Adjustments API
  slug: organizely-inventory-adjustments-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only bin assignments — which bin each item is assigned to and the bin's recorded count of it.
  name: Organizely Inventory Bins API
  slug: organizely-inventory-bins-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only per-location stock rows — the single source of truth for stock on this API.
  name: Organizely Inventory Levels API
  slug: organizely-inventory-levels-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only per-lot stock rows — one row per lot, store location and pool.
  name: Organizely Inventory Lots API
  slug: organizely-inventory-lots-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only lot records — the identity and expiry record for a tracked lot of an item, with no quantity on it.
  name: Organizely Lots API
  slug: organizely-lots-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only production batches — work orders built and posted together from one sheet, one row per batch with a row per work order.
  name: Organizely Production Batches API
  slug: organizely-production-batches-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only product catalog shells (no variants embedded, no stock, no cost).
  name: Organizely Products API
  slug: organizely-products-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only purchase order retrieval.
  name: Organizely Purchase Orders API
  slug: organizely-purchase-orders-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only sales-channel lookup — resolves a channel id or shop domain to a name and its current state.
  name: Organizely Sales Channels API
  slug: organizely-sales-channels-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only store-location lookup — resolves `storeLocationId` / `receivingLocationId` references to names.
  name: Organizely Store Locations API
  slug: organizely-store-locations-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only supplier records — identity, contacts, address, default business terms, and billing currency.
  name: Organizely Suppliers API
  slug: organizely-suppliers-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: 'Per-item supplier terms: one row per item and supplier, with that supplier''s SKU, price, pack size, lead time and order minimum. Also includes the API''s one write endpoint, which updates lead times, m'
  name: Organizely Variant Suppliers API
  slug: organizely-variant-suppliers-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only flat product-variant rows (catalog + pricing + the resolved unit cost; no stock numbers).
  name: Organizely Variants API
  slug: organizely-variants-api
- baseURL: https://organizely.io
  baseurl_source: declared
  description: Read-only work orders — one row per work order, released or later, with its builds, the materials they consumed, and the time and labor production batches recorded on them.
  name: Organizely Work Orders API
  slug: organizely-work-orders-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/organizely/mcp/organizely-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/organizely-mcp.yml
- group: agent
  href: https://artifacts.apis.io/organizely/agentic-access/organizely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/organizely-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/organizely/rate-limits/organizely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/organizely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/organizely/plans/organizely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/organizely-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/organizely/rules/organizely-rules.yml
  title: ''
  type: Spectral
  url: rules/organizely-rules.yml
- group: design
  href: https://artifacts.apis.io/organizely/json-ld/organizely-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/organizely-context.jsonld
- group: design
  href: https://artifacts.apis.io/organizely/vocabulary/organizely-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/organizely-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/organizely/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/organizely/data-model/organizely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/organizely-data-model.yml
- group: operate
  href: https://artifacts.apis.io/organizely/changelog/organizely-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/organizely-changelog.yml
- group: design
  href: https://artifacts.apis.io/organizely/conventions/organizely-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/organizely-conventions.yml
- group: design
  href: https://artifacts.apis.io/organizely/conventions/organizely-conventions.yml
  title: ''
  type: Conventions
  url: conventions/organizely-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.organizely.io/
- group: design
  href: https://artifacts.apis.io/organizely/lifecycle/organizely-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/organizely-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/organizely/errors/organizely-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/organizely-problem-types.yml
- group: design
  href: https://artifacts.apis.io/organizely/conformance/organizely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/organizely-conformance.yml
- group: other
  href: https://artifacts.apis.io/organizely/hosts/organizely-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/organizely-hosts.yml
- group: build
  href: https://artifacts.apis.io/organizely/integrations/organizely-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/organizely-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/organizely/vendors/organizely-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/organizely-vendors.yml
- group: auth
  href: https://artifacts.apis.io/organizely/authentication/organizely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/organizely-authentication.yml
- group: auth
  href: https://artifacts.apis.io/organizely/security/organizely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/organizely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://organizely.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.organizely.io/
- group: docs
  title: ''
  type: APIReference
  url: https://organizely.io/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.organizely.io/p/S9jmSalzbC-90K/Quickstart-Guide
- group: operate
  title: ''
  type: Support
  url: https://docs.organizely.io/p/Vxcq5O49DrHE-6/Contact-Support
- group: company
  title: ''
  type: Blog
  url: https://organizely.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.organizely.io/p/4FhCGYsm8xnfp6/News-and-Updates
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.organizely.io/p/gODkpnHB-fE-56/Billing-and-plans
- group: start
  title: ''
  type: Login
  url: https://organizely.io/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://organizely.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://organizely.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://organizely.io/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://organizely.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://organizely.io/privacy
created: '2026-12-23'
description: 'Organizely, Inc. (Y Combinator-backed) builds an AI-native operations platform for manufacturers and Shopify merchants: inventory and warehouse management, purchasing and suppliers, demand planning and forecasting, manufacturing work orders and bills of materials, with an in-app AI assistant (Oppy). Developers get a key-authenticated Public (Business Intelligence) API, mostly read-only, for pulling purchase orders, products, inventory, suppliers, lots and manufacturing data into BI or warehouse tools, plus a read-only remote MCP server for AI assistants.'
image: https://organizely.io/favicon.ico
json_schemas:
- name: InventoryAdjustmentListResponse
  property_count: 2
  slug: organizely-inventory-adjustment-list-response
- name: InventoryBinListResponse
  property_count: 2
  slug: organizely-inventory-bin-list-response
- name: InventoryLevelListResponse
  property_count: 2
  slug: organizely-inventory-level-list-response
- name: ProductionBatchListResponse
  property_count: 2
  slug: organizely-production-batch-list-response
- name: PurchaseOrderListResponse
  property_count: 2
  slug: organizely-purchase-order-list-response
- name: VariantSupplierListResponse
  property_count: 2
  slug: organizely-variant-supplier-list-response
jsonld:
- class_count: 83
  name: Organizely Context
  property_count: 243
  slug: organizely-context
layout: provider
mcp_servers:
- description: Official, read-only remote MCP server documented by Organizely. Clients (Claude Desktop, Claude Code, Codex CLI or any HTTP MCP client) connect to https://organizely.io/api/mcp with a personal orgz_mc
  name: Organizely MCP Server
  slug: organizely-mcp-server
modified: '2026-12-23'
name: Organizely
nav: Providers
network: true
overview: 'Organizely publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Adjustment Reasons API, Bills of Materials API, Custom Field Definitions API, and 15 more. Tagged areas include Company, Manufacturing, Inventory, Purchasing, and ERP.


  The Organizely catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Organizely''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 28 more developer resources.'
plans:
- name: Organizely Plans Pricing
  plan_count: 3
  slug: organizely-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Organizely Rate Limits
  slug: organizely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Organizely API Rules
  rule_count: 70
  severity_counts:
    error: 60
    hint: 0
    info: 2
    warn: 8
  slug: organizely-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.99
  coverage:
    artifact_dirs: 24
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Organizely Authentication
  slug: organizely-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Organizely Domain Security
  slug: organizely-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: organizely-sync-catalog-inventory
  slug: organizely-sync-catalog-inventory
  url: https://artifacts.apis.io/organizely/skills/organizely-sync-catalog-inventory.md
- name: organizely-sync-manufacturing
  slug: organizely-sync-manufacturing
  url: https://artifacts.apis.io/organizely/skills/organizely-sync-manufacturing.md
- name: organizely-sync-purchase-orders
  slug: organizely-sync-purchase-orders
  url: https://artifacts.apis.io/organizely/skills/organizely-sync-purchase-orders.md
- name: organizely-update-supplier-terms
  slug: organizely-update-supplier-terms
  url: https://artifacts.apis.io/organizely/skills/organizely-update-supplier-terms.md
slug: organizely
tags:
- Company
- Manufacturing
- Inventory
- Purchasing
- ERP
- Shopify
- MCP
- Business Intelligence
website: https://organizely.io/
---
