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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: REST API of the OpenWISP Controller module for configuration management, device provisioning, templates, VPNs and remote commands; served by each self-hosted OpenWISP instance under /api/v1/ (live Ope
  name: OpenWISP Controller API
  slug: controller
- description: REST API of the OpenWISP Users module for users, organizations, groups and authentication tokens; served by each self-hosted OpenWISP instance under /api/v1/ (live OpenAPI docs at /api/v1/docs/ on the
  name: OpenWISP Users API
  slug: users
- description: REST API of the OpenWISP RADIUS module for RADIUS accounting, captive-portal user registration and batch user creation; served by each self-hosted OpenWISP instance under /api/v1/ (live OpenAPI docs a
  name: OpenWISP RADIUS API
  slug: radius
- description: REST API of the OpenWISP Monitoring module for device metrics, checks, charts and alerts; served by each self-hosted OpenWISP instance under /api/v1/ (live OpenAPI docs at /api/v1/docs/ on the instanc
  name: OpenWISP Monitoring API
  slug: monitoring
- description: REST API of the OpenWISP Network Topology module for network topologies, nodes and links; served by each self-hosted OpenWISP instance under /api/v1/ (live OpenAPI docs at /api/v1/docs/ on the instanc
  name: OpenWISP Network Topology API
  slug: network-topology
- description: REST API of the OpenWISP Firmware Upgrader module for firmware builds, images and mass upgrade operations; served by each self-hosted OpenWISP instance under /api/v1/ (live OpenAPI docs at /api/v1/doc
  name: OpenWISP Firmware Upgrader API
  slug: firmware-upgrader
- baseURL: https://{openwisp-host}/api/v1/
  baseurl_source: declared
  description: 'OpenWISP API as documented publicly: 181 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: OpenWISP API
  slug: openwisp-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/openwisp/capabilities/openwisp-capability-edges.yml
  title: OpenWISP Business Capability Map
  type: CapabilityMap
  url: capabilities/openwisp-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/openwisp/rules/openwisp-rules.yml
  title: ''
  type: Spectral
  url: rules/openwisp-rules.yml
- group: design
  href: https://artifacts.apis.io/openwisp/json-ld/openwisp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openwisp-context.jsonld
- group: design
  href: https://artifacts.apis.io/openwisp/vocabulary/openwisp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openwisp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openwisp/data-model/openwisp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openwisp-data-model.yml
- group: design
  href: https://artifacts.apis.io/openwisp/conventions/openwisp-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openwisp-conventions.yml
- group: auth
  href: https://artifacts.apis.io/openwisp/authentication/openwisp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openwisp-authentication.yml
- group: design
  href: https://artifacts.apis.io/openwisp/conformance/openwisp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openwisp-conformance.yml
- group: other
  href: https://artifacts.apis.io/openwisp/hosts/openwisp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openwisp-hosts.yml
- group: build
  href: https://artifacts.apis.io/openwisp/packages/openwisp-packages.yml
  title: ''
  type: SDKs
  url: packages/openwisp-packages.yml
- group: build
  href: https://artifacts.apis.io/openwisp/packages/openwisp-packages.yml
  title: ''
  type: Packages
  url: packages/openwisp-packages.yml
- group: auth
  href: https://artifacts.apis.io/openwisp/security/openwisp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwisp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openwisp.org/
- group: docs
  title: ''
  type: Documentation
  url: https://openwisp.io/docs/stable/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openwisp
- group: operate
  title: ''
  type: Support
  url: https://openwisp.org/support/
- group: company
  title: ''
  type: Blog
  url: https://openwisp.org/blog/
created: '2026-11-24'
description: OpenWISP is an open source network management system for OpenWrt and other routers and access points, built as modular Django applications (controller, monitoring, network topology, RADIUS, firmware upgrader, users). Each self-hosted OpenWISP instance exposes a Django REST Framework API under /api/v1/ with live OpenAPI documentation at /api/v1/docs/, authenticated with a user bearer token.
json_schemas:
- name: GetApiV1FreeradiusAccountingResponse
  property_count: 25
  slug: openwisp-get-api-v1-freeradius-accounting-response
- name: GetApiV1MonitoringDevicePkResponse
  property_count: 4
  slug: openwisp-get-api-v1-monitoring-device-pk-response
- name: PostApiV1ControllerDeviceDeviceidCommandRequest
  property_count: 3
  slug: openwisp-post-api-v1-controller-device-deviceid-command-request
- name: PostApiV1FirmwareUpgraderBuildIdUpgradeRequest
  property_count: 2
  slug: openwisp-post-api-v1-firmware-upgrader-build-id-upgrade-request
- name: PostApiV1UsersPasswordResetConfirmRequest
  property_count: 4
  slug: openwisp-post-api-v1-users-password-reset-confirm-request
- name: PostApiV1UsersUserPasswordChangeRequest
  property_count: 3
  slug: openwisp-post-api-v1-users-user-password-change-request
jsonld:
- class_count: 25
  name: Openwisp Context
  property_count: 58
  slug: openwisp-context
layout: provider
modified: '2026-11-24'
name: OpenWISP
nav: Providers
network: true
overview: 'OpenWISP is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Network Management, Open Source, OpenWrt, and RADIUS.


  The OpenWISP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OpenWISP''s developer surface includes authentication, documentation, support, engineering blog, and 13 more developer resources.'
plans:
- name: OpenWISP Plans Pricing
  plan_count: 0
  slug: openwisp-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: OpenWISP Rate Limits
  slug: openwisp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: OpenWISP API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 4
  slug: openwisp-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 24.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.69
  coverage:
    artifact_dirs: 23
    catalog_earned: 63.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenWISP Authentication
  slug: openwisp-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: OpenWISP Domain Security
  slug: openwisp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: openwisp
tags:
- Company
- Network Management
- Open Source
- OpenWrt
- RADIUS
- Wi-Fi
- IoT
- Self-Hosted
website: https://openwisp.org/
---
