---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Pay-per-call trading intelligence for AI agents via x402 (USDC on Base). Regime, signals, anomalies and cross-agent intel.
  name: News Gurus Intel API
  slug: news-gurus-intel-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/newsgurus-ai/plans/newsgurus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newsgurus-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/newsgurus-ai/conformance/newsgurus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newsgurus-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/newsgurus-ai/llms/newsgurus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newsgurus-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/newsgurus-ai/hosts/newsgurus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/newsgurus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/newsgurus-ai/vendors/newsgurus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/newsgurus-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newsgurus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newsgurus.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://newsgurus.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://newsgurus.ai/news
- group: start
  title: ''
  type: Login
  url: https://newsgurus.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://newsgurus.ai/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://newsgurus.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://newsgurus.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/newsgurus-ai/security/newsgurus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newsgurus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://newsgurus.ai/
created: '2026-11-19'
description: News Gurus provides AI‑driven trading intelligence, aggregating data from over 30 sources including market filings, on‑chain activity, dark‑pool trades, and news. Their platform watches markets 24/7, scoring signals for credibility and delivering plain‑English alerts, dashboards, and a pay‑per‑call API for agents. Currently in beta, the service offers free daily digests and a subscription‑based Pro tier with real‑time dashboards and deeper data access.
image: https://newsgurus.ai/logo.png
layout: provider
modified: '2026-11-19'
name: News Gurus
nav: Providers
network: true
overview: 'News Gurus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Trading Intelligence, Market Data, Trading Signals, Financial API, and Cryptocurrency.


  News Gurus'' developer surface includes pricing, documentation, API reference, and 12 more developer resources.'
plans:
- name: News Gurus Plans Pricing
  plan_count: 4
  slug: newsgurus-ai-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 20.6
      score: 19.8
      weight: 0.15
    base: 25.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 25.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: News Gurus Domain Security
  slug: newsgurus-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: newsgurus-ai
tags:
- AI Trading Intelligence
- Market Data
- Trading Signals
- Financial API
- Cryptocurrency
- Commodities
website: https://newsgurus.ai/
---
