---
access_model:
  confidence: high
  label: Self-service SaaS, no API
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://heyo.com/pricing/
  - https://platform.heyo.com/register
  trial: true
  try_now: true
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
  type: BlogRSS
  url: https://blog.heyo.com/feed/
- group: auth
  href: https://artifacts.apis.io/heyo/security/heyo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heyo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyo.com
- group: commercial
  title: ''
  type: Pricing
  url: https://heyo.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyo.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyo.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://platform.heyo.com/login
- group: start
  title: ''
  type: SignUp
  url: https://platform.heyo.com/register
- group: operate
  title: ''
  type: Support
  url: https://support.heyo.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.heyo.com/
- group: commercial
  href: https://artifacts.apis.io/heyo/plans/heyo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heyo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/heyo/rate-limits/heyo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heyo-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/heyo/llms/heyo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heyo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/heyo/terms/heyo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heyo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heyo/privacy/heyo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heyo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heyo/eligibility/heyo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heyo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/heyo/data-license/heyo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heyo-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Heyo ships only an end-user campaign builder — the words "Developer API" appear once on the heyo.com homepage as static headline copy with no link behind them, while /api, /developer, /developers, /docs and /api-docs all 404 and api.heyo.com, developer.heyo.com and docs.heyo.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://heyo.com/developer
  - status: 404
    url: https://heyo.com/api-docs
  - status: 404
    url: https://heyo.com/.well-known/api-catalog
  - status: 200
    url: https://heyo.com/pricing/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Heyo is a social marketing platform for building and running online promotions such as sweepstakes, contests, giveaways, quizzes, and coupons. Businesses use Heyo's drag-and-drop campaign builder and landing pages to create interactive campaign apps that publish to the web, mobile, and social networks including Facebook, Instagram, and Twitter. It is used to grow email marketing lists, generate sales leads, acquire new customers, reward existing customers, and increase social followers, with templated promotion apps and a free trial. Heyo is a portfolio company of 500 Global and was acquired by Votigo, Inc. in January 2016, continuing to operate as a stand-alone self-serve brand. Heyo publishes no public API, SDK or developer portal; the product is used entirely through the web dashboard at platform.heyo.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heyo.png
layout: provider
modified: '2026-10-06'
name: Heyo
nav: Providers
network: true
overview: 'Heyo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Social Media, Promotions, and Contests.


  Heyo''s developer surface includes pricing, signup flow, support, engineering blog, and 13 more developer resources.'
plans:
- name: Heyo Plans Pricing
  plan_count: 4
  slug: heyo-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Heyo Rate Limits
  slug: heyo-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 21.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.85
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.9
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
screenshot: https://apis.io/screenshots/heyo/heyo-2026-07-25T221123.png
security:
- kind: domain-security
  name: Heyo Domain Security
  slug: heyo-domain-security
  summary_line: TLSv1.2 · DMARC
slug: heyo
tags:
- Company
- Marketing
- Social Media
- Promotions
- Contests
- Sweepstakes
- Giveaways
- Lead Generation
- Email Marketing
- Campaigns
website: https://heyo.com
---
