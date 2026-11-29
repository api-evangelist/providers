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
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-11-28'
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
artifact_total: 29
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
  title: ''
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
created: '2024-01-01'
description: Starbucks provides partner APIs for ordering, loyalty program integration, store locations, and menu data through their developer portal. These APIs enable authorized partners to integrate Starbucks ordering, rewards, and store discovery into their applications.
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
- name: Starbucks Loyalty Account
  property_count: 7
  slug: starbucks-loyalty-account
- name: Menu Item
  property_count: 11
  slug: starbucks-menu-item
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


  Starbucks'' developer surface includes authentication, developer portal, documentation, and 20 more developer resources.'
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
random_paper: 16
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
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 26.2
    discoverability: 42.9
    operational_transparency: 9.5
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
