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
  url: https://www.afterhour.com/
- group: company
  title: ''
  type: Blog
  url: https://www.afterhour.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.afterhour.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afterhour.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/afterhour-lounge-970246105319239690
- group: start
  title: ''
  type: SignUp
  url: https://apps.apple.com/app/id1640766056
- group: auth
  href: https://artifacts.apis.io/afterhour/security/afterhour-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afterhour-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/afterhour/terms/afterhour-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/afterhour-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/afterhour/privacy/afterhour-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/afterhour-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/afterhour/eligibility/afterhour-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/afterhour-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/afterhour/ai-preferences/afterhour-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/afterhour-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/afterhour/data-license/afterhour-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/afterhour-data-license.yml
created: '2026-07-17'
description: AfterHour is a social copy-trading and investing community for retail investors, founded in 2022 and headquartered in San Francisco. The mobile app lets verified traders connect their real brokerage accounts and share live, proven positions — more than $300M in live trades every day — so members can follow top traders, copy trades, discuss tickers in real-time stock chat rooms, receive alerts, and track their own portfolios. AfterHour is backed by Founders Fund and General Catalyst. This provider was surfaced as a General Catalyst portfolio company; it publishes a consumer app and marketing site but no public developer API at this time.
image: https://cdn.prod.website-files.com/65d857072c79296aeb081345/6668a2a24a3b13cf6d05fdff_afterhour.jpeg
layout: provider
modified: '2026-07-17'
name: AfterHour
nav: Providers
network: true
overview: 'AfterHour is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fintech, Social Trading, and Investing.


  AfterHour''s developer surface includes engineering blog, support, signup flow, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.62
      facet: regulatory
      mean: 20.6
      score: 16.5
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.13
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afterhour/afterhour-2026-07-25T181745.png
security:
- kind: domain-security
  name: AfterHour Domain Security
  slug: afterhour-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: afterhour
tags:
- Company
- Consumer
- Fintech
- Social Trading
- Investing
- Stock Market
- Community
- Brokerage
- Mobile App
website: https://www.afterhour.com/
---
