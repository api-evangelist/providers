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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Staples Agentic Access
  operation_count: 11
  slug: staples-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- description: The Staples Product Catalog API provides programmatic access to Staples' office supply catalog including product search, pricing, availability, and category browsing for integration with procurement a
  name: Staples Product Catalog API
  slug: staples-product-catalog-api
- baseURL: https://api.staplesadvantage.com
  baseurl_source: spec
  description: Account and contract management operations
  name: Staples Account API
  slug: staples-account-api
- baseURL: https://api.staplesadvantage.com
  baseurl_source: spec
  description: Product catalog search and browse operations
  name: Staples Catalog API
  slug: staples-catalog-api
- baseURL: https://api.staplesadvantage.com
  baseurl_source: spec
  description: Delivery tracking and scheduling operations
  name: Staples Delivery API
  slug: staples-delivery-api
- baseURL: https://api.staplesadvantage.com
  baseurl_source: spec
  description: Invoice and billing operations
  name: Staples Invoices API
  slug: staples-invoices-api
- baseURL: https://api.staplesadvantage.com
  baseurl_source: spec
  description: Order management operations
  name: Staples Orders API
  slug: staples-orders-api
artifact_total: 26
collections:
- collection_type: open
  name: Staples Advantage eProcurement Account API
  slug: open-staples-account-api
- collection_type: open
  name: Staples Advantage eProcurement API
  slug: open-staples-advantage-eprocurement-api
- collection_type: open
  name: Staples Advantage eProcurement Account Catalog API
  slug: open-staples-catalog-api
- collection_type: open
  name: Staples Advantage eProcurement Account Delivery API
  slug: open-staples-delivery-api
- collection_type: open
  name: Staples Advantage eProcurement Account Invoices API
  slug: open-staples-invoices-api
- collection_type: open
  name: Staples Advantage eProcurement Account Orders API
  slug: open-staples-orders-api
common:
- group: commercial
  href: https://artifacts.apis.io/staples/plans/staples-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/staples-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/staples/rate-limits/staples-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/staples-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/staples/finops/staples-finops.yml
  title: ''
  type: FinOps
  url: finops/staples-finops.yml
- group: other
  href: https://artifacts.apis.io/staples/capabilities/staples-capability-edges.yml
  title: Staples Business Capability Map
  type: CapabilityMap
  url: capabilities/staples-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/staples/agentic-access/staples-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/staples-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/staples/security/staples-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/staples-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/staples/authentication/staples-authentication.yml
  title: ''
  type: Authentication
  url: authentication/staples-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Staples-Inc
- group: company
  title: ''
  type: Website
  url: https://www.staples.com
- group: start
  title: ''
  type: Portal
  url: https://www.staplesadvantage.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.staplesadvantage.com/learn/eprocurement-integrations
- group: company
  title: ''
  type: Blog
  url: https://news.staples.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.staples.com/sbd/cre/programs/privacy_policy/index.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.staples.com/sbd/cre/marketing/terms-and-conditions/
- group: other
  title: ''
  type: X
  url: https://x.com/Staples
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/staples
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Staples
- group: other
  href: https://artifacts.apis.io/staples/eligibility/staples-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/staples-eligibility.yml
created: '2024-01-01'
description: Staples is an American multinational office supply retail company that offers B2B procurement integration through Staples Business Advantage. The platform supports over 170 eProcurement system integrations including PunchOut catalogs, EDI, and REST-based procurement APIs for enterprise customers.
examples:
- key_count: 2
  name: Staples Create Order Example
  slug: staples-create-order-example
- key_count: 2
  name: Staples Search Products Example
  slug: staples-search-products-example
finops:
- has_sources: true
  method: generated
  name: Staples Finops
  primary_unit: ''
  service_category: B2B Procurement
  slug: staples-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/staples.png
json_schemas:
- name: Staples Advantage Order
  property_count: 10
  slug: staples-order
- name: Staples Product
  property_count: 15
  slug: staples-product
json_structures:
- name: Staples Product Structure
  property_count: 0
  slug: staples-product-structure
jsonld:
- class_count: 47
  name: Staples Context
  property_count: 0
  slug: staples-context
layout: provider
modified: '2026-05-19'
name: Staples
nav: Providers
network: true
overview: 'Staples publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Catalog API, Delivery API, and 3 more. Tagged areas include Office Supplies, Retail, Procurement, B2B, and eProcurement.


  The Staples catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Staples'' developer surface includes authentication, developer portal, documentation, engineering blog, and 14 more developer resources.'
plans:
- name: Staples Plans Pricing
  plan_count: 1
  slug: staples-plans-pricing
press:
- date: ''
  title: 'Staples Canada: Scaling AI-Driven Ecommerce Search ...'
  url: https://www.algolia.com/customers/staples
- date: ''
  title: Will Staples 'Business is Human' Campaign Connect With ...
  url: https://retailwire.com/discussion/will-staples-business-is-human-campaign-connect-with-customers/
- date: ''
  title: Staples Launches “Business is Human” Brand Campaign
  url: https://www.businesswire.com/news/home/20230518005153/en/Staples-Launches-Business-is-Human-Brand-Campaign
- date: ''
  title: Staples Canada rethinks its fulfillment model
  url: https://www.scmr.com/article/staples-canada-rethinks-its-fulfillment-model
- date: ''
  title: Staples Canada ULC Press Releases | Cision
  url: https://www.newswire.ca/news/staples-canada-ulc/
random_paper: 4
rate_limits:
- limit_count: 1
  name: Staples Rate Limits
  slug: staples-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Staples — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: staples-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Staples API Rules
  rule_count: 21
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 10
  slug: staples-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.64
  coverage:
    artifact_dirs: 23
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 63.9
    developer_ergonomics: 23.3
    discoverability: 42.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/staples/staples-2026-06-20T194507.png
security:
- kind: authentication
  name: Staples Authentication
  slug: staples-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Staples Domain Security
  slug: staples-domain-security
  summary_line: TLSv1.3 · DMARC
slug: staples
tags:
- Office Supplies
- Retail
- Procurement
- B2B
- eProcurement
- Fortune 500
website: https://www.staples.com
---
