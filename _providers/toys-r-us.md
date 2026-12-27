---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 40.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Toys R Us Agentic Access
  operation_count: 10
  slug: toys-r-us-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://commerceapi.io
  baseurl_source: declared
  description: Create and retrieve order acknowledgements (EDI 855) to accept, cancel, or backorder order items. Sent after order receipt and before shipment or invoice creation.
  name: Toys R Us Acknowledgements API
  slug: toys-r-us-acknowledgements-api
- baseURL: https://commerceapi.io
  baseurl_source: declared
  description: Create and retrieve invoices (EDI 810) providing billing details and item pricing for fulfilled goods.
  name: Toys R Us Invoices API
  slug: toys-r-us-invoices-api
- baseURL: https://commerceapi.io
  baseurl_source: declared
  description: Retrieve and manage purchase orders in the EDI 850 format. Orders initiate the order lifecycle and update until all items are fulfilled and invoiced.
  name: Toys R Us Orders API
  slug: toys-r-us-orders-api
- baseURL: https://commerceapi.io
  baseurl_source: declared
  description: Manage product catalog items including item creation, updates, and availability synchronization.
  name: Toys R Us Products API
  slug: toys-r-us-products-api
- baseURL: https://commerceapi.io
  baseurl_source: declared
  description: Create and retrieve shipment notifications (EDI 856) containing containerized data, tracking numbers, and fulfillment details for shipped order items.
  name: Toys R Us Shipments API
  slug: toys-r-us-shipments-api
artifact_total: 24
collections:
- collection_type: open
  name: Toys R Us Commerce Acknowledgements API
  slug: open-toys-r-us-acknowledgements-api
- collection_type: open
  name: Toys R Us Commerce API
  slug: open-toys-r-us-commerce
- collection_type: open
  name: Toys R Us Commerce Acknowledgements Invoices API
  slug: open-toys-r-us-invoices-api
- collection_type: open
  name: Toys R Us Commerce Acknowledgements Orders API
  slug: open-toys-r-us-orders-api
- collection_type: open
  name: Toys R Us Commerce Acknowledgements Products API
  slug: open-toys-r-us-products-api
- collection_type: open
  name: Toys R Us Commerce Acknowledgements Shipments API
  slug: open-toys-r-us-shipments-api
common:
- group: commercial
  href: https://artifacts.apis.io/toys-r-us/plans/toys-r-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toys-r-us-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toys-r-us/rate-limits/toys-r-us-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toys-r-us-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toys-r-us/finops/toys-r-us-finops.yml
  title: ''
  type: FinOps
  url: finops/toys-r-us-finops.yml
- group: other
  href: https://artifacts.apis.io/toys-r-us/capabilities/toys-r-us-capability-edges.yml
  title: Toys R Us Business Capability Map
  type: CapabilityMap
  url: capabilities/toys-r-us-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toys-r-us/agentic-access/toys-r-us-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toys-r-us-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toys-r-us/security/toys-r-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toys-r-us-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toys-r-us/authentication/toys-r-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toys-r-us-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/toysrus1
- group: company
  title: ''
  type: Website
  url: https://www.toysrus.com
- group: start
  title: ''
  type: SupplierPortal
  url: https://toysrus.logicbroker.com
- group: docs
  title: ''
  type: Documentation
  url: https://toysrus.logicbroker.com/hc/en-us/articles/9357008230164-API-Documentation
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.logicbroker.com
- group: company
  title: ''
  type: Blog
  url: https://www.toysrus.com/blogs/diy-activities.atom
created: '2026-03-24'
description: Toys 'R' Us is a leading toys and juvenile-products retailer offering a vast selection of toys, games, baby products, and children's apparel through retail stores and e-commerce sites. The brand integrates with suppliers and dropship vendors via the LogicBroker commerce platform, providing APIs for order management, shipment processing, product catalog synchronization, and invoice workflows.
examples:
- key_count: 2
  name: Toys R Us Create Shipment Example
  slug: toys-r-us-create-shipment-example
- key_count: 2
  name: Toys R Us Get Orders Example
  slug: toys-r-us-get-orders-example
finops:
- has_sources: false
  method: generated
  name: Toys R Us Finops
  primary_unit: request
  service_category: API
  slug: toys-r-us-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toys-r-us.png
json_schemas:
- name: Toys R Us Order
  property_count: 6
  slug: toys-r-us-order
json_structures:
- name: Toys R Us Order Structure
  property_count: 0
  slug: toys-r-us-order-structure
jsonld:
- class_count: 34
  name: Toys R Us Context
  property_count: 0
  slug: toys-r-us-context
layout: provider
modified: '2026-05-19'
name: Toys R Us
nav: Providers
network: true
overview: 'Toys R Us publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Acknowledgements API, Invoices API, Orders API, and 2 more. Tagged areas include Commerce, Dropship, E-Commerce, Retail, and Supply Chain.


  The Toys R Us catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Toys R Us'' developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Toys R Us Plans Pricing
  plan_count: 3
  slug: toys-r-us-plans-pricing
press:
- date: ''
  title: Is AI Video the Future of Advertising? Toys “R” Us ...
  url: https://x.com/linqtoinc/status/1809326405697552864?lang=ar
- date: ''
  title: Toys R Us creates first brand film to use OpenAI's text-to- ...
  url: https://www.marketingdive.com/news/toys-r-us-openai-sora-gen-ai-first-text-video/719797/
- date: ''
  title: Why Toys R Us created an AI ad | Jason Mitchell posted on ...
  url: https://www.linkedin.com/posts/jhmitchell_this-entire-ad-was-made-with-ai-and-its-activity-7212092135708196864--_uY
- date: ''
  title: Toys"R"Us Studios and Native Foreign Use OpenAI's Sora ...
  url: https://www.prnewswire.com/news-releases/toysrus-studios-and-native-foreign-use-openais-sora-to-narrate-the-origin-story-of-beloved-toyrus-brand-302180332.html
- date: ''
  title: Toys 'R' Us calls AI-made video successful despite criticism
  url: https://www.nbcnews.com/tech/internet/toys-r-us-ai-video-ad-controversy-explained-commercial-rcna159030
random_paper: 19
rate_limits:
- limit_count: 5
  name: Toys R Us Rate Limits
  slug: toys-r-us-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Toys R Us — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: toys-r-us-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Toys R Us API Rules
  rule_count: 10
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 6
  slug: toys-r-us-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 67.9
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 37.6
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
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/toys-r-us/toys-r-us-2026-06-20T195516.png
security:
- kind: authentication
  name: Toys R Us Authentication
  slug: toys-r-us-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Toys R Us Domain Security
  slug: toys-r-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toys-r-us
tags:
- Commerce
- Dropship
- E-Commerce
- Retail
- Supply Chain
- Fortune 500
website: https://www.toysrus.com
---
