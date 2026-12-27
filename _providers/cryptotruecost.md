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
- description: Provides data on cryptocurrency buying costs across 59 countries via JSON/CSV outputs.
  name: CryptoTrueCost Data API
  slug: cryptotruecost-data-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cryptotruecost/llms/cryptotruecost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptotruecost-llms.txt
- group: other
  href: https://artifacts.apis.io/cryptotruecost/hosts/cryptotruecost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cryptotruecost-hosts.yml
- group: other
  href: https://artifacts.apis.io/cryptotruecost/vendors/cryptotruecost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cryptotruecost-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cryptotruecost/security/cryptotruecost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptotruecost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cryptotruecost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cryptotruecost.com/data/
coverage:
  checked: '2026-12-05'
  detail: The site serves only a JavaScript shell with no machine‑readable API specifications despite having documentation pages.
  evidence:
  - status: 200
    url: https://www.cryptotruecost.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: CryptoTrueCost provides a calculator that compares the real total cost of buying cryptocurrency across 59 countries, incorporating exchange fees, spreads, deposit, conversion, and withdrawal costs. The service aggregates data from exchange APIs and official fee pages, updating daily, to help users understand the full financial impact of crypto trades. It offers free JSON/CSV outputs for analysis and supports multiple currencies and payment methods.
layout: provider
modified: '2026-12-05'
name: CryptoTrueCost
nav: Providers
network: true
overview: 'CryptoTrueCost is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Finance, Data, and Calculator.


  CryptoTrueCost''s developer surface includes documentation and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CryptoTrueCost Domain Security
  slug: cryptotruecost-domain-security
  summary_line: TLSv1.3
slug: cryptotruecost
tags:
- Cryptocurrency
- Finance
- Data
- Calculator
website: https://www.cryptotruecost.com/
---
