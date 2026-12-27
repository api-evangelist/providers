---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for GoodBuyGear storefront
  name: GoodBuyGear API
  slug: goodbuygear-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/goodbuygear/llms/goodbuygear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodbuygear-llms.txt
- group: agent
  href: https://artifacts.apis.io/goodbuygear/well-known/goodbuygear-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/goodbuygear-well-known.yml
- group: other
  href: https://artifacts.apis.io/goodbuygear/hosts/goodbuygear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodbuygear-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodbuygear/vendors/goodbuygear-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodbuygear-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goodbuygear.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goodbuygear.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://goodbuygear.com/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoodBuyGear
- group: auth
  href: https://artifacts.apis.io/goodbuygear/security/goodbuygear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodbuygear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodbuygear.com
created: '2026-12-02'
description: GoodBuy Gear is an online retailer specializing in quality‑checked open‑box, used, and overstock baby and kid gear. The store offers a wide range of products including strollers, car seats, high chairs, and accessories from top brands, providing budget‑friendly options for parents. Customers can shop collections such as Holiday Gifts, Clearance, and Budget Picks, and benefit from promotions and price‑drop deals. The site emphasizes safety, quality, and affordability for families seeking reliable gear for their children.
image: https://goodbuygear.com/cdn/shop/files/logo_a34eedbc-5025-4c14-b920-8509bd997165_244x58.png?v=1628105622
layout: provider
modified: '2026-12-02'
name: Goodbuygear
nav: Providers
network: true
overview: Goodbuygear is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Baby Gear, E-Commerce, and Parenting.
random_paper: 16
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodbuygear/goodbuygear-2026-12-08T212854.png
security:
- kind: domain-security
  name: Goodbuygear Domain Security
  slug: goodbuygear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodbuygear
tags:
- Company
- Retail
- Baby Gear
- E-Commerce
- Parenting
website: https://goodbuygear.com
---
