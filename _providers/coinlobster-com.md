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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real-time crypto whale tracker API providing live trades, alerts, and market data.
  name: CoinLobster Crypto Data API
  slug: coinlobster-crypto-data-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/coinlobster-com/plans/coinlobster-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinlobster-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coinlobster-com/conformance/coinlobster-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinlobster-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coinlobster-com/llms/coinlobster-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinlobster-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coinlobster-com/well-known/coinlobster-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinlobster-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinlobster-com/hosts/coinlobster-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinlobster-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coinlobster-com/vendors/coinlobster-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinlobster-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://coinlobster.com/login
- group: company
  title: ''
  type: Blog
  url: https://coinlobster.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoinLobster
- group: auth
  href: https://artifacts.apis.io/coinlobster-com/security/coinlobster-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinlobster-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinlobster.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coinlobster.com/docs
- group: other
  title: ''
  type: Developers
  url: https://coinlobster.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://coinlobster.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinlobster.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinlobster.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://coinlobster.com/faq
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/coinlobster/agent-skills
created: '2026-11-04'
description: CoinLobster provides live crypto market data, tracking whale trades, order books, funding, and smart‑money positions across 18 exchanges and 3 blockchains. The platform offers a terminal, radar, and AI‑driven insights, with free sign‑up and API access for developers and traders.
image: https://coinlobster.com/images/og-home.png
layout: provider
modified: '2026-11-04'
name: CoinLobster
nav: Providers
network: true
overview: 'CoinLobster is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Data, Whale Tracking, and Artificial Intelligence.


  CoinLobster''s developer surface includes engineering blog, documentation, pricing, support, and 14 more developer resources.'
plans:
- name: CoinLobster Plans Pricing
  plan_count: 2
  slug: coinlobster-com-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 22.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 23.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coinlobster-com/coinlobster-com-2026-12-08T200530.png
security:
- kind: domain-security
  name: CoinLobster Domain Security
  slug: coinlobster-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coinlobster-com
tags:
- Cryptocurrency
- Data
- Whale Tracking
- Artificial Intelligence
website: https://coinlobster.com/
---
