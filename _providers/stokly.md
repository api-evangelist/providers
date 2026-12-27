---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 170
  human_in_the_loop: 5
  name: Stokly Agentic Access
  operation_count: 389
  slug: stokly-agentic-access
  summary_line: 389 operations · 170 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage account registration, details and payment cards.
  name: Stokly Accounts API
  slug: stokly-accounts-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage reasons used on stock adjustments.
  name: Stokly Adjustment Reasons API
  slug: stokly-adjustment-reasons-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage stock adjustments.
  name: Stokly Adjustments API
  slug: stokly-adjustments-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage item attributes.
  name: Stokly Attributes API
  slug: stokly-attributes-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage sales channels.
  name: Stokly Channels API
  slug: stokly-channels-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage couriers and their options.
  name: Stokly Couriers API
  slug: stokly-couriers-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage credit notes.
  name: Stokly Credit Notes API
  slug: stokly-credit-notes-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage currencies and exchange rates.
  name: Stokly Currencies API
  slug: stokly-currencies-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage customer groups.
  name: Stokly Customer Groups API
  slug: stokly-customer-groups-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage customers, their contacts and their notes.
  name: Stokly Customers API
  slug: stokly-customers-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Read dispatch providers, services and carriers.
  name: Stokly Dispatch API
  slug: stokly-dispatch-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage goods out notes and their packages.
  name: Stokly Goods Out Notes API
  slug: stokly-goods-out-notes-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage goods receipts.
  name: Stokly Goods Receipts API
  slug: stokly-goods-receipts-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Read inventory records.
  name: Stokly Inventory API
  slug: stokly-inventory-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Read and create inventory movements.
  name: Stokly Inventory Movements API
  slug: stokly-inventory-movements-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage catalogue items and their sub-resources (barcodes, attribute values, bill of materials, composing items, units of measure, manufacturing costs, preferred storage locations).
  name: Stokly Items API
  slug: stokly-items-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage item listings on a channel.
  name: Stokly Listings API
  slug: stokly-listings-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage inventory locations and read the bins within them.
  name: Stokly Locations API
  slug: stokly-locations-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage manufacturers.
  name: Stokly Manufacturers API
  slug: stokly-manufacturers-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage manufacturing runs, their items and invoices.
  name: Stokly Manufacturing Runs API
  slug: stokly-manufacturing-runs-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage packaging.
  name: Stokly Packaging API
  slug: stokly-packaging-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage picks and their items.
  name: Stokly Picks API
  slug: stokly-picks-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage stock preallocations.
  name: Stokly Preallocations API
  slug: stokly-preallocations-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage purchase orders, their invoices and receipt summaries.
  name: Stokly Purchase Orders API
  slug: stokly-purchase-orders-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage replenishment orders.
  name: Stokly Replenishment Orders API
  slug: stokly-replenishment-orders-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage roles and their permissions.
  name: Stokly Roles API
  slug: stokly-roles-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage sale orders, read items across all sale orders, and manage sale invoices and their payments.
  name: Stokly Sale Orders API
  slug: stokly-sale-orders-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Aggregated sales data.
  name: Stokly Sales Data API
  slug: stokly-sales-data-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage stock returns.
  name: Stokly Stock Returns API
  slug: stokly-stock-returns-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage stock takes.
  name: Stokly Stock Takes API
  slug: stokly-stock-takes-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage stock transfers between locations.
  name: Stokly Stock Transfers API
  slug: stokly-stock-transfers-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage suppliers and their contacts.
  name: Stokly Suppliers API
  slug: stokly-suppliers-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage tags.
  name: Stokly Tags API
  slug: stokly-tags-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage tax classes.
  name: Stokly Tax Classes API
  slug: stokly-tax-classes-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage item types.
  name: Stokly Types API
  slug: stokly-types-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage user accounts.
  name: Stokly Users API
  slug: stokly-users-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage inventory variances.
  name: Stokly Variances API
  slug: stokly-variances-api
- baseURL: https://api.stok.ly
  baseurl_source: declared
  description: Manage webhook subscriptions and read their deliveries and delivery attempts.
  name: Stokly Webhooks API
  slug: stokly-webhooks-api
artifact_total: 46
asyncapis:
- description: ''
  name: Stokly Webhooks
  slug: stokly-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/stokly/agentic-access/stokly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stokly-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stokly/plans/stokly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stokly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stokly/rules/stokly-rules.yml
  title: ''
  type: Spectral
  url: rules/stokly-rules.yml
- group: design
  href: https://artifacts.apis.io/stokly/json-ld/stokly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stokly-context.jsonld
- group: design
  href: https://artifacts.apis.io/stokly/vocabulary/stokly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stokly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stokly/asyncapi/stokly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/stokly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/stokly/data-model/stokly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stokly-data-model.yml
- group: design
  href: https://artifacts.apis.io/stokly/conventions/stokly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stokly-conventions.yml
- group: design
  href: https://artifacts.apis.io/stokly/conventions/stokly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stokly-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stokly/authentication/stokly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stokly-authentication.yml
- group: design
  href: https://artifacts.apis.io/stokly/errors/stokly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stokly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stokly/conformance/stokly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stokly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stokly/llms/stokly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stokly-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stok.ly/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://www.stok.ly/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stok.ly/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stok.ly/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.stok.ly/news/the-peak-season-visibility-gap/
- group: company
  title: ''
  type: Blog
  url: https://www.stok.ly/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.stok.ly/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.stok.ly/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.stok.ly/reference/getaccountinfo
- group: auth
  href: https://artifacts.apis.io/stokly/scopes/stokly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stokly-scopes.yml
- group: other
  href: https://artifacts.apis.io/stokly/hosts/stokly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stokly-hosts.yml
- group: other
  href: https://artifacts.apis.io/stokly/vendors/stokly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stokly-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stokly/security/stokly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stokly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.stok.ly
coverage:
  checked: '2026-12-18'
  detail: The Stok.ly developer portal provides only HTML documentation without a machine‑readable OpenAPI or GraphQL spec.
  evidence:
  - status: 200
    url: https://www.stok.ly
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Stokly provides an integrated ERP, OMS and WMS solution for growing retail and wholesale businesses. It combines multi-channel order management, warehouse management, manufacturing and inventory control in one platform, serving UK, EU and US brands with turnover up to £80m. The service focuses on streamlining operations, inventory tracking, and order fulfillment across channels.
image: https://www.stok.ly/og-default.png
jsonld:
- class_count: 50
  name: Stokly Context
  property_count: 322
  slug: stokly-context
layout: provider
modified: '2026-12-18'
name: Stokly
nav: Providers
network: true
overview: 'Stokly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Accounts API, Adjustment Reasons API, Adjustments API, and 35 more. Tagged areas include Company, Retail, ERP, Order Management, and Inventory.


  The Stokly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Stokly''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, API reference, and 21 more developer resources.'
plans:
- name: Stokly Plans Pricing
  plan_count: 8
  slug: stokly-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Stokly API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: stokly-rules
scopes:
- name: Stokly Scopes
  scope_count: 149
  slug: stokly-scopes
  summary_line: 149 scopes · authorizationCode
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.93
      facet: regulatory
      mean: 15.1
      score: 34.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.62
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 38
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Stokly Authentication
  slug: stokly-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Stokly Domain Security
  slug: stokly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stokly
tags:
- Company
- Retail
- ERP
- Order Management
- Inventory
website: https://www.stok.ly
---
