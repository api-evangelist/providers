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
  href: https://artifacts.apis.io/koyal/llms/koyal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koyal-llms.txt
- group: other
  href: https://artifacts.apis.io/koyal/hosts/koyal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/koyal-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://v3.koyal.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.koyal.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.koyal.ai/
- group: auth
  href: https://artifacts.apis.io/koyal/security/koyal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koyal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koyal.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://koyal.ai
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Koyal is an AI film company that provides a filmmaking platform enabling creators to generate consistent characters, assets, locations, and storyboards for full-length films using AI agents. Their services include Koyal Act 3, Film Arena, Studio Koko, and Koyal Experiences, offering research-backed video and image benchmarks published at NeurIPS and leveraging millions of human votes. The platform connects via MCP to route shots to appropriate models through a live leaderboard, supporting feature films, streaming shows, music videos, and advertisements.
image: https://koyal.ai/media/social/home-35db101c4a12.jpg
layout: provider
modified: '2026-12-20'
name: Koyal
nav: Providers
network: true
overview: 'Koyal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Film, Filmmaking, and Platform.


  Koyal''s developer surface includes documentation and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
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
  name: Koyal Domain Security
  slug: koyal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: koyal
tags:
- Company
- Artificial Intelligence
- Film
- Filmmaking
- Platform
website: https://koyal.ai
---
