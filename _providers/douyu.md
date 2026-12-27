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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Douyu Agentic Access
  operation_count: 3
  slug: douyu-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Douyu provides APIs for stream data, user profiles, and platform analytics as described on their website. No public machine‑readable contract was found.
  name: Douyu API
  slug: douyu-api
- description: The helloworld.v1.GreeterService API from Douyu, for helloworld.v1.greeterservice.
  name: Douyu Helloworld.v1.Greeter Service API
  slug: douyu-helloworld-v1-greeterservice-api
- description: This is how we do it.
  name: Douyu Project 001 API
  slug: douyu-project-001-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/douyu/agentic-access/douyu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/douyu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/douyu/rules/douyu-rules.yml
  title: ''
  type: Spectral
  url: rules/douyu-rules.yml
- group: design
  href: https://artifacts.apis.io/douyu/vocabulary/douyu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/douyu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/douyu/data-model/douyu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/douyu-data-model.yml
- group: design
  href: https://artifacts.apis.io/douyu/conformance/douyu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/douyu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/douyu/well-known/douyu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/douyu-well-known.yml
- group: other
  href: https://artifacts.apis.io/douyu/hosts/douyu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/douyu-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://www.douyu.com/member/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/douyu
- group: auth
  href: https://artifacts.apis.io/douyu/security/douyu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/douyu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://douyu.com
created: '2026-12-13'
description: Douyu is a leading Chinese live‑streaming platform focused on gaming and entertainment. Founded in 2014, it provides real‑time video broadcasts, interactive chat, virtual gifting, and community features for creators and viewers. Douyu operates a large user base in China and offers APIs for accessing stream data, user profiles, and platform analytics.
image: https://sta-op.douyucdn.cn/front-publish/static-file-master/share/og-graph.132a77d50cb746150881a2c63f1e38fb.279078.jpg
layout: provider
modified: '2026-12-13'
name: Douyu
nav: Providers
network: true
overview: 'Douyu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Helloworld.v1.Greeter Service API, Project 001 API, and 1 more. Tagged areas include Company, Live Streaming, Gaming, Entertainment, and Video.


  The Douyu catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Douyu API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: douyu-rules
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 19.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.35
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 33.3
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Douyu Domain Security
  slug: douyu-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: douyu
tags:
- Company
- Live Streaming
- Gaming
- Entertainment
- Video
- Community
website: https://douyu.com
---
