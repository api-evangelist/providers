---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: auth
  href: https://artifacts.apis.io/mayan/security/mayan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mayan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mayan.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mayan.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.mayan.co/signup
- group: start
  title: ''
  type: Login
  url: https://app.mayan.co/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mayan.co/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mayan.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.mayan.co/contact
- group: company
  title: ''
  type: Blog
  url: https://www.mayan.co/blog-category/updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mayanco
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mayan.co/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trymayan
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCps7NamcWMEU5IxwJ5vvx1Q
- group: commercial
  href: https://artifacts.apis.io/mayan/plans/mayan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mayan-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mayan/rate-limits/mayan-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mayan-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mayan/lifecycle/mayan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mayan-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/mayan/llms/mayan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mayan-llms.txt
- group: build
  href: https://artifacts.apis.io/mayan/packages/mayan-packages.yml
  title: ''
  type: Packages
  url: packages/mayan-packages.yml
- group: commercial
  href: https://artifacts.apis.io/mayan/terms/mayan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mayan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mayan/privacy/mayan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mayan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mayan/eligibility/mayan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mayan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mayan/ai-preferences/mayan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mayan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mayan/data-license/mayan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mayan-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Mayan ships an Amazon-seller SaaS as an end-user web app only — its own sitemap enumerates marketing, pricing, blog, case-study and legal pages with no developer section, api.mayan.co and docs.mayan.co do not resolve in DNS, and every spec and /.well-known probe on www.mayan.co and app.mayan.co returned 404.
  evidence:
  - status: 200
    url: https://www.mayan.co/sitemap.xml
  - status: 404
    url: https://www.mayan.co/openapi.json
  - status: 404
    url: https://www.mayan.co/.well-known/api-catalog
  - status: 404
    url: https://app.mayan.co/openapi.json
  - status: 404
    url: https://www.mayan.co/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'Mayan is a Las Vegas, Nevada growth-automation platform for Amazon sellers, founded in 2020 and a Y Combinator W21 company. Its software pairs advertising optimization with inventory intelligence: automated Sponsored Products campaign creation, keyword and category targeting, competitor product targeting, placement adjustments, search expansion, pricing optimization, profit dashboards and replenishment alerts. It is sold self-serve as Copilot Lite (free) and the Smart Ads Platform, and as expert-managed Gold, Diamond and Enterprise engagements. Mayan is an official Amazon Ads partner and consumes Amazon''s Selling Partner and Advertising APIs; as of this profile it publishes no public API, developer portal, or machine-readable contract of its own.'
image: https://cdn.prod.website-files.com/63ea8205733cc93bcb2836e5/6407877bdecd95d7099abb69_mayan-256x256.png
layout: provider
modified: '2026-08-26'
name: Mayan
nav: Providers
network: true
overview: 'Mayan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Amazon, E-Commerce, Advertising, and Retail Media.


  Mayan''s developer surface includes pricing, signup flow, support, engineering blog, YouTube channel, and 18 more developer resources.'
plans:
- name: Mayan Plans Pricing
  plan_count: 5
  slug: mayan-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Mayan Rate Limits
  slug: mayan-rate-limits
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 25.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.43
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 28.6
  previous_composite: 24.4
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
screenshot: https://apis.io/screenshots/mayan/mayan-2026-09-02T150443.png
security:
- kind: domain-security
  name: Mayan Domain Security
  slug: mayan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mayan
tags:
- Company
- Amazon
- E-Commerce
- Advertising
- Retail Media
- Marketing Automation
- Inventory
- Analytics
- Software-as-a-Service
website: https://www.mayan.co/
---
