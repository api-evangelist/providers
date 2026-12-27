---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: The KFC China Super App is Yum China's digital ordering and loyalty platform providing members with digital ordering, personalized recommendations, loyalty points, and an AI ordering assistant. The pl
  name: KFC China Super App Platform
  slug: kfc-super-app
- description: Pizza Hut China's digital ordering and loyalty platform, part of Yum China's integrated membership ecosystem with shared loyalty infrastructure.
  name: Pizza Hut China Digital Platform
  slug: pizza-hut-digital
artifact_total: 20
common:
- group: auth
  href: https://artifacts.apis.io/yum-china/security/yum-china-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yum-china-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yumchina
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yum-china
- group: company
  title: ''
  type: Website
  url: https://www.yumchina.com
- group: company
  title: ''
  type: Investors
  url: https://ir.yumchina.com
- group: company
  title: ''
  type: Blog
  url: https://www.yumchina.com/en/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yumchina.com/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/yum-china/plans/yum-china-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yum-china-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yum-china/rate-limits/yum-china-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yum-china-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yum-china/finops/yum-china-finops.yml
  title: ''
  type: FinOps
  url: finops/yum-china-finops.yml
- group: design
  href: https://artifacts.apis.io/yum-china/vocabulary/yum-china-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yum-china-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yum-china/json-ld/yum-china-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yum-china-context.jsonld
created: '2026-03-21'
description: Yum China Holdings is the largest restaurant company in China by system sales, operating KFC, Pizza Hut, Taco Bell, Lavazza, Little Sheep, and Huang Ji Huang restaurants. As the exclusive licensee of Yum! Brands in mainland China, Yum China serves over 16,000 restaurants across China and operates Super App platforms with over 590 million loyalty members.
features:
- name: Digital Ordering
- name: Super App Platform
- name: AI Ordering Assistant
- name: Q-Smart AI Restaurant Manager Assistant
- name: Loyalty Programs (590M+ Members)
- name: Super Brain AI Operations
- name: KCOFFEE
- name: Delivery Management
- name: Smart Kitchen Operations
finops:
- has_sources: false
  method: generated
  name: Yum China Finops
  primary_unit: request
  service_category: API
  slug: yum-china-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yum-china.png
jsonld:
- class_count: 10
  name: Yum China Context
  property_count: 21
  slug: yum-china-context
layout: provider
modified: '2026-06-03'
name: Yum China
nav: Providers
network: true
overview: 'Yum China is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Fast Food, Quick Service Restaurant, Digital Ordering, and Loyalty.


  The Yum China catalog on APIs.io includes 1 JSON-LD context.


  Yum China''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Yum China Plans Pricing
  plan_count: 3
  slug: yum-china-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Yum China Rate Limits
  slug: yum-china-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 15.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 17.5
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yum-china/yum-china-2026-06-20T201757.png
security:
- kind: domain-security
  name: Yum China Domain Security
  slug: yum-china-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yum-china
solutions:
- name: China Restaurant Operations
- name: Digital Customer Engagement
- name: AI-Powered Store Management
- name: Franchise Technology Platform
tags:
- Restaurant
- Fast Food
- Quick Service Restaurant
- Digital Ordering
- Loyalty
- China
- Food Technology
website: https://www.yumchina.com
---
