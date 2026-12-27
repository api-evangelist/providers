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
- group: other
  href: https://artifacts.apis.io/million/hosts/million-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/million-hosts.yml
- group: other
  href: https://artifacts.apis.io/million/vendors/million-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/million-vendors.yml
- group: build
  href: https://artifacts.apis.io/million/packages/million-packages.yml
  title: ''
  type: SDKs
  url: packages/million-packages.yml
- group: build
  href: https://artifacts.apis.io/million/packages/million-packages.yml
  title: ''
  type: Packages
  url: packages/million-packages.yml
- group: auth
  href: https://artifacts.apis.io/million/security/million-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/million-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://million.dev
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://million.dev
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Million Software, Inc. is a research lab focused on evaluating AI models for their ability to create code and developer tools. They provide open‑source projects such as React Doctor, React Scan, and React Bench, and maintain a suite of AI‑powered coding agents and reinforcement‑learning environments. The company, backed by Y‑Combinator, aims to advance web development productivity through AI.
image: https://million.dev/og/million-og-6ac6d9d4.png
layout: provider
modified: '2026-12-21'
name: Million Software, Inc.
nav: Providers
network: true
overview: Million Software, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Open Source, Developer Tools, Research Lab, and Y Combinator.
random_paper: 36
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Million Software, Inc. Domain Security
  slug: million-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: million
tags:
- Artificial Intelligence
- Open Source
- Developer Tools
- Research Lab
- Y Combinator
website: https://million.dev
---
