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
  type: Blog
  url: https://www.hijojo-partners.com/news
- group: auth
  href: https://artifacts.apis.io/hijojo-partners/security/hijojo-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hijojo-partners-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hijojo-partners/conformance/hijojo-partners-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hijojo-partners-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hijojo-partners/llms/hijojo-partners-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hijojo-partners-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.hijojo-partners.com/
- group: company
  title: ''
  type: About
  url: https://www.hijojo-partners.com/en/about/company
- group: company
  title: ''
  type: News
  url: https://www.hijojo-partners.com/en/news
- group: operate
  title: ''
  type: Support
  url: https://www.hijojo.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://www.hijojo.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://members.hijojo.com/register/memberinfo
- group: start
  title: ''
  type: Login
  url: https://members.hijojo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hijojo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hijojo.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.hijojo-partners.com/en/inquiry
- group: commercial
  href: https://artifacts.apis.io/hijojo-partners/plans/hijojo-partners-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hijojo-partners-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hijojo-partners/rate-limits/hijojo-partners-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hijojo-partners-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hijojo-partners/terms/hijojo-partners-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hijojo-partners-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hijojo-partners/privacy/hijojo-partners-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hijojo-partners-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hijojo-partners/eligibility/hijojo-partners-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hijojo-partners-eligibility.yml
coverage:
  checked: '2026-08-22'
  detail: HiJoJo Partners ships an end-user investment platform only - the member application at members.hijojo.com is a login wall with no API behind it that the company documents, and DNS enumeration returns no api., dev., developer., docs., portal. or mcp. host on either hijojo-partners.com or hijojo.com.
  evidence:
  - status: 404
    url: https://members.hijojo.com/openapi.json
  - status: 404
    url: https://members.hijojo.com/graphql
  - status: 404
    url: https://www.hijojo-partners.com/openapi.json
  - status: 404
    url: https://www.hijojo-partners.com/llms.txt
  - status: 403
    url: https://www.hijojo.com/.well-known/agent-card.json
  - status: 200
    url: https://www.hijojo-partners.com/en/about/company
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'HiJoJo Partners Inc. (HiJoJo Partners株式会社) is a Tokyo-based independent asset management and fintech group, established in November 2017 and registered with the Director of the Kanto Local Finance Bureau (No. 3065) for Type II Financial Instruments Business, Investment Management Business, and Investment Advisory and Agency Business. The firm forms, sells and manages funds that give Japanese institutional and individual investors access to late-stage private and pre-IPO companies, and works to develop Japan''s secondary market for unlisted shares. It operates three lines: HiJoJo Prime (in-person advisory for investors with 100M JPY or more in investable assets), HiJoJo.com (an online fund platform for individual investors with 30M JPY or more), and HiJoJo Private Market Solution for institutional investors and startups. HiJoJo joined the Nasdaq Private Market investor consortium in 2024 to expand secondary-market access in Japan. Its investor-facing platform is delivered as
  an authenticated member web application; the company publishes no public API, developer portal, SDK or machine-readable specification of any kind.'
image: https://www.hijojo-partners.com/ogp.jpg
layout: provider
modified: '2026-10-06'
name: HiJoJo Partners
nav: Providers
network: true
overview: 'HiJoJo Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Investment Management, Private Markets, and Secondary Market.


  HiJoJo Partners'' developer surface includes engineering blog, product news, support, FAQ, signup flow, and 14 more developer resources.'
plans:
- name: HiJoJo Partners Plans Pricing
  plan_count: 0
  slug: hijojo-partners-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: HiJoJo Partners Rate Limits
  slug: hijojo-partners-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.47
  coverage:
    artifact_dirs: 12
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 14.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hijojo-partners/hijojo-partners-2026-09-02T145731.png
security:
- kind: domain-security
  name: HiJoJo Partners Domain Security
  slug: hijojo-partners-domain-security
  summary_line: TLSv1.3
slug: hijojo-partners
tags:
- Company
- Financial Services
- Investment Management
- Private Markets
- Secondary Market
- Pre-IPO
- Venture Capital
- Fintech
- Japan
- Asset Management
website: https://www.hijojo-partners.com/
---
