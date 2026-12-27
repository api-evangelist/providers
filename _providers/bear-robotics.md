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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Bear Robotics Agentic Access
  operation_count: 23
  slug: bear-robotics-agentic-access
  summary_line: 23 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The on-robot gRPC service for direct local control of a Bear robot, used where the cloud is not in the path. 23 RPCs covering drive/twist commands, odometry, battery and robot status, missions, settin
  name: Bear Base API
  slug: bear-base-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: Carti-specific operations
  name: Bear Robotics Carti API
  slug: bear-robotics-carti-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: Fleet-level operations
  name: Bear Robotics Fleet Management API
  slug: bear-robotics-fleet-management-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: Low-level endpoints for robot pose and localization
  name: Bear Robotics Localization & Navigation API
  slug: bear-robotics-localization-navigation-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: Operations for fetching and setting location and map settings
  name: Bear Robotics Locations & Maps API
  slug: bear-robotics-locations-maps-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: Basic mission-related operations
  name: Bear Robotics Mission API
  slug: bear-robotics-mission-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: Queries for real-time robot status data
  name: Bear Robotics Robot Status API
  slug: bear-robotics-robot-status-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: System-level operations and Queries for static robot configurations
  name: Bear Robotics Robot System API
  slug: bear-robotics-robot-system-api
- baseURL: https://api.bearrobotics.ai
  baseurl_source: declared
  description: Servi-specific operations
  name: Bear Robotics Servi API
  slug: bear-robotics-servi-api
artifact_total: 27
asyncapis:
- description: ''
  name: Bear Robotics Webhooks
  slug: bear-robotics-webhooks
collections:
- collection_type: open
  name: Bear Cloud Carti API
  slug: open-bear-robotics-carti-api
- collection_type: open
  name: API Collection
  slug: open-bear-robotics-cloud-v1-3-postman-collection
- collection_type: open
  name: Bear Cloud Fleet Management API
  slug: open-bear-robotics-fleet-management-api
- collection_type: open
  name: Bear Cloud Localization & Navigation API
  slug: open-bear-robotics-localization-navigation-api
- collection_type: open
  name: Bear Cloud Locations & Maps API
  slug: open-bear-robotics-locations-maps-api
- collection_type: open
  name: Bear Cloud Mission API
  slug: open-bear-robotics-mission-api
- collection_type: open
  name: Bear Cloud Robot Status API
  slug: open-bear-robotics-robot-status-api
- collection_type: open
  name: Bear Cloud Robot System API
  slug: open-bear-robotics-robot-system-api
- collection_type: open
  name: Bear Cloud Servi API
  slug: open-bear-robotics-servi-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bearrobotics.ai/blog?format=rss
- group: agent
  href: https://artifacts.apis.io/bear-robotics/mcp/bear-robotics-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bear-robotics-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.bearrobotics.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.api.bearrobotics.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.api.bearrobotics.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.api.bearrobotics.ai/v1.3/resources/RestAPI/
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.api.bearrobotics.ai/guides/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bearrobotics-public
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/44195110/2sBXwto8ex
- group: company
  title: ''
  type: Blog
  url: https://www.bearrobotics.ai/blog
- group: start
  title: ''
  type: Login
  url: https://universe.bearrobotics.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bearrobotics.ai/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bearrobotics.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bear-robotics/authentication/bear-robotics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bear-robotics-authentication.yml
- group: design
  href: https://artifacts.apis.io/bear-robotics/conventions/bear-robotics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bear-robotics-conventions.yml
- group: design
  href: https://artifacts.apis.io/bear-robotics/errors/bear-robotics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bear-robotics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bear-robotics/lifecycle/bear-robotics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bear-robotics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bear-robotics/lifecycle/bear-robotics-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bear-robotics-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bear-robotics/changelog/bear-robotics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bear-robotics-changelog.yml
- group: design
  href: https://artifacts.apis.io/bear-robotics/conformance/bear-robotics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bear-robotics-conformance.yml
- group: design
  href: https://artifacts.apis.io/bear-robotics/data-model/bear-robotics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bear-robotics-data-model.yml
- group: build
  href: https://artifacts.apis.io/bear-robotics/packages/bear-robotics-packages.yml
  title: ''
  type: Packages
  url: packages/bear-robotics-packages.yml
- group: build
  href: https://artifacts.apis.io/bear-robotics/packages/bear-robotics-packages.yml
  title: ''
  type: SDKs
  url: packages/bear-robotics-packages.yml
- group: other
  href: https://artifacts.apis.io/bear-robotics/grpc/v1/bear-robotics-services-cloud-api_service.proto
  title: ''
  type: Protobuf
  url: grpc/v1/bear-robotics-services-cloud-api_service.proto
- group: other
  href: https://artifacts.apis.io/bear-robotics/overlays/bear-robotics-cloud-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bear-robotics-cloud-overlay.yaml
- group: design
  href: https://artifacts.apis.io/bear-robotics/asyncapi/bear-robotics-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bear-robotics-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bear-robotics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/bear-robotics/llms/bear-robotics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bear-robotics-llms.txt
- group: agent
  href: https://artifacts.apis.io/bear-robotics/agentic-access/bear-robotics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bear-robotics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bear-robotics/security/bear-robotics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bear-robotics-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bear-robotics/terms/bear-robotics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bear-robotics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bear-robotics/privacy/bear-robotics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bear-robotics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bear-robotics/eligibility/bear-robotics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bear-robotics-eligibility.yml
created: '2026-08-06'
description: 'Bear Robotics builds AI-driven autonomous mobile robots for hospitality and service environments — the Servi family (Servi, Servi Plus, Servi Q, Servi Clean) for restaurants, senior living, hotels and hospitals, the Carti cargo line for warehouses and factories, and Kinisi — all managed through the Bear Universe cloud fleet platform. Founded in 2017 by former Google engineer John Ha, headquartered in Redwood City, California, and now majority-owned by LG Electronics. Bear publishes a genuinely open, gRPC-first third-party developer surface: the Bear Cloud API (39 RPCs, 27 unary and 12 server-streaming) for creating missions, streaming robot state and managing fleets, plus an on-robot Bear Base API for direct local control. The Protobuf definitions are published under MPL-2.0 in a public GitHub organization, an OpenAPI 3.0.3 document covers the transcoded REST projection, and v1.3 added outbound webhooks. API keys are issued through an account manager rather than self-serve
  signup.'
image: http://static1.squarespace.com/static/652cbb3fb1f91809d4610dc0/t/6a3dc3f863ff8c5ce8254bd0/1782432760376/og-bear-robotics-default.webp?format=1500w
layout: provider
modified: '2026-10-06'
name: Bear Robotics
nav: Providers
network: true
overview: 'Bear Robotics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Carti API, Fleet Management API, Localization & Navigation API, and 6 more. Tagged areas include Robotics, Autonomous Mobile Robots, Fleet Management, Hospitality, and Food Service.


  The Bear Robotics catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bear Robotics'' developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, changelog, and 27 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Bear Robotics API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 5
  slug: bear-robotics-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.04
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 61.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bear-robotics/bear-robotics-2026-08-07T162236.png
security:
- kind: authentication
  name: Bear Robotics Authentication
  slug: bear-robotics-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bear Robotics Domain Security
  slug: bear-robotics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Dispatch a Servi delivery mission
  slug: bear-robotics-dispatch-delivery-mission
  url: https://artifacts.apis.io/bear-robotics/skills/bear-robotics-dispatch-delivery-mission.md
- name: Manage maps and locations
  slug: bear-robotics-manage-maps-and-locations
  url: https://artifacts.apis.io/bear-robotics/skills/bear-robotics-manage-maps-and-locations.md
- name: Monitor fleet health
  slug: bear-robotics-monitor-fleet-health
  url: https://artifacts.apis.io/bear-robotics/skills/bear-robotics-monitor-fleet-health.md
- name: Receive robot events by webhook
  slug: bear-robotics-receive-robot-events
  url: https://artifacts.apis.io/bear-robotics/skills/bear-robotics-receive-robot-events.md
slug: bear-robotics
tags:
- Robotics
- Autonomous Mobile Robots
- Fleet Management
- Hospitality
- Food Service
- Logistics
- gRPC
- Protobuf
- Webhook
- IoT
- Company
website: https://www.bearrobotics.ai/
---
