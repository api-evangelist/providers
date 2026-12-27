---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 38.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 商品マスタ / 商品対応表 — product master and mapping
  name: Logiless Articles API
  slug: logiless-articles-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 入荷予定伝票 — expected inbound shipments
  name: Logiless Inbound Deliveries API
  slug: logiless-inbound-deliveries-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 倉庫間移動伝票 — stock transfers between warehouses
  name: Logiless Inter-Warehouse Transfers API
  slug: logiless-inter-warehouse-transfers-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 在庫 / 保管状況 / 日次在庫表 / 在庫操作ログ / 倉庫別発注点 — inventory & storage summaries
  name: Logiless Inventory API
  slug: logiless-inventory-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 店舗 / 倉庫 / ロケーション — stores, warehouses and locations
  name: Logiless Locations API
  slug: logiless-locations-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 出荷伝票 — shipment records
  name: Logiless Outbound Deliveries API
  slug: logiless-outbound-deliveries-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 受注伝票 — order intake, editing, confirmation and reversal
  name: Logiless Sales Orders API
  slug: logiless-sales-orders-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 売上返品 — returns
  name: Logiless Sales Returns API
  slug: logiless-sales-returns-api
- baseURL: https://app2.logiless.com/api/v1
  baseurl_source: declared
  description: 仕入先マスタ — supplier master
  name: Logiless Suppliers API
  slug: logiless-suppliers-api
artifact_total: 26
collections:
- collection_type: open
  name: LOGILESS Articles API
  slug: open-logiless-articles-api
- collection_type: open
  name: LOGILESS Articles Inbound Deliveries API
  slug: open-logiless-inbound-deliveries-api
- collection_type: open
  name: LOGILESS Articles Inter-Warehouse Transfers API
  slug: open-logiless-inter-warehouse-transfers-api
- collection_type: open
  name: LOGILESS Articles Inventory API
  slug: open-logiless-inventory-api
- collection_type: open
  name: LOGILESS Articles Locations API
  slug: open-logiless-locations-api
- collection_type: open
  name: LOGILESS Articles Outbound Deliveries API
  slug: open-logiless-outbound-deliveries-api
- collection_type: open
  name: LOGILESS Articles Sales Orders API
  slug: open-logiless-sales-orders-api
- collection_type: open
  name: LOGILESS Articles Sales Returns API
  slug: open-logiless-sales-returns-api
- collection_type: open
  name: LOGILESS Articles Suppliers API
  slug: open-logiless-suppliers-api
common:
- group: other
  href: https://artifacts.apis.io/logiless/overlays/logiless-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/logiless-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/logiless/openapi/_original/logiless-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/logiless-openapi.yml
- group: auth
  href: https://artifacts.apis.io/logiless/authentication/logiless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logiless-authentication.yml
- group: auth
  href: https://artifacts.apis.io/logiless/scopes/logiless-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/logiless-scopes.yml
- group: design
  href: https://artifacts.apis.io/logiless/conventions/logiless-conventions.yml
  title: ''
  type: Conventions
  url: conventions/logiless-conventions.yml
- group: design
  href: https://artifacts.apis.io/logiless/errors/logiless-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logiless-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/logiless/rate-limits/logiless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/logiless-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/logiless/lifecycle/logiless-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/logiless-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/logiless/changelog/logiless-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logiless-changelog.yml
- group: design
  href: https://artifacts.apis.io/logiless/data-model/logiless-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logiless-data-model.yml
- group: design
  href: https://artifacts.apis.io/logiless/conformance/logiless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logiless-conformance.yml
- group: agent
  href: https://artifacts.apis.io/logiless/mcp/logiless-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/logiless-mcp.yml
- group: agent
  href: https://artifacts.apis.io/logiless/llms/logiless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logiless-llms.txt
- group: agent
  href: https://artifacts.apis.io/logiless/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/logiless/security/logiless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logiless-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app2.logiless.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://support.logiless.com/
- group: docs
  title: ''
  type: APIReference
  url: https://app2.logiless.com/developer/documents/specifications
- group: start
  title: ''
  type: GettingStarted
  url: https://app2.logiless.com/developer/documents/authentication
- group: operate
  title: ''
  type: Support
  url: https://support.logiless.com/
- group: company
  title: ''
  type: Blog
  url: https://www.logiless.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.logiless.com/price/
- group: start
  title: ''
  type: SignUp
  url: https://app2.logiless.com/merchant/sign_up
- group: start
  title: ''
  type: Login
  url: https://app2.logiless.com/merchant/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.logiless.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.logiless.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Contact
  url: https://go.logiless.com/contact
- group: company
  title: ''
  type: Website
  url: https://www.logiless.com
- group: commercial
  href: https://artifacts.apis.io/logiless/terms/logiless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/logiless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/logiless/privacy/logiless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logiless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/logiless/eligibility/logiless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/logiless-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/logiless/ai-preferences/logiless-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/logiless-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/logiless/data-license/logiless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/logiless-data-license.yml
created: '2026-07-17'
description: LOGILESS (ロジレス) is a Japanese cloud EC logistics platform that unifies order management (OMS) and warehouse management (WMS) for e-commerce merchants — automating order intake from marketplaces and shopping carts (Rakuten, Shopify, ColorMe, futureshop, ec-force and more), inventory synchronization, allocation, shipping-label issuance and warehouse operations. LOGILESS exposes a RESTful, OAuth2-protected API (scoped per merchant) for reading and writing sales orders, outbound and inbound deliveries, sales returns, inter-warehouse transfers, articles (product master), multi-layer inventory summaries, warehouses, stores and suppliers. The company is a 500 Global portfolio company. This profile was enriched by the API Evangelist pipeline from LOGILESS's public developer documentation; the OpenAPI here is derived and not an official LOGILESS artifact.
image: https://support.logiless.com/wp-content/uploads/2021/06/ogp.png
layout: provider
modified: '2026-07-20'
name: Logiless
nav: Providers
network: true
overview: 'Logiless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Articles API, Inbound Deliveries API, Inter-Warehouse Transfers API, and 6 more. Tagged areas include Logistics, E-Commerce, Order Management, Warehouse Management, and Inventory.


  The Logiless catalog on APIs.io includes 1 Spectral governance ruleset.


  Logiless'' developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 26 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 1
  name: Logiless Rate Limits
  slug: logiless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Logiless API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: logiless-rules
scopes:
- name: Logiless Scopes
  scope_count: 0
  slug: logiless-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 40.1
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
    base: 38.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.14
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 12.7
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 40.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/logiless/logiless-2026-07-25T225502.png
security:
- kind: authentication
  name: Logiless Authentication
  slug: logiless-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Logiless Domain Security
  slug: logiless-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Create and fulfill a sales order
  slug: logiless-create-and-fulfill-order
  url: https://artifacts.apis.io/logiless/skills/logiless-create-and-fulfill-order.md
- name: Register and track inbound stock
  slug: logiless-receive-inbound-stock
  url: https://artifacts.apis.io/logiless/skills/logiless-receive-inbound-stock.md
- name: Sync products and read inventory
  slug: logiless-sync-inventory
  url: https://artifacts.apis.io/logiless/skills/logiless-sync-inventory.md
slug: logiless
tags:
- Logistics
- E-Commerce
- Order Management
- Warehouse Management
- Inventory
- Fulfillment
- Shipping
- OMS
- WMS
- Japan
website: https://www.logiless.com
---
