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
  band: agent-aware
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
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
asyncapis:
- description: ''
  name: Alta5 Webhooks
  slug: alta5-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://optionalpha.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://optionalpha.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.optionalpha.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.optionalpha.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://optionalpha.com/community
- group: company
  title: ''
  type: Blog
  url: https://optionalpha.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://optionalpha.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://optionalpha.com/signup
- group: start
  title: ''
  type: Login
  url: https://optionalpha.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alta5
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optionalpha.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optionalpha.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optionalpha.com
- group: operate
  href: https://artifacts.apis.io/alta5/changelog/alta5-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alta5-changelog.yml
- group: design
  href: https://artifacts.apis.io/alta5/lifecycle/alta5-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alta5-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alta5/asyncapi/alta5-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alta5-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alta5/errors/alta5-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/alta5-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/alta5/llms/alta5-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alta5-llms.txt
- group: auth
  href: https://artifacts.apis.io/alta5/security/alta5-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alta5-domain-security.yml
created: '2026-07-17'
description: Alta5 is the technology brand of Option Alpha, LLC, a St. Petersburg, Florida company (founded 2010) that operates optionalpha.com, a no-code automated options-and-stock trading platform for retail traders. Users build "bots" from natural-language recipes that discover, backtest, and automate trading strategies, then connect a brokerage account (TradeStation, Tradier, Charles Schwab, tastytrade) so bots submit trades through the broker's API. Option Alpha does not publish a general-purpose public REST API; its only programmatic integration surface is inbound trigger Webhooks, which let external platforms such as TradingView, TrendSpider, and Zapier fire bot automations from custom signals and indicators. Alta5 was added to the API Evangelist network as a 500 Global portfolio company.
image: https://cdn.prod.website-files.com/5fba23ebc651c6d16f446fc4/62388f2777982d6b8344216a_oa%20logo.svg
layout: provider
modified: '2026-10-06'
name: Alta5
nav: Providers
network: true
overview: 'Alta5 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Options, Automated Trading, and Fintech.


  The Alta5 catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Alta5''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 12 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 20.6
      score: 10.2
      weight: 0.15
    base: 33.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.82
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 40.5
  previous_composite: 31.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alta5/alta5-2026-07-25T195813.png
security:
- kind: domain-security
  name: Alta5 Domain Security
  slug: alta5-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: alta5
tags:
- Company
- Trading
- Options
- Automated Trading
- Fintech
- Bots
- Webhook
- Backtesting
- Brokerage
website: https://optionalpha.com
---
