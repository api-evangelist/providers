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
- group: company
  title: ''
  type: Website
  url: https://www.archermoney.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archermoney/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/archer_money
- group: auth
  href: https://artifacts.apis.io/archer/security/archer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archer-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/archer/well-known/archer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archer-well-known.yml
- group: agent
  href: https://artifacts.apis.io/archer/llms/archer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archer-llms.txt
created: '2026-07-17'
description: Archer (archermoney.com) is a Y Combinator (Spring 2026) financial-infrastructure startup building global payouts, stablecoin banking, and yield infrastructure for the companies powering the AI data economy. Archer lets data marketplaces, AI labor platforms, and reinforcement-learning environment providers onboard workers globally, pay contributors instantly with stablecoins, and earn yield on idle platform balances while funds remain on platform. The company aims to be the financial layer for the global workforce generating the data that trains frontier AI models, reducing cross-border payout costs and improving the financial experience for contributors. Founded by Benjamin Nguyen (CEO) and Vivek Yanamadula (CTO); early stage, no public developer surface or API specification published yet.
image: https://www.archermoney.com/assets/favicon.png
layout: provider
modified: '2026-07-18'
name: Archer
nav: Providers
network: true
overview: Archer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Payouts, Stablecoins, and Fintech.
random_paper: 29
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.81
      facet: regulatory
      mean: 20.4
      score: 1.7
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.74
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archer/archer-2026-07-25T201038.png
security:
- kind: domain-security
  name: Archer Domain Security
  slug: archer-domain-security
  summary_line: DMARC
slug: archer
tags:
- Company
- Payments
- Payouts
- Stablecoins
- Fintech
- Financial Infrastructure
- Artificial Intelligence
- Banking
website: https://www.archermoney.com/
---
