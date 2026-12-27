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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hashtag-paid/security/hashtag-paid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hashtag-paid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hashtagpaid.com/
- group: operate
  title: ''
  type: Support
  url: https://support.hashtagpaid.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://hashtagpaid.com/banknotes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hashtagpaid.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hashtagpaid.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.hashtagpaid.app/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hashtagpaid
- group: other
  title: ''
  type: AIPrinciples
  url: https://hashtagpaid.com/ai-principles
- group: commercial
  href: https://artifacts.apis.io/hashtag-paid/plans/hashtag-paid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hashtag-paid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hashtag-paid/rate-limits/hashtag-paid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hashtag-paid-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/hashtag-paid/llms/hashtag-paid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hashtag-paid-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hashtag-paid/terms/hashtag-paid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hashtag-paid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hashtag-paid/privacy/hashtag-paid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hashtag-paid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hashtag-paid/eligibility/hashtag-paid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hashtag-paid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hashtag-paid/ai-preferences/hashtag-paid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hashtag-paid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hashtag-paid/data-license/hashtag-paid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hashtag-paid-data-license.yml
coverage:
  checked: '2026-08-22'
  detail: '#paid ships only end-user brand and creator web apps — hashtagpaid.com has no /developers, /api or /docs route (all 404), its two public GitHub repos are an org README and a 2023 notion-tracker, and the private backend at api.hashtagpaid.app 404s every spec path — the company consumes the TikTok/Meta advertising APIs rather than publishing one of its own.'
  evidence:
  - status: 404
    url: https://hashtagpaid.com/developers
  - status: 404
    url: https://hashtagpaid.com/docs
  - status: 404
    url: https://hashtagpaid.com/openapi.json
  - status: 404
    url: https://api.hashtagpaid.app/openapi.json
  - status: 200
    url: https://creator.hashtagpaid.app/openapi.json
  - status: 404
    url: https://hashtagpaid.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-22'
description: 'Hashtag Paid Inc., which trades as #paid, is a Toronto-headquartered creator marketing platform that connects brands and agencies with social media creators. The product is a marketplace and campaign workspace: brands brief a campaign, are matched to vetted creators, review and approve content, license and amplify that content as paid social advertising across Meta, TikTok, YouTube, Snapchat and Pinterest, then measure results and pay creators automatically. #paid is a badged TikTok Marketing Partner and consumes the social platforms'' advertising APIs on its customers'' behalf. It runs as an end-user SaaS product with brand and creator web applications; as of this profile it publishes no public developer program, API reference, or machine-readable contract.'
image: https://cdn.prod.website-files.com/5c34f4c0ee3329913fc72eac/651c65cce2071a7de8b14a73_open-graph.webp
layout: provider
modified: '2026-08-22'
name: Hashtag Paid
nav: Providers
network: true
overview: 'Hashtag Paid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Marketing, Influencer Marketing, Marketing, and Advertising.


  Hashtag Paid''s developer surface includes support, engineering blog, and 15 more developer resources.'
plans:
- name: Hashtag Paid Plans Pricing
  plan_count: 0
  slug: hashtag-paid-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Hashtag Paid Rate Limits
  slug: hashtag-paid-rate-limits
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hashtag-paid/hashtag-paid-2026-09-02T145707.png
security:
- kind: domain-security
  name: Hashtag Paid Domain Security
  slug: hashtag-paid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hashtag-paid
tags:
- Company
- Creator Marketing
- Influencer Marketing
- Marketing
- Advertising
- Social Media
- Content
- Marketplace
- Creator Economy
website: https://hashtagpaid.com/
---
