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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Fuel Labs services
  name: Fuel GraphQL API
  slug: fuel-graphql-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fuel-labs/vendors/fuel-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fuel-labs-vendors.yml
- group: operate
  href: https://artifacts.apis.io/fuel-labs/changelog/fuel-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fuel-labs-changelog.yml
- group: agent
  href: https://artifacts.apis.io/fuel-labs/llms/fuel-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fuel-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/fuel-labs/hosts/fuel-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fuel-labs-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FuelLabs
- group: company
  title: ''
  type: Blog
  url: https://fuel.network/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fuel.network/docs/sway/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fuel.network/docs/sway/introduction/getting_started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fuel.network/
- group: auth
  href: https://artifacts.apis.io/fuel-labs/security/fuel-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fuel-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fuel.network/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fuellabs/fuel-network-skills
created: '2026-12-02'
description: Fuel Labs develops Fuel, a high-performance Ethereum layer‑2 rollup powered by the FuelVM. It aims to provide fast, low‑cost transaction processing for decentralized applications, offering scalable smart‑contract execution and a developer‑friendly ecosystem.
image: https://framerusercontent.com/images/KLZ4WnTSVt5Fr0e43kUPLUCWmbg.png
layout: provider
modified: '2026-12-02'
name: Fuel Labs
nav: Providers
network: true
overview: 'Fuel Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Layer 2, Ethereum, Rollup, Blockchain, and High Throughput.


  Fuel Labs'' developer surface includes changelog, engineering blog, API reference, getting-started guide, documentation, and 7 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.6
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fuel-labs/fuel-labs-2026-12-08T210941.png
security:
- kind: domain-security
  name: Fuel Labs Domain Security
  slug: fuel-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fuel-labs
tags:
- Layer 2
- Ethereum
- Rollup
- Blockchain
- High Throughput
- Smart Contracts
website: https://fuel.network/
---
