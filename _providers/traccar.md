---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 5
  name: Traccar Agentic Access
  operation_count: 124
  slug: traccar-agentic-access
  summary_line: 124 operations · 62 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Computed attributes management
  name: Traccar Attributes API
  slug: traccar-attributes-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Audit log access
  name: Traccar Audit API
  slug: traccar-audit-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Calendar management
  name: Traccar Calendars API
  slug: traccar-calendars-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Sending commands to devices and stored command management
  name: Traccar Commands API
  slug: traccar-commands-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Device management
  name: Traccar Devices API
  slug: traccar-devices-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Drivers management
  name: Traccar Drivers API
  slug: traccar-drivers-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Retrieving event information
  name: Traccar Events API
  slug: traccar-events-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Geofence management
  name: Traccar Geofences API
  slug: traccar-geofences-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Group management
  name: Traccar Groups API
  slug: traccar-groups-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Checking server health status
  name: Traccar Health API
  slug: traccar-health-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Maintenance management
  name: Traccar Maintenance API
  slug: traccar-maintenance-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: User notifications management
  name: Traccar Notifications API
  slug: traccar-notifications-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Order management
  name: Traccar Orders API
  slug: traccar-orders-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Password reset flow
  name: Traccar Password API
  slug: traccar-password-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: User permissions and other object linking
  name: Traccar Permissions API
  slug: traccar-permissions-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Retrieving raw location information
  name: Traccar Positions API
  slug: traccar-positions-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Reports generation
  name: Traccar Reports API
  slug: traccar-reports-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Server information
  name: Traccar Server API
  slug: traccar-server-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: User session management
  name: Traccar Session API
  slug: traccar-session-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Share devices and groups
  name: Traccar Share API
  slug: traccar-share-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Retrieving server statistics
  name: Traccar Statistics API
  slug: traccar-statistics-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: Live video streaming
  name: Traccar Stream API
  slug: traccar-stream-api
- baseURL: https://demo.traccar.org/api
  baseurl_source: declared
  description: User management
  name: Traccar Users API
  slug: traccar-users-api
artifact_total: 40
common:
- group: other
  href: https://artifacts.apis.io/traccar/capabilities/traccar-capability-edges.yml
  title: Traccar Business Capability Map
  type: CapabilityMap
  url: capabilities/traccar-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/traccar/agentic-access/traccar-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/traccar-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/traccar/plans/traccar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/traccar-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/traccar/rules/traccar-rules.yml
  title: ''
  type: Spectral
  url: rules/traccar-rules.yml
- group: design
  href: https://artifacts.apis.io/traccar/json-ld/traccar-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/traccar-context.jsonld
- group: design
  href: https://artifacts.apis.io/traccar/vocabulary/traccar-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/traccar-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/traccar/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/traccar/data-model/traccar-data-model.yml
  title: ''
  type: DataModel
  url: data-model/traccar-data-model.yml
- group: design
  href: https://artifacts.apis.io/traccar/errors/traccar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/traccar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/traccar/conformance/traccar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/traccar-conformance.yml
- group: agent
  href: https://artifacts.apis.io/traccar/well-known/traccar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traccar-well-known.yml
- group: other
  href: https://artifacts.apis.io/traccar/hosts/traccar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/traccar-hosts.yml
- group: build
  href: https://artifacts.apis.io/traccar/packages/traccar-packages.yml
  title: ''
  type: SDKs
  url: packages/traccar-packages.yml
- group: build
  href: https://artifacts.apis.io/traccar/packages/traccar-packages.yml
  title: ''
  type: Packages
  url: packages/traccar-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.traccar.org/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.traccar.org/quick-start/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.traccar.org/blog/category/releases/
- group: docs
  title: ''
  type: APIReference
  url: https://www.traccar.org/api-reference/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traccar
- group: auth
  href: https://artifacts.apis.io/traccar/authentication/traccar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/traccar-authentication.yml
- group: auth
  href: https://artifacts.apis.io/traccar/security/traccar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traccar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traccar.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.traccar.org/documentation/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.traccar.org/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.traccar.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.traccar.org/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.traccar.org/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.traccar.org/support/
created: '2026-11-15'
description: Traccar provides a free and open source GPS tracking platform that enables users to monitor and manage devices in real time. The system supports self‑hosting on Windows, Linux, or cloud environments, as well as managed hosting services. It offers a web interface, mobile apps, and extensive device compatibility, allowing businesses and individuals to track assets, receive alerts, generate reports, and integrate with other systems via APIs.
image: https://www.traccar.org/images/social-preview.jpg
json_schemas:
- name: Device
  property_count: 13
  slug: traccar-device
- name: Permission
  property_count: 10
  slug: traccar-permission
- name: Position
  property_count: 17
  slug: traccar-position
- name: ReportTrips
  property_count: 18
  slug: traccar-report-trips
- name: Server
  property_count: 19
  slug: traccar-server
- name: User
  property_count: 21
  slug: traccar-user
jsonld:
- class_count: 28
  name: Traccar Context
  property_count: 115
  slug: traccar-context
layout: provider
modified: '2026-11-15'
name: Traccar
nav: Providers
network: true
overview: 'Traccar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Attributes API, Audit API, Calendars API, and 20 more. Tagged areas include GPS Tracking, Open-source software, and Managed Hosting.


  The Traccar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Traccar''s developer surface includes getting-started guide, changelog, API reference, authentication, documentation, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Traccar Plans Pricing
  plan_count: 2
  slug: traccar-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Traccar API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 8
  slug: traccar-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.82
  coverage:
    artifact_dirs: 24
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 55.2
    discoverability: 57.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Traccar Authentication
  slug: traccar-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Traccar Domain Security
  slug: traccar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: traccar-create-and-fetch-device
  slug: traccar-create-and-fetch-device
  url: https://artifacts.apis.io/traccar/skills/traccar-create-and-fetch-device.md
- name: traccar-create-order
  slug: traccar-create-order
  url: https://artifacts.apis.io/traccar/skills/traccar-create-order.md
- name: traccar-create-user
  slug: traccar-create-user
  url: https://artifacts.apis.io/traccar/skills/traccar-create-user.md
- name: traccar-geofence-create-and-retrieve
  slug: traccar-geofence-create-and-retrieve
  url: https://artifacts.apis.io/traccar/skills/traccar-geofence-create-and-retrieve.md
- name: traccar-notify-create-and-test
  slug: traccar-notify-create-and-test
  url: https://artifacts.apis.io/traccar/skills/traccar-notify-create-and-test.md
slug: traccar
tags:
- GPS Tracking
- Open-source software
- Managed Hosting
website: https://traccar.org/
---
