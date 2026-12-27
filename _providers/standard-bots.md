---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'On-robot REST API (served by the RO1 control box on /api/v1, Bearer-token auth) for controlling arm position and motion, the gripper/end-effector, cameras, routines, teleoperation, the recorder, I/O, '
  name: RO1 Robotics REST API
  slug: ro1-robotics-rest-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/standard-bots/security/standard-bots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/standard-bots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://standardbots.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://standardbots.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.standardbots.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.standardbots.com/docs/rest-api/
- group: operate
  title: ''
  type: Support
  url: https://standardbots.com/support
- group: company
  title: ''
  type: Blog
  url: https://standardbots.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/standardbots
- group: start
  title: ''
  type: Login
  url: https://admin.standardbots.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://standardbots.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://standardbots.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/standard-bots/packages/standard-bots-packages.yml
  title: ''
  type: Packages
  url: packages/standard-bots-packages.yml
- group: build
  href: https://artifacts.apis.io/standard-bots/packages/standard-bots-packages.yml
  title: ''
  type: SDKs
  url: packages/standard-bots-packages.yml
- group: auth
  href: https://artifacts.apis.io/standard-bots/authentication/standard-bots-authentication.yml
  title: ''
  type: Authentication
  url: authentication/standard-bots-authentication.yml
- group: design
  href: https://artifacts.apis.io/standard-bots/conventions/standard-bots-conventions.yml
  title: ''
  type: Conventions
  url: conventions/standard-bots-conventions.yml
- group: design
  href: https://artifacts.apis.io/standard-bots/errors/standard-bots-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/standard-bots-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/standard-bots/mcp/standard-bots-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/standard-bots-mcp.yml
- group: design
  href: https://artifacts.apis.io/standard-bots/data-model/standard-bots-data-model.yml
  title: ''
  type: DataModel
  url: data-model/standard-bots-data-model.yml
- group: design
  href: https://artifacts.apis.io/standard-bots/lifecycle/standard-bots-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/standard-bots-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/standard-bots/conformance/standard-bots-conformance.yml
  title: ''
  type: Conformance
  url: conformance/standard-bots-conformance.yml
- group: start
  href: https://artifacts.apis.io/standard-bots/sandbox/standard-bots-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/standard-bots-sandbox.yml
- group: other
  href: https://artifacts.apis.io/standard-bots/grpc/standard-bots-external-control.proto
  title: ''
  type: Protobuf
  url: grpc/standard-bots-external-control.proto
- group: agent
  href: https://artifacts.apis.io/standard-bots/llms/standard-bots-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/standard-bots-llms.txt
- group: agent
  href: https://artifacts.apis.io/standard-bots/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/standard-bots/terms/standard-bots-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/standard-bots-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/standard-bots/privacy/standard-bots-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/standard-bots-privacy-policy.yml
created: '2026-07-17'
description: 'Standard Bots designs and builds AI-native industrial robotic arms — the RO1 family (Spark, Core/RO1, Thor, and the Bolt beta) — designed and assembled in the USA for machine tending, welding, palletizing, pick & place, and inspection. The robots ship with a developer platform, "StandardOS", that exposes a Bearer-token REST API served on the robot control box (/api/v1) for controlling arm motion, the gripper/end-effector, cameras, routines, teleoperation, recording, I/O and fault recovery. Alongside the REST API, Standard Bots publishes an official Python SDK (PyPI: standardbots), a realtime protobuf external-control streaming channel, and a ROS2 bridge (Cyclone DDS) with MoveIt and Modbus tooling — making the RO1 programmable both for high-level orchestration and low-latency realtime control.'
image: https://assets-global.website-files.com/63d925b46a84dec214bc0bbd/6408ee2c083a0474a480124a_OG%20Image-Home.jpg
layout: provider
modified: '2026-07-21'
name: Standard Bots
nav: Providers
network: true
overview: 'Standard Bots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Industrial Automation, Robotic Arm, and Manufacturing.


  Standard Bots'' developer surface includes documentation, API reference, support, engineering blog, authentication, sandbox, and 20 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.25
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 4.5
    contract_quality: 28.6
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.3
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/standard-bots/standard-bots-2026-09-02T160741.png
security:
- kind: authentication
  name: Standard Bots Authentication
  slug: standard-bots-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Standard Bots Domain Security
  slug: standard-bots-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: RO1 emergency stop and recover
  slug: standard-bots-estop-and-recover
  url: https://artifacts.apis.io/standard-bots/skills/standard-bots-estop-and-recover.md
- name: RO1 pick-and-place move
  slug: standard-bots-pick-and-place
  url: https://artifacts.apis.io/standard-bots/skills/standard-bots-pick-and-place.md
- name: RO1 run a routine
  slug: standard-bots-run-routine
  url: https://artifacts.apis.io/standard-bots/skills/standard-bots-run-routine.md
slug: standard-bots
tags:
- Company
- Robotics
- Industrial Automation
- Robotic Arm
- Manufacturing
- Artificial Intelligence
- Machine Tending
- Developer API
- ROS 2
- Physical AI
website: https://standardbots.com
---
