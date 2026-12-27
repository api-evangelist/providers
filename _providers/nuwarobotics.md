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
- group: agent
  href: https://artifacts.apis.io/nuwarobotics/llms/nuwarobotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nuwarobotics-llms.txt
- group: other
  href: https://artifacts.apis.io/nuwarobotics/hosts/nuwarobotics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuwarobotics-hosts.yml
- group: build
  href: https://artifacts.apis.io/nuwarobotics/packages/nuwarobotics-packages.yml
  title: ''
  type: SDKs
  url: packages/nuwarobotics-packages.yml
- group: build
  href: https://artifacts.apis.io/nuwarobotics/packages/nuwarobotics-packages.yml
  title: ''
  type: Packages
  url: packages/nuwarobotics-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nuwarobotics.com/zh-hant/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.nuwarobotics.com/zh-hant/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nuwarobotics.com/zh-hant/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://support.nuwarobotics.com/zh-hant/docs/biztools/plans/
- group: company
  title: ''
  type: Newsroom
  url: https://www.nuwarobotics.com/zh-hant/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.nuwarobotics.com/zh-hant/team/
- group: docs
  title: ''
  type: Documentation
  url: https://support.nuwarobotics.com/zh-hant/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.nuwarobotics.com/en/developers/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.nuwarobotics.com/zh-hant/docs/biztools/quizeditor/setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nuwarobotics
- group: auth
  href: https://artifacts.apis.io/nuwarobotics/security/nuwarobotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuwarobotics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nuwarobotics.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal page returns errors and appears to be JavaScript‑rendered without a static API spec.
  evidence:
  - status: error
    url: https://www.nuwarobotics.com/zh-hant/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: NUWA Robotics Corp. designs and manufactures AI-enabled service and industrial robots for a variety of applications, including hospitality, logistics, education, and manufacturing. The company provides developer resources, SDKs, and APIs to integrate robot control, telemetry, and AI capabilities into custom solutions. Founded in Taiwan, NUWA Robotics focuses on advancing human‑robot interaction and delivering scalable robotic platforms for enterprises and developers worldwide.
image: https://www.nuwarobotics.com/wp-content/uploads/2020/11/NuwaOfficialWeb_Logo_150.png
layout: provider
modified: '2026-12-17'
name: Nuwarobotics
nav: Providers
network: true
overview: 'Nuwarobotics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Service Robots, and ODM/OEM.


  Nuwarobotics'' developer surface includes support, pricing, documentation, getting-started guide, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nuwarobotics Domain Security
  slug: nuwarobotics-domain-security
  summary_line: TLSv1.2 · DMARC
slug: nuwarobotics
tags:
- Robotics
- Service Robots
- ODM/OEM
website: https://www.nuwarobotics.com
---
