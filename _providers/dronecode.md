---
access_model:
  confidence: high
  label: Free and open source · no account, no key, no quota
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  - license
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: PX4 is the open source flight control firmware the Dronecode Foundation stewards — the software running on the vehicle that MAVLink and MAVSDK talk to. It exposes no network API of its own; its progra
  name: PX4 Autopilot
  slug: dronecode-api
- description: MAVSDK is the Dronecode Foundation's programmable interface to any MAVLink vehicle, and the only surface in the estate with a full machine-readable contract. 38 protobuf services and 387 RPCs cover ar
  name: MAVSDK gRPC API
  slug: mavsdk
- description: MAVLink is the message-level interoperability standard for drones, and the Dronecode Foundation publishes it. The contract is the dialect XML — 19 files including common.xml, standard.xml, minimal.xml
  name: MAVLink Protocol
  slug: mavlink
- description: 'The public WordPress REST API (wp-json) of the Dronecode Foundation website at dronecode.org: the route index of the site''s content management system, catalogued as one site surface rather than as sep'
  name: Dronecode Foundation Website (WordPress REST)
  slug: dronecode-org-website-wordpress-rest
artifact_total: 19
common:
- group: company
  title: ''
  type: Website
  url: https://www.dronecode.org/
- group: start
  title: Dronecode Projects
  type: DeveloperPortal
  url: https://dronecode.org/projects/
- group: docs
  title: PX4 User and Developer Guide
  type: Documentation
  url: https://docs.px4.io/
- group: docs
  title: MAVSDK API Reference
  type: APIReference
  url: https://mavsdk.mavlink.io/main/en/cpp/api_reference/index.html
- group: start
  title: MAVSDK Python Quickstart
  type: Quickstart
  url: https://mavsdk.mavlink.io/main/en/python/quickstart.html
- group: operate
  title: Dronecode Forum
  type: Support
  url: https://discuss.px4.io/
- group: operate
  title: Dronecode mailing lists
  type: Community
  url: https://lists.dronecode.org/groups
- group: company
  title: ''
  type: Blog
  url: https://dronecode.org/feed/
- group: build
  title: Dronecode Foundation GitHub
  type: GitHubOrg
  url: https://github.com/Dronecode
- group: build
  title: MAVLink / MAVSDK / QGroundControl GitHub
  type: GitHubOrganization
  url: https://github.com/mavlink
- group: build
  title: PX4 GitHub organisation
  type: GitHubRepository
  url: https://github.com/PX4
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dronecode-foundation
- group: commercial
  title: Dronecode membership
  type: Pricing
  url: https://dronecode.org/membership/
- group: start
  title: Dronecode Forum signup
  type: SignUp
  url: https://discuss.px4.io/signup
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://dronecode.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dronecode.org/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/dronecode/plans/dronecode-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dronecode-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dronecode/rate-limits/dronecode-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dronecode-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dronecode/finops/dronecode-finops.yml
  title: ''
  type: FinOps
  url: finops/dronecode-finops.yml
- group: auth
  href: https://artifacts.apis.io/dronecode/security/dronecode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dronecode-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dronecode/security/dronecode-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dronecode-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dronecode/security/dronecode-vulnerability-disclosure.yml
  title: PX4 security policy
  type: Security
  url: security/dronecode-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/dronecode/packages/dronecode-packages.yml
  title: ''
  type: Packages
  url: packages/dronecode-packages.yml
- group: build
  href: https://artifacts.apis.io/dronecode/packages/dronecode-packages.yml
  title: First-party MAVSDK clients
  type: SDKs
  url: packages/dronecode-packages.yml
- group: other
  href: https://artifacts.apis.io/dronecode/grpc/_index.yml
  title: MAVSDK protobuf contract
  type: Protobuf
  url: grpc/_index.yml
- group: design
  href: https://artifacts.apis.io/dronecode/errors/dronecode-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dronecode-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dronecode/data-model/dronecode-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dronecode-data-model.yml
- group: design
  href: https://artifacts.apis.io/dronecode/conventions/dronecode-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dronecode-conventions.yml
- group: design
  href: https://artifacts.apis.io/dronecode/conformance/dronecode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dronecode-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dronecode/authentication/dronecode-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dronecode-authentication.yml
- group: design
  href: https://artifacts.apis.io/dronecode/lifecycle/dronecode-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dronecode-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dronecode/lifecycle/dronecode-lifecycle.yml
  title: MAVLink deprecation mechanism
  type: Deprecation
  url: lifecycle/dronecode-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dronecode/changelog/dronecode-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dronecode-changelog.yml
- group: start
  href: https://artifacts.apis.io/dronecode/sandbox/dronecode-sandbox.yml
  title: PX4 SITL
  type: Sandbox
  url: sandbox/dronecode-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/dronecode/mcp/dronecode-mcp.yml
  title: MCP candidate (no server published)
  type: MCPServer
  url: mcp/dronecode-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dronecode/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dronecode/llms/dronecode-llms.txt
  title: dronecode.org llms.txt
  type: LLMsTxt
  url: llms/dronecode-llms.txt
- group: agent
  href: https://artifacts.apis.io/dronecode/well-known/dronecode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dronecode-well-known.yml
- group: other
  href: https://artifacts.apis.io/dronecode/well-known/dronecode-api-catalog.json
  title: RFC 9727 api-catalog
  type: APICatalog
  url: well-known/dronecode-api-catalog.json
- group: commercial
  href: https://artifacts.apis.io/dronecode/terms/dronecode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dronecode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dronecode/privacy/dronecode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dronecode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dronecode/eligibility/dronecode-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dronecode-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.dronecode.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dronecode.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: 'The Dronecode Foundation is a vendor-neutral Linux Foundation collaborative project and the home of the open source flight stack the drone industry runs on: PX4 Autopilot, the MAVLink communication protocol, MAVSDK, QGroundControl and the Pixhawk hardware standards. Its machine-readable surface is a gRPC one — MAVSDK-Proto publishes 38 protobuf services and 387 RPCs covering arming, takeoff, missions, geofencing, telemetry, camera, gimbal and parameter control — alongside the MAVLink dialect XML and the component-metadata JSON Schemas that define how vehicles describe themselves. Nothing is hosted: the consumer runs mavsdk_server themselves, and every contract, SDK and firmware is free and open source.'
finops:
- has_sources: true
  method: derived
  name: Dronecode Foundation Finops
  primary_unit: ''
  service_category: ''
  slug: dronecode-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dronecode.png
json_schemas:
- name: Dronecode Mavlink Component Metadata Actuators.Schema
  property_count: 6
  slug: dronecode-mavlink-component-metadata-actuators.schema
- name: Dronecode Mavlink Component Metadata General.Schema
  property_count: 6
  slug: dronecode-mavlink-component-metadata-general.schema
- name: Dronecode Mavlink Component Metadata Parameter.Schema
  property_count: 3
  slug: dronecode-mavlink-component-metadata-parameter.schema
- name: Dronecode Mavlink Component Metadata Peripherals.Schema
  property_count: 2
  slug: dronecode-mavlink-component-metadata-peripherals.schema
- name: Dronecode Mavlink Component Metadata Translation.Schema
  property_count: 1
  slug: dronecode-mavlink-component-metadata-translation.schema
layout: provider
mcp_servers:
- description: Derived candidate tool list. Dronecode publishes no MCP server — deployment.mode is none.
  name: MCP candidate (no server published)
  slug: mcp-candidate-no-server-published
modified: '2026-09-06'
name: Dronecode Foundation
nav: Providers
network: true
overview: 'Dronecode Foundation is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Drones, UAV, Robotics, MAVLink, and PX4.


  Dronecode Foundation''s developer surface includes documentation, API reference, quickstart, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Dronecode Foundation Plans Pricing
  plan_count: 0
  slug: dronecode-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Dronecode Foundation Rate Limits
  slug: dronecode-rate-limits
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 46.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.08
  coverage:
    artifact_dirs: 30
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 4.5
    contract_quality: 42.9
    developer_ergonomics: 71.5
    discoverability: 71.4
    operational_transparency: 35.7
  previous_composite: 49.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dronecode/dronecode-2026-06-20T180242.png
security:
- kind: authentication
  name: Dronecode Foundation Authentication
  slug: dronecode-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Dronecode Foundation Domain Security
  slug: dronecode-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dronecode Foundation Vulnerability Disclosure
  slug: dronecode-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 3
skills:
- name: dronecode-preflight-arm-takeoff-land
  slug: dronecode-preflight-arm-takeoff-land
  url: https://artifacts.apis.io/dronecode/skills/dronecode-preflight-arm-takeoff-land.md
- name: dronecode-stream-telemetry
  slug: dronecode-stream-telemetry
  url: https://artifacts.apis.io/dronecode/skills/dronecode-stream-telemetry.md
- name: dronecode-upload-and-run-mission
  slug: dronecode-upload-and-run-mission
  url: https://artifacts.apis.io/dronecode/skills/dronecode-upload-and-run-mission.md
slug: dronecode
tags:
- Drones
- UAV
- Robotics
- MAVLink
- PX4
- Autopilot
- Aerial Robotics
- gRPC
- Open Source
- Linux Foundation
website: https://www.dronecode.org/
---
