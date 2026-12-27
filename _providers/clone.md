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
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'High-level gRPC (proto3) API to directly control the Clone Robot — muscle actuation (impulses/pulses/pressures), pinch/hydra valve control, water-pump pressure source, telemetry streaming, and camera '
  name: Clone Robot Control API
  slug: clone-robot-control-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://clonerobotics.com/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/clonerobotics/clone_client/issues
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/clonerobotics/clone_client/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://clonerobotics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clonerobotics
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/clonerobotics/clone_client
- group: build
  href: https://artifacts.apis.io/clone/packages/clone-packages.yml
  title: ''
  type: Packages
  url: packages/clone-packages.yml
- group: build
  href: https://artifacts.apis.io/clone/packages/clone-packages.yml
  title: ''
  type: SDKs
  url: packages/clone-packages.yml
- group: other
  href: https://artifacts.apis.io/clone/grpc/_index.yml
  title: ''
  type: Protobuf
  url: grpc/_index.yml
- group: design
  href: https://artifacts.apis.io/clone/data-model/clone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clone-data-model.yml
- group: design
  href: https://artifacts.apis.io/clone/errors/clone-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/clone-error-codes.yml
- group: design
  href: https://artifacts.apis.io/clone/conventions/clone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clone-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clone/security/clone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clone-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/clone/llms/clone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clone-llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clonerobotics.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clonerobotics.com/terms-of-use
- group: other
  title: ''
  type: X
  url: https://x.com/clonerobotics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clonerobotics/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCd0xLOw6No5IAsq3Y2-b0eA
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/clonerobotics
- group: commercial
  href: https://artifacts.apis.io/clone/terms/clone-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clone-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/clone/data-license/clone-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clone-data-license.yml
created: '2026-07-17'
description: Clone Robotics develops musculoskeletal, intelligent humanoid androids and robotic hands built on Myofiber, its artificial-muscle technology pioneered in 2021, driven by water-based hydraulics and biomimetic joints. Its flagship Clone Alpha is a full-body biomimetic humanoid with synthetic organs; the Clone Hand is its foundational dexterous-manipulation platform. The developer surface is a first-party Python client (clone_client) exposing a high-level gRPC (proto3) API to directly control the Clone Robot over the local network — actuating muscles via impulses/pulses/pressures, driving pinch and hydra valves, managing the water-pump pressure source, streaming IMU/pose/joint telemetry, and configuring cameras. There is no public HTTP/REST API or hosted endpoint; control is LAN-scoped gRPC discovered over zeroconf/mDNS by robot name or IP. Co-founded 2021 by Dhanush Radhakrishna and Lukasz Kozlik.
image: https://avatars.githubusercontent.com/u/140611352?v=4
layout: provider
modified: '2026-10-06'
name: Clone
nav: Providers
network: true
overview: 'Clone is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontier Tech, Robotics, Humanoid, and Androids.


  Clone''s developer surface includes engineering blog, YouTube channel, and 20 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    - against: base
      contribution: -2.07
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 20.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.68
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 4.8
  open_source:
    applies: true
    score: 0.0
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clone/clone-2026-07-25T205641.png
security:
- kind: domain-security
  name: Clone Domain Security
  slug: clone-domain-security
  summary_line: TLSv1.3
slug: clone
tags:
- Company
- Frontier Tech
- Robotics
- Humanoid
- Androids
- Artificial Muscle
- gRPC
- Hardware
- Actuation
website: https://clonerobotics.com/
---
