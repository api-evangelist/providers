---
access_model:
  confidence: high
  label: Paid · Partner-only onboarding
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - documentation
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Virtual Peaker Agentic Access
  operation_count: 47
  slug: virtual-peaker-agentic-access
  summary_line: 47 operations · 30 acting
api_count: 2
apis:
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: Command specific endpoints
  name: Virtual Peaker Commands API
  phrasing_intents:
  - id: sendCommand
    intent: Send a command to a device
    question: How do I send a command to a device through Gravity Connect?
  - id: readCommandState
    intent: Check a scheduled command's state
    question: Has the scheduled command been executed yet?
  - id: cancelCommand
    intent: Cancel a scheduled command
    question: How do I cancel a command I scheduled?
  phrasing_ops: 3
  slug: virtual-peaker-commands-api
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: Device specific endpoints
  name: Virtual Peaker Devices API
  phrasing_intents:
  - id: readDeviceDetails
    intent: Get a device's details
    question: What are the details of a device on my platform?
  - id: updateSignalSetting
    intent: Update a device signal or setting
    question: How do I change a device setting remotely?
  - id: readSignalSetting
    intent: Read a device signal or setting
    question: How do I read a signal value from a device?
  - id: modifySubscription
    intent: Enable or disable device data publishing
    question: How do I stop publishing a device's signals to Virtual Peaker?
  phrasing_ops: 4
  slug: virtual-peaker-devices-api
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: The Energy Interval Endpoint API from Virtual Peaker — 1 operation(s) for energy interval endpoint.
  name: Virtual Peaker Energy Interval Endpoint API
  phrasing_intents:
  - id: readDeviceEnergyInterval
    intent: Get energy interval data for a device
    question: How much energy has a non-thermostat device used over a time period?
  phrasing_ops: 1
  slug: virtual-peaker-energy-interval-endpoint-api
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: Virtual Peaker supports managing groups of devices, in addition to individual device control. Grouping enables utilities to target clusters of devices together in demand response events.While device t
  name: Virtual Peaker Group Management API
  phrasing_intents:
  - id: createGroup
    intent: Create a device group
    question: How do I create a group of devices to manage together?
  - id: readGroup
    intent: Get a device group's details
    question: Which devices are in a particular device group?
  - id: updateGroup
    intent: Rename or replace devices in a group
    question: Can I rename an existing device group?
  - id: deleteGroup
    intent: Delete a device group
    question: What happens to the devices in a group when I delete it?
  - id: manageGroupDevices
    intent: Add or remove devices from a group
    question: How do I add devices to an existing group?
  - id: commandOptOut
    intent: Opt devices out of a command
    question: How do I tell Gravity Connect that some devices in a group opted out of a command?
  phrasing_ops: 6
  slug: virtual-peaker-group-management-api
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: 'The OAuth device discovery flow works as follows: 1. The device owner fills out an onboarding form on Virtual Peaker''s site. 2. At the end of the form, we redirect them to the Device Partner''s OAuth a'
  name: Virtual Peaker OAuth Device Discovery (Preferred) API
  phrasing_intents:
  - id: readCurrentUserDevices
    intent: List the user's connected devices
    question: Which devices are connected to my Gravity Connect account?
  - id: readCurrentUser
    intent: Get the current user's details
    question: Who is the user signed in to Gravity Connect?
  phrasing_ops: 2
  slug: virtual-peaker-oauth-device-discovery-preferred-api
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: 'The [pairing code](./device-partner-api.html#section/Pairing-Codes) device discovery flow works as follows: 1. The device owner fills out an onboarding form on Virtual Peaker''s site. 2. At the end of '
  name: Virtual Peaker Pairing Code Device Discovery - End User App API
  phrasing_intents:
  - id: readDeviceUser
    intent: Describe the user of a device
    question: Which user is a device enrolled under?
  phrasing_ops: 1
  slug: virtual-peaker-pairing-code-device-discovery-end-user-app-api
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: 'The utility commissioned [pairing code](./device-partner-api.html#section/Pairing-Codes) flow could work as follows: 1. The device owner fills out an onboarding form on Virtual Peaker''s site. 2. The u'
  name: Virtual Peaker Pairing Code Device Discovery - Utility Commissioned Installation API
  phrasing_intents:
  - id: readDeviceUser
    intent: Find the user behind a device
    question: Which user is a new device enrolled under?
  - id: publishHouseList
    intent: Publish houses for device installation
    question: How does Virtual Peaker send the list of houses to install devices?
  phrasing_ops: 2
  slug: virtual-peaker-pairing-code-device-discovery-utility-commissioned-installation-api
- baseURL: https://partner.virtualpeaker.io/v1
  baseurl_source: declared
  description: 'All of the endpoints below allow the Device Partner to publish data to the Virtual Peaker platform, which avoids Virtual Peaker having to constantly poll the data when there haven''t been any changes. '
  name: Virtual Peaker Publishing API
  phrasing_intents:
  - id: publishSignalSetting
    intent: Publish a device signal or setting
    question: How do I report a battery signal or setting from a device back to Virtual Peaker?
  - id: publishCommand
    intent: Report a command's status
    question: How do I tell Virtual Peaker whether a scheduled command succeeded?
  - id: publishDeviceCommand
    intent: Report a grouped command for a device
    question: Can I report the status of a command that applies to a single device in a group?
  - id: publishDeviceEnrollment
    intent: Report a device's enrollment status
    question: How do I report that a device is enrolled in a program?
  - id: publishDevicePartnerDrivenEnrollment
    intent: Enroll devices through a partner
    question: How do I enroll many devices through an OEM marketplace?
  phrasing_ops: 5
  slug: virtual-peaker-publishing-api
artifact_total: 21
asyncapis:
- description: ''
  name: Virtual Peaker Gravity Connect Webhooks
  slug: virtual-peaker-gravity-connect-webhooks
collections:
- collection_type: postman
  name: Gravity Connect API
  slug: postman-virtual-peaker-gravity-connect-api
- collection_type: open
  name: Gravity Connect API (Device Partner)
  slug: open-virtual-peaker-gravity-connect-device-partner-api
- collection_type: open
  name: Gravity Connect API (Virtual Peaker)
  slug: open-virtual-peaker-gravity-connect-vpp-api
common:
- group: other
  href: https://artifacts.apis.io/virtual-peaker/capabilities/virtual-peaker-capability-edges.yml
  title: Virtual Peaker Business Capability Map
  type: CapabilityMap
  url: capabilities/virtual-peaker-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/virtual-peaker/overlays/virtual-peaker-gravity-connect-device-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/virtual-peaker-gravity-connect-device-partner-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/virtual-peaker/overlays/virtual-peaker-gravity-connect-vpp-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/virtual-peaker-gravity-connect-vpp-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/virtual-peaker/mcp/virtual-peaker-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/virtual-peaker-mcp.yml
- group: agent
  href: https://artifacts.apis.io/virtual-peaker/agentic-access/virtual-peaker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/virtual-peaker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/virtual-peaker/security/virtual-peaker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virtual-peaker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/virtual-peaker/scopes/virtual-peaker-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/virtual-peaker-scopes.yml
- group: auth
  href: https://artifacts.apis.io/virtual-peaker/authentication/virtual-peaker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virtual-peaker-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://virtual-peaker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://virtual-peaker.com/apis/
- group: docs
  title: ''
  type: APIReference
  url: https://assets.virtualpeaker.io/gravity-connect/device-partner-api.html
- group: company
  title: ''
  type: Blog
  url: https://virtual-peaker.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://virtual-peaker.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://support.virtual-peaker.com/knowledge
- group: operate
  title: ''
  type: SupportCenter
  url: https://support.virtual-peaker.com/knowledge
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/virtual-peaker
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/virtual-peaker/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://virtual-peaker.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://virtual-peaker.com/terms-of-use/
- group: operate
  title: ''
  type: ContactForm
  url: https://virtual-peaker.com/company/contact/
- group: start
  title: Device Partners — the marketing entry point for OEM integrations (the Gravity Connect references themselves are linked from nowhere on the site)
  type: PartnerPortal
  url: https://virtual-peaker.com/partners/device-partners/
- group: start
  title: ''
  type: GettingStarted
  url: https://assets.virtualpeaker.io/gravity-connect/device-partner-api.html#section/Getting-Started
- group: start
  title: Utility application sign-in (no self-serve sign-up exists)
  type: Login
  url: https://utility.virtualpeaker.io/
- group: build
  title: Gravity Connect API Postman collection — published, anonymously downloadable, 19 requests with HMAC pre-request scripts
  type: Postman
  url: https://assets.virtualpeaker.io/gravity-connect/Gravity%20Connect%20API.postman_collection.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://virtual-peaker.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/virtual-peaker/llms/virtual-peaker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virtual-peaker-llms.txt
- group: agent
  title: ''
  type: llmsTxt
  url: https://virtual-peaker.com/llms.txt
- group: design
  href: https://artifacts.apis.io/virtual-peaker/conventions/virtual-peaker-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virtual-peaker-conventions.yml
- group: design
  href: https://artifacts.apis.io/virtual-peaker/errors/virtual-peaker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/virtual-peaker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/virtual-peaker/lifecycle/virtual-peaker-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virtual-peaker-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/virtual-peaker/changelog/virtual-peaker-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/virtual-peaker-changelog.yml
- group: design
  href: https://artifacts.apis.io/virtual-peaker/conformance/virtual-peaker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virtual-peaker-conformance.yml
- group: design
  href: https://artifacts.apis.io/virtual-peaker/data-model/virtual-peaker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/virtual-peaker-data-model.yml
- group: start
  href: https://artifacts.apis.io/virtual-peaker/sandbox/virtual-peaker-sandbox.yml
  title: Partner-only development environment (partner-dev.virtualpeaker.io) — no self-serve sandbox
  type: Sandbox
  url: sandbox/virtual-peaker-sandbox.yml
- group: design
  href: https://artifacts.apis.io/virtual-peaker/asyncapi/virtual-peaker-gravity-connect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/virtual-peaker-gravity-connect-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/virtual-peaker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/virtual-peaker/packages/virtual-peaker-packages.yml
  title: No first-party SDK exists in any registry — recorded as a verified negative
  type: Packages
  url: packages/virtual-peaker-packages.yml
- group: commercial
  href: https://artifacts.apis.io/virtual-peaker/terms/virtual-peaker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virtual-peaker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virtual-peaker/privacy/virtual-peaker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virtual-peaker-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/virtual-peaker/data-license/virtual-peaker-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/virtual-peaker-data-license.yml
created: '2026-07-27'
description: 'Virtual Peaker is a Louisville, Kentucky software company selling grid-edge DERMS and virtual power plant software to United States and Canadian electric utilities — investor-owned utilities, municipal utilities, and rural electric cooperatives. Its platform is sold as three suites: Shift (grid-edge DERMS device control and demand response event dispatch), Relay (customer engagement, enrollment, and incentive processing), and Envision (demand forecasting). Virtual Peaker sits in the private DER-orchestration layer of the energy value chain, between device OEMs behind the meter and the utility back office — it is a vendor, not a utility, not a retailer, and not a data holder, so no consumer energy data right attaches to it. There is no Green Button / ESPI implementation here, no Consumer Data Right obligation, and no open market or grid data of any kind. What it does publish is its own API specification: Gravity Connect, an OpenAPI 3.0.0 contract (v2.0.6) that Virtual Peaker
  authored and openly published as a vendor-agnostic alternative to OpenADR and IEEE 2030.5 for onboarding and controlling DER devices. Gravity Connect is two-sided — the device OEM implements one half, the VPP platform implements the other — and both halves are readable anonymously as full Redoc API references. The honest posture: a real, downloadable, standards-ambitious API contract that is effectively undiscoverable (it is linked from nowhere on the marketing site) and whose credentials are partner-only, issued per utility program by emailing the Gravity Connect team. The commercial Shift API is named and sold on the marketing site but has no public documentation at all.'
image: https://assets.virtualpeaker.io/gravity-connect/assets/vp_logo.png
layout: provider
modified: '2026-07-27'
name: Virtual Peaker
nav: Providers
network: true
overview: 'Virtual Peaker publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Commands API, Devices API, Energy Interval Endpoint API, and 5 more. Tagged areas include Energy, United States, Utilities, Electricity, and Grid.


  The Virtual Peaker catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Virtual Peaker''s developer surface includes authentication, documentation, API reference, engineering blog, support, getting-started guide, changelog, and 33 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Virtual Peaker API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 1
  slug: virtual-peaker-rules
scopes:
- name: Virtual Peaker Scopes
  scope_count: 3
  slug: virtual-peaker-scopes
  summary_line: 3 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 13.2
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.65
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 53.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 12.5
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/virtual-peaker/virtual-peaker-2026-08-17T082758.png
security:
- kind: authentication
  name: Virtual Peaker Authentication
  slug: virtual-peaker-authentication
  summary_line: oauth2/hmac · 3 schemes
- kind: domain-security
  name: Virtual Peaker Domain Security
  slug: virtual-peaker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Dispatch and settle a demand response event over Gravity Connect
  slug: virtual-peaker-dispatch-demand-response-event
  url: https://artifacts.apis.io/virtual-peaker/skills/virtual-peaker-dispatch-demand-response-event.md
- name: Enroll a DER device via Gravity Connect OAuth Device Discovery
  slug: virtual-peaker-oauth-device-enrollment
  url: https://artifacts.apis.io/virtual-peaker/skills/virtual-peaker-oauth-device-enrollment.md
- name: Enroll utility-commissioned devices with Gravity Connect pairing codes
  slug: virtual-peaker-pairing-code-enrollment
  url: https://artifacts.apis.io/virtual-peaker/skills/virtual-peaker-pairing-code-enrollment.md
- name: Publish device telemetry to Virtual Peaker with HMAC signing
  slug: virtual-peaker-publish-device-telemetry
  url: https://artifacts.apis.io/virtual-peaker/skills/virtual-peaker-publish-device-telemetry.md
slug: virtual-peaker
tags:
- Energy
- United States
- Utilities
- Electricity
- Grid
- Demand Response
- DER
- DERMS
- Virtual Power Plant
- EV Charging
- Smart Thermostats
- Energy Storage
website: https://virtual-peaker.com/
---
