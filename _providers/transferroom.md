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
api_count: 1
apis:
- description: Real-time football market-intelligence API exposing valuation data (Expected Transfer Value / xTV base and development values), transfer data (availability signals, contract expiry, estimated salary b
  name: TransferRoom API
  slug: transferroom-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://blog.transferroom.com/all
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.transferroom.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.transferroom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.transferroom.com/api-docs
- group: company
  title: ''
  type: Blog
  url: https://blog.transferroom.com/
- group: start
  title: ''
  type: Login
  url: https://transferroom.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transferroom.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transferroom.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/transferroom/security/transferroom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transferroom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/transferroom/llms/transferroom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transferroom-llms.txt
- group: commercial
  href: https://artifacts.apis.io/transferroom/terms/transferroom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transferroom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transferroom/privacy/transferroom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transferroom-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/transferroom/ai-preferences/transferroom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/transferroom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/transferroom/data-license/transferroom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transferroom-data-license.yml
created: '2026-07-17'
description: 'TransferRoom is football''s real-time transfer marketplace, connecting clubs, agents and players to buy, sell and loan players and to recruit head coaches. Its API delivers verified, real-time market intelligence — Expected Transfer Value (xTV) benchmarks, player availability and deal-viability signals, contract-expiry and estimated-salary data, agent and coach representation, and head-coach ratings — returned as JSON for clubs to integrate directly into their own systems (SQL databases, BI dashboards, spreadsheets and code notebooks). Trusted by 800+ clubs across 130 leagues and 500+ agencies, covering 130,000+ players and 7,000+ head coaches, and powering 7,500+ transfer deals. The API is sales-gated: technical reference (endpoints, authentication, base URL) is provided to clubs on engagement and is not published publicly.'
image: https://www.transferroom.com/hubfs/Featured-Images/TransferRoom_Homepage.jpg
layout: provider
modified: '2026-10-06'
name: TransferRoom
nav: Providers
network: true
overview: 'TransferRoom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Football, Soccer, and Sports.


  TransferRoom''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 16.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transferroom/transferroom-2026-09-02T164123.png
security:
- kind: domain-security
  name: TransferRoom Domain Security
  slug: transferroom-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: transferroom
tags:
- Company
- Applicative Saas
- Football
- Soccer
- Sports
- Transfer Market
- Recruiting
- Scouting
- Market Intelligence
- Data
- Analytics
website: https://www.transferroom.com/
---
