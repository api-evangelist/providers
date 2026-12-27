---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.coohua.com/about.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coohua.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://www.coohua.com/faq.html
- group: operate
  title: ''
  type: Contact
  url: https://www.coohua.com/contact.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coohua-dev
- group: build
  href: https://artifacts.apis.io/coohua/packages/coohua-packages.yml
  title: ''
  type: Packages
  url: packages/coohua-packages.yml
- group: auth
  href: https://artifacts.apis.io/coohua/security/coohua-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coohua-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coohua/llms/coohua-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coohua-llms.txt
- group: commercial
  href: https://artifacts.apis.io/coohua/plans/coohua-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coohua-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coohua/rate-limits/coohua-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coohua-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coohua/terms/coohua-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coohua-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coohua/eligibility/coohua-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coohua-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coohua/data-license/coohua-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coohua-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: Coohua ships consumer reward apps and sells lock-screen ad inventory by email (sale@coohua.com on its 广告合作 page); its own coohua.cn domain is dead — the apex has no A record and www/api/open/developer/docs are a DNS wildcard to 39.106.94.60 that answers openresty HTTP 500 on every path, including "/" — while the surviving coohua.com pages carry no developer, API or SDK entry anywhere in their navigation.
  evidence:
  - status: 500
    url: http://developer.coohua.cn/
  - status: 500
    url: http://api.coohua.cn/
  - status: 200
    url: https://www.coohua.com/partner.html
  - status: 404
    url: https://www.coohua.com/.well-known/agent-card.json
  - status: 404
    url: https://www.coohua.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Coohua (酷划在线) is a Beijing-based Chinese mobile advertising company founded in 2014 and backed by Qiming Venture Partners. It pioneered the incentive- and lock-screen-advertising model in China, rewarding users with cash for unlocking their screens, reading content, and engaging with ads. Its flagship products include Coohua Lockscreen (酷划锁屏) and the Tao News (淘新闻) reading-rewards app, serving advertisers across internet, finance, automotive, and e-commerce verticals. At its peak Coohua captured a majority share of China's lock-screen advertising market and returned billions of yuan in cash rewards to users annually. No public API, developer portal, SDK, or machine-readable specification could be found during enrichment; advertising business is transacted through a sales contact (sale@coohua.com) on the 广告合作 page rather than through any self-serve or programmatic surface. The company does maintain a GitHub organization (github.com/coohua-dev) publishing CocoaPods spec repositories
  for the iOS modules behind its two apps, but every podspec resolves its source to an unreachable internal gitlab.coohua.com host, so none of it is consumable by a third party. This profile is retained as a company/provider record surfaced from the Qiming portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coohua.png
layout: provider
modified: '2026-08-12'
name: coohua
nav: Providers
network: true
overview: 'coohua is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Mobile, AdTech, and Incentive Advertising.


  coohua''s developer surface includes support and 12 more developer resources.'
plans:
- name: coohua Plans Pricing
  plan_count: 0
  slug: coohua-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: coohua Rate Limits
  slug: coohua-rate-limits
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.07
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coohua/coohua-2026-10-11T103353.png
security:
- kind: domain-security
  name: coohua Domain Security
  slug: coohua-domain-security
  summary_line: TLSv1.2
slug: coohua
tags:
- Company
- Advertising
- Mobile
- AdTech
- Incentive Advertising
- China
- Consumer
website: https://www.coohua.com/about.html
---
