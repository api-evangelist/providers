---
access_model:
  confidence: low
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tape D is NPM's private-company pricing and valuation dataset — real-time private market pricing integrating primary round data, secondary market transactions, mutual fund marks and 409A valuations ac
  name: Nasdaq Private Market Tape D API
  slug: tape-d
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/nasdaq-private-market/security/nasdaq-private-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasdaq-private-market-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nasdaqprivatemarket.com/learning-hub/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.nasdaqprivatemarket.com/learning-hub/
- group: company
  title: ''
  type: Blog
  url: https://www.nasdaqprivatemarket.com/about-us/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.nasdaqprivatemarket.com/about-us/insights/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.nasdaqprivatemarket.com/about-us/contact-us-3/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nasdaqprivatemarket.com/data-intelligence/
- group: start
  title: ''
  type: SignUp
  url: https://fe.secondmarket.com/preplatform/
- group: start
  title: ''
  type: Login
  url: https://fe.secondmarket.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nasdaqprivatemarket.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nasdaqprivatemarket.com/privacy-policy/
- group: commercial
  title: ''
  type: DataTerms
  url: https://www.nasdaqprivatemarket.com/data-terms/
- group: commercial
  title: ''
  type: AITermsOfUse
  url: https://www.nasdaqprivatemarket.com/ai-terms-of-use/
- group: other
  title: ''
  type: DataProcessingAddendum
  url: https://www.nasdaqprivatemarket.com/data-processing-addendum/
- group: auth
  title: ''
  type: Disclosures
  url: https://www.nasdaqprivatemarket.com/disclosures-disclaimers/
- group: agent
  href: https://artifacts.apis.io/nasdaq-private-market/well-known/nasdaq-private-market-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nasdaq-private-market-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nasdaq-private-market/authentication/nasdaq-private-market-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nasdaq-private-market-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nasdaq-private-market/scopes/nasdaq-private-market-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nasdaq-private-market-scopes.yml
- group: other
  href: https://artifacts.apis.io/nasdaq-private-market/well-known/nasdaq-private-market-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/nasdaq-private-market-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/nasdaq-private-market/conformance/nasdaq-private-market-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nasdaq-private-market-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.nasdaqprivatemarket.com/data-intelligence/
- group: agent
  href: https://artifacts.apis.io/nasdaq-private-market/llms/nasdaq-private-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nasdaq-private-market-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nasdaq-private-market/terms/nasdaq-private-market-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nasdaq-private-market-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nasdaq-private-market/privacy/nasdaq-private-market-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nasdaq-private-market-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nasdaq-private-market/compliance/nasdaq-private-market-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nasdaq-private-market-compliance.yml
- group: other
  href: https://artifacts.apis.io/nasdaq-private-market/eligibility/nasdaq-private-market-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nasdaq-private-market-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nasdaq-private-market/ai-preferences/nasdaq-private-market-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nasdaq-private-market-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nasdaq-private-market/data-license/nasdaq-private-market-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nasdaq-private-market-data-license.yml
coverage:
  checked: '2026-08-04'
  detail: NPM's Data & Intelligence page sells API access only on the Premium "Talk to Sales" tier, and its own "Learn about API Access" call to action is an empty "#" anchor — the Tape D API is distributed exclusively through Nasdaq Data Link, whose public docs index carries no Tape D dataset entry, so no reference or spec is reachable without a sales conversation.
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/data-intelligence/
  - status: 200
    url: https://docs.data.nasdaq.com/llms.txt
  - status: 404
    url: https://www.nasdaqprivatemarket.com/openapi.json
  - status: 404
    url: https://www.nasdaqprivatemarket.com/llms.txt
  - status: 404
    url: https://www.nasdaqprivatemarket.com/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2026-08-04'
description: Nasdaq Private Market (NPM) operates infrastructure for the secondary market in pre-IPO private company equity — tender offers, company buybacks, auctions, block trades and a settlement engine for private share transfers — alongside a Data & Intelligence business built on NPM Price, a daily price estimate for 400+ liquid private companies, and Tape D, a private-company pricing dataset combining primary round data, secondary market transactions, mutual fund marks and 409A valuations. Securities are offered through NPM Securities, LLC (member FINRA/SIPC); SecondMarket Financial, LLC is an SEC-registered investment adviser and wholly owned subsidiary. Programmatic access to Tape D is sold on the Premium tier and distributed exclusively through Nasdaq Data Link; NPM itself publishes no developer portal, API reference, or machine-readable specification.
image: https://www.nasdaqprivatemarket.com/wp-content/uploads/2026/05/logo-header.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.nasdaqprivatemarket.com over HTTP.
  name: Nasdaq Private Market MCP Server
  slug: nasdaq-private-market
modified: '2026-08-04'
name: Nasdaq Private Market
nav: Providers
network: true
overview: 'Nasdaq Private Market is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Markets, Secondary Market, Market Data, and Financial Services.


  Nasdaq Private Market''s developer surface includes documentation, getting-started guide, engineering blog, support, pricing, signup flow, authentication, and 22 more developer resources.'
random_paper: 9
scopes:
- name: Nasdaq Private Market Scopes
  scope_count: 7
  slug: nasdaq-private-market-scopes
  summary_line: 7 scopes · authorizationCode/implicit
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 20.6
      score: 38.2
      weight: 0.15
    base: 27.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 29.8
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 38.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nasdaq-private-market/nasdaq-private-market-2026-08-07T184636.png
security:
- kind: authentication
  name: Nasdaq Private Market Authentication
  slug: nasdaq-private-market-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Nasdaq Private Market Domain Security
  slug: nasdaq-private-market-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nasdaq-private-market
tags:
- Company
- Private Markets
- Secondary Market
- Market Data
- Financial Services
- Valuation
- Pre-IPO Equity
- Capital Markets
website: https://www.nasdaqprivatemarket.com/
---
