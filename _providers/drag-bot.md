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
  url: https://www.dragandbot.com/en/home
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.dragandbot.com/development/introduction.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.dragandbot.com/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dragandbot
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dragandbot.com/en/data_privacy
- group: auth
  href: https://artifacts.apis.io/drag-bot/security/drag-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drag-bot-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/drag-bot/llms/drag-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drag-bot-llms.txt
- group: other
  href: https://artifacts.apis.io/drag-bot/privacy/drag-bot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/drag-bot-privacy-policy.yml
created: '2026-07-17'
description: drag&bot is a web-based industrial robotics software platform for the intuitive setup, programming, and operation of industrial robots without prior robotics or coding skills. Founded in Stuttgart in 2016 and acquired by KEBA in 2021, it lets production workers assemble robot programs by dragging and dropping reusable Function Blocks. The platform is built on ROS (Robot Operating System), making it vendor-neutral across robot brands such as KUKA, ABB, Universal Robots, FANUC, Denso, Kinova, and Aubo, as well as a wide range of grippers and peripheral tools. Developers extend the platform with Python/JSON Function Blocks and ROS-based Components (hardware drivers), and integrate with factory equipment over Modbus TCP/IP and MQTT. drag&bot has been integrated into KEBA's Kemro X automation platform. Its programmatic surface is exposed as ROS services, topics, and messages rather than a public REST/HTTP API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/drag-bot.png
layout: provider
modified: '2026-07-18'
name: Drag Bot
nav: Providers
network: true
overview: 'Drag Bot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Industrial Automation, ROS, and Manufacturing.


  Drag Bot''s developer surface includes documentation and 7 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/drag-bot/drag-bot-2026-07-25T212341.png
security:
- kind: domain-security
  name: Drag Bot Domain Security
  slug: drag-bot-domain-security
  summary_line: no transport/DNS hardening detected
slug: drag-bot
tags:
- Company
- Robotics
- Industrial Automation
- ROS
- Manufacturing
- Robot Programming
- No-Code
- Industrial Tech
- KEBA
website: https://www.dragandbot.com/en/home
---
