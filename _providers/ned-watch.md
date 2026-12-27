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
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ned-watch/llms/ned-watch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ned-watch-llms.txt
- group: other
  href: https://artifacts.apis.io/ned-watch/hosts/ned-watch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ned-watch-hosts.yml
- group: other
  href: https://artifacts.apis.io/ned-watch/vendors/ned-watch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ned-watch-vendors.yml
- group: build
  href: https://artifacts.apis.io/ned-watch/packages/ned-watch-packages.yml
  title: ''
  type: SDKs
  url: packages/ned-watch-packages.yml
- group: build
  href: https://artifacts.apis.io/ned-watch/packages/ned-watch-packages.yml
  title: ''
  type: Packages
  url: packages/ned-watch-packages.yml
- group: auth
  href: https://artifacts.apis.io/ned-watch/security/ned-watch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ned-watch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ned.watch/
- group: docs
  title: ''
  type: Documentation
  url: https://ned.watch/skill.md
- group: other
  title: ''
  type: AgentCard
  url: https://api.ned.watch/.well-known/agent-card.json
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known endpoints and the redoc page returned only HTML.
  evidence:
  - status: 410
    url: https://api.ned.watch/openapi.json
  - status: 200
    url: https://api.ned.watch/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Ned Watch creates an AI‑guided, continuously evolving digital world where characters Ned and Stilt live on a drawn hill. The platform streams live artwork, stories, and environmental updates via its API, inviting participants to observe and interact with the evolving scene. It also hosts a Twitch stream and integrates with social platforms, offering a unique blend of art, AI, and real‑time data.
image: https://api.ned.watch/world/photo/today.jpg
layout: provider
modified: '2026-11-19'
name: Ned Watch
nav: Providers
network: true
overview: 'Ned Watch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Art, Real-Time, and Digital-World.


  Ned Watch''s developer surface includes documentation and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 8.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ned Watch Domain Security
  slug: ned-watch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ned-watch
tags:
- Company
- Artificial Intelligence
- Art
- Real-Time
- Digital-World
website: https://ned.watch/
---
