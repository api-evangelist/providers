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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Synnex Agentic Access
  operation_count: 15
  slug: synnex-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- description: The Digital Bridge Developer Portal gives engineering teams direct access to REST APIs for products, pricing, orders, renewals, and cloud services. Partners can get sandbox API keys, test endpoints, a
  name: TD SYNNEX Digital Bridge API
  slug: digital-bridge
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Shopping cart operations.
  name: Synnex Cart API
  slug: synnex-cart-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: End customer account management.
  name: Synnex Customers API
  slug: synnex-customers-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Order creation and management.
  name: Synnex Orders API
  slug: synnex-orders-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Product catalog and SKU operations.
  name: Synnex Products API
  slug: synnex-products-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Usage and billing reports.
  name: Synnex Reports API
  slug: synnex-reports-api
- baseURL: https://ion.tdsynnex.com/api/v3
  baseurl_source: declared
  description: Cloud subscription lifecycle management.
  name: Synnex Subscriptions API
  slug: synnex-subscriptions-api
artifact_total: 28
collections:
- collection_type: open
  name: TD SYNNEX StreamOne ION Cart API
  slug: open-synnex-cart-api
- collection_type: open
  name: TD SYNNEX StreamOne ION Cart Customers API
  slug: open-synnex-customers-api
- collection_type: open
  name: TD SYNNEX StreamOne ION Cart Orders API
  slug: open-synnex-orders-api
- collection_type: open
  name: TD SYNNEX StreamOne ION Cart Products API
  slug: open-synnex-products-api
- collection_type: open
  name: TD SYNNEX StreamOne ION Cart Reports API
  slug: open-synnex-reports-api
- collection_type: open
  name: TD SYNNEX StreamOne ION API
  slug: open-synnex-streamone-ion
- collection_type: open
  name: TD SYNNEX StreamOne ION Cart Subscriptions API
  slug: open-synnex-subscriptions-api
common:
- group: commercial
  href: https://artifacts.apis.io/synnex/plans/synnex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synnex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/synnex/rate-limits/synnex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/synnex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/synnex/finops/synnex-finops.yml
  title: ''
  type: FinOps
  url: finops/synnex-finops.yml
- group: other
  href: https://artifacts.apis.io/synnex/capabilities/synnex-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/synnex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/synnex/agentic-access/synnex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/synnex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/synnex/security/synnex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synnex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/synnex/authentication/synnex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/synnex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tdsynnex
- group: company
  title: ''
  type: Website
  url: https://www.tdsynnex.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tdsynnex.com/ion/api/
- group: docs
  title: ''
  type: APIDocumentation
  url: https://docs.streamone.cloud/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cloudmindsab/td-synnex
- group: design
  href: https://artifacts.apis.io/synnex/json-ld/synnex-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/synnex-context.jsonld
- group: design
  href: https://artifacts.apis.io/synnex/vocabulary/synnex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synnex-vocabulary.yml
created: '2026-05-03'
description: SYNNEX Corporation (now TD SYNNEX) is a Fortune 100 global IT distribution company and solutions aggregator that connects technology vendors with resellers, system integrators, and enterprise customers. The company provides comprehensive API access through its StreamOne ION platform for managing cloud subscriptions, product catalogs, customer accounts, and orders. TD SYNNEX was formed in 2021 through the merger of Synnex Corporation and Tech Data.
examples:
- key_count: 2
  name: Synnex Streamone Ion Createorder Example
  slug: synnex-streamone-ion-createOrder-example
- key_count: 2
  name: Synnex Streamone Ion Listcustomers Example
  slug: synnex-streamone-ion-listCustomers-example
finops:
- has_sources: true
  method: generated
  name: Synnex Finops
  primary_unit: ''
  service_category: IT Distribution / Cloud Marketplace
  slug: synnex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/synnex.png
json_schemas:
- name: Customer
  property_count: 8
  slug: synnex-customer
- name: Subscription
  property_count: 10
  slug: synnex-subscription
json_structures:
- name: Synnex Subscription Structure
  property_count: 0
  slug: synnex-subscription-structure
jsonld:
- class_count: 18
  name: Synnex Context
  property_count: 2
  slug: synnex-context
layout: provider
modified: '2026-05-19'
name: Synnex
nav: Providers
network: true
overview: 'Synnex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cart API, Customers API, Orders API, and 4 more. Tagged areas include Technology Distribution, IT Distribution, Cloud Marketplace, Fortune 100, and Supply Chain.


  The Synnex catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Synnex''s developer surface includes authentication and 13 more developer resources.'
plans:
- name: Synnex Plans Pricing
  plan_count: 1
  slug: synnex-plans-pricing
press:
- date: ''
  title: TD SYNNEX Releases AI Game Plan to Support Partners ...
  url: https://news.tdsynnex.com/news/td-synnex-releases-ai-game-plan-to-support-partners-effort-to-accelerate-ai-adoption-with-customers/
- date: ''
  title: News - TD Synnex
  url: https://news.tdsynnex.com/
- date: ''
  title: AI Is the Future. Let's Build It Together!
  url: https://connect.tdsynnex.be/vendor/hpe/ai-is-the-future-lets-build-it-together/
- date: ''
  title: AI and analytics leader SAS selects TD SYNNEX as ...
  url: https://www.sas.com/cs_cz/news/press-releases/2023/september/ai-and-analytics-leader-sas-selects-td-synnex-as-primary-global-.html
- date: ''
  title: TD SYNNEX Evolves AI Go-to-Market Strategy Through ...
  url: https://www.thecannatareport.com/td-synnex-ai-gtm/
random_paper: 1
rate_limits:
- limit_count: 3
  name: Synnex Rate Limits
  slug: synnex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Synnex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: synnex-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Synnex API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 6
  slug: synnex-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 15.1
      score: 10.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.35
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 61.3
    developer_ergonomics: 38.1
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
    score: 0.0
screenshot: https://apis.io/screenshots/synnex/synnex-2026-06-20T194829.png
security:
- kind: authentication
  name: Synnex Authentication
  slug: synnex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Synnex Domain Security
  slug: synnex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: synnex
tags:
- Technology Distribution
- IT Distribution
- Cloud Marketplace
- Fortune 100
- Supply Chain
website: https://www.tdsynnex.com
---
