---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: US Foods MOXe is a comprehensive foodservice eCommerce platform enabling restaurants, healthcare facilities, and institutional customers to place orders, manage inventory, track deliveries, and pay in
  name: US Foods MOXe eCommerce Platform
  slug: moxe-ordering-platform
- description: US Foods supports electronic data interchange (EDI) for B2B integration with suppliers and trading partners. EDI transactions support purchase orders, invoices, advance ship notices, and product catal
  name: US Foods EDI Integration
  slug: edi-integration
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/us-foods/plans/us-foods-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-foods-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-foods/rate-limits/us-foods-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-foods-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-foods/finops/us-foods-finops.yml
  title: ''
  type: FinOps
  url: finops/us-foods-finops.yml
- group: company
  title: ''
  type: Website
  url: https://usfoods.com
- group: auth
  href: https://artifacts.apis.io/us-foods/security/us-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-foods-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/usfoods
- group: other
  title: ''
  type: Suppliers
  url: https://www.usfoods.com/supplier-info.html
created: '2024-12-03'
description: US Foods is one of the largest foodservice distributors in the United States, serving restaurants, healthcare facilities, hospitality businesses, government institutions, and educational facilities. As a Fortune 500 company, US Foods operates a national distribution network with over 70 distribution centers and serves approximately 250,000 customers. The company's digital platform includes the MOXe eCommerce application for ordering and business management, EDI integration for B2B transactions, and a supplier PIM system for product data synchronization. US Foods has undergone significant digital transformation building a data mesh architecture on Apache Kafka, MongoDB, and cloud platforms to support its eCommerce and supply chain operations.
examples:
- key_count: 3
  name: US Foods Order Example
  slug: us-foods-order-example
finops:
- has_sources: true
  method: generated
  name: US Foods Finops
  primary_unit: ''
  service_category: Food Service Distribution
  slug: us-foods-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-foods.png
json_schemas:
- name: US Foods Order
  property_count: 11
  slug: us-foods-order
- name: US Foods Product
  property_count: 20
  slug: us-foods-product
json_structures:
- name: US Foods Order Structure
  property_count: 0
  slug: us-foods-order-structure
jsonld:
- class_count: 25
  name: Us Foods Context
  property_count: 4
  slug: us-foods-context
layout: provider
modified: '2026-09-16'
name: US Foods
nav: Providers
network: true
overview: 'US Foods is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Food Service, Fortune 500, Distribution, Supply Chain, and E-Commerce.


  The US Foods catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: US Foods Plans Pricing
  plan_count: 1
  slug: us-foods-plans-pricing
press:
- date: ''
  title: US Foods adds AI ordering as ecommerce drives Q4 sales ...
  url: https://www.digitalcommerce360.com/2026/02/13/us-foods-ai-ordering-tools-sales-q4-2025/
- date: ''
  title: Improve Restaurant Efficiency With AI
  url: https://www.usfoods.com/tools-tips-and-ideas/articles-and-publications/articles/improve-restaurant-efficiency-with-ai-
- date: ''
  title: Use AI to Drive Restaurant Customer Engagement and ...
  url: https://www.usfoods.com/tools-tips-and-ideas/articles-and-publications/articles/use-ai-to-drive-restaurant-customer-engagement-and-loyalty
- date: ''
  title: US Foods Case Study
  url: https://aws.amazon.com/solutions/case-studies/us-foods-case-study/
- date: ''
  title: US Foods Reports First Quarter Fiscal Year 2026 Earnings
  url: https://ir.usfoods.com/newsroom/news/news-details/2026/US-Foods-Reports-First-Quarter-Fiscal-Year-2026-Earnings/default.aspx
random_paper: 16
rate_limits:
- limit_count: 1
  name: US Foods Rate Limits
  slug: us-foods-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Foods — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: us-foods-jsonschema-spectral-rules
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 14.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-foods/us-foods-2026-10-11T193244.png
security:
- kind: domain-security
  name: US Foods Domain Security
  slug: us-foods-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: us-foods
tags:
- Food Service
- Fortune 500
- Distribution
- Supply Chain
- E-Commerce
- Food and Beverage
website: https://usfoods.com
---
