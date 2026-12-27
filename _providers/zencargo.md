---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.2
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: 'Query bookings by Zencargo reference and retrieve booking details: cargo, consignor/consignee, forwarder, incoterms, load type, mode of transport, bills of lading, required delivery date, and attached'
  name: Zencargo Bookings API
  slug: zencargo-bookings-api
- description: Track shipment progress through scheduled carriage legs, cargo journey details (estimated/actual collection and delivery), and voyage milestones (collected, gate in, cargo aboard, departed/arrived ter
  name: Zencargo Shipment Visibility API
  slug: zencargo-shipment-visibility-api
- description: Create, query, update, close, and delete purchase orders and their ordered line items and SKU-level Lots. Keeps an ERP in sync with Zencargo as the source of truth for pre-booking PO data (cargo ready
  name: Zencargo Purchase Orders API
  slug: zencargo-purchase-orders-api
- description: Manage the product catalog - create, query, update, archive, and unarchive products (and core products with characteristics, dimensions, weights, tariff codes, and pricing), plus product categories an
  name: Zencargo Products API
  slug: zencargo-products-api
- description: Query packing lists for a booking (BOOKING_REFERENCE) or a specific cargo (CARGO_ID), returning per-container lines with the Lot and Product behind each packed item. Available for POs on FCL bookings.
  name: Zencargo Packing Lists API
  slug: zencargo-packing-lists-api
- description: Retrieve account details by UUID and search assignable accounts (customers, suppliers, manufacturers) and their locations to resolve the origin, destination, and manufacturer IDs referenced when creat
  name: Zencargo Accounts and Locations API
  slug: zencargo-accounts-locations-api
- description: Outbound HTTP webhooks. Zencargo POSTs a JSON payload (topic, targetType, targetId) to a customer-registered HTTPS callback URL when events such as BOOKING_CREATED occur, signed with a base64 Zencargo
  name: Zencargo Webhooks
  slug: zencargo-webhooks
- baseURL: https://zawesomedev.api.staging.zencargo.com
  baseurl_source: declared
  description: Zencargo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-12); not the provider's own document.
  name: Zencargo API
  slug: zencargo-api
artifact_total: 16
collections:
- collection_type: open
  name: Zencargo GraphQL API
  slug: open-zencargo
common:
- group: design
  href: https://artifacts.apis.io/zencargo/rules/zencargo-rules.yml
  title: ''
  type: Spectral
  url: rules/zencargo-rules.yml
- group: design
  href: https://artifacts.apis.io/zencargo/vocabulary/zencargo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zencargo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zencargo/conformance/zencargo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zencargo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zencargo/llms/zencargo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zencargo-llms.txt
- group: agent
  href: https://artifacts.apis.io/zencargo/mcp/zencargo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zencargo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zencargo/well-known/zencargo-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zencargo-help-security.txt
- group: agent
  href: https://artifacts.apis.io/zencargo/well-known/zencargo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zencargo-well-known.yml
- group: other
  href: https://artifacts.apis.io/zencargo/hosts/zencargo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zencargo-hosts.yml
- group: other
  href: https://artifacts.apis.io/zencargo/vendors/zencargo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zencargo-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://api-docs.zencargo.com/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zencargo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.zencargo.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zencargo.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.zencargo.com/press/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zencargo.com/get-started/
- group: auth
  href: https://artifacts.apis.io/zencargo/security/zencargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zencargo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zencargo/authentication/zencargo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zencargo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zencargo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zencargo
- group: company
  title: ''
  type: Website
  url: https://www.zencargo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.zencargo.com/
- group: commercial
  href: https://artifacts.apis.io/zencargo/plans/zencargo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zencargo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zencargo/rate-limits/zencargo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zencargo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zencargo/finops/zencargo-finops.yml
  title: ''
  type: FinOps
  url: finops/zencargo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.zencargo.com/resources/
created: '2026-07-12'
description: Zencargo is a digital freight forwarder and supply-chain visibility platform for ocean, air, road, and rail shipments. Its GraphQL API gives enterprise customers programmatic access to bookings, shipment tracking and voyage milestones, purchase orders, products, packing lists, and accounts, plus HTTP webhooks for booking and purchase-order events. The API is customer-provisioned - each account is issued a dedicated staging and production endpoint and API-key credentials by their Zencargo account manager.
finops:
- has_sources: true
  method: generated
  name: Zencargo Finops
  primary_unit: ''
  service_category: Logistics and Supply Chain
  slug: zencargo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zencargo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zencargo.com over HTTP.
  name: Zencargo MCP Server
  slug: zencargo
modified: '2026-07-12'
name: Zencargo
nav: Providers
network: true
overview: 'Zencargo is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Freight Forwarding, Supply Chain, Logistics, Ocean Freight, and Shipment Tracking.


  The Zencargo catalog on APIs.io includes 1 Spectral governance ruleset.


  Zencargo''s developer surface includes support, getting-started guide, authentication, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Zencargo Plans Pricing
  plan_count: 1
  slug: zencargo-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: Zencargo Rate Limits
  slug: zencargo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Zencargo API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: zencargo-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.95
  coverage:
    artifact_dirs: 26
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 19.8
    developer_ergonomics: 46.5
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 33.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zencargo/zencargo-2026-09-02T171600.png
security:
- kind: authentication
  name: Zencargo Authentication
  slug: zencargo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zencargo Domain Security
  slug: zencargo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zencargo
tags:
- Freight Forwarding
- Supply Chain
- Logistics
- Ocean Freight
- Shipment Tracking
- Booking
- Supply Chain Visibility
- Freight
- Software-as-a-Service
- GraphQL
website: https://www.zencargo.com/
---
