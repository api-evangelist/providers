---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The AimDK protocol is AgiBot's first-party Protocol Buffers definition of its robots' interfaces, published as the aimrt_protocol repository of Link-U OS. It defines 33 gRPC services and 175 RPCs acro
  name: AimDK Protocol (Link-U OS Robot Interface)
  slug: aimdk-protocol
- description: AimDK_X2 is the published secondary-development SDK for the AgiBot X2 humanoid. It exposes the robot to Python and C++ programs through five documented interface modules — a control module (motion mod
  name: AimDK_X2 SDK
  slug: aimdk-x2
- description: The AGIBOT online store implements the Universal Commerce Protocol (UCP) for agent-driven commerce and exposes a live, anonymous, hosted Model Context Protocol endpoint. A JSON-RPC 2.0 tools/list call
  name: AGIBOT Store Agent Commerce API (UCP / MCP)
  slug: store-commerce
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/agibot/plans/agibot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agibot-plans-pricing.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Link-U-OS/aimrt_protocol/issues
- group: auth
  href: https://artifacts.apis.io/agibot/security/agibot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agibot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agibot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.agibot.com/DOCS/OS
- group: docs
  title: ''
  type: Documentation
  url: https://www.agibot.com/filepage/282.html
- group: docs
  title: ''
  type: APIReference
  url: https://x2-aimdk.agibot.com/en/latest/Interface/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://x2-aimdk.agibot.com/en/latest/quick_start/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgibotTech
- group: company
  title: ''
  type: Blog
  url: https://www.agibot.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.agibot.com/Contact/Business
- group: commercial
  title: ''
  type: Pricing
  url: https://store.agibot.com/collections/all
- group: start
  title: ''
  type: Login
  url: https://store-account.agibot.com/authentication/oauth/authorize
- group: commercial
  title: ''
  type: TermsOfService
  url: https://store.agibot.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agibot.com/AGIBOT%20Website%20Privacy%20Policy.pdf
- group: other
  href: https://artifacts.apis.io/agibot/grpc/agibot-aimdk-protocol-index.yml
  title: ''
  type: Protobuf
  url: grpc/agibot-aimdk-protocol-index.yml
- group: build
  href: https://artifacts.apis.io/agibot/packages/agibot-packages.yml
  title: ''
  type: Packages
  url: packages/agibot-packages.yml
- group: build
  href: https://artifacts.apis.io/agibot/packages/agibot-packages.yml
  title: ''
  type: SDKs
  url: packages/agibot-packages.yml
- group: agent
  href: https://artifacts.apis.io/agibot/mcp/agibot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agibot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agibot/llms/agibot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agibot-llms.txt
- group: agent
  href: https://artifacts.apis.io/agibot/well-known/agibot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agibot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agibot/authentication/agibot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agibot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agibot/scopes/agibot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agibot-scopes.yml
- group: design
  href: https://artifacts.apis.io/agibot/conformance/agibot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agibot-conformance.yml
- group: design
  href: https://artifacts.apis.io/agibot/errors/agibot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agibot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agibot/conventions/agibot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agibot-conventions.yml
- group: design
  href: https://artifacts.apis.io/agibot/lifecycle/agibot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agibot-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/agibot/lifecycle/agibot-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/agibot-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/agibot/changelog/agibot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agibot-changelog.yml
- group: auth
  href: https://artifacts.apis.io/agibot/security/agibot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agibot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agibot/security/agibot-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agibot-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/agibot/rate-limits/agibot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agibot-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/agibot/sandbox/agibot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agibot-sandbox.yml
- group: build
  href: https://artifacts.apis.io/agibot/cli/agibot-cli.yml
  title: ''
  type: CLI
  url: cli/agibot-cli.yml
- group: agent
  href: https://artifacts.apis.io/agibot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/agibot/terms/agibot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agibot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agibot/privacy/agibot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agibot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agibot/eligibility/agibot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agibot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agibot/ai-preferences/agibot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agibot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agibot/data-license/agibot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agibot-data-license.yml
created: '2026-08-06'
description: 'AgiBot (AGIBOT Innovation (Shanghai) Technology Co., Ltd., known in Chinese as Zhiyuan Robotics / 智元机器人) is a Shanghai-based embodied-intelligence company founded in 2023 that designs and mass-produces humanoid and wheeled service robots — the Expedition A2/A3 full-size humanoids, the X1/X2 open-source bipeds, the Genie G1/G2 and D1 series, the C5, and the OmniHand dexterous hands. Its developer surface is not a public web API but a robotics contract stack: AimRT, an in-house C++20 runtime and middleware compatible with ROS 2, gRPC, HTTP, MQTT, Zenoh and Iceoryx; Link-U OS, an open-source embodied operating system; and the AimDK protocol, a first-party Protocol Buffers definition of the robot itself — hardware abstraction (hands, arms, audio, lights, neck, battery management, cameras, temperature, emergency stop), motion control, kinematics, force control, teleoperation and a health-and-diagnostics service. AgiBot also publishes the AgiBot World dataset, the Genie Sim simulation
  platform, and runs an online store that implements the Universal Commerce Protocol with a live hosted MCP endpoint for agent-driven purchasing.'
finops:
- has_sources: true
  method: derived
  name: AgiBot Finops
  primary_unit: robot
  service_category: ''
  slug: agibot-finops
  template: false
image: https://www.agibot.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at store.agibot.com over HTTP; 13 tools listed.
  name: AgiBot MCP Server
  slug: agibot-store
modified: '2026-08-06'
name: AgiBot
nav: Providers
network: true
overview: 'AgiBot is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Humanoid Robots, Embodied AI, and Artificial Intelligence.


  AgiBot''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 33 more developer resources.'
plans:
- name: AgiBot Plans Pricing
  plan_count: 7
  slug: agibot-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: AgiBot Rate Limits
  slug: agibot-rate-limits
scopes:
- name: AgiBot Scopes
  scope_count: 4
  slug: agibot-scopes
  summary_line: 4 scopes · authorization_code/refresh_token/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.19
      facet: regulatory
      mean: 15.1
      score: 36.4
      weight: 0.15
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.38
  coverage:
    artifact_dirs: 32
    catalog_earned: 50.0
    catalog_earned_first_party: 12.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 4.5
    contract_quality: 36.3
    developer_ergonomics: 80.8
    discoverability: 71.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 57.4
  provenance:
    conformance: derived
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agibot/agibot-2026-08-07T161032.png
security:
- kind: authentication
  name: AgiBot Authentication
  slug: agibot-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AgiBot Domain Security
  slug: agibot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AgiBot Vulnerability Disclosure
  slug: agibot-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: Bring an AgiBot robot up and move it under the AimDK protocol
  slug: agibot-robot-motion-control
  url: https://artifacts.apis.io/agibot/skills/agibot-robot-motion-control.md
- name: Buy from the AGIBOT store as an agent
  slug: agibot-store-agent-purchase
  url: https://artifacts.apis.io/agibot/skills/agibot-store-agent-purchase.md
slug: agibot
tags:
- Company
- Robotics
- Humanoid Robots
- Embodied AI
- Artificial Intelligence
- Manufacturing
- Hardware
- Middleware
- ROS 2
- gRPC
- Protocol Buffers
- Simulation
- Machine Learning
- Open Source
- MCP
- Agentic Commerce
- China
website: https://www.agibot.com/
---
