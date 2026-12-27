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
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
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
  score: 10.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: Support
  url: https://support.makeblock.com/hc/en-us
- group: agent
  href: https://artifacts.apis.io/makeblock/llms/makeblock-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makeblock-llms.txt
- group: agent
  href: https://artifacts.apis.io/makeblock/well-known/makeblock-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makeblock-well-known.yml
- group: other
  href: https://artifacts.apis.io/makeblock/hosts/makeblock-hosts.yml
  title: ''
  type: Hosts
  url: hosts/makeblock-hosts.yml
- group: other
  href: https://artifacts.apis.io/makeblock/vendors/makeblock-vendors.yml
  title: ''
  type: Vendors
  url: vendors/makeblock-vendors.yml
- group: build
  href: https://artifacts.apis.io/makeblock/packages/makeblock-packages.yml
  title: ''
  type: SDKs
  url: packages/makeblock-packages.yml
- group: build
  href: https://artifacts.apis.io/makeblock/packages/makeblock-packages.yml
  title: ''
  type: Packages
  url: packages/makeblock-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.makeblock.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.makeblock.com/account/login
- group: auth
  href: https://artifacts.apis.io/makeblock/security/makeblock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makeblock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.makeblock.com
- group: company
  title: ''
  type: Blog
  url: https://makeblock.com/blogs/all
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makeblock
coverage:
  checked: '2026-12-15'
  detail: Developer documentation is served via Redoc JavaScript rendering with no machine-readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.makeblock.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Makeblock provides robot kits and xTool laser cutters designed for STEAM education. Its products, such as mBot, Codey Rocky, and xTool P2S, target K‑12 schools, educators, and children for classroom, after‑school, and homeschooling use. The company also offers related software, lesson resources, and teacher training to support hands‑on learning.
layout: provider
modified: '2026-12-15'
name: Makeblock
nav: Providers
network: true
overview: 'Makeblock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include robot kits, laser cutters, STEAM, K-12, and Makerspace.


  Makeblock''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.09
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Makeblock Domain Security
  slug: makeblock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: makeblock
tags:
- robot kits
- laser cutters
- STEAM
- K-12
- Makerspace
website: https://www.makeblock.com
---
