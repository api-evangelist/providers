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
- description: Dexzbitz does not publish a public API; the website provides information about its trading platform but no developer documentation.
  name: Dexzbitz API
  slug: dexzbitz-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/dexzbitz/hosts/dexzbitz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dexzbitz-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DEXZBITZ
- group: auth
  href: https://artifacts.apis.io/dexzbitz/security/dexzbitz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dexzbitz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dexzbitz.com
coverage:
  checked: '2026-11-30'
  detail: The provider's website offers no API documentation or developer program, and no machine‑readable contracts were discovered.
  evidence:
  - status: 200
    url: https://www.dexzbitz.com
  reason: no-developer-program
  state: none
created: '2026-11-30'
description: Dexzbitz is an AI-driven financial technology company focused on high‑frequency algorithmic trading solutions for crypto and equity markets. Leveraging advanced artificial intelligence, Dexzbitz builds real‑time data analysis and predictive trading algorithms that execute trades in milliseconds, aiming to capture market inefficiencies and provide dynamic, adaptive trading strategies across multiple asset classes.
image: https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg6J_Vi2JgplH3jR1gZk-FsEY5auKE-3RdTNA8ka9xDOLWpry36P6sQKHMmfhzQtTet4R-BNW7xe8U4TH797R1hXgOitsX0rNhTnbRqLOYXRyTtHsso3oTQr4yeqmeRzJnMkjdvnNMb1EbfyoYyaPRdKZ3JmGKE3tvEYDe0pNScTk_ID0VIZI5usivqy4E/w1200-h630-p-k-no-nu/Untitled.jpeg
layout: provider
modified: '2026-11-30'
name: Dexzbitz
nav: Providers
network: true
overview: Dexzbitz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Artificial Intelligence, Trading, and High Frequency.
random_paper: 4
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.94
      facet: regulatory
      mean: 20.6
      score: 1.0
      weight: 0.15
    base: 6.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dexzbitz/dexzbitz-2026-12-08T202225.png
security:
- kind: domain-security
  name: Dexzbitz Domain Security
  slug: dexzbitz-domain-security
  summary_line: TLSv1.3
slug: dexzbitz
tags:
- Company
- Fintech
- Artificial Intelligence
- Trading
- High Frequency
website: https://www.dexzbitz.com
---
