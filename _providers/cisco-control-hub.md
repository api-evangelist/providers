---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 1
  name: Cisco Control Hub Agentic Access
  operation_count: 166
  slug: cisco-control-hub-agentic-access
  summary_line: 166 operations · 70 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Devices API from Cisco Control Hub — 1 operation(s) for devices.
  name: Cisco Control Hub Devices API
  slug: cisco-control-hub-devices-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Licenses API from Cisco Control Hub — 2 operation(s) for licenses.
  name: Cisco Control Hub Licenses API
  slug: cisco-control-hub-licenses-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Locations API from Cisco Control Hub — 2 operation(s) for locations.
  name: Cisco Control Hub Locations API
  slug: cisco-control-hub-locations-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Organizations API from Cisco Control Hub — 2 operation(s) for organizations.
  name: Cisco Control Hub Organizations API
  slug: cisco-control-hub-organizations-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The People API from Cisco Control Hub — 2 operation(s) for people.
  name: Cisco Control Hub People API
  slug: cisco-control-hub-people-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Workspaces API from Cisco Control Hub — 1 operation(s) for workspaces.
  name: Cisco Control Hub Workspaces API
  slug: cisco-control-hub-workspaces-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: The Admin Audit Events API from Cisco Control Hub — 1 operation(s) for admin audit events.
  name: Cisco Control Hub Admin Audit Events API
  slug: cisco-control-hub-admin-audit-events-api
- baseURL: https://webexapis.com/v1
  baseurl_source: declared
  description: Cisco's published Webex Admin OpenAPI (webex/webex-openapi-specs, public-spec/webex-admin.json) — 149 operations behind Control Hub administration, including people, groups, SCIM 2 users and groups, o
  name: Webex Admin API
  slug: cisco-control-hub-webex-admin-api
artifact_total: 35
asyncapis:
- description: ''
  name: Cisco Control Hub Webhooks
  slug: cisco-control-hub-webhooks
collections:
- collection_type: open
  name: Cisco Webex Control Hub Admin AdminAuditEvents API
  slug: open-cisco-control-hub-adminauditevents-api
- collection_type: open
  name: Cisco Webex Control Hub Admin AdminAuditEvents Devices API
  slug: open-cisco-control-hub-devices-api
- collection_type: open
  name: Cisco Webex Control Hub Admin AdminAuditEvents Licenses API
  slug: open-cisco-control-hub-licenses-api
- collection_type: open
  name: Cisco Webex Control Hub Admin AdminAuditEvents Locations API
  slug: open-cisco-control-hub-locations-api
- collection_type: open
  name: Cisco Webex Control Hub Admin AdminAuditEvents Organizations API
  slug: open-cisco-control-hub-organizations-api
- collection_type: open
  name: Cisco Webex Control Hub Admin AdminAuditEvents People API
  slug: open-cisco-control-hub-people-api
- collection_type: open
  name: Cisco Webex Control Hub Admin AdminAuditEvents Workspaces API
  slug: open-cisco-control-hub-workspaces-api
- collection_type: open
  name: Cisco Webex Control Hub Admin API
  slug: open-cisco-control-hub
common:
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/rules/cisco-control-hub-rules.yml
  title: ''
  type: Spectral
  url: rules/cisco-control-hub-rules.yml
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/json-ld/cisco-control-hub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cisco-control-hub-context.jsonld
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/vocabulary/cisco-control-hub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cisco-control-hub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/asyncapi/cisco-control-hub-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cisco-control-hub-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/data-model/cisco-control-hub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-control-hub-data-model.yml
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/conventions/cisco-control-hub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-control-hub-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.webex.com/docs/api/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.webex.com/
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/lifecycle/cisco-control-hub-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-control-hub-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/errors/cisco-control-hub-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-control-hub-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/errors/cisco-control-hub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-control-hub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-control-hub/conformance/cisco-control-hub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-control-hub-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cisco-control-hub/llms/cisco-control-hub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-control-hub-llms.txt
- group: other
  href: https://artifacts.apis.io/cisco-control-hub/hosts/cisco-control-hub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-control-hub-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-control-hub/vendors/cisco-control-hub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-control-hub-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/
- group: auth
  href: https://artifacts.apis.io/cisco-control-hub/scopes/cisco-control-hub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cisco-control-hub-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-control-hub/plans/cisco-control-hub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-control-hub-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-control-hub/rate-limits/cisco-control-hub-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-control-hub-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-control-hub/finops/cisco-control-hub-finops.yml
  title: ''
  type: FinOps
  url: finops/cisco-control-hub-finops.yml
- group: other
  href: https://artifacts.apis.io/cisco-control-hub/capabilities/cisco-control-hub-capability-edges.yml
  title: Cisco Control Hub Business Capability Map
  type: CapabilityMap
  url: capabilities/cisco-control-hub-capability-edges.yml
- group: other
  title: Webex
  type: ParentCompany
  url: https://apis.io/providers/webex/
- group: agent
  href: https://artifacts.apis.io/cisco-control-hub/agentic-access/cisco-control-hub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cisco-control-hub-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cisco-control-hub/security/cisco-control-hub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-control-hub-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cisco-control-hub/authentication/cisco-control-hub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-control-hub-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.webex.com/feed/
- group: company
  title: ''
  type: Website
  url: https://help.webex.com/en-us/landing/ld-n100f0u-ControlHub/Control-Hub
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.webex.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.webex.com/admin/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://developer.webex.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.webex.com/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/webex
- group: start
  title: ''
  type: Login
  url: https://admin.webex.com/
created: '2024-01-01'
description: Cisco Control Hub is the administration console for Webex services. Programmatic access is delivered through the Webex Admin and adjacent REST APIs at webexapis.com — covering people, organizations, locations, workspaces, devices, licenses, calling configuration, audit events, and analytics reports. Authentication uses OAuth 2.0 access tokens or service-app tokens scoped to the organization.
finops:
- has_sources: false
  method: generated
  name: Cisco Control Hub Finops
  primary_unit: request
  service_category: API
  slug: cisco-control-hub-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco-control-hub.png
json_schemas:
- name: AdminAuditEvent
  property_count: 6
  slug: cisco-control-hub-admin-audit-event
- name: Event
  property_count: 8
  slug: cisco-control-hub-event
- name: GetUserResponse
  property_count: 22
  slug: cisco-control-hub-get-user-response
- name: Location
  property_count: 6
  slug: cisco-control-hub-location
- name: Organization
  property_count: 7
  slug: cisco-control-hub-organization
- name: Person
  property_count: 18
  slug: cisco-control-hub-person
- name: PostUser
  property_count: 20
  slug: cisco-control-hub-post-user
- name: PutUser
  property_count: 19
  slug: cisco-control-hub-put-user
- name: RecordingObjectWithDirectDownloadLinks
  property_count: 19
  slug: cisco-control-hub-recording-object-with-direct-download-links
jsonld:
- class_count: 0
  name: Cisco Control Hub Context
  property_count: 7
  slug: cisco-control-hub-context
layout: provider
modified: '2026-11-25'
name: Cisco Control Hub
nav: Providers
network: true
overview: 'Cisco Control Hub publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Devices API, Licenses API, Locations API, and 5 more. Tagged areas include Administration, Calling, Collaboration, Communications, and Device Management.


  The Cisco Control Hub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cisco Control Hub''s developer surface includes documentation, authentication, engineering blog, getting-started guide, support, and 28 more developer resources.'
plans:
- name: Cisco Control Hub Plans Pricing
  plan_count: 3
  slug: cisco-control-hub-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Cisco Control Hub Rate Limits
  slug: cisco-control-hub-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Cisco Control Hub API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: cisco-control-hub-rules
scopes:
- name: Cisco Control Hub Scopes
  scope_count: 1
  slug: cisco-control-hub-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.78
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cisco-control-hub/cisco-control-hub-2026-06-20T174357.png
security:
- kind: authentication
  name: Cisco Control Hub Authentication
  slug: cisco-control-hub-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cisco Control Hub Domain Security
  slug: cisco-control-hub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cisco-control-hub
tags:
- Administration
- Calling
- Collaboration
- Communications
- Device Management
- Identity and Access Management
- Licenses
- Reporting
- Webex
website: https://help.webex.com/en-us/landing/ld-n100f0u-ControlHub/Control-Hub
---
