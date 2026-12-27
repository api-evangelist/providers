---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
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
    rate_limit_signal: false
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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pico.net/blog/feed.xml
- group: auth
  href: https://artifacts.apis.io/pico-trading/security/pico-trading-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pico-trading-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pico-trading/llms/pico-trading-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pico-trading-llms.txt
- group: agent
  href: https://artifacts.apis.io/pico-trading/well-known/pico-trading-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pico-trading-well-known.yml
- group: design
  href: https://artifacts.apis.io/pico-trading/conformance/pico-trading-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pico-trading-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pico-trading/authentication/pico-trading-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pico-trading-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pico-trading/scopes/pico-trading-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pico-trading-scopes.yml
- group: operate
  href: https://artifacts.apis.io/pico-trading/changelog/pico-trading-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pico-trading-changelog.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.pico.net/products/corvil-analytics/corvil-api-sdk/
- group: company
  title: ''
  type: Website
  url: https://www.pico.net/
- group: start
  title: ''
  type: Portal
  url: https://portal.pico.net/
- group: company
  title: ''
  type: Blog
  url: https://www.pico.net/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corvil
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/picotrading/
- group: operate
  title: ''
  type: Support
  url: https://www.pico.net/company/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pico.net/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pico.net/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/pico-trading/terms/pico-trading-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pico-trading-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pico-trading/privacy/pico-trading-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pico-trading-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/pico-trading/data-license/pico-trading-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pico-trading-data-license.yml
created: '2026-07-21'
description: Pico (pico.net) is a trading-infrastructure and financial market data company - not the creator-CRM company of the same name - providing global exchange connectivity, colocation and managed infrastructure in 55+ data centers, Redline trading software (InRush ticker plant feed handlers and Execution Gateway, acquired 2021), RedlineFeed normalized market data from 230+ venues, and Corvil network and trading analytics (acquired 2019). Market data is delivered to entitled customers via multicast feeds and an embedded InRush software API rather than public HTTP endpoints, and Corvil exposes analytics via a REST API, SDK, and streaming to Kafka, Splunk, and Elastic. Privately held; everything is sales-gated - there is no public developer portal, no self-serve signup, and no public API reference, with product documentation and the Corvil API docs behind the login-gated customer portal at portal.pico.net.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pico-trading.png
layout: provider
modified: '2026-10-06'
name: Pico
nav: Providers
network: true
overview: 'Pico is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Trading, Real-Time, and Low Latency.


  Pico''s developer surface includes authentication, changelog, documentation, developer portal, engineering blog, support, and 14 more developer resources.'
random_paper: 17
scopes:
- name: Pico Scopes
  scope_count: 36
  slug: pico-trading-scopes
  summary_line: 36 scopes · authorizationCode
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 20.6
      score: 33.9
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 25.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pico-trading/pico-trading-2026-07-22T202550.png
security:
- kind: authentication
  name: Pico Authentication
  slug: pico-trading-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Pico Domain Security
  slug: pico-trading-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pico-trading
tags:
- Finance
- Market Data
- Trading
- Real-Time
- Low Latency
- Feed Handlers
- Order Execution
- Network Analytics
- Exchange Connectivity
website: https://www.pico.net/
---
