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
- group: auth
  href: https://artifacts.apis.io/5miles/security/5miles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/5miles-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/5miles/llms/5miles-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/5miles-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.5miles.com/
- group: company
  title: ''
  type: About
  url: https://www.5miles.com/info/about
- group: operate
  title: ''
  type: Support
  url: https://www.5miles.com/info/support
- group: company
  title: ''
  type: Press
  url: https://www.5miles.com/press
- group: company
  title: ''
  type: News
  url: https://www.5miles.com/info/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.5miles.com/info/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.5miles.com/info/privacy
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/id917554930
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.thirdrock.fivemiles
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/5miles-llc
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/5miles
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/5miles_stock/
- group: commercial
  href: https://artifacts.apis.io/5miles/terms/5miles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/5miles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/5miles/privacy/5miles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/5miles-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/5miles/eligibility/5miles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/5miles-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/5miles/ai-preferences/5miles-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/5miles-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/5miles/data-license/5miles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/5miles-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: 5miles ships only consumer iOS, Android and web marketplace products — /developers, /docs and every OpenAPI, GraphQL, MCP and .well-known discovery path on api.5miles.com return 404, and www.5miles.com/robots.txt disallows all crawlers.
  evidence:
  - status: 404
    url: https://www.5miles.com/developers
  - status: 404
    url: https://api.5miles.com/openapi.json
  - status: 404
    url: https://api.5miles.com/graphql
  - status: 404
    url: https://www.5miles.com/.well-known/agent-card.json
  - status: 200
    url: https://www.5miles.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: '5miles is a hyper-local mobile marketplace for buying and selling used goods — cars, furniture, electronics, fashion, baby and kids items — and for offering local services such as beauty, auto repair and home cleaning. Founded in 2014 in Dallas, Texas by Lucas Lu and acquired by a China-based buyer in 2020, the company runs the 5miles iOS and Android apps, the 5miles.com web marketplace, and the 5miles Dash bidding site. 5miles operates as an end-user consumer product only: it publishes no developer portal, no API reference and no machine-readable specification, and its api.5miles.com host serves the company''s own mobile and web clients rather than third-party integrators.'
image: https://www.5miles.com/images/logoOrange_nosub.png
layout: provider
modified: '2026-08-05'
name: 5miles
nav: Providers
network: true
overview: '5miles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Classifieds, E-Commerce, and Local Commerce.


  5miles'' developer surface includes support, product news, and 17 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/5miles/5miles-2026-08-07T160708.png
security:
- kind: domain-security
  name: 5miles Domain Security
  slug: 5miles-domain-security
  summary_line: TLSv1.3
slug: 5miles
tags:
- Company
- Marketplace
- Classifieds
- E-Commerce
- Local Commerce
- Mobile App
- Consumer
- Secondhand
website: https://www.5miles.com/
---
