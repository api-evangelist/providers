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
  href: https://artifacts.apis.io/autopallet-robotics/hosts/autopallet-robotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autopallet-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/autopallet-robotics/vendors/autopallet-robotics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autopallet-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autopallet-robotics/security/autopallet-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autopallet-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autopallet.bot
coverage:
  checked: '2026-12-09'
  detail: autopallet.bot is a single-page marketing site (robots.txt allows only the root, every other path serves the same page) whose only call to action is a Calendly meeting for design partners; api.autopallet.bot and docs.autopallet.bot do not resolve and no contract, docs, SDK or MCP surface exists.
  evidence:
  - status: 200
    url: https://autopallet.bot
  - status: 200
    url: https://autopallet.bot/robots.txt
  - status: no-dns
    url: https://api.autopallet.bot/
  - status: no-dns
    url: https://docs.autopallet.bot/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: AutoPallet Robotics, Inc. is a San Francisco warehouse-robotics company (Y Combinator Summer 2024) building cost-effective, flexible automated case handling that can pick, sort, buffer and palletize cases in parallel across large warehouse areas, integrating into existing or greenfield facilities. It is commercializing with a limited set of design partners and publishes no public API, SDK or developer documentation.
image: https://autopallet.bot/static/images/moodyrack.png
layout: provider
modified: '2026-12-09'
name: AutoPallet Robotics
nav: Providers
network: true
overview: AutoPallet Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Warehouse Automation, Logistics, and Palletizing.
random_paper: 37
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AutoPallet Robotics Domain Security
  slug: autopallet-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autopallet-robotics
tags:
- Company
- Robotics
- Warehouse Automation
- Logistics
- Palletizing
- Hardware
website: https://autopallet.bot
---
