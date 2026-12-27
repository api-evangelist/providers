---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - apis
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Cabela's offers an online storefront for hunting, fishing, camping, and outdoor gear, along with store locator, customer service, and loyalty program pages. No public developer API is currently docume
  name: Cabela's
  provenance: unpublished
  slug: cabelas-website
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/cabelas/plans/cabelas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cabelas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cabelas/rate-limits/cabelas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cabelas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cabelas/finops/cabelas-finops.yml
  title: ''
  type: FinOps
  url: finops/cabelas-finops.yml
- group: auth
  href: https://artifacts.apis.io/cabelas/security/cabelas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabelas-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cabelas/llms/cabelas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cabelas-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.cabelas.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.basspro.com
- group: other
  title: ''
  type: Store Locator
  url: https://stores.cabelas.com
- group: operate
  title: ''
  type: Support
  url: https://help.cabelas.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cabelas.com/shop/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cabelas.com/shop/en/terms-and-conditions
coverage:
  checked: '2026-09-05'
  detail: 'Cabela''s runs a consumer storefront and a Shelf.io-hosted help centre and nothing developer-facing behind them: api., developer., dev., apis., status. and trust.cabelas.com have no DNS records at all, /openapi.json and every /.well-known/ path return genuine app-router 404s on www.cabelas.com, and the provider''s own llms.txt on help.cabelas.com indexes roughly 140 published FAQ articles without a single developer, API or integration topic among them.'
  evidence:
  - status: 404
    url: https://www.cabelas.com/openapi.json
  - status: 404
    url: https://www.cabelas.com/.well-known/agent-card.json
  - status: 404
    url: https://www.cabelas.com/.well-known/api-catalog
  - status: 200
    url: https://help.cabelas.com/llms.txt
  - status: 404
    url: https://stores.cabelas.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-03-23'
description: Cabela's is a specialty retailer of hunting, fishing, camping, and outdoor recreation merchandise, operating retail stores and an e-commerce platform. Cabela's is a subsidiary of Bass Pro Shops following the 2017 acquisition, and continues to operate under its own brand with retail locations and a consumer-facing web storefront.
finops:
- has_sources: false
  method: generated
  name: Cabela's Finops
  primary_unit: request
  service_category: API
  slug: cabelas-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cabelas.png
layout: provider
modified: '2026-09-05'
name: Cabela's
nav: Providers
network: true
overview: 'Cabela''s publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Retail, Outdoor, Hunting, Fishing, and Camping.


  Cabela''s'' developer surface includes support and 10 more developer resources.'
plans:
- name: Cabela's Plans Pricing
  plan_count: 0
  slug: cabelas-plans-pricing
press:
- date: ''
  title: Bass Pro Shops acquires Cabela's in $5.5-billion transaction
  url: https://www.knopnews2.com/content/news/Bass-Pro-Shops-acquires-Cabelas-395635171.html
- date: ''
  title: Privacy Policy Summary
  url: https://www.cabelas.com/b/privacy-policy-summary
- date: ''
  title: Bass Pro Shops Sells 11 Cabela's Stores for $324.3 Million
  url: https://www.grandviewoutdoors.com/news/bass-pro-shops-sells-11-cabelas-stores-for-324-3-million
- date: ''
  title: Sportsman's Warehouse Acquired by Bass Pro Parent
  url: https://www.mytotalretail.com/article/sportsmans-warehouse-acquired-by-bass-pro-shops-cabelas-parent-company/
- date: ''
  title: B+E Brokers $324 million Cabela's Sale-leaseback ...
  url: https://www.24-7pressrelease.com/press-release/463191/be-brokers-324-million-cabelas-sale-leaseback-through-proprietary-digital-platform
random_paper: 35
rate_limits:
- limit_count: 0
  name: Cabela's Rate Limits
  slug: cabelas-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.95
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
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
screenshot: https://apis.io/screenshots/cabelas/cabelas-2026-06-20T173836.png
security:
- kind: domain-security
  name: Cabela's Domain Security
  slug: cabelas-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cabelas
tags:
- Retail
- Outdoor
- Hunting
- Fishing
- Camping
- E-Commerce
- Company
- Fortune 1000
website: https://www.cabelas.com
---
