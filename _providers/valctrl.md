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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://valctrl.com/blog/
- group: auth
  href: https://artifacts.apis.io/valctrl/security/valctrl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valctrl-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://valctrl.com
- group: other
  href: https://artifacts.apis.io/valctrl/well-known/valctrl-robots.txt
  title: Content Signals (robots.txt)
  type: ContentSignal
  url: well-known/valctrl-robots.txt
- group: agent
  href: https://artifacts.apis.io/valctrl/llms/valctrl-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/valctrl-llms.txt
created: '2026-07-17'
description: ValCtrl is a Y Combinator-backed (Spring 2026 batch) startup building an intelligent prediction market platform, where users can input any public, resolvable belief about the future and the platform structures, prices, and enables trading on that claim. Its world model maps typed beliefs to relevant market signals, evaluates basis risk, and provides model-priced liquidity. Founded by Gaurav Paliwal and Sarth Garg in New York City, the company is pre-launch with a stealth landing page and no public API, documentation, or developer surface as of July 2026.
image: https://valctrl.com/ValCtrl.png
layout: provider
modified: '2026-10-06'
name: ValCtrl
nav: Providers
network: true
overview: 'ValCtrl is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Prediction Markets, Fintech, Trading, and Market Infrastructure.


  ValCtrl''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valctrl/valctrl-2026-10-11T194129.png
security:
- kind: domain-security
  name: ValCtrl Domain Security
  slug: valctrl-domain-security
  summary_line: TLSv1.3 · DMARC
slug: valctrl
tags:
- Company
- Prediction Markets
- Fintech
- Trading
- Market Infrastructure
- Forecasting
website: https://valctrl.com
---
