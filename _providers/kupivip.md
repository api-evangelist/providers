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
- group: company
  title: ''
  type: Website
  url: https://kupivip.ru/
- group: company
  title: ''
  type: About
  url: https://kupivip.ru/about/
- group: company
  title: ''
  type: Blog
  url: https://kupivip.ru/blog/
- group: operate
  title: ''
  type: Support
  url: https://kupivip.ru/about/contacts/
- group: operate
  title: ''
  type: HelpCenter
  url: https://kupivip.ru/about/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kupivip.ru/usloviya-prodazhi/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kupivip.ru/policy/
- group: start
  title: ''
  type: Login
  url: https://kupivip.ru/personal/
- group: other
  title: ''
  type: Telegram
  url: https://t.me/kupivip2024
- group: other
  title: ''
  type: VK
  url: https://vk.com/kupivipru
- group: agent
  href: https://artifacts.apis.io/kupivip/llms/kupivip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kupivip-llms.txt
- group: auth
  href: https://artifacts.apis.io/kupivip/security/kupivip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kupivip-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kupivip/terms/kupivip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kupivip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kupivip/privacy/kupivip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kupivip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kupivip/eligibility/kupivip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kupivip-eligibility.yml
created: '2026-07-17'
description: KupiVIP (kupivip.ru) is a Russian online outlet retailer for luxury and premium fashion, selling women's and men's apparel, footwear, bags, accessories and home goods from more than 250 international designer brands at discounts of up to 90% on previous-season collections. The 1C-Bitrix storefront ships across Russia, publishes a 100% authenticity guarantee backed by expert verification, offers free delivery on orders over 30,000 RUB, and runs telephone, email, WhatsApp and Telegram customer support. The company was originally surfaced in the API Evangelist network as an Accel portfolio company. As of the 2026-07-19 enrichment probe KupiVIP publishes no public API, developer portal, SDK, or machine-readable interface of any kind.
image: https://kupivip.ru/local/assets/img/logokv.jpg
layout: provider
modified: '2026-07-19'
name: KupiVIP
nav: Providers
network: true
overview: 'KupiVIP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Retail, and Fashion.


  KupiVIP''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/kupivip/kupivip-2026-10-11T191048.png
security:
- kind: domain-security
  name: KupiVIP Domain Security
  slug: kupivip-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kupivip
tags:
- Company
- Consumer
- E-Commerce
- Retail
- Fashion
- Apparel
- Luxury Goods
- Online Shopping
- Russia
website: https://kupivip.ru/
---
