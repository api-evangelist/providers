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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 4
  name: Polymath Robotics Agentic Access
  operation_count: 37
  slug: polymath-agentic-access
  summary_line: 37 operations · 18 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: The CANBus API from Polymath Robotics — 1 operation(s) for canbus.
  name: Polymath Robotics CANBus API
  slug: polymath-canbus-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: The filesystem API from Polymath Robotics — 3 operation(s) for filesystem.
  name: Polymath Robotics Filesystem API
  slug: polymath-filesystem-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: Contains UUID endpoint that can be used to health check the robot
  name: Polymath Robotics Health Check API
  slug: polymath-health-check-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: The Livekit API from Polymath Robotics — 4 operation(s) for livekit.
  name: Polymath Robotics Livekit API
  slug: polymath-livekit-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: All endpoints related to interacting with Robot's media resources
  name: Polymath Robotics Media API
  slug: polymath-media-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: The ros API from Polymath Robotics — 1 operation(s) for ros.
  name: Polymath Robotics Ros API
  slug: polymath-ros-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: The systemd API from Polymath Robotics — 1 operation(s) for systemd.
  name: Polymath Robotics Systemd API
  slug: polymath-systemd-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: Endpoints for managing control leases
  name: Polymath Robotics Teleop Control API
  slug: polymath-teleop-control-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: All endpoints related to interacting with Robot's autonomy operations here
  name: Polymath Robotics Vehicle Autonomy API
  slug: polymath-vehicle-autonomy-api
- baseURL: https://polyglot.polymathrobotics.dev/api
  baseurl_source: declared
  description: All endpoints related to interacting with Robot's vehicle operations here
  name: Polymath Robotics Vehicle Operations API
  slug: polymath-vehicle-operations-api
artifact_total: 27
collections:
- collection_type: open
  name: Polymath API Service CANBus API
  slug: open-polymath-canbus-api
- collection_type: open
  name: Polymath API Service CANBus filesystem API
  slug: open-polymath-filesystem-api
- collection_type: open
  name: Polymath API Service CANBus Health Check API
  slug: open-polymath-health-check-api
- collection_type: open
  name: Polymath API Service CANBus Livekit API
  slug: open-polymath-livekit-api
- collection_type: open
  name: Polymath API Service CANBus Media API
  slug: open-polymath-media-api
- collection_type: open
  name: Polymath API Service CANBus ros API
  slug: open-polymath-ros-api
- collection_type: open
  name: Polymath API Service CANBus systemd API
  slug: open-polymath-systemd-api
- collection_type: open
  name: Polymath API Service CANBus Teleop Control API
  slug: open-polymath-teleop-control-api
- collection_type: open
  name: Polymath API Service CANBus Vehicle Autonomy API
  slug: open-polymath-vehicle-autonomy-api
- collection_type: open
  name: Polymath API Service CANBus Vehicle Operations API
  slug: open-polymath-vehicle-operations-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.polymathrobotics.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/polymath/overlays/polymath-synapse-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/polymath-synapse-v2-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://synapse.docs.polymathrobotics.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://synapse.docs.polymathrobotics.dev/docs/reference
- group: docs
  title: ''
  type: APIReference
  url: https://synapse.docs.polymathrobotics.dev/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://synapse.docs.polymathrobotics.dev/docs/guides/authentication
- group: company
  title: ''
  type: Blog
  url: https://www.polymathrobotics.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@polymathrobotics.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polymathrobotics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polymathrobotics.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polymathrobotics.com/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.polymathrobotics.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/polymathrobotics/caladan_examples
- group: agent
  href: https://artifacts.apis.io/polymath/agentic-access/polymath-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/polymath-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/polymath/authentication/polymath-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polymath-authentication.yml
- group: build
  href: https://artifacts.apis.io/polymath/packages/polymath-packages.yml
  title: ''
  type: Packages
  url: packages/polymath-packages.yml
- group: agent
  href: https://artifacts.apis.io/polymath/mcp/polymath-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/polymath-mcp.yml
- group: agent
  href: https://artifacts.apis.io/polymath/llms/polymath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polymath-llms.txt
- group: design
  href: https://artifacts.apis.io/polymath/conformance/polymath-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polymath-conformance.yml
- group: design
  href: https://artifacts.apis.io/polymath/lifecycle/polymath-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polymath-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/polymath/conventions/polymath-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polymath-conventions.yml
- group: start
  href: https://artifacts.apis.io/polymath/sandbox/polymath-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/polymath-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/polymath/security/polymath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polymath-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/polymath/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/polymath/terms/polymath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polymath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polymath/privacy/polymath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polymath-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polymath/eligibility/polymath-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polymath-eligibility.yml
created: '2026-07-17'
description: 'Polymath Robotics builds general autonomy and safety software for off-highway and industrial vehicles such as tractors, loaders, dozers, and mining trucks. Its Synapse REST API lets developers command a real or simulated Polymath-powered vehicle: sending GPS and relative waypoints, issuing motion and vehicle commands, reading combined autonomy, navigation, and vehicle feedback, managing exclusive teleoperation control leases, and streaming media over LiveKit. Caladan, its browser-based simulation environment, lets teams build and test autonomous behaviors in Python without ROS, Gazebo, or Linux before deploying to physical machines. Founded in 2021 (YC S22), San Francisco.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polymath.png
layout: provider
modified: '2026-10-06'
name: Polymath Robotics
nav: Providers
network: true
overview: 'Polymath Robotics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including CANBus API, Filesystem API, Health Check API, and 7 more. Tagged areas include Robotics, Autonomy, Industrial Vehicles, Off-Highway, and Machine Learning.


  The Polymath Robotics catalog on APIs.io includes 1 Spectral governance ruleset.


  Polymath Robotics'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 20 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Polymath Robotics API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 9
  slug: polymath-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.31
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 47.8
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/polymath/polymath-2026-09-02T151709.png
security:
- kind: authentication
  name: Polymath Robotics Authentication
  slug: polymath-authentication
  summary_line: oauth2/http · 1 scheme
- kind: domain-security
  name: Polymath Robotics Domain Security
  slug: polymath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Navigate a Polymath robot with GPS waypoints
  slug: polymath-navigate-gps-waypoints
  url: https://artifacts.apis.io/polymath/skills/polymath-navigate-gps-waypoints.md
- name: Set a reference target and read autonomy feedback
  slug: polymath-set-reference-target
  url: https://artifacts.apis.io/polymath/skills/polymath-set-reference-target.md
- name: Take exclusive teleop control and send a motion command
  slug: polymath-teleop-motion-command
  url: https://artifacts.apis.io/polymath/skills/polymath-teleop-motion-command.md
slug: polymath
tags:
- Robotics
- Autonomy
- Industrial Vehicles
- Off-Highway
- Machine Learning
- Simulation
- Teleoperation
- Automation
- Artificial Intelligence
- Unmanned Vehicles
website: https://www.polymathrobotics.com/
---
