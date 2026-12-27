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
  href: https://artifacts.apis.io/freeport-markets/security/freeport-markets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freeport-markets-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/freeport-markets/llms/freeport-markets-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freeport-markets-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.freeportmarkets.com/
- group: company
  title: ''
  type: Blog
  url: https://freeportmarkets.com/learn.html
- group: operate
  title: ''
  type: Support
  url: https://freeportmarkets.com/contact.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freeportmarkets.com/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freeportmarkets.com/privacy-policy.html
- group: commercial
  href: https://artifacts.apis.io/freeport-markets/terms/freeport-markets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/freeport-markets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/freeport-markets/privacy/freeport-markets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/freeport-markets-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/freeport-markets/eligibility/freeport-markets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/freeport-markets-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/freeport-markets/ai-preferences/freeport-markets-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/freeport-markets-ai-preferences.yml
created: '2026-07-17'
description: Freeport Markets is a Y Combinator-backed fintech and crypto trading platform offering 24/7 self-custody access to stocks, crypto, commodities, forex, rates, perpetual futures and pre-IPO shares, with leverage and AI analysts that turn social and financial media into a real-time feed of market-moving news and actionable trade ideas. The consumer product is delivered primarily through iOS and Android apps and emphasizes self-custody, "smart money" signal tracking (insiders, politicians, hedge funds and social media), and unified DeFi opportunities in a single interface. This profile was surfaced as a Y Combinator portfolio company and enriched by the API Evangelist pipeline; Freeport Markets does not publish a public developer API, OpenAPI, SDKs, or developer documentation at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freeport-markets.png
layout: provider
modified: '2026-07-19'
name: Freeport Markets
nav: Providers
network: true
overview: 'Freeport Markets is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Cryptocurrency, Fintech, and Investing.


  Freeport Markets'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freeport-markets/freeport-markets-2026-07-25T215141.png
security:
- kind: domain-security
  name: Freeport Markets Domain Security
  slug: freeport-markets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freeport-markets
tags:
- Company
- Trading
- Cryptocurrency
- Fintech
- Investing
- DeFi
- Pre-IPO
- Web3
website: https://www.freeportmarkets.com/
---
