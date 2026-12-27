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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/retrofit-shop/hosts/retrofit-shop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/retrofit-shop-hosts.yml
- group: other
  href: https://artifacts.apis.io/retrofit-shop/vendors/retrofit-shop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/retrofit-shop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/retrofit-shop/security/retrofit-shop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retrofit-shop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.retrofit.shop/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryretrofit.notion.site/Retrofit-Privacy-Policy-182bc9dc99d680bd9ab1d4df9ef45dfb
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryretrofit.notion.site/Retrofit-Terms-of-Service-182bc9dc99d680b199bede253141a751
coverage:
  checked: '2026-12-23'
  detail: retrofit.shop is a JavaScript-rendered consumer AI vintage personal-shopper app whose rendered homepage, sitemap (/ and /browse only) and footer link no docs, API reference or developer page, serve no llms.txt, and offer no published contract.
  evidence:
  - status: 200
    url: https://www.retrofit.shop/
  - status: 200
    url: https://www.retrofit.shop/sitemap/static
  - status: 404
    url: https://www.retrofit.shop/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Retrofit is a Y Combinator-backed consumer service billed as "Your Vintage Personal Shopper": an AI shopper that hunts independent vintage stores and resale marketplaces for pieces matched to a member''s style, learned from a shared Pinterest board, inspiration photos or the Retrofit Style quiz, and refines its picks over time. It publishes no developer program, public API or API documentation; its surface is the consumer web app at retrofit.shop.'
image: https://retrofit.shop/img/landing_page/hero-middle.png
layout: provider
modified: '2026-12-23'
name: Retrofit
nav: Providers
network: true
overview: Retrofit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vintage Marketplace and Resale.
random_paper: 6
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 7.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Retrofit Domain Security
  slug: retrofit-shop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: retrofit-shop
tags:
- Vintage Marketplace
- Resale
website: https://www.retrofit.shop/
---
