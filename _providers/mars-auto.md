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
  href: https://artifacts.apis.io/mars-auto/hosts/mars-auto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mars-auto-hosts.yml
- group: other
  href: https://artifacts.apis.io/mars-auto/vendors/mars-auto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mars-auto-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mars-auto/security/mars-auto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mars-auto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marsauto.com
- group: company
  title: ''
  type: Blog
  url: https://blog.marsauto.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marsauto
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://marsauto.com/mcp
  - status: 200
    url: https://marsauto.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Mars Auto is a Korean autonomous trucking company that operates self-driving Class 8 trucks hauling commercial freight across Korea and the United States. The company builds a vision-focused, end-to-end AI driving agent trained directly on real-world driving data rather than HD maps or hand-written routing rules, and runs revenue-generating autonomous trucking operations in Korea since 2022 and the United States since 2024, with a stated plan to deploy fully unmanned Class 8 trucks at scale by 2028.
image: https://marsauto.com/assets/marsauto_logo.png
layout: provider
modified: '2026-12-24'
name: Mars Auto
nav: Providers
network: true
overview: 'Mars Auto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Autonomous Vehicles, Self-Driving, Trucking, Freight, and Logistics.


  Mars Auto''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.79
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mars Auto Domain Security
  slug: mars-auto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mars-auto
tags:
- Autonomous Vehicles
- Self-Driving
- Trucking
- Freight
- Logistics
- Transportation
- Artificial Intelligence
- Computer Vision
- Robotics
website: https://marsauto.com
---
