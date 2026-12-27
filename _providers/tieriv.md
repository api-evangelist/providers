---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: TIER IV Agentic Access
  operation_count: 19
  slug: tieriv-agentic-access
  summary_line: 19 operations · 6 acting
api_count: 1
apis:
- description: gRPC API (package OtaClientV2) for OTAClient, TIER IV's over-the-air software update client for vehicle ECUs, published as a .proto in the tier4/otaclient-api GitHub repository. It is a device-local s
  name: TIER IV OTAClient API
  slug: otaclient-api
- description: 'gRPC API of the OTAClient IoT logging server, which receives logs from otaclient and uploads them to AWS CloudWatch, published as a .proto in the tier4/otaclient-iot-logging-server GitHub repository. '
  name: TIER IV OTAClient IoT Logging Server API
  slug: otaclient-iot-logging-server
- description: gRPC APIs (packages drs.module.v1 and drs.ros2bridge.v1) for TIER IV's DRS - module service management, monitoring and system control, plus a ROS 2 bridge for recording and sensing - published as .pro
  name: TIER IV DRS API
  slug: drs-api
- baseURL: https://fms.web.auto/api/v1
  baseurl_source: declared
  description: '### Overview This API allows you to retrieve routes and places in environments. Before using this API, map data must have been registered in the environment by the administrator.'
  name: TIER IV FMS Map API
  slug: tieriv-fms-map-api-api
- baseURL: https://fms.web.auto/api/v1
  baseurl_source: declared
  description: '### Overview The project has environments, vehicles and area maps. This API allows you to retrieve and configure the project''s environment settings. ### What''s environment The environment is your serv'
  name: TIER IV FMS Project API
  slug: tieriv-fms-project-api-api
- baseURL: https://fms.web.auto/api/v1
  baseurl_source: declared
  description: '#### Overview This API allows you to schedule self-driving vehicles. #### About schedules A schedule represents a series of activities carried out by a vehicle, which is created by one request. #### A'
  name: TIER IV FMS Schedule API
  slug: tieriv-fms-schedule-api-api
- baseURL: https://fms.web.auto/api/v1
  baseurl_source: declared
  description: '### Overview This API allows you to access information of vehicles belonging to the project. The vehicle must have been created and registered in the project in advance by an administrator.'
  name: TIER IV FMS Vehicle API
  slug: tieriv-fms-vehicle-api-api
- baseURL: https://fms.web.auto/api/v1
  baseurl_source: declared
  description: '### Overview By using the WebSocket protocol, data such as vehicle movement information can be efficiently acquired in real time. If you want to detect changes in the data in real time, we recommend u'
  name: TIER IV FMS WebSocket API
  slug: tieriv-fms-websocket-api-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/tieriv/agentic-access/tieriv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tieriv-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tieriv/rate-limits/tieriv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tieriv-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tieriv/rules/tieriv-rules.yml
  title: ''
  type: Spectral
  url: rules/tieriv-rules.yml
- group: design
  href: https://artifacts.apis.io/tieriv/json-ld/tieriv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tieriv-context.jsonld
- group: design
  href: https://artifacts.apis.io/tieriv/vocabulary/tieriv-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tieriv-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tieriv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tieriv/data-model/tieriv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tieriv-data-model.yml
- group: build
  href: https://artifacts.apis.io/tieriv/cli/tieriv-cli.yml
  title: ''
  type: CLI
  url: cli/tieriv-cli.yml
- group: operate
  href: https://artifacts.apis.io/tieriv/changelog/tieriv-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tieriv-changelog.yml
- group: design
  href: https://artifacts.apis.io/tieriv/conventions/tieriv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tieriv-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tieriv/authentication/tieriv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tieriv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tieriv/scopes/tieriv-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tieriv-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.web.auto/user-manuals/service-status/introduction
- group: design
  href: https://artifacts.apis.io/tieriv/lifecycle/tieriv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tieriv-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tieriv/errors/tieriv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tieriv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tieriv/conformance/tieriv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tieriv-conformance.yml
- group: other
  href: https://artifacts.apis.io/tieriv/overlays/tieriv-fms-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tieriv-fms-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tieriv/hosts/tieriv-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tieriv-hosts.yml
- group: other
  href: https://artifacts.apis.io/tieriv/vendors/tieriv-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tieriv-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.web.auto/user-manuals/tier-iv-account/quick-start/
- group: company
  title: ''
  type: Website
  url: https://tier4.co.jp/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.tier4.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.web.auto/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pilot.auto/
- group: company
  title: ''
  type: Blog
  url: https://tier4.co.jp/en/updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tier4
- group: operate
  title: ''
  type: Support
  url: https://tier4.co.jp/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tier4.co.jp/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tier4.co.jp/en/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/tier_iv_global
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tier-iv-inc/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC_rY-0gjUuzeqSWakSOUblg
- group: company
  title: ''
  type: Careers
  url: https://careers.tier4.jp/
- group: auth
  href: https://artifacts.apis.io/tieriv/security/tieriv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tieriv-domain-security.yml
created: '2026-12-23'
description: TIER IV, Inc. (株式会社ティアフォー) is a Japanese autonomous driving technology company and a leading developer of Autoware, the open-source software stack for self-driving vehicles. It offers products and services built around Autoware, including Pilot.Auto (autonomous driving software reference designs), Web.Auto (a cloud DevOps platform for developing and operating autonomous vehicles), and Edge.Auto (sensing and edge computing), with developer documentation published for Web.Auto and Pilot.Auto and access managed through the TIER IV Portal and TIER IV Account.
image: https://tier4.co.jp/hubfs/ogp.jpg
json_schemas:
- name: ActiveSchedule
  property_count: 16
  slug: tieriv-active-schedule
- name: requestProjectSchedule
  property_count: 5
  slug: tieriv-request-project-schedule
- name: requestVehicleSchedule
  property_count: 5
  slug: tieriv-request-vehicle-schedule
- name: Schedule
  property_count: 17
  slug: tieriv-schedule
- name: VehicleList
  property_count: 2
  slug: tieriv-vehicle-list
- name: Vehicle
  property_count: 10
  slug: tieriv-vehicle
jsonld:
- class_count: 74
  name: Tieriv Context
  property_count: 75
  slug: tieriv-context
layout: provider
modified: '2026-12-25'
name: TIER IV
nav: Providers
network: true
overview: 'TIER IV publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including FMS Map API, FMS Project API, FMS Schedule API, and 5 more. Tagged areas include Company, Autonomous Driving, Automotive, Mobility, and Open Source.


  The TIER IV catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TIER IV''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, engineering blog, support, and 27 more developer resources.'
plans:
- name: TIER IV Plans Pricing
  plan_count: 0
  slug: tieriv-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: TIER IV Rate Limits
  slug: tieriv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: TIER IV API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 7
  slug: tieriv-rules
scopes:
- name: TIER IV Scopes
  scope_count: 20
  slug: tieriv-scopes
  summary_line: 20 scopes
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.38
  coverage:
    artifact_dirs: 29
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 59.9
    discoverability: 57.1
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TIER IV Authentication
  slug: tieriv-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TIER IV Domain Security
  slug: tieriv-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: dispatch-a-vehicle-schedule
  slug: tieriv-dispatch-a-vehicle-schedule
  url: https://artifacts.apis.io/tieriv/skills/tieriv-dispatch-a-vehicle-schedule.md
- name: monitor-fleet-vehicles
  slug: tieriv-monitor-fleet-vehicles
  url: https://artifacts.apis.io/tieriv/skills/tieriv-monitor-fleet-vehicles.md
- name: operate-a-vehicle
  slug: tieriv-operate-a-vehicle
  url: https://artifacts.apis.io/tieriv/skills/tieriv-operate-a-vehicle.md
slug: tieriv
tags:
- Company
- Autonomous Driving
- Automotive
- Mobility
- Open Source
- Autoware
- Robotics
- Japan
website: https://tier4.co.jp/en/
---
