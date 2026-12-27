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
    mcp_server: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Unitree robot SDK version 2 (BSD-3-Clause), the open-source C++ SDK for programming Unitree quadruped and humanoid robots (Go2, B2, H1, G1) over CycloneDDS 0.10.2 topics and request/response services;
  name: Unitree SDK2
  slug: unitree-sdk2
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/unitreerobotics/changelog/unitreerobotics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unitreerobotics-changelog.yml
- group: agent
  href: https://artifacts.apis.io/unitreerobotics/mcp/unitreerobotics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unitreerobotics-mcp.yml
- group: other
  href: https://artifacts.apis.io/unitreerobotics/hosts/unitreerobotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unitreerobotics-hosts.yml
- group: build
  href: https://artifacts.apis.io/unitreerobotics/packages/unitreerobotics-packages.yml
  title: ''
  type: SDKs
  url: packages/unitreerobotics-packages.yml
- group: build
  href: https://artifacts.apis.io/unitreerobotics/packages/unitreerobotics-packages.yml
  title: ''
  type: Packages
  url: packages/unitreerobotics-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.unitree.com/news
- group: auth
  href: https://artifacts.apis.io/unitreerobotics/security/unitreerobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unitreerobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unitree.com/
- group: company
  title: ''
  type: About
  url: https://www.unitree.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.unitree.com/news/
- group: operate
  title: ''
  type: Support
  url: https://support.unitree.com/main/en
- group: operate
  title: ''
  type: Contact
  url: https://www.unitree.com/contact/
- group: other
  title: ''
  type: OpenSource
  url: https://www.unitree.com/opensource/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unitreerobotics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unitree.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unitree.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://security.unitree.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unitreerobotics
- group: other
  title: ''
  type: X
  url: https://x.com/UnitreeRobotics
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@unitreerobotics
created: '2026-12-24'
description: Unitree Robotics (Hangzhou Yushu Technology, 宇树科技) is a Hangzhou, China robotics company that designs, manufactures and sells high-performance quadruped robot dogs (Go2, B2, A2), humanoid robots (G1, H1, H2, R1), dexterous hands, robotic arms and 4D LiDAR for consumer, education, research and industrial use. It publishes open-source SDKs and robot software on GitHub and operates a support portal for its products.
image: https://www.unitree.com/images/c43089cbfb2a454cb2fac2f747f8aff1_256x170.jpg
layout: provider
mcp_servers:
- description: Unitree has no hosted or remote MCP server. Its official open-source skill library, unitreerobotics/unitree_robotskills ("The official skill library for Unitree robots · Plug into your agent and run")
  name: Unitree RobotSkills MCP servers (on-robot, local)
  slug: unitree-robotskills-mcp-servers-on-robot-local
modified: '2026-12-24'
name: Unitree Robotics
nav: Providers
network: true
overview: 'Unitree Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Quadruped Robots, Humanoid Robots, and Hardware.


  Unitree Robotics'' developer surface includes changelog, engineering blog, support, YouTube channel, and 16 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unitree Robotics Domain Security
  slug: unitreerobotics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: unitreerobotics
tags:
- Company
- Robotics
- Quadruped Robots
- Humanoid Robots
- Hardware
- Open Source
- SDK
- LiDAR
website: https://www.unitree.com/
---
