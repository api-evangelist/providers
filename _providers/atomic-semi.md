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
- group: auth
  href: https://artifacts.apis.io/atomic-semi/security/atomic-semi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomic-semi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fab2.com/
- group: company
  title: ''
  type: About
  url: https://fab2.com/about/
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/fab2
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/atomic-semi-stock
coverage:
  checked: '2026-08-06'
  detail: atomicsemi.com 301s to fab2.com, a three-page marketing site (root, /about/, /careers/) whose own sitemap.xml lists no developer surface at all; the company makes chip-fab hardware, its one software product (the Studio in-browser EDA) is used internally rather than sold, and its GitHub org holds only forks of upstream open-source EDA tools with no first-party code.
  evidence:
  - status: 301
    url: https://atomicsemi.com/
  - status: 200
    url: https://fab2.com/sitemap.xml
  - status: 404
    url: https://fab2.com/openapi.json
  - status: 404
    url: https://fab2.com/llms.txt
  - status: 404
    url: https://fab2.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/AtomicSemi/repos
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: Atomic Semi is a semiconductor company founded in 2023 by Sam Zeloof and Jim Keller, now operating publicly as fab2 (atomicsemi.com redirects to fab2.com). It designs and manufactures semiconductor fabrication equipment and the fabs that house it — pumps, valves, sensors, actuators, chambers, heaters, gas lines and robots — with the stated goal of mass-producing small, software-defined chip fabs, a "fab fab". It runs a 120K sq ft chip fab in Austin TX (HQ), a 30K sq ft fab fab in Lockhart TX, and the original 25K sq ft garage fab in San Francisco. Its one software product, Studio (formerly Atomic Studio), is an in-browser collaborative EDA for schematic capture, layout and simulation, used internally rather than sold as a developer platform. The company publishes no API, SDK, developer portal or machine-readable specification.
layout: provider
modified: '2026-08-06'
name: fab2
nav: Providers
network: true
overview: fab2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware, Manufacturing, and Electronic Design Automation.
random_paper: 32
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.69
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
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomic-semi/atomic-semi-2026-08-07T161925.png
security:
- kind: domain-security
  name: fab2 Domain Security
  slug: atomic-semi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atomic-semi
tags:
- Company
- Semiconductors
- Hardware
- Manufacturing
- Electronic Design Automation
- Chip Design
- Deep Tech
website: https://fab2.com/
---
