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
- group: auth
  title: ''
  type: Security
  url: https://physicalturing.ai/solutions/security
- group: other
  href: https://artifacts.apis.io/physical-turing/hosts/physical-turing-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/physical-turing-hosts.yml
- group: other
  href: https://artifacts.apis.io/physical-turing/vendors/physical-turing-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/physical-turing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/physical-turing/security/physical-turing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/physical-turing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://physicalturing.ai/
- group: company
  title: ''
  type: Blog
  url: https://physicalturing.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://physicalturing.ai/news
- group: company
  title: ''
  type: About
  url: https://physicalturing.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/physical-turing
coverage:
  checked: '2026-12-23'
  detail: physicalturing.ai is a robotics deployment services site (Riff robot dog, inspection, digital twins, security patrols) whose sitemap lists only marketing, solution, news and blog pages; it links no docs, API, SDK or developer portal, /docs and /llms.txt return 404, no GitHub org or npm/PyPI package exists, and api.physicalturing.ai does not resolve.
  evidence:
  - status: 200
    url: https://physicalturing.ai/
  - status: 200
    url: https://physicalturing.ai/sitemap.xml
  - status: 404
    url: https://physicalturing.ai/docs
  - status: 404
    url: https://physicalturing.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Physical Turing is a Y Combinator-backed robotics deployment company that runs autonomous robot dogs (its wheel-legged quadruped Riff, plus Unitree, Deep Robotics and Boston Dynamics platforms it owns and selects per site) for automated reality capture and digital twins, real-to-sim physics simulations of a site, plant inspection rounds, environmental gas and particulate sensing, and security patrols with operator-verified alerts. It describes itself as deployment and testing infrastructure for humanoids. It sells field deployments through site surveys and demos and publishes no public developer API, SDK or documentation.
image: https://physicalturing.ai/og.jpg?v=2
layout: provider
modified: '2026-12-23'
name: Physical Turing
nav: Providers
network: true
overview: 'Physical Turing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous Robots, Inspection, and Digital Twin.


  Physical Turing''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.77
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Physical Turing Domain Security
  slug: physical-turing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: physical-turing
tags:
- Company
- Robotics
- Autonomous Robots
- Inspection
- Digital Twin
- Security
- Environmental Sensing
website: https://physicalturing.ai/
---
