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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Tech Data Agentic Access
  operation_count: 36
  slug: tech-data-agentic-access
  summary_line: 36 operations · 13 acting
api_count: 1
apis:
- description: Digital Bridge is TD SYNNEX's integration platform providing enterprise-grade REST APIs and pre-built connectors. Engineering teams get direct access to APIs for products, pricing, orders, renewals, a
  name: TD SYNNEX Digital Bridge API
  slug: digital-bridge-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: OAuth 2.0 token management
  name: Tech Data Authentication API
  slug: tech-data-authentication-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Cart line item management
  name: Tech Data Cart Items API
  slug: tech-data-cart-items-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Shopping cart management
  name: Tech Data Carts API
  slug: tech-data-carts-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Customer cloud provider account management
  name: Tech Data Cloud Providers API
  slug: tech-data-cloud-providers-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: End customer account management
  name: Tech Data Customers API
  slug: tech-data-customers-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Order creation, management, and cancellation
  name: Tech Data Orders API
  slug: tech-data-orders-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Product catalog browsing and filtering
  name: Tech Data Products API
  slug: tech-data-products-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Vendor provisioning template retrieval
  name: Tech Data Provisioning Templates API
  slug: tech-data-provisioning-templates-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Billing and business intelligence reports
  name: Tech Data Reports API
  slug: tech-data-reports-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Customer subscription management
  name: Tech Data Subscriptions API
  slug: tech-data-subscriptions-api
artifact_total: 38
collections:
- collection_type: open
  name: TD SYNNEX StreamOne Ion API
  slug: open-streamone-ion
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication API
  slug: open-tech-data-authentication-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Cart Items API
  slug: open-tech-data-cart-items-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Carts API
  slug: open-tech-data-carts-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Cloud Providers API
  slug: open-tech-data-cloud-providers-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Customers API
  slug: open-tech-data-customers-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Orders API
  slug: open-tech-data-orders-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Products API
  slug: open-tech-data-products-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Provisioning Templates API
  slug: open-tech-data-provisioning-templates-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Reports API
  slug: open-tech-data-reports-api
- collection_type: open
  name: TD SYNNEX StreamOne Ion Authentication Subscriptions API
  slug: open-tech-data-subscriptions-api
common:
- group: commercial
  href: https://artifacts.apis.io/tech-data/plans/tech-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tech-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tech-data/rate-limits/tech-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tech-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tech-data/finops/tech-data-finops.yml
  title: ''
  type: FinOps
  url: finops/tech-data-finops.yml
- group: other
  href: https://artifacts.apis.io/tech-data/capabilities/tech-data-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/tech-data-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tech-data/agentic-access/tech-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tech-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tech-data/security/tech-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tech-data-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tech-data/authentication/tech-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tech-data-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tdsynnex.com
- group: company
  title: ''
  type: About
  url: https://www.tdsynnex.com/na/us/about-td-synnex/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tdsynnex.com/na/us/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tdsynnex.com/na/us/legal/privacy-notice/
- group: start
  title: ''
  type: Login
  url: https://ion.tdsynnex.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/td-synnex/
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/tech-data/refs/heads/main/vocabulary/tech-data-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/tech-data/refs/heads/main/json-ld/tech-data-context.jsonld
created: '2026-03-24'
description: Tech Data (now TD SYNNEX) is one of the world's largest IT distributors and solutions aggregators, serving as an intermediary between technology vendors and resellers. The company merged with SYNNEX in 2021 to form TD SYNNEX. TD SYNNEX exposes the StreamOne Ion API platform for reseller partners to manage customers, products, orders, subscriptions, and cloud services programmatically. The Digital Bridge platform provides pre-built connectors and enterprise-grade APIs for live pricing, inventory, and order workflows.
examples:
- key_count: 2
  name: Streamone Ion Create Order Example
  slug: streamone-ion-create-order-example
- key_count: 2
  name: Streamone Ion List Customers Example
  slug: streamone-ion-list-customers-example
finops:
- has_sources: false
  method: generated
  name: Tech Data Finops
  primary_unit: request
  service_category: API
  slug: tech-data-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tech-data.png
json_schemas:
- name: StreamOne Ion Customer
  property_count: 8
  slug: streamone-ion-customer
- name: StreamOne Ion Order
  property_count: 10
  slug: streamone-ion-order
- name: StreamOne Ion Subscription
  property_count: 10
  slug: streamone-ion-subscription
json_structures:
- name: Streamone Ion Customer Structure
  property_count: 0
  slug: streamone-ion-customer-structure
- name: Streamone Ion Order Structure
  property_count: 0
  slug: streamone-ion-order-structure
jsonld:
- class_count: 55
  name: Tech Data Context
  property_count: 0
  slug: tech-data-context
layout: provider
modified: '2026-05-19'
name: Tech Data
nav: Providers
network: true
overview: 'Tech Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Authentication API, Cart Items API, Carts API, and 8 more. Tagged areas include Cloud, Distribution, Information Technology, Partners, and Fortune 500.


  The Tech Data catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Tech Data''s developer surface includes authentication and 14 more developer resources.'
plans:
- name: Tech Data Plans Pricing
  plan_count: 3
  slug: tech-data-plans-pricing
press:
- date: ''
  title: Majority of Americans Oppose Fast-Tracking Data Centers ...
  url: https://techoversight.org/2025/01/09/data-center-poll/
- date: ''
  title: Tech Data Completes Acquisition of Innovix ...
  url: https://www.techdata.com/hk_tdcs/en/about-us/our-news/recent-news/tech-data-completes-acquisition-of-innovix-distributiontech-data.html
- date: ''
  title: A new report reveals that expanding AI data centers are ...
  url: https://www.facebook.com/TheDailyNote/posts/breaking-a-new-report-reveals-that-expanding-ai-data-centers-are-moving-into-wat/122289098210214858/
- date: ''
  title: Data Centers are Spreading the AI Boom Beyond Tech Hubs
  url: https://www.reveliolabs.com/news/tech/data-centers-are-spreading-the-ai-boom-beyond-tech-hubs/
- date: ''
  title: data & AI
  url: https://aholddelhaize.com/about/technology-innovation/data-ai/
random_paper: 17
rate_limits:
- limit_count: 5
  name: Tech Data Rate Limits
  slug: tech-data-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Tech Data — streamone ion rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 7
  slug: streamone-ion-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tech Data — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: tech-data-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.17
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 69.0
    developer_ergonomics: 21.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/tech-data/tech-data-2026-06-20T195006.png
security:
- kind: authentication
  name: Tech Data Authentication
  slug: tech-data-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tech Data Domain Security
  slug: tech-data-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tech-data
tags:
- Cloud
- Distribution
- Information Technology
- Partners
- Fortune 500
website: https://www.tdsynnex.com
---
