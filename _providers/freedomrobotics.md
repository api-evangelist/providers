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
  href: https://artifacts.apis.io/freedomrobotics/security/freedomrobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freedomrobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.freedomrobotics.com
- group: other
  title: ''
  type: Platform
  url: https://www.freedomrobotics.com/robotics-fleet-management-platform
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freedomrobotics.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.freedomrobotics.ai/docs/overview-mission-control
- group: docs
  title: ''
  type: APIReference
  url: https://docs.freedomrobotics.ai/reference
- group: other
  title: ''
  type: APIBaseURL
  url: https://api.freedomrobotics.ai/
- group: build
  title: ''
  type: PythonSDK
  url: https://docs.freedomrobotics.ai/docs/python-module-1
- group: build
  title: ''
  type: ROSIntegration
  url: https://docs.freedomrobotics.ai/docs/connect-with-python
- group: build
  title: ''
  type: MicrocontrollerSDK
  url: https://docs.freedomrobotics.ai/docs/freedom-for-microcontrollers
- group: other
  title: ''
  type: MultiRobotAPI
  url: https://docs.freedomrobotics.ai/docs/multi-robot-programmatic-access
- group: other
  title: ''
  type: AgentInstall
  url: https://docs.freedomrobotics.ai/docs/install
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.freedomrobotics.ai/changelog
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.freedomrobotics.ai/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://docs.freedomrobotics.ai/docs/contact-us
- group: build
  title: ''
  type: GitHub
  url: https://github.com/frdmrobotics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freedomrobotics
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/freedom-robotics
- group: other
  title: ''
  type: PitchBook
  url: https://pitchbook.com/profiles/company/277361-11
created: '2026-05-25'
description: Freedom Robotics is a San Francisco-based robotics infrastructure company founded in 2017 that builds mission-critical software to help robotics companies build, operate, support, and scale heterogeneous robot fleets. Its cloud platform — sometimes referred to as Mission Control — provides device and fleet management, remote teleoperation (Pilot), live data streaming, smart alerts and notifications, fleet maps and heatmaps, deployment and service management, remote development, and analytics across cobots, industrial robots, AMRs, drones, and custom hardware. The platform is robot- and OS-agnostic, installs on a device in seconds via a single-line Freedom Agent installer, and integrates with ROS, ROS 2, Python, microcontrollers, Protobuf, Docker, and the cloud offerings of AWS, Google Cloud, and Azure. Freedom exposes a public REST API at api.freedomrobotics.ai covering accounts, devices, alerts, statistics, uploads, tokens, users, user groups, and zones, plus a Python SDK (freedomrobotics.link)
  with Link, MicroLink, message, log, image, and command-callback primitives for programmatic control and telemetry of large numbers of robots. The company has raised approximately $17M in venture funding and operates on a per-robot subscription model (publicly cited at roughly $300 per robot per month) with custom enterprise plans negotiated through sales.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freedomrobotics.png
layout: provider
modified: '2026-05-25'
name: Freedom Robotics
nav: Providers
network: true
overview: 'Freedom Robotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Robot Fleet Management, Fleet Operations, Robotics Infrastructure, and Remote Teleoperation.


  Freedom Robotics'' developer surface includes documentation, getting-started guide, API reference, changelog, support, GitHub presence, and 13 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.16
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 26.7
    discoverability: 55.4
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freedomrobotics/freedomrobotics-2026-06-20T181529.png
security:
- kind: domain-security
  name: Freedom Robotics Domain Security
  slug: freedomrobotics-domain-security
  summary_line: DNSSEC
slug: freedomrobotics
tags:
- Robotics
- Robot Fleet Management
- Fleet Operations
- Robotics Infrastructure
- Remote Teleoperation
- Robotics Observability
- ROS
- ROS 2
- Device Management
- Deployment Management
- Cobots
- AMR
- Drones
- Industrial Robots
- Embodied AI
website: https://www.freedomrobotics.com
---
