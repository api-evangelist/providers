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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: weclapp Agentic Access
  operation_count: 42
  slug: weclapp-agentic-access
  summary_line: 42 operations · 21 acting
api_count: 1
apis:
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Articles / products in the catalog.
  name: weclapp Article API
  slug: weclapp-article-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Customer master data (a party in the customer role).
  name: weclapp Customer API
  slug: weclapp-customer-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Purchase orders to suppliers.
  name: weclapp Purchase Order API
  slug: weclapp-purchase-order-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Sales quotations / quotes.
  name: weclapp Quotation API
  slug: weclapp-quotation-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Sales invoices.
  name: weclapp Sales Invoice API
  slug: weclapp-sales-invoice-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Sales orders.
  name: weclapp Sales Order API
  slug: weclapp-sales-order-api
- baseURL: https://{tenant}.weclapp.com/webapp/api/v1
  baseurl_source: declared
  description: Outbound shipments / deliveries.
  name: weclapp Shipment API
  slug: weclapp-shipment-api
artifact_total: 23
collections:
- collection_type: open
  name: weclapp REST Article API
  slug: open-weclapp-article-api
- collection_type: open
  name: weclapp REST Article Customer API
  slug: open-weclapp-customer-api
- collection_type: open
  name: weclapp REST Article Purchase Order API
  slug: open-weclapp-purchase-order-api
- collection_type: open
  name: weclapp REST Article Quotation API
  slug: open-weclapp-quotation-api
- collection_type: open
  name: weclapp REST Article Sales Invoice API
  slug: open-weclapp-sales-invoice-api
- collection_type: open
  name: weclapp REST Article Sales Order API
  slug: open-weclapp-sales-order-api
- collection_type: open
  name: weclapp REST Article Shipment API
  slug: open-weclapp-shipment-api
- collection_type: open
  name: weclapp REST API
  slug: open-weclapp
common:
- group: company
  title: ''
  type: Blog
  url: https://www.weclapp.com/de/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.weclapp.com/en/pricing/
- group: other
  href: https://artifacts.apis.io/weclapp/capabilities/weclapp-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/weclapp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/weclapp/agentic-access/weclapp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weclapp-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/weclapp/security/weclapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weclapp-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/weclapp/authentication/weclapp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weclapp-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weclapp
- group: company
  title: ''
  type: Website
  url: https://www.weclapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.weclapp.com/api/
- group: commercial
  href: https://artifacts.apis.io/weclapp/plans/weclapp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weclapp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/weclapp/rate-limits/weclapp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weclapp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/weclapp/finops/weclapp-finops.yml
  title: ''
  type: FinOps
  url: finops/weclapp-finops.yml
created: '2026-07-12'
description: weclapp is a German cloud ERP / CRM / commerce platform for small and mid-sized businesses, combining CRM, sales, order management, accounting, inventory / warehouse management, purchasing, and e-commerce in one SaaS suite. Every weclapp tenant exposes a documented REST API at https://<tenant>.weclapp.com/webapp/api/v1/ with a live Swagger, covering 150+ business entities - parties (customers, suppliers, contacts, leads), articles, sales orders, quotations, sales invoices, shipments, purchase orders, warehouses, and more. Authentication is a per-user API token sent in the AuthenticationToken request header.
finops:
- has_sources: true
  method: generated
  name: weclapp Finops
  primary_unit: ''
  service_category: Business Applications
  slug: weclapp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/weclapp.png
layout: provider
modified: '2026-10-06'
name: weclapp
nav: Providers
network: true
overview: 'weclapp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Article API, Customer API, Purchase Order API, and 4 more. Tagged areas include ERP, CRM, Cloud ERP, Accounting, and Inventory.


  The weclapp catalog on APIs.io includes 1 Spectral governance ruleset.


  weclapp''s developer surface includes engineering blog, pricing, authentication, documentation, and 8 more developer resources.'
plans:
- name: weclapp Plans Pricing
  plan_count: 15
  slug: weclapp-plans-pricing
- name: weclapp Price Estimates
  plan_count: 0
  slug: weclapp-price-estimates
random_paper: 20
rate_limits:
- limit_count: 2
  name: weclapp Rate Limits
  slug: weclapp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: weclapp API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: weclapp-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.5
    catalog_earned_first_party: 12.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 51.8
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weclapp/weclapp-2026-09-02T170543.png
security:
- kind: authentication
  name: weclapp Authentication
  slug: weclapp-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: weclapp Domain Security
  slug: weclapp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: weclapp
tags:
- ERP
- CRM
- Cloud ERP
- Accounting
- Inventory
- Commerce
- Germany
- Order Management
- Business Software
- Software-as-a-Service
website: https://www.weclapp.com/
---
