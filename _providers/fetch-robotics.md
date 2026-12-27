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
api_count: 1
apis:
- description: Fetch Robotics provides autonomous mobile robot control via ROS interfaces; no public HTTP API is documented.
  name: Fetch Robotics API
  slug: fetch-robotics-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/fetch-robotics/hosts/fetch-robotics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fetch-robotics-hosts.yml
- group: build
  href: https://artifacts.apis.io/fetch-robotics/integrations/fetch-robotics-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fetch-robotics-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fetch-robotics/vendors/fetch-robotics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fetch-robotics-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://skild.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fetchrobotics
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/fetchrobotics
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/fetchrobotics/docs
- group: build
  href: https://artifacts.apis.io/fetch-robotics/packages/fetch-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/fetch-robotics-packages.yml
- group: build
  href: https://artifacts.apis.io/fetch-robotics/packages/fetch-robotics-packages.yml
  title: ''
  type: SDKs
  url: packages/fetch-robotics-packages.yml
- group: design
  href: https://artifacts.apis.io/fetch-robotics/conformance/fetch-robotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fetch-robotics-conformance.yml
- group: design
  href: https://artifacts.apis.io/fetch-robotics/lifecycle/fetch-robotics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fetch-robotics-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/fetch-robotics/security/fetch-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fetch-robotics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fetch-robotics/well-known/fetch-robotics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fetch-robotics-well-known.yml
coverage:
  checked: '2026-12-20'
  detail: 'Marked dead 2026-12-20: fetchrobotics.com redirects to skild.ai, a different company; Fetch Robotics was acquired by Zebra Technologies in 2021.'
  evidence:
  - status: redirects to https://skild.ai
    url: https://fetchrobotics.com
  reason: defunct
  state: none
created: '2026-07-17'
description: Fetch Robotics is a provider of autonomous mobile robots (AMRs) for the manufacturing, distribution, and fulfillment industries, enabling customers to optimize warehouse and material-handling workflows through robotic automation. Its Fetch and Freight robots are programmed through a ROS (Robot Operating System) interface — standard ROS topics, services, and actions conforming to ROS Enhancement Proposals (REPs) — rather than an HTTP/REST API, and the first-party client, driver, and simulation libraries are published as open source in the fetchrobotics GitHub organization. Fetch Robotics was acquired by Zebra Technologies in August 2021 for approximately $290M; fetchrobotics.com now redirects to Zebra and the autonomous-mobile-robot product line is being wound down (2025-2026), though the open-source ROS packages remain available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fetch-robotics.png
layout: provider
modified: '2026-07-19'
name: Fetch Robotics
nav: Providers
network: true
overview: 'Fetch Robotics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Autonomous Mobile Robots, Warehouse Automation, and ROS.


  Fetch Robotics'' developer surface includes documentation and 12 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 11.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fetch-robotics/fetch-robotics-2026-07-25T214404.png
security:
- kind: domain-security
  name: Fetch Robotics Domain Security
  slug: fetch-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fetch-robotics
tags:
- Company
- Robotics
- Autonomous Mobile Robots
- Warehouse Automation
- ROS
- Robot Operating System
- Material Handling
- Manufacturing
- Fulfillment
- Open Source
website: https://skild.ai
---
