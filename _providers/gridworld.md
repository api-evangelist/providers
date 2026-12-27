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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gridworld/well-known/gridworld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gridworld-well-known.yml
- group: other
  href: https://artifacts.apis.io/gridworld/hosts/gridworld-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridworld-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://gridworld.co/news/
- group: company
  title: ''
  type: Blog
  url: https://gridworld.co/blog
- group: auth
  href: https://artifacts.apis.io/gridworld/security/gridworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridworld-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gridworld.co/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI or other machine‑readable contract was found; attempts to fetch common spec URLs returned HTML 404 pages.
  evidence:
  - status: 404
    url: https://gridworld.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Gridworld 合同会社 provides IT engineering services, focusing on SES and contract-based software development. Based in Japan, they offer offshore engineering teams from Southeast Asia at competitive rates, delivering remote and on‑site staff augmentation, project outsourcing, and AI‑enhanced solutions. Their platform connects clients with vetted engineers, emphasizing speed, cost‑effectiveness, and quality. The company also runs a media outlet GridJapan for AI services and publishes news, blogs, and technical updates on their site.
layout: provider
modified: '2026-12-02'
name: Gridworld
nav: Providers
network: true
overview: 'Gridworld is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Services, Engineering, Outsourcing, and Japan.


  Gridworld''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.0
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridworld/gridworld-2026-12-08T213322.png
security:
- kind: domain-security
  name: Gridworld Domain Security
  slug: gridworld-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gridworld
tags:
- Company
- IT Services
- Engineering
- Outsourcing
- Japan
website: https://gridworld.co/
---
