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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: ScanSource Agentic Access
  operation_count: 18
  slug: scansource-agentic-access
  summary_line: 18 operations · 4 acting
api_count: 3
apis:
- baseURL: https://services.scansource.com/api
  baseurl_source: declared
  description: Real-time inventory availability checks
  name: ScanSource Availability API
  slug: scansource-availability-api
- baseURL: https://services.scansource.com/api
  baseurl_source: declared
  description: Invoice retrieval and management operations
  name: ScanSource Invoices API
  slug: scansource-invoices-api
- baseURL: https://services.scansource.com/api
  baseurl_source: declared
  description: Sales order creation and management
  name: ScanSource Orders API
  slug: scansource-orders-api
- baseURL: https://services.scansource.com/api
  baseurl_source: declared
  description: Real-time pricing lookups for partner customers
  name: ScanSource Pricing API
  slug: scansource-pricing-api
- baseURL: https://services.scansource.com/api
  baseurl_source: declared
  description: Product information, search, and catalog operations
  name: ScanSource Products API
  slug: scansource-products-api
- baseURL: https://services.scansource.com/api
  baseurl_source: declared
  description: Shipping quotes and logistics
  name: ScanSource Shipping API
  slug: scansource-shipping-api
- baseURL: https://services.scansource.com/api
  baseurl_source: declared
  description: Order tracking and delivery information
  name: ScanSource Tracking API
  slug: scansource-tracking-api
artifact_total: 31
collections:
- collection_type: open
  name: ScanSource Invoice Availability API
  slug: open-scansource-availability-api
- collection_type: open
  name: ScanSource Invoice API
  slug: open-scansource-invoice
- collection_type: open
  name: ScanSource Invoice Availability Invoices API
  slug: open-scansource-invoices-api
- collection_type: open
  name: ScanSource Invoice Availability Orders API
  slug: open-scansource-orders-api
- collection_type: open
  name: ScanSource Invoice Availability Pricing API
  slug: open-scansource-pricing-api
- collection_type: open
  name: ScanSource Product API
  slug: open-scansource-product
- collection_type: open
  name: ScanSource Invoice Availability Products API
  slug: open-scansource-products-api
- collection_type: open
  name: ScanSource Sales Order API
  slug: open-scansource-sales-order
- collection_type: open
  name: ScanSource Invoice Availability Shipping API
  slug: open-scansource-shipping-api
- collection_type: open
  name: ScanSource Invoice Availability Tracking API
  slug: open-scansource-tracking-api
common:
- group: commercial
  href: https://artifacts.apis.io/scansource/plans/scansource-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scansource-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/scansource/rate-limits/scansource-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scansource-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scansource/finops/scansource-finops.yml
  title: ''
  type: FinOps
  url: finops/scansource-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.scansource.com/blogs
- group: agent
  href: https://artifacts.apis.io/scansource/agentic-access/scansource-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scansource-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/scansource/security/scansource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scansource-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/scansource/authentication/scansource-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scansource-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scansource
- group: company
  title: ''
  type: Website
  url: https://www.scansource.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partnerportal.scansource.com
- group: docs
  title: ''
  type: Documentation
  url: https://services.scansource.com/api/Help
- group: start
  title: ''
  type: GettingStarted
  url: https://partnerportal.scansource.com/getstarted
- group: start
  title: ''
  type: PartnerPortal
  url: https://partnerdevportal.scansource.com
- group: design
  href: https://artifacts.apis.io/scansource/rules/scansource-rules.yml
  title: ''
  type: SpectralRules
  url: rules/scansource-rules.yml
- group: design
  href: https://artifacts.apis.io/scansource/json-structure/scansource-product-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/scansource-product-structure.json
- group: design
  href: https://artifacts.apis.io/scansource/json-ld/scansource-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/scansource-context.jsonld
- group: design
  href: https://artifacts.apis.io/scansource/vocabulary/scansource-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scansource-vocabulary.yml
created: '2026-05-02'
description: ScanSource is an international technology distributor specializing in point-of-sale (POS), payments, barcode, physical security, unified communications, collaboration, telecom, and cloud services. Founded in 1992 in Greenville, South Carolina, ScanSource provides APIs that give partners real-time access to inventory, pricing, order management, and product information to automate the sales cycle and integrate with backend ERP systems and customer portals.
examples:
- key_count: 4
  name: ScanSource Create Order Example
  slug: scansource-create-order-example
- key_count: 4
  name: ScanSource Product Availability Example
  slug: scansource-product-availability-example
finops:
- has_sources: true
  method: generated
  name: ScanSource Finops
  primary_unit: ''
  service_category: B2B Distribution
  slug: scansource-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/scansource.png
json_schemas:
- name: ScanSource Sales Order
  property_count: 12
  slug: scansource-order
- name: ScanSource Product
  property_count: 12
  slug: scansource-product
json_structures:
- name: ScanSource Product Structure
  property_count: 0
  slug: scansource-product-structure
jsonld:
- class_count: 7
  name: Scansource Context
  property_count: 27
  slug: scansource-context
layout: provider
modified: '2026-10-06'
name: ScanSource
nav: Providers
network: true
overview: 'ScanSource publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Availability API, Invoices API, Orders API, and 4 more. Tagged areas include ScanSource, Distribution, Barcodes, Point-of-Sale, and AIDC.


  The ScanSource catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ScanSource''s developer surface includes engineering blog, authentication, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: ScanSource Plans Pricing
  plan_count: 1
  slug: scansource-plans-pricing
press:
- date: ''
  title: ScanSource, Inc. (SCSC) Q3 2026 Earnings Call Transcript
  url: https://seekingalpha.com/article/4901024-scansource-inc-scsc-q3-2026-earnings-call-transcript
- date: ''
  title: ScanSource's Post
  url: https://www.linkedin.com/posts/scansource_executiveleadership-companygrowth-pressrelease-activity-6959867268562399232-vTqf?trk=public_profile_like_view
- date: ''
  title: Retail
  url: https://www.scansource.com/resource-center/market-resource-center/retail
- date: ''
  title: Blog
  url: https://intelisys.com/blog/
- date: ''
  title: ScanSource Q3 Earnings Call Highlights
  url: https://www.theglobeandmail.com/investing/markets/stocks/SCSC/pressreleases/1832981/scansource-q3-earnings-call-highlights/
random_paper: 38
rate_limits:
- limit_count: 1
  name: ScanSource Rate Limits
  slug: scansource-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ScanSource — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: scansource-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 10
  extends: []
  name: ScanSource API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: scansource-rules
score:
  band: thin
  composite: 36.8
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
    base: 37.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 23.5
    contract_quality: 69.8
    developer_ergonomics: 44.2
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 36.8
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/scansource/scansource-2026-06-20T193517.png
security:
- kind: authentication
  name: ScanSource Authentication
  slug: scansource-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ScanSource Domain Security
  slug: scansource-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scansource
tags:
- ScanSource
- Distribution
- Barcodes
- Point-of-Sale
- AIDC
- Inventory
- Order Management
- E-Commerce
- Fortune 1000
website: https://www.scansource.com
---
