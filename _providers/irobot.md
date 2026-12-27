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
  href: https://artifacts.apis.io/irobot/security/irobot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/irobot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.irobot.com
- group: company
  title: ''
  type: About
  url: https://about.irobot.com
- group: other
  title: ''
  type: Products
  url: https://www.irobot.com/en_US/roomba.html
- group: operate
  title: ''
  type: Support
  url: https://homesupport.irobot.com
- group: docs
  title: ''
  type: OpenAPIStatement
  url: https://homesupport.irobot.com/app/answers/detail/a_id/9840/~/open-api-availability-for-a-wi-fi-connected-roomba
- group: company
  title: ''
  type: Blog
  url: https://blog.irobot.com
- group: company
  title: ''
  type: Newsroom
  url: https://media.irobot.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.irobot.com
- group: company
  title: ''
  type: Careers
  url: https://careers.irobot.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/iRobot
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/iRobot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/irobot-corporation
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/iRobotCorporation
created: '2026-05-25'
description: iRobot Corporation is a Bedford, Massachusetts consumer robotics company best known for the Roomba robot vacuum and the Braava and Braava jet robot mop product lines. Founded in 1990 by MIT roboticists, iRobot pioneered the home cleaning robot category and has sold tens of millions of units worldwide. Its current portfolio includes the Roomba Max, Roomba Plus, and Roomba 100/200 series vacuums and combo (vacuum + mop) models, along with AutoWash and AutoEmpty docks, the iRobot Home App for scheduling and mapping, and a cleaning accessories and trade-in program. The proposed acquisition by Amazon was abandoned in January 2024 after regulatory pushback from the European Commission, after which iRobot underwent a major restructuring and layoffs. iRobot's revenue model is direct robot and accessory sales plus recurring consumables; it does not publish a public developer API, SDK, or OpenAPI specification, and its homesupport documentation explicitly notes that Wi-Fi connected Roombas
  do not have an open API. A community of unofficial reverse-engineered libraries (dorita980, rest980, pyirobot) exists but is not endorsed by iRobot.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/irobot.png
layout: provider
modified: '2026-05-25'
name: iRobot
nav: Providers
network: true
overview: 'iRobot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Consumer Robotics, Home Robotics, Robot Vacuums, and Robot Mops.


  iRobot''s developer surface includes support, engineering blog, GitHub presence, YouTube channel, and 10 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 7.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.42
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/irobot/irobot-2026-06-20T183613.png
security:
- kind: domain-security
  name: iRobot Domain Security
  slug: irobot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: irobot
tags:
- Robotics
- Consumer Robotics
- Home Robotics
- Robot Vacuums
- Robot Mops
- Roomba
- Braava
- Smart Home
- IoT
- Connected Devices
- Hardware
- Cleaning
website: https://www.irobot.com
---
