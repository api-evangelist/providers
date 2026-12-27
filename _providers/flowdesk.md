---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flowdesk Platform Connect is the developer API for programmatic OTC spot trading. It offers a REST interface for quoting and trading OTC spot orders and a WebSocket channel for real-time streaming, au
  name: Flowdesk Platform Connect
  slug: flowdesk-platform-connect
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/flowdesk/security/flowdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowdesk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flowdesk.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flowdesk.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flowdesk.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.flowdesk.co/reference/otc-spot
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flowdesk.co/getting-started/intro
- group: auth
  href: https://artifacts.apis.io/flowdesk/authentication/flowdesk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flowdesk-authentication.yml
- group: design
  href: https://artifacts.apis.io/flowdesk/conventions/flowdesk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flowdesk-conventions.yml
- group: company
  title: ''
  type: Blog
  url: https://www.flowdesk.co/insights
- group: operate
  title: ''
  type: Support
  url: https://www.flowdesk.co/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowdesk.co/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowdesk.co/legal/privacy-notice
- group: auth
  href: https://artifacts.apis.io/flowdesk/security/flowdesk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flowdesk-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.flowdesk.co
- group: agent
  href: https://artifacts.apis.io/flowdesk/llms/flowdesk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowdesk-llms.txt
- group: commercial
  href: https://artifacts.apis.io/flowdesk/terms/flowdesk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flowdesk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flowdesk/privacy/flowdesk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flowdesk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flowdesk/eligibility/flowdesk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flowdesk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/flowdesk/ai-preferences/flowdesk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/flowdesk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/flowdesk/data-license/flowdesk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flowdesk-data-license.yml
created: '2026-07-17'
description: Flowdesk is a full-service digital-asset trading and technology firm that delivers liquidity, execution, and market infrastructure to token issuers, exchanges, and institutions. It is a regulated Crypto-Asset Service Provider registered with France's AMF and licensed by Dubai's Virtual Assets Regulatory Authority (VARA). Products span liquidity solutions (token, stablecoin, exchange, and DeFi), OTC trading (spot, derivatives, and credit) across 150+ venues and 1,000+ asset pairs, tokenized-market infrastructure, and ventures. Flowdesk exposes a developer-facing "Platform Connect" API for programmatic OTC spot trading over REST with a companion WebSocket streaming channel, authenticated with OAuth 2.0 JWT bearer tokens issued through its Auth0 tenant.
image: https://www.flowdesk.co/favicon.ico
layout: provider
modified: '2026-07-19'
name: Flowdesk
nav: Providers
network: true
overview: 'Flowdesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Cryptocurrency, Digital Assets, and Trading.


  Flowdesk''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, and 14 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 17.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.34
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowdesk/flowdesk-2026-07-25T214834.png
security:
- kind: authentication
  name: Flowdesk Authentication
  slug: flowdesk-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Flowdesk Domain Security
  slug: flowdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Flowdesk Trust Center
  slug: flowdesk-trust-center
  summary_line: trust center published
slug: flowdesk
tags:
- Company
- Fintech
- Cryptocurrency
- Digital Assets
- Trading
- Liquidity
- Market Maker
- OTC
- WebSocket
website: https://www.flowdesk.co
---
