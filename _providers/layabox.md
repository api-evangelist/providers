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
  href: https://artifacts.apis.io/layabox/hosts/layabox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layabox-hosts.yml
- group: build
  href: https://artifacts.apis.io/layabox/packages/layabox-packages.yml
  title: ''
  type: SDKs
  url: packages/layabox-packages.yml
- group: build
  href: https://artifacts.apis.io/layabox/packages/layabox-packages.yml
  title: ''
  type: Packages
  url: packages/layabox-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/layabox
- group: auth
  href: https://artifacts.apis.io/layabox/security/layabox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layabox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layabox.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/layabox/layaair-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/layabox/layaair-mcp
coverage:
  checked: '2026-12-05'
  detail: Layabox provides game engine tools but no public developer API documentation was found.
  evidence:
  - status: 200
    url: https://layabox.com
  reason: no-developer-program
  state: none
created: '2026-12-05'
description: Layabox (北京蓝亚盒子科技有限公司) is a leading Chinese provider of next‑generation 3D game engine technology and a full‑stack metaverse service platform. It offers the LayaAir engine for 2D/3D/AR/VR development across browsers, apps, and mini‑games, supporting multiple languages such as AS3, JavaScript, and TypeScript. The company also runs related services like LayaIdea, Layaverse, LayaMe, and FairyGUI, serving developers, enterprises, and education sectors with tools for game creation, AI workflows, and immersive experiences.
layout: provider
modified: '2026-12-05'
name: Layabox
nav: Providers
network: true
overview: Layabox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Game Engine, Metaverse, 3D Graphics, and Development Tools.
random_paper: 32
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.81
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
    developer_ergonomics: 13.3
    discoverability: 44.6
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
  previous_composite: 5.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/layabox/layabox-2026-12-08T224043.png
security:
- kind: domain-security
  name: Layabox Domain Security
  slug: layabox-domain-security
  summary_line: TLSv1.2 · HSTS
slug: layabox
tags:
- Company
- Game Engine
- Metaverse
- 3D Graphics
- Development Tools
website: https://layabox.com
---
