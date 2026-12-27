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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/rexedge/llms/rexedge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rexedge-llms.txt
- group: other
  href: https://artifacts.apis.io/rexedge/hosts/rexedge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rexedge-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rexedge/security/rexedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rexedge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rex-edge.com/
- group: company
  title: ''
  type: Blog
  url: https://rex-edge.com/category/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rex-edge.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://rex-edge.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rexedge
- group: company
  title: ''
  type: BlogRSS
  url: https://rex-edge.com/feed/
coverage:
  checked: '2026-12-23'
  detail: RexEdge (rex-edge.com) is a WordPress marketing site for a manufacturer of data-center liquid-cooling, power and steel-pipe systems; its sitemap, Yoast llms.txt and nav list only product pages, blog posts and a contact form, with no developer, API or docs surface.
  evidence:
  - status: 200
    url: https://rex-edge.com/
  - status: 200
    url: https://rex-edge.com/llms.txt
  - status: 200
    url: https://rex-edge.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: RexEdge designs, manufactures, and delivers engineered liquid‑cooling systems, power distribution equipment, and precision stainless‑steel pipes, tubes, fittings and flanges for AI and hyperscale data centers, colocation facilities, and industrial plants. It provides complete, tested systems—including thermal, hydraulic and electrical design—rather than supplying individual components, serving customers that require high‑density, mission‑critical infrastructure. RexEdge Pvt. Ltd. is headquartered in Noida, India, with a US office in Bellevue, Washington, and is backed by Accel and Kae Capital.
image: https://rex-edge.com/wp-content/uploads/2026/08/hyperscale-data-center.png
layout: provider
modified: '2026-12-23'
name: RexEdge
nav: Providers
network: true
overview: 'RexEdge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cooling Systems, Power Systems, Pipes & Tubes, Data Center Infrastructure, and Engineering.


  RexEdge''s developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: RexEdge Plans Pricing
  plan_count: 0
  slug: rexedge-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: RexEdge Rate Limits
  slug: rexedge-rate-limits
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.52
      facet: regulatory
      mean: 13.2
      score: 3.1
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RexEdge Domain Security
  slug: rexedge-domain-security
  summary_line: TLSv1.3
slug: rexedge
tags:
- Cooling Systems
- Power Systems
- Pipes & Tubes
- Data Center Infrastructure
- Engineering
- Manufacturing
- Industrial
website: https://rex-edge.com/
---
