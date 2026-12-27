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
- group: other
  href: https://artifacts.apis.io/vassar-robotics/hosts/vassar-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vassar-robotics-hosts.yml
- group: build
  href: https://artifacts.apis.io/vassar-robotics/integrations/vassar-robotics-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vassar-robotics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vassar-robotics/vendors/vassar-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vassar-robotics-vendors.yml
- group: build
  href: https://artifacts.apis.io/vassar-robotics/packages/vassar-robotics-packages.yml
  title: ''
  type: SDKs
  url: packages/vassar-robotics-packages.yml
- group: build
  href: https://artifacts.apis.io/vassar-robotics/packages/vassar-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/vassar-robotics-packages.yml
- group: auth
  href: https://artifacts.apis.io/vassar-robotics/security/vassar-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vassar-robotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vassarrobotics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vassar-robotics
coverage:
  checked: '2026-12-24'
  detail: vassarrobotics.com is a single-page hardware site (sitemap lists only the homepage) whose torque-level control API ships with the arm and is not publicly documented; /docs and /api return 404 and the only developer output is device-level Python SDKs in github.com/vassar-robotics.
  evidence:
  - status: 200
    url: https://vassarrobotics.com/
  - status: 200
    url: https://vassarrobotics.com/sitemap.xml
  - status: 404
    url: https://vassarrobotics.com/docs
  - status: 404
    url: https://vassarrobotics.com/api
  - status: 404
    url: https://vassarrobotics.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vassar Robotics is a Y Combinator-backed robotics hardware company building transverse-flux motors and gearbox-free, direct-drive robot arms for embodied-AI and robot-learning labs. Removing the gearbox eliminates backlash, stiction and wear drift so demonstrations and policies transfer cleanly between simulation and the real joint. Firmware, drivers, a torque-level control API and simulation-ready actuator models ship with the hardware; the company publishes open-source Python SDKs and LeRobot tooling on GitHub but no public web API.
image: https://vassarrobotics.com/assets/logo.webp
layout: provider
modified: '2026-12-24'
name: Vassar Robotics
nav: Providers
network: true
overview: Vassar Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Hardware, Robot Arms, and Embodied AI.
plans:
- name: Vassar Robotics Plans Pricing
  plan_count: 0
  slug: vassar-robotics-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Vassar Robotics Rate Limits
  slug: vassar-robotics-rate-limits
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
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
  name: Vassar Robotics Domain Security
  slug: vassar-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vassar-robotics
tags:
- Company
- Robotics
- Hardware
- Robot Arms
- Embodied AI
- Motors
- Python SDK
- Y Combinator
website: https://vassarrobotics.com/
---
