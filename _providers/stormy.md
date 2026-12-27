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
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stormy.ai/
- group: agent
  href: https://artifacts.apis.io/stormy/llms/stormy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stormy-llms.txt
- group: other
  href: https://artifacts.apis.io/stormy/hosts/stormy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stormy-hosts.yml
- group: other
  href: https://artifacts.apis.io/stormy/vendors/stormy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stormy-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stormy/security/stormy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stormy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stormy.ai
- group: company
  title: ''
  type: Blog
  url: https://stormy.ai/blog
coverage:
  checked: '2026-12-23'
  detail: Stormy is a physical AI lab whose site (stormy.ai, llms.txt, sitemap) lists only a homepage, blog and benchmark leaderboard with founders@stormy.ai as contact; docs.stormy.ai and dev.stormy.ai redirect to the homepage, api.stormy.ai answers 503, and no OpenAPI, GraphQL, MCP or agent card was found.
  evidence:
  - status: 200
    url: https://stormy.ai/
  - status: 200
    url: https://stormy.ai/llms.txt
  - status: 308
    url: https://docs.stormy.ai/
  - status: 503
    url: https://api.stormy.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Stormy is a Y Combinator-backed physical AI lab. It is building Workcell, a robot in a box with two arms and a dexterous hand that assembles products from parts and a written instruction, proven in simulation first, and it publishes Stormy Bench (the Physical AI Bench), a benchmark that evaluates AI models on long-horizon engineering tasks using industrial control programs, electrical drawings, CAD and acceptance protocols, alongside research articles such as FloorBench-H200 for GPU kernels. Stormy publishes no public developer API; contact is via founders@stormy.ai.
image: https://stormy.ai/og/og-physical-ai.jpg?v=2026-09-27
layout: provider
modified: '2026-12-23'
name: Stormy
nav: Providers
network: true
overview: 'Stormy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical AI, Robotics, Artificial Intelligence, and Benchmarks.


  Stormy''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.91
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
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
  name: Stormy Domain Security
  slug: stormy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stormy
tags:
- Company
- Physical AI
- Robotics
- Artificial Intelligence
- Benchmarks
- Manufacturing
- Y Combinator
website: https://stormy.ai
---
