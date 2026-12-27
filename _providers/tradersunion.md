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
- group: agent
  href: https://artifacts.apis.io/tradersunion/llms/tradersunion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradersunion-llms.txt
- group: other
  href: https://artifacts.apis.io/tradersunion/hosts/tradersunion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradersunion-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradersunion/vendors/tradersunion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradersunion-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tradersunion.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://tradersunion.com/support/
- group: start
  title: ''
  type: SignUp
  url: https://tradersunion.com/user/register/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradersunion.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tradersunion.com/news/
- group: auth
  href: https://artifacts.apis.io/tradersunion/security/tradersunion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradersunion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradersunion.com/
- group: commercial
  href: https://artifacts.apis.io/tradersunion/terms/tradersunion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tradersunion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tradersunion/privacy/tradersunion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tradersunion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tradersunion/eligibility/tradersunion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tradersunion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tradersunion/ai-preferences/tradersunion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tradersunion-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tradersunion/data-license/tradersunion-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tradersunion-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: No developer program or API documentation is publicly available.
  evidence:
  - status: error
    url: https://api.tradersunion.com/
  reason: no-developer-program
  state: none
created: '2026-10-19'
description: Traders Union operates an online platform that publishes financial news, market analytics, and price predictions for assets such as stocks, commodities, forex, and cryptocurrencies. It also offers broker comparison tools, reviews, and educational guides covering forex, crypto, prop trading, and related topics for traders seeking information and broker selection assistance.
image: https://tradersunion.com/images/og-image.jpg
layout: provider
modified: '2026-10-19'
name: Traders Union
nav: Providers
network: true
overview: 'Traders Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial News, Broker Reviews, Trading Guides, Market Data, and Cryptocurrency.


  Traders Union''s developer surface includes support, signup flow, and 13 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.62
      facet: regulatory
      mean: 20.6
      score: 16.5
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.56
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.6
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
screenshot: https://apis.io/screenshots/tradersunion/tradersunion-2026-11-03T145007.png
security:
- kind: domain-security
  name: Traders Union Domain Security
  slug: tradersunion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tradersunion
tags:
- Financial News
- Broker Reviews
- Trading Guides
- Market Data
- Cryptocurrency
- Foreign Exchange
- Prop Trading
website: https://tradersunion.com/
---
