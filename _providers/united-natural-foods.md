---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: United Natural Foods (UNFI) Agentic Access
  operation_count: 12
  slug: united-natural-foods-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- description: UNFI supports Electronic Data Interchange (EDI) for automated exchanges of purchase orders, invoices, and fulfillment data between UNFI and its supplier and retail partners. EDI integration supports t
  name: UNFI EDI Integration
  slug: unfi-edi-integration
- baseURL: https://api.unfi.com/v1
  baseurl_source: declared
  description: Analytics and data reporting
  name: United Natural Foods (UNFI) Insights API
  slug: united-natural-foods-insights-api
- baseURL: https://api.unfi.com/v1
  baseurl_source: declared
  description: Purchase orders and fulfillment
  name: United Natural Foods (UNFI) Orders API
  slug: united-natural-foods-orders-api
- baseURL: https://api.unfi.com/v1
  baseurl_source: declared
  description: Product catalog and listing management
  name: United Natural Foods (UNFI) Products API
  slug: united-natural-foods-products-api
- baseURL: https://api.unfi.com/v1
  baseurl_source: declared
  description: Supplier profile and warehouse management
  name: United Natural Foods (UNFI) Suppliers API
  slug: united-natural-foods-suppliers-api
artifact_total: 25
collections:
- collection_type: open
  name: UNFI Supplier and Data API
  slug: open-unfi-supplier
- collection_type: open
  name: UNFI Supplier and Data Insights API
  slug: open-united-natural-foods-insights-api
- collection_type: open
  name: UNFI Supplier and Data Insights Orders API
  slug: open-united-natural-foods-orders-api
- collection_type: open
  name: UNFI Supplier and Data Insights Products API
  slug: open-united-natural-foods-products-api
- collection_type: open
  name: UNFI Supplier and Data Insights Suppliers API
  slug: open-united-natural-foods-suppliers-api
common:
- group: commercial
  href: https://artifacts.apis.io/united-natural-foods/plans/united-natural-foods-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/united-natural-foods-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/united-natural-foods/rate-limits/united-natural-foods-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/united-natural-foods-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/united-natural-foods/finops/united-natural-foods-finops.yml
  title: ''
  type: FinOps
  url: finops/united-natural-foods-finops.yml
- group: other
  href: https://artifacts.apis.io/united-natural-foods/capabilities/united-natural-foods-capability-edges.yml
  title: United Natural Foods (UNFI) Business Capability Map
  type: CapabilityMap
  url: capabilities/united-natural-foods-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/united-natural-foods/agentic-access/united-natural-foods-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/united-natural-foods-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/united-natural-foods/security/united-natural-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/united-natural-foods-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/united-natural-foods/authentication/united-natural-foods-authentication.yml
  title: ''
  type: Authentication
  url: authentication/united-natural-foods-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.unfi.com
- group: start
  title: ''
  type: Supplier Portal
  url: https://suppliers.unfi.com
- group: start
  title: ''
  type: Customer Portal
  url: https://www.myunfi.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unfi
- group: other
  title: ''
  type: X
  url: https://twitter.com/UNFIInc
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.unfi.com
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/united-natural-foods/main/openapi/unfi-supplier-openapi.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/united-natural-foods/main/rules/unfi-supplier-rules.yml
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/united-natural-foods/main/json-schema/unfi-supplier-product-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/united-natural-foods/main/json-schema/unfi-supplier-order-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/united-natural-foods/main/json-ld/united-natural-foods-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/united-natural-foods/main/vocabulary/united-natural-foods-vocabulary.yml
created: '2026-03-21'
description: United Natural Foods, Inc. (UNFI) is the largest publicly traded wholesale distributor of health and specialty food in the United States and Canada. UNFI supplies natural, organic, specialty, and conventional foods to over 30,000 retail locations. UNFI provides digital supplier and customer portals including myUNFI, supplier portal, EDI integration, and the Harmony Core API for data access.
examples:
- key_count: 2
  name: Unfi Supplier Getsalesinsights Example
  slug: unfi-supplier-getSalesInsights-example
- key_count: 2
  name: Unfi Supplier Listorders Example
  slug: unfi-supplier-listOrders-example
- key_count: 2
  name: Unfi Supplier Listproducts Example
  slug: unfi-supplier-listProducts-example
finops:
- has_sources: true
  method: generated
  name: United Natural Foods (UNFI) Finops
  primary_unit: ''
  service_category: Food Distribution
  slug: united-natural-foods-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/united-natural-foods.png
json_schemas:
- name: UNFI Purchase Order
  property_count: 9
  slug: unfi-supplier-order
- name: UNFI Product
  property_count: 13
  slug: unfi-supplier-product
json_structures:
- name: Unfi Supplier Product Structure
  property_count: 0
  slug: unfi-supplier-product-structure
jsonld:
- class_count: 0
  name: United Natural Foods Context
  property_count: 28
  slug: united-natural-foods-context
layout: provider
modified: '2026-05-19'
name: United Natural Foods (UNFI)
nav: Providers
network: true
overview: 'United Natural Foods (UNFI) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Insights API, Orders API, Products API, and 2 more. Tagged areas include Food Distribution, Wholesale, Natural Foods, Supply Chain, and Fortune 500.


  The United Natural Foods (UNFI) catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  United Natural Foods (UNFI)''s developer surface includes authentication and 18 more developer resources.'
plans:
- name: United Natural Foods (UNFI) Plans Pricing
  plan_count: 1
  slug: united-natural-foods-plans-pricing
press:
- date: ''
  title: UNFI taps into AI to improve forecasting, fulfillment
  url: https://www.digitalcommerce360.com/2025/12/02/unfi-ai-digital-overhaul-q1-fiscal-2026/
- date: ''
  title: AI is starting to take over inventory planning and it's ...
  url: https://www.instagram.com/reel/DWICYYlBpb6/
- date: ''
  title: United Natural Foods Expands Supply Chain Evolution ...
  url: https://www.businesswire.com/news/home/20240129358372/en/United-Natural-Foods-Expands-Supply-Chain-Evolution-with-Implementation-of-A.I.-Powered-Warehouse-Automation-System-in-its-New-Manchester-Distribution-Center
- date: ''
  title: United Natural Foods announces partnership with ...
  url: https://www.relexsolutions.com/news/united-natural-foods-announces-partnership-with-relex-solutions/
- date: ''
  title: UNFI and Symbotic Announce Agreement to Implement ...
  url: https://ir.unfi.com/news/press-release-details/2022/UNFI-and-Symbotic-Announce-Agreement-to-Implement-Industry-Leading-Warehouse-Automation-Systems/default.aspx
random_paper: 37
rate_limits:
- limit_count: 1
  name: United Natural Foods (UNFI) Rate Limits
  slug: united-natural-foods-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: United Natural Foods (UNFI) — unfi supplier rules
  rule_count: 15
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 9
  slug: unfi-supplier-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: United Natural Foods (UNFI) — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: united-natural-foods-jsonschema-spectral-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.72
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 63.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: United Natural Foods (UNFI) Authentication
  slug: united-natural-foods-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: United Natural Foods (UNFI) Domain Security
  slug: united-natural-foods-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: united-natural-foods
tags:
- Food Distribution
- Wholesale
- Natural Foods
- Supply Chain
- Fortune 500
website: https://www.unfi.com
---
