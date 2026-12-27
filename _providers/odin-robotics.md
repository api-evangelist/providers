---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/odin-robotics/hosts/odin-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/odin-robotics-hosts.yml
- group: other
  href: https://artifacts.apis.io/odin-robotics/vendors/odin-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/odin-robotics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/odin-robotics/security/odin-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odin-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odin-robotics.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/odin-robotics/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odin-robotics
coverage:
  checked: '2026-12-23'
  detail: odin-robotics.com is a single-page marketing site for robot cells sold through pilots and integration contracts; /docs, /api, /developers and /llms.txt all 404, the GitHub org has no public repos, and no SDK or API is published.
  evidence:
  - status: 200
    url: https://odin-robotics.com/
  - status: 404
    url: https://odin-robotics.com/docs
  - status: 404
    url: https://odin-robotics.com/api
  - status: 404
    url: https://odin-robotics.com/developers
  - status: 200
    url: https://github.com/odin-robotics
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Odin Robotics, Inc. builds factory software and robot cells for high-mix manufacturing. Its software connects a factory''s ERP orders and part library to robot arms and machines on the floor: operators describe a job in a sentence, teach the arm by hand, check the sequence in simulation and reuse taught skills when parts change. Odin integrates the hardware for machine tending, picking and packing, kitting and palletizing, and charges a one-time integration fee plus a monthly per-robot fee. It is backed by Y Combinator and publishes no public API.'
layout: provider
modified: '2026-12-23'
name: Odin Robotics
nav: Providers
network: true
overview: Odin Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Manufacturing, Industrial Automation, and Machine Tending.
plans:
- name: Odin Robotics Plans Pricing
  plan_count: 0
  slug: odin-robotics-plans-pricing
random_paper: 20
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
    base: 5.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Odin Robotics Domain Security
  slug: odin-robotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: odin-robotics
tags:
- Company
- Robotics
- Manufacturing
- Industrial Automation
- Machine Tending
- Factory Software
website: https://odin-robotics.com
---
