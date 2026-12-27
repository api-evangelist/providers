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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/eclipse-foods/security/eclipse-foods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eclipse-foods-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eclipse-foods/llms/eclipse-foods-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eclipse-foods-llms.txt
- group: company
  title: ''
  type: Website
  url: https://eclipsefoods.com/
- group: company
  title: ''
  type: Blog
  url: https://eclipsefoods.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://eclipsefoods.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eclipsefoods.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eclipsefoods.com/terms/
created: '2026-07-17'
description: Eclipse Foods is a Berkeley, California plant-based food company making non-dairy ice cream and soft-serve engineered from cassava, corn, rapeseed, and potato to replicate the taste and texture of traditional dairy. Marketed as chef-crafted (co-founder brings 16-Michelin-Star kitchen experience) and sold in gallon tubs and soft-serve mixes to consumers and foodservice operators. Backed by Initialized Capital. This is a consumer/CPG brand with a WordPress marketing storefront and no public developer API; the profile captures its web identity, published llms.txt, and domain-security posture.
image: https://eclipsefoods.com/wp-content/uploads/2023/12/Eclipse-1-1024x576.png
layout: provider
modified: '2026-07-19'
name: Eclipse Foods
nav: Providers
network: true
overview: 'Eclipse Foods is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food and Beverage, Plant-Based, and Consumer Packaged Goods.


  Eclipse Foods'' developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eclipse-foods/eclipse-foods-2026-07-25T212738.png
security:
- kind: domain-security
  name: Eclipse Foods Domain Security
  slug: eclipse-foods-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eclipse-foods
tags:
- Company
- Consumer
- Food and Beverage
- Plant-Based
- Consumer Packaged Goods
- Non-Dairy
- Food Service
website: https://eclipsefoods.com/
---
