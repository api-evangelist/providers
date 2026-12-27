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
- group: other
  href: https://artifacts.apis.io/proprio-robotics/hosts/proprio-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proprio-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/proprio-robotics/vendors/proprio-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proprio-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/proprio-robotics/security/proprio-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proprio-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.propriorobotics.com/
coverage:
  checked: '2026-12-23'
  detail: Proprio Robotics sells data-center maintenance robots and its single-page site (propriorobotics.com) offers only a contact form, with no docs, llms.txt, sitemap or developer host, and api.propriorobotics.com does not resolve.
  evidence:
  - status: 200
    url: https://www.propriorobotics.com/
  - status: 404
    url: https://www.propriorobotics.com/llms.txt
  - status: 404
    url: https://www.propriorobotics.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Proprio Robotics is a San Francisco robotics startup, backed by Y Combinator and a member of NVIDIA Inception, building robots to maintain and assemble data centers. Its site, which describes the mission as enabling autonomous data centers, shows robots performing fan insertion, switch recabling, RAM extraction, GPU cabling, disk hot-swap and heatsink removal. The company publishes no public API, SDK, developer portal or documentation; contact is through a form on its website.
layout: provider
modified: '2026-12-23'
name: Proprio Robotics
nav: Providers
network: true
overview: Proprio Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Data Center, Automation, and Hardware.
random_paper: 13
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.51
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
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
  name: Proprio Robotics Domain Security
  slug: proprio-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proprio-robotics
tags:
- Company
- Robotics
- Data Center
- Automation
- Hardware
- Artificial Intelligence
website: https://www.propriorobotics.com/
---
