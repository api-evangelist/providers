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
  href: https://artifacts.apis.io/fancraze/security/fancraze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fancraze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fancraze.com/
- group: operate
  title: ''
  type: Support
  url: https://support.fancraze.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://blog.fancraze.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fancraze.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fancraze.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/fancraze/terms/fancraze-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fancraze-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fancraze/privacy/fancraze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fancraze-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fancraze/eligibility/fancraze-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fancraze-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fancraze/ai-preferences/fancraze-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fancraze-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fancraze/data-license/fancraze-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fancraze-data-license.yml
created: '2026-07-17'
description: FanCraze is an International Cricket Council (ICC) officially licensed platform for cricket collectibles, trading, and fantasy gaming, serving more than 500,000 cricket fans worldwide. Its flagship products are Grails, a digital collectibles experience where fans pull officially licensed ICC player cards (Common through Legendary), trade them with other fans, and complete themed sets; and Matchday, a free-to-play fantasy cricket game where fans build squads from their collectibles and compete on live challenges tied to real ICC tournaments including Men's and Women's Cricket World Cups, T20 World Cups, and U-19 World Cups. The company was surfaced as a portfolio company of Insight Partners and is backed by investors including Tiger Global, Sequoia, Coatue, Dapper Labs, and Coinbase Ventures. FanCraze operates as a consumer (B2C) mobile and web app and does not currently publish a public developer API, SDKs, or API documentation; this profile captures its public web identity
  and domain-security posture.
image: https://www.fancraze.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: FanCraze
nav: Providers
network: true
overview: 'FanCraze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Cricket, Sports, and Collectibles.


  FanCraze''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 20.6
      score: 13.3
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.51
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fancraze/fancraze-2026-07-25T214215.png
security:
- kind: domain-security
  name: FanCraze Domain Security
  slug: fancraze-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fancraze
tags:
- Company
- Consumer
- Cricket
- Sports
- Collectibles
- Fantasy Sports
- Gaming
- Digital Collectibles
- Trading
website: https://www.fancraze.com/
---
