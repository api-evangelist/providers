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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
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
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Starbucks Agentic Access
  operation_count: 10
  slug: starbucks-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.starbucks.com
  baseurl_source: spec
  description: Starbucks Rewards loyalty program operations
  name: Starbucks Loyalty API
  slug: starbucks-loyalty-api
- baseURL: https://api.starbucks.com
  baseurl_source: spec
  description: Menu categories and items operations
  name: Starbucks Menu API
  slug: starbucks-menu-api
- baseURL: https://api.starbucks.com
  baseurl_source: spec
  description: Ordering and cart management operations
  name: Starbucks Orders API
  slug: starbucks-orders-api
- baseURL: https://api.starbucks.com
  baseurl_source: spec
  description: API health and status operations
  name: Starbucks Status API
  slug: starbucks-status-api
- baseURL: https://api.starbucks.com
  baseurl_source: spec
  description: Store location and search operations
  name: Starbucks Stores API
  slug: starbucks-stores-api
artifact_total: 37
collections:
- collection_type: open
  name: Starbucks Loyalty API
  slug: open-starbucks-loyalty-api
- collection_type: open
  name: Starbucks Loyalty Menu API
  slug: open-starbucks-menu-api
- collection_type: open
  name: Starbucks Loyalty Orders API
  slug: open-starbucks-orders-api
- collection_type: open
  name: Starbucks API
  slug: open-starbucks-starbucks-api
- collection_type: open
  name: Starbucks Loyalty Status API
  slug: open-starbucks-status-api
- collection_type: open
  name: Starbucks Loyalty Stores API
  slug: open-starbucks-stores-api
common:
- group: design
  href: https://artifacts.apis.io/starbucks/rules/starbucks-rules.yml
  title: ''
  type: Spectral
  url: rules/starbucks-rules.yml
- group: design
  href: https://artifacts.apis.io/starbucks/rules/starbucks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/starbucks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/starbucks/json-ld/starbucks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/starbucks-context.jsonld
- group: design
  href: https://artifacts.apis.io/starbucks/vocabulary/starbucks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/starbucks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/starbucks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/starbucks/data-model/starbucks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/starbucks-data-model.yml
- group: design
  href: https://artifacts.apis.io/starbucks/errors/starbucks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/starbucks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/starbucks/conformance/starbucks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starbucks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/starbucks/llms/starbucks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/starbucks-llms.txt
- group: agent
  href: https://artifacts.apis.io/starbucks/well-known/starbucks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starbucks-well-known.yml
- group: other
  href: https://artifacts.apis.io/starbucks/hosts/starbucks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starbucks-hosts.yml
- group: build
  href: https://artifacts.apis.io/starbucks/integrations/starbucks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/starbucks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/starbucks/vendors/starbucks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/starbucks-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.starbucks.com/
- group: commercial
  href: https://artifacts.apis.io/starbucks/plans/starbucks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starbucks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/starbucks/rate-limits/starbucks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/starbucks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/starbucks/finops/starbucks-finops.yml
  title: ''
  type: FinOps
  url: finops/starbucks-finops.yml
- group: other
  href: https://artifacts.apis.io/starbucks/capabilities/starbucks-capability-edges.yml
  title: Starbucks Business Capability Map
  type: CapabilityMap
  url: capabilities/starbucks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/starbucks/agentic-access/starbucks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/starbucks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/starbucks/security/starbucks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starbucks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/starbucks/authentication/starbucks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starbucks-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/starbucks
- group: company
  title: ''
  type: Website
  url: https://www.starbucks.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.starbucks.com/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.starbucks.com/
- group: company
  title: ''
  type: About
  url: https://www.starbucks.com/about-us/company-information/starbucks-company-timeline
- group: company
  title: ''
  type: Careers
  url: https://www.starbucks.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.starbucks.com/responsibility/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.starbucks.com/about-us/company-information/online-policies/terms-of-use
- group: other
  title: ''
  type: X
  url: https://x.com/Starbucks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/starbucks
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Starbucks
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/starbucks
- group: commercial
  href: https://artifacts.apis.io/starbucks/terms/starbucks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/starbucks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/starbucks/eligibility/starbucks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/starbucks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/starbucks/ai-preferences/starbucks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/starbucks-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/starbucks/data-license/starbucks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/starbucks-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation pages are rendered via JavaScript and return errors when fetched directly, preventing machine‑readable contract discovery.
  evidence:
  - status: error
    url: https://help.starbucks.com/
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Starbucks is a global coffeehouse chain that offers a suite of partner APIs enabling authorized developers to integrate Starbucks ordering, loyalty rewards, store location search, and menu data into their applications. Through the Starbucks developer portal, partners can embed the Starbucks experience, allowing customers to place orders, earn and redeem rewards, locate nearby stores, and view up‑to‑date menu offerings, thereby extending the Starbucks brand across third‑party platforms and services.
examples:
- key_count: 2
  name: Starbucks Create Order Example
  slug: starbucks-create-order-example
- key_count: 2
  name: Starbucks Get Loyalty Account Example
  slug: starbucks-get-loyalty-account-example
- key_count: 2
  name: Starbucks List Menu Categories Example
  slug: starbucks-list-menu-categories-example
- key_count: 2
  name: Starbucks List Stores Example
  slug: starbucks-list-stores-example
finops:
- has_sources: true
  method: generated
  name: Starbucks Finops
  primary_unit: ''
  service_category: Food & Beverage / Retail
  slug: starbucks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/starbucks.png
json_schemas:
- name: ApiStatus
  property_count: 3
  slug: starbucks-api-status
- name: CreateOrderRequest
  property_count: 4
  slug: starbucks-create-order-request
- name: Starbucks Loyalty Account
  property_count: 7
  slug: starbucks-loyalty-account
- name: LoyaltyTransaction
  property_count: 7
  slug: starbucks-loyalty-transaction
- name: MenuCategory
  property_count: 5
  slug: starbucks-menu-category
- name: MenuItemDetail
  property_count: 11
  slug: starbucks-menu-item-detail
- name: Menu Item
  property_count: 11
  slug: starbucks-menu-item
- name: Order
  property_count: 10
  slug: starbucks-order
- name: StoreDetail
  property_count: 11
  slug: starbucks-store-detail
- name: Starbucks Store
  property_count: 11
  slug: starbucks-store
json_structures:
- name: Starbucks Menu Item Structure
  property_count: 0
  slug: starbucks-menu-item-structure
- name: Starbucks Store Structure
  property_count: 0
  slug: starbucks-store-structure
jsonld:
- class_count: 32
  name: Starbucks Context
  property_count: 5
  slug: starbucks-context
layout: provider
modified: '2026-05-19'
name: Starbucks
nav: Providers
network: true
overview: 'Starbucks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Loyalty API, Menu API, Orders API, and 2 more. Tagged areas include Coffee, Food Service, Loyalty, Ordering, and Retail.


  The Starbucks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Starbucks'' developer surface includes support, authentication, developer portal, documentation, and 33 more developer resources.'
plans:
- name: Starbucks Plans Pricing
  plan_count: 1
  slug: starbucks-plans-pricing
press:
- date: ''
  title: Starbucks is sunsetting its AI inventory program after it ...
  url: https://www.facebook.com/KIRO7Seattle/posts/starbucks-is-sunsetting-its-ai-inventory-program-after-it-reportedly-miscounted-/1404923738337353/
- date: ''
  title: Starbucks ditches AI inventory system after just 9 months
  url: https://www.restaurantdive.com/news/Starbucks-eliminates-computer-vision-ai-inventory-system/820934/
- date: ''
  title: Supporting the moments that matter with artificial intelligence
  url: https://about.starbucks.com/press/2026/supporting-the-moments-that-matter-with-artificial-intelligence/
- date: ''
  title: 'Meet Green Dot Assist: Starbucks Generative AI-Powered ...'
  url: https://about.starbucks.com/press/2025/meet-green-dot-assist-starbucks-generative-ai-powered-coffeehouse-companion/
- date: ''
  title: News Blog
  url: https://about.starbucks.com/press/news-blog/
random_paper: 18
rate_limits:
- limit_count: 1
  name: Starbucks Rate Limits
  slug: starbucks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Starbucks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: starbucks-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Starbucks API Rules
  rule_count: 18
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 12
  slug: starbucks-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.96
  coverage:
    artifact_dirs: 37
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 67.3
    developer_ergonomics: 32.0
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/starbucks/starbucks-2026-06-20T194508.png
security:
- kind: authentication
  name: Starbucks Authentication
  slug: starbucks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Starbucks Domain Security
  slug: starbucks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: starbucks-create-and-get-order
  slug: starbucks-create-and-get-order
  url: https://artifacts.apis.io/starbucks/skills/starbucks-create-and-get-order.md
slug: starbucks
tags:
- Coffee
- Food Service
- Loyalty
- Ordering
- Retail
- Fortune 500
- Restaurant
- Food and Beverage
website: https://www.starbucks.com/
---
