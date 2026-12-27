---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
  score: 34.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Access groups API from ButterflyMX — 6 operation(s) for access groups.
  name: ButterflyMX Access groups API
  phrasing_intents:
  - id: postV4AccessGroupsByIdTenants
    intent: Add tenants to an access group
    question: How do I give tenants access to an access group?
  - id: deleteV4AccessGroupsByIdTenantsBulkDestroy
    intent: Remove tenants from an access group
    question: How do I revoke tenants' access to an access group?
  - id: postV4AccessGroupsByIdUnits
    intent: Add units to an access group
    question: How do I grant access to specific units in an access group?
  - id: deleteV4AccessGroupsByIdUnitsBulkDestroy
    intent: Remove units from an access group
    question: How do I revoke unit access to an access group?
  - id: getV4AccessGroups
    intent: List access groups
    question: Which access groups exist for a building?
  - id: getV4AccessGroupsById
    intent: Show an access group
    question: What tenants and units are in a given access group?
  phrasing_ops: 6
  slug: butterflymx-access-groups-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Access Logs API from ButterflyMX — 2 operation(s) for access logs.
  name: ButterflyMX Access Logs API
  phrasing_intents:
  - id: getV4BuildingsByBuildingIdAccessLogs
    intent: List a building's access logs
    question: Who entered or exited a building recently?
  - id: getV4BuildingsByBuildingIdAccessLogsById
    intent: Get one access log
    question: What happened in a specific access log entry?
  phrasing_ops: 2
  slug: butterflymx-access-logs-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Access Points API from ButterflyMX — 3 operation(s) for access points.
  name: ButterflyMX Access Points API
  phrasing_intents:
  - id: getV4AccessPoints
    intent: List access points
    question: Which doors, gates or entrances are set up as access points?
  - id: getV4AccessPointsById
    intent: Get an access point
    question: What are the details of one access point?
  - id: getV4AccessPointsByIdSchedules
    intent: List an access point's schedules
    question: When can the current user use a given access point?
  phrasing_ops: 3
  slug: butterflymx-access-points-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Access Tools API from ButterflyMX — 5 operation(s) for access tools.
  name: ButterflyMX Access Tools API
  phrasing_intents:
  - id: postV4AccessToolsPins
    intent: Create a PIN access tool
    question: How do I let a resident use a PIN to open the door?
  - id: putV4AccessToolsPinsById
    intent: Change a PIN access tool
    question: Can I change the PIN on an access tool?
  - id: postV4AccessToolsRfidTags
    intent: Create an RFID tag access tool
    question: How do I issue an RFID keycard or keyfob?
  - id: getV4AccessTools
    intent: List access tools
    question: Which PINs and RFID tags give permanent access to the building?
  - id: getV4AccessToolsById
    intent: Show an access tool
    question: What type and code does a specific access tool have?
  - id: deleteV4AccessToolsById
    intent: Delete an access tool
    question: How do I revoke someone's PIN or RFID tag?
  phrasing_ops: 6
  slug: butterflymx-access-tools-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Building Integrations API from ButterflyMX — 2 operation(s) for building integrations.
  name: ButterflyMX Building Integrations API
  phrasing_intents:
  - id: getV4BuildingsByBuildingIdIntegrations
    intent: List integrations for a building
    question: Which integrations are connected to a building?
  - id: postV4BuildingsByBuildingIdIntegrations
    intent: Connect an integration to a building
    question: How do I connect a new integration to a building?
  - id: getV4BuildingsByBuildingIdIntegrationsById
    intent: Get one integration on a building
    question: What are the details of a single integration on a building?
  - id: putV4BuildingsByBuildingIdIntegrationsById
    intent: Update an integration on a building
    question: How do I change an existing integration on a building?
  - id: deleteV4BuildingsByBuildingIdIntegrationsById
    intent: Disconnect an integration from a building
    question: How do I disconnect an integration from a building?
  phrasing_ops: 5
  slug: butterflymx-building-integrations-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Buildings API from ButterflyMX — 3 operation(s) for buildings.
  name: ButterflyMX Buildings API
  phrasing_intents:
  - id: getV4Buildings
    intent: List buildings
    question: Which buildings exist in ButterflyMX?
  - id: getV4BuildingsById
    intent: Get a building
    question: What are the details of one building?
  - id: getV4BuildingsByIdCapabilities
    intent: List a building's capabilities
    question: What does a building support, like video or intercom?
  phrasing_ops: 3
  slug: butterflymx-buildings-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Calls API from ButterflyMX — 2 operation(s) for calls.
  name: ButterflyMX Calls API
  phrasing_intents:
  - id: getV4BuildingsByBuildingIdCalls
    intent: List a building's call logs
    question: How do I see who has been calling into a building?
  - id: getV4BuildingsByBuildingIdCallsById
    intent: Get one call log entry
    question: How do I look up a single call log entry?
  phrasing_ops: 2
  slug: butterflymx-calls-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Devices API from ButterflyMX — 2 operation(s) for devices.
  name: ButterflyMX Devices API
  phrasing_intents:
  - id: getV4Devices
    intent: List access control devices
    question: Which door controllers are installed in a building?
  - id: getV4DevicesById
    intent: Get an access control device
    question: What type and status does one device have?
  phrasing_ops: 2
  slug: butterflymx-devices-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Door Release Requests API from ButterflyMX — 1 operation(s) for door release requests.
  name: ButterflyMX Door Release Requests API
  phrasing_intents:
  - id: postV4DoorReleaseRequests
    intent: Request a door to open
    question: How do I open a door or access point with a request?
  phrasing_ops: 1
  slug: butterflymx-door-release-requests-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Keychains API from ButterflyMX — 6 operation(s) for keychains.
  name: ButterflyMX Keychains API
  phrasing_intents:
  - id: postV4KeychainsCustom
    intent: Create a custom keychain
    question: How do I create a custom keychain that grants access for a set start and end date?
  - id: postV4KeychainsDeliveryPass
    intent: Create a delivery pass keychain
    question: How do I create a keychain that issues a delivery pass?
  - id: postV4KeychainsOneTime
    intent: Create a one-time keychain
    question: How do I create a keychain that grants access for just one visit?
  - id: postV4KeychainsRecurring
    intent: Create a recurring keychain
    question: How do I create a keychain that grants access on a recurring schedule?
  - id: getV4Keychains
    intent: List virtual keychains
    question: Which virtual keychains are granted access to my buildings?
  - id: getV4KeychainsById
    intent: Show a keychain
    question: What are the settings of a specific keychain?
  - id: deleteV4KeychainsById
    intent: Delete a keychain
    question: How do I revoke a keychain permanently?
  phrasing_ops: 7
  slug: butterflymx-keychains-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Tenant Integrations API from ButterflyMX — 2 operation(s) for tenant integrations.
  name: ButterflyMX Tenant Integrations API
  phrasing_intents:
  - id: getV4TenantsByTenantIdIntegrations
    intent: List a tenant's integrations
    question: Which integrations are connected to my tenant?
  - id: postV4TenantsByTenantIdIntegrations
    intent: Create an integration for a tenant
    question: How do I connect a new integration to my tenant?
  - id: getV4TenantsByTenantIdIntegrationsById
    intent: Get one integration on a tenant
    question: What are the details of a specific integration on my tenant?
  - id: putV4TenantsByTenantIdIntegrationsById
    intent: Update an integration on a tenant
    question: How do I change the settings of an existing integration on my tenant?
  - id: deleteV4TenantsByTenantIdIntegrationsById
    intent: Delete an integration from a tenant
    question: How do I disconnect an integration from my tenant?
  phrasing_ops: 5
  slug: butterflymx-tenant-integrations-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Tenants API from ButterflyMX — 3 operation(s) for tenants.
  name: ButterflyMX Tenants API
  phrasing_intents:
  - id: postV4TenantsByTenantIdResendConfirmation
    intent: Resend a tenant's invitation email
    question: How do I send a new invite email to a tenant who never opened the first one?
  - id: getV4Tenants
    intent: List residents in a building
    question: Who are the residents living in a building?
  - id: postV4Tenants
    intent: Create a tenant
    question: How do I add a new resident to a building?
  - id: getV4TenantsById
    intent: Get a tenant
    question: What access tools and virtual keys does a specific tenant have?
  - id: putV4TenantsById
    intent: Update a tenant
    question: How do I change a tenant's name or unit?
  - id: deleteV4TenantsById
    intent: Delete a tenant
    question: How do I remove a resident from a building?
  phrasing_ops: 6
  slug: butterflymx-tenants-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Units API from ButterflyMX — 4 operation(s) for units.
  name: ButterflyMX Units API
  phrasing_intents:
  - id: postV4BuildingsByBuildingIdUnits
    intent: Create a unit in a building
    question: How do I add a new unit to a building?
  - id: putV4BuildingsByBuildingIdUnitsById
    intent: Update an existing unit
    question: How do I change the details of a unit I already created?
  - id: deleteV4BuildingsByBuildingIdUnitsById
    intent: Delete a unit
    question: How do I remove a unit from a building?
  - id: getV4Units
    intent: List units in buildings
    question: Which units are in a particular building?
  - id: getV4UnitsById
    intent: Get a unit
    question: What are the details of one unit?
  phrasing_ops: 5
  slug: butterflymx-units-api
- baseURL: https://api.butterflymx.com
  baseurl_source: declared
  description: The Virtual Keys API from ButterflyMX — 2 operation(s) for virtual keys.
  name: ButterflyMX Virtual Keys API
  phrasing_intents:
  - id: getV4VirtualKeys
    intent: List virtual keys
    question: Which guest virtual keys have been issued?
  - id: postV4VirtualKeys
    intent: Issue a guest virtual key
    question: How do I give a guest temporary access to a building?
  - id: getV4VirtualKeysById
    intent: Get a virtual key
    question: What are the details of one virtual key?
  - id: deleteV4VirtualKeysById
    intent: Revoke a virtual key
    question: How do I revoke a guest's temporary access?
  phrasing_ops: 4
  slug: butterflymx-virtual-keys-api
artifact_total: 40
asyncapis:
- description: ''
  name: Butterflymx Webhooks
  slug: butterflymx-webhooks
collections:
- collection_type: open
  name: ButterflyMX Access groups API
  slug: open-butterflymx-access-groups-api
- collection_type: open
  name: ButterflyMX Access Logs API
  slug: open-butterflymx-access-logs-api
- collection_type: open
  name: ButterflyMX Access Points API
  slug: open-butterflymx-access-points-api
- collection_type: open
  name: ButterflyMX Access Tools API
  slug: open-butterflymx-access-tools-api
- collection_type: open
  name: ButterflyMX Building Integrations API
  slug: open-butterflymx-building-integrations-api
- collection_type: open
  name: ButterflyMX Buildings API
  slug: open-butterflymx-buildings-api
- collection_type: open
  name: ButterflyMX Calls API
  slug: open-butterflymx-calls-api
- collection_type: open
  name: ButterflyMX Devices API
  slug: open-butterflymx-devices-api
- collection_type: open
  name: ButterflyMX Door Release Requests API
  slug: open-butterflymx-door-release-requests-api
- collection_type: open
  name: ButterflyMX Keychains API
  slug: open-butterflymx-keychains-api
- collection_type: open
  name: ButterflyMX Tenant Integrations API
  slug: open-butterflymx-tenant-integrations-api
- collection_type: open
  name: ButterflyMX Tenants API
  slug: open-butterflymx-tenants-api
- collection_type: open
  name: ButterflyMX Units API
  slug: open-butterflymx-units-api
- collection_type: open
  name: ButterflyMX Virtual Keys API
  slug: open-butterflymx-virtual-keys-api
common:
- group: commercial
  href: https://artifacts.apis.io/butterflymx/plans/butterflymx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/butterflymx-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/butterflymx/capabilities/butterflymx-capability-edges.yml
  title: ButterflyMX Business Capability Map
  type: CapabilityMap
  url: capabilities/butterflymx-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/butterflymx/mcp/butterflymx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/butterflymx-mcp.yml
- group: other
  href: https://artifacts.apis.io/butterflymx/overlays/butterflymx-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/butterflymx-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://butterflymx.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.butterflymx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.butterflymx.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.butterflymx.com/reference/get_v4-buildings-1
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.butterflymx.com/docs/getting-started-in-the-sandbox
- group: operate
  title: ''
  type: Support
  url: https://help.butterflymx.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://butterflymx.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runslikebutter
- group: commercial
  title: ''
  type: Pricing
  url: https://butterflymx.com/cost/
- group: start
  title: ''
  type: Login
  url: https://accounts.butterflymx.com/login/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://butterflymx.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://butterflymx.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.butterflymx.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.butterflymx.com/changelog
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.butterflymx.com/
- group: agent
  href: https://artifacts.apis.io/butterflymx/llms/butterflymx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/butterflymx-llms.txt
- group: agent
  href: https://artifacts.apis.io/butterflymx/well-known/butterflymx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/butterflymx-well-known.yml
- group: auth
  href: https://artifacts.apis.io/butterflymx/authentication/butterflymx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/butterflymx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/butterflymx/scopes/butterflymx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/butterflymx-scopes.yml
- group: design
  href: https://artifacts.apis.io/butterflymx/conventions/butterflymx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/butterflymx-conventions.yml
- group: design
  href: https://artifacts.apis.io/butterflymx/errors/butterflymx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/butterflymx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/butterflymx/lifecycle/butterflymx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/butterflymx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/butterflymx/conformance/butterflymx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/butterflymx-conformance.yml
- group: auth
  href: https://artifacts.apis.io/butterflymx/security/butterflymx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/butterflymx-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/butterflymx/security/butterflymx-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/butterflymx-trust-center.yml
- group: build
  href: https://artifacts.apis.io/butterflymx/packages/butterflymx-packages.yml
  title: ''
  type: Packages
  url: packages/butterflymx-packages.yml
- group: build
  href: https://artifacts.apis.io/butterflymx/packages/butterflymx-packages.yml
  title: ''
  type: SDKs
  url: packages/butterflymx-packages.yml
- group: design
  href: https://artifacts.apis.io/butterflymx/data-model/butterflymx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/butterflymx-data-model.yml
- group: design
  href: https://artifacts.apis.io/butterflymx/asyncapi/butterflymx-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/butterflymx-webhooks.yml
- group: start
  href: https://artifacts.apis.io/butterflymx/sandbox/butterflymx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/butterflymx-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/butterflymx/changelog/butterflymx-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/butterflymx-changelog.yml
- group: agent
  href: https://artifacts.apis.io/butterflymx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/butterflymx/terms/butterflymx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/butterflymx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/butterflymx/privacy/butterflymx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/butterflymx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/butterflymx/compliance/butterflymx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/butterflymx-compliance.yml
- group: other
  href: https://artifacts.apis.io/butterflymx/eligibility/butterflymx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/butterflymx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/butterflymx/ai-preferences/butterflymx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/butterflymx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/butterflymx/data-license/butterflymx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/butterflymx-data-license.yml
created: '2026-08-08'
description: 'ButterflyMX is a property-access technology company whose smart video intercoms, keypads, smart locks, elevator controls, vehicle-access readers, package rooms and front-desk stations are installed in more than 20,000 multifamily, commercial, gated-community, student-housing and senior-living buildings. Its public ButterflyMX API (v4) exposes the same access-control core to partners and property-technology platforms: buildings, units, tenants, access points, devices, access groups, permanent access tools (PINs and RFID tags), keychains and virtual keys for visitor passes, door-release requests for programmatic swipe-to-open, and access and video-call logs. Real-time delivery is handled by building- and tenant-scoped webhook integrations, and native iOS and Android SDKs add in-app video-call handling on top of the REST surface. Authorization is OAuth 2.0 authorization-code, issued by an OpenID-Connect-discoverable authorization server at accounts.butterflymx.com, with a full
  sandbox replica for pre-production testing.'
finops:
- has_sources: true
  method: derived
  name: ButterflyMX Finops
  primary_unit: device
  service_category: ''
  slug: butterflymx-finops
  template: false
image: https://butterflymx.com/wp-content/uploads/2023/10/gated-community-intercom.webp
layout: provider
modified: '2026-08-08'
name: ButterflyMX
nav: Providers
network: true
overview: 'ButterflyMX publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Access groups API, Access Logs API, Access Points API, and 11 more. Tagged areas include Access Control, Physical Access, Smart Intercom, PropTech, and Property Management.


  The ButterflyMX catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ButterflyMX''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 35 more developer resources.'
plans:
- name: ButterflyMX Plans Pricing
  plan_count: 5
  slug: butterflymx-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: ButterflyMX API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 6
  slug: butterflymx-rules
scopes:
- name: ButterflyMX Scopes
  scope_count: 6
  slug: butterflymx-scopes
  summary_line: 6 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.4
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 55.2
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 56.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/butterflymx/butterflymx-2026-08-17T080748.png
security:
- kind: authentication
  name: ButterflyMX Authentication
  slug: butterflymx-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: ButterflyMX Domain Security
  slug: butterflymx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ButterflyMX Trust Center
  slug: butterflymx-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Issue a ButterflyMX visitor pass
  slug: butterflymx-issue-visitor-pass
  url: https://artifacts.apis.io/butterflymx/skills/butterflymx-issue-visitor-pass.md
- name: Manage ButterflyMX resident access credentials
  slug: butterflymx-manage-resident-access
  url: https://artifacts.apis.io/butterflymx/skills/butterflymx-manage-resident-access.md
- name: Open a ButterflyMX door programmatically
  slug: butterflymx-open-a-door
  url: https://artifacts.apis.io/butterflymx/skills/butterflymx-open-a-door.md
- name: Subscribe to ButterflyMX access and call events
  slug: butterflymx-subscribe-to-events
  url: https://artifacts.apis.io/butterflymx/skills/butterflymx-subscribe-to-events.md
slug: butterflymx
tags:
- Access Control
- Physical Access
- Smart Intercom
- PropTech
- Property Management
- Multifamily
- Building Automation
- Visitor Management
- IoT
- Smart Locks
- OAuth
- Webhook
- Authentication
website: https://butterflymx.com/
---
