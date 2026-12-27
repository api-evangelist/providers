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
- group: agent
  href: https://artifacts.apis.io/rownd/llms/rownd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rownd-llms.txt
- group: agent
  href: https://artifacts.apis.io/rownd/well-known/rownd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rownd-well-known.yml
- group: other
  href: https://artifacts.apis.io/rownd/hosts/rownd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rownd-hosts.yml
- group: other
  href: https://artifacts.apis.io/rownd/vendors/rownd-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rownd-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rownd/security/rownd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rownd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rownd.ai
- group: company
  title: ''
  type: Blog
  url: https://rownd.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://rownd.ai/support
- group: company
  title: ''
  type: Careers
  url: https://rownd.ai/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rownd
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rownd
- group: other
  title: ''
  type: X
  url: https://x.com/RowndAI
coverage:
  checked: '2026-12-23'
  detail: 'Rownd pivoted from a developer authentication platform to autonomous defense hardware: rownd.ai offers only briefing requests, its legacy API host api.rownd.io returns Cloudflare error 1016, docs.rownd.io no longer resolves, and every SDK repository in github.com/rownd is archived.'
  evidence:
  - status: 200
    url: https://rownd.ai
  - status: 530
    url: https://api.rownd.io/
  - status: 200
    url: https://rownd.io
  - status: 200
    url: https://api.github.com/orgs/rownd/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Rownd, Inc. (YC-backed, Raleigh NC, with a production hub in Wisconsin) builds autonomous defense systems it describes as a new type of weapon system: the Rownd Loop, a sovereign edge runtime linking operators, sensors, autonomous vehicles, software, models and hardware (Rownd-Edge, UAS, Command, RF, Fusion, UXV, Sentry, Forge). The company formerly ran an authentication and user-account platform with a public REST API at api.rownd.io and SDKs on GitHub; that product has been retired, its SDK repositories are archived and its API host no longer answers.'
image: https://rownd.ai/rownd-autonomy-poster.jpg
layout: provider
modified: '2026-12-23'
name: Rownd
nav: Providers
network: true
overview: 'Rownd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defense, Autonomous Systems, Drones, and Edge Computing.


  Rownd''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.63
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rownd Domain Security
  slug: rownd-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: rownd
tags:
- Company
- Defense
- Autonomous Systems
- Drones
- Edge Computing
- Y Combinator
website: https://rownd.ai
---
