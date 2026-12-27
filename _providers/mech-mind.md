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
- group: company
  title: ''
  type: Website
  url: https://www.mech-mind.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mech-mind.net/en/home/latest/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mech-mind.net/en/home/latest/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mech-mind.net/en/eye-3d-camera/latest/getting-started/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MechMindRobotics
- group: company
  title: ''
  type: Blog
  url: https://www.mech-mind.com/blog.html
- group: operate
  title: ''
  type: Support
  url: https://community.mech-mind.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mech-mind.net/en/eye-3d-camera/latest/getting-started/release-notes.html
- group: other
  title: ''
  type: Download
  url: https://downloads.mech-mind.com/?tab=tab-sdk
- group: build
  href: https://artifacts.apis.io/mech-mind/packages/mech-mind-packages.yml
  title: ''
  type: Packages
  url: packages/mech-mind-packages.yml
- group: build
  href: https://artifacts.apis.io/mech-mind/packages/mech-mind-packages.yml
  title: ''
  type: SDKs
  url: packages/mech-mind-packages.yml
- group: agent
  href: https://artifacts.apis.io/mech-mind/llms/mech-mind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mech-mind-llms.txt
- group: auth
  href: https://artifacts.apis.io/mech-mind/security/mech-mind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mech-mind-domain-security.yml
created: '2026-07-17'
description: Mech-Mind Robotics provides industrial 3D cameras (the Mech-Eye industrial 3D camera and laser profiler line) together with software suites — Mech-Vision machine-vision software, Mech-Viz robot-programming software, and the Mech-DLK deep-learning toolkit — that give industrial robots embodied AI and 3D vision. Typical applications include bin picking, depalletizing, machine tending, piece picking, and item picking; the company reports 3000+ deployed applications for 1000+ clients worldwide. The developer surface is the Mech-Eye SDK (a C++ core with Python and C# bindings), ROS and ROS2 interfaces, and the Mech-DLK SDK, all published under the MechMindRobotics GitHub organization; there is no public REST/HTTP API.
image: https://www.mech-mind.com/Images/logo.png
layout: provider
modified: '2026-07-20'
name: Mech-Mind Robotics
nav: Providers
network: true
overview: 'Mech-Mind Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, 3D Vision, Computer Vision, and Machine Vision.


  Mech-Mind Robotics'' developer surface includes documentation, getting-started guide, engineering blog, support, changelog, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 16.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.9
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mech-mind/mech-mind-2026-08-07T172305.png
security:
- kind: domain-security
  name: Mech-Mind Robotics Domain Security
  slug: mech-mind-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mech-mind
tags:
- Company
- Robotics
- 3D Vision
- Computer Vision
- Machine Vision
- Industrial Automation
- Embodied AI
- Bin Picking
- SDK
website: https://www.mech-mind.com
---
