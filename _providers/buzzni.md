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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/buzzni/hosts/buzzni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buzzni-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://buzzni.com/news
- group: company
  title: ''
  type: Blog
  url: https://buzzni.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buzzni
- group: auth
  href: https://artifacts.apis.io/buzzni/security/buzzni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buzzni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buzzni.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/buzzni/claude-memory-layer
created: '2026-10-06'
description: Buzzni is a Korean AI-driven commerce technology company offering subscription-based AI solutions for e‑commerce, home‑shopping platforms, and digital marketing. It provides large‑scale product and review data, AI recommendation engines, and tools for video and image analysis, serving millions of users and partnering with major retailers.
image: https://thum.buzzni.com/unsafe/1280x0/https://buzzni-biz-strategy.s3-ap-northeast-1.amazonaws.com/cms/328/2022-05-16/d126521ddfea43d3967c8a2254c5e9b3.JPG
layout: provider
modified: '2026-10-06'
name: Buzzni
nav: Providers
network: true
overview: 'Buzzni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Commerce, E-Commerce, and Data.


  Buzzni''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 8.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.94
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 8.6
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buzzni/buzzni-2026-11-03T122840.png
security:
- kind: domain-security
  name: Buzzni Domain Security
  slug: buzzni-domain-security
  summary_line: TLSv1.2 · DMARC
slug: buzzni
tags:
- Company
- Artificial Intelligence
- Commerce
- E-Commerce
- Data
website: https://buzzni.com
---
