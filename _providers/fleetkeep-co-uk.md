---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Fleetkeep Agentic Access
  operation_count: 103
  slug: fleetkeep-co-uk-agentic-access
  summary_line: 103 operations · 49 acting
api_count: 1
apis:
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Read the authorised user's Fleetkeep profile and approved driver guidance.
  name: Fleetkeep Account API
  slug: fleetkeep-co-uk-account-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Save maintenance-derived booking requests. Garage email is a separate confirmed action.
  name: Fleetkeep Bookings API
  slug: fleetkeep-co-uk-bookings-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Charging Prices API from Fleetkeep — 1 operation(s) for charging prices.
  name: Fleetkeep Charging Prices API
  slug: fleetkeep-co-uk-charging-prices-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Costs API from Fleetkeep — 1 operation(s) for costs.
  name: Fleetkeep Costs API
  slug: fleetkeep-co-uk-costs-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Report and complete defects while preserving defect history.
  name: Fleetkeep Defects API
  slug: fleetkeep-co-uk-defects-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Driver Workspace API from Fleetkeep — 3 operation(s) for driver workspace.
  name: Fleetkeep Driver Workspace API
  slug: fleetkeep-co-uk-driver-workspace-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Drivers API from Fleetkeep — 2 operation(s) for drivers.
  name: Fleetkeep Drivers API
  slug: fleetkeep-co-uk-drivers-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Manage installed equipment, accounts and preserved lifecycle history.
  name: Fleetkeep Equipment API
  slug: fleetkeep-co-uk-equipment-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Download private no-store account and fleet spreadsheet exports.
  name: Fleetkeep Exports API
  slug: fleetkeep-co-uk-exports-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Fuel Economy API from Fleetkeep — 2 operation(s) for fuel economy.
  name: Fleetkeep Fuel Economy API
  slug: fleetkeep-co-uk-fuel-economy-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Fuel Prices API from Fleetkeep — 1 operation(s) for fuel prices.
  name: Fleetkeep Fuel Prices API
  slug: fleetkeep-co-uk-fuel-prices-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Preview and explicitly confirm fleet spreadsheet imports.
  name: Fleetkeep Imports API
  slug: fleetkeep-co-uk-imports-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Jobs API from Fleetkeep — 2 operation(s) for jobs.
  name: Fleetkeep Jobs API
  slug: fleetkeep-co-uk-jobs-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Manage maintenance tasks while preserving completed history.
  name: Fleetkeep Maintenance API
  slug: fleetkeep-co-uk-maintenance-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Public Charging Prices API from Fleetkeep — 1 operation(s) for public charging prices.
  name: Fleetkeep Public Charging Prices API
  slug: fleetkeep-co-uk-public-charging-prices-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Manage consented reminder settings and contacts. External verification is previewed and confirmed separately.
  name: Fleetkeep Reminders API
  slug: fleetkeep-co-uk-reminders-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Settings API from Fleetkeep — 1 operation(s) for settings.
  name: Fleetkeep Settings API
  slug: fleetkeep-co-uk-settings-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: The Tolls API from Fleetkeep — 7 operation(s) for tolls.
  name: Fleetkeep Tolls API
  slug: fleetkeep-co-uk-tolls-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Read stored fleet tracking snapshots and authorised Wex route data without changing provider connections.
  name: Fleetkeep Tracking API
  slug: fleetkeep-co-uk-tracking-api
- baseURL: https://fleetkeep.co.uk
  baseurl_source: declared
  description: Manage the authorised user's vehicles.
  name: Fleetkeep Vehicles API
  slug: fleetkeep-co-uk-vehicles-api
artifact_total: 67
common:
- group: agent
  href: https://artifacts.apis.io/fleetkeep-co-uk/agentic-access/fleetkeep-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fleetkeep-co-uk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fleetkeep-co-uk/plans/fleetkeep-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fleetkeep-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/rules/fleetkeep-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/fleetkeep-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/json-ld/fleetkeep-co-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fleetkeep-co-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/vocabulary/fleetkeep-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fleetkeep-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fleetkeep-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/data-model/fleetkeep-co-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fleetkeep-co-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/conventions/fleetkeep-co-uk-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fleetkeep-co-uk-conventions.yml
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/conventions/fleetkeep-co-uk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fleetkeep-co-uk-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://fleetkeep.co.uk/legal/privacy
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/errors/fleetkeep-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fleetkeep-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fleetkeep-co-uk/conformance/fleetkeep-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fleetkeep-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fleetkeep-co-uk/llms/fleetkeep-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fleetkeep-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/fleetkeep-co-uk/well-known/fleetkeep-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fleetkeep-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/fleetkeep-co-uk/well-known/fleetkeep-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fleetkeep-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/fleetkeep-co-uk/hosts/fleetkeep-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fleetkeep-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/fleetkeep-co-uk/vendors/fleetkeep-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fleetkeep-co-uk-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://fleetkeep.co.uk/developers
- group: auth
  href: https://artifacts.apis.io/fleetkeep-co-uk/scopes/fleetkeep-co-uk-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fleetkeep-co-uk-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fleetkeep-co-uk/authentication/fleetkeep-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fleetkeep-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fleetkeep-co-uk/security/fleetkeep-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fleetkeep-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fleetkeep-co-uk/security/fleetkeep-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetkeep-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fleetkeep.co.uk/
- group: commercial
  title: ''
  type: Pricing
  url: https://fleetkeep.co.uk/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fleetkeep.co.uk/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fleetkeep.co.uk/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://fleetkeep.co.uk/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://fleetkeep.co.uk/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://fleetkeep.co.uk/openapi.json
  - status: 401
    url: https://fleetkeep.co.uk/mcp
  - status: 200
    url: https://fleetkeep.co.uk/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Fleetkeep helps UK businesses track vehicle dates, maintenance, checks, documents and running costs. It offers a 30‑day trial with no card required, and provides fleet management tools such as MOT reminders, tax and insurance tracking, and integration with DVLA and DVSA services. The platform supports spreadsheet imports, connected tracking devices, and detailed cost reporting, aiming to simplify fleet compliance and operations for small to medium enterprises across the United Kingdom.
image: https://fleetkeep.co.uk/og-image.png?v=20260928-master
json_schemas:
- name: ApplySpreadsheetPayload
  property_count: 4
  slug: fleetkeep-co-uk-apply-spreadsheet-payload
- name: BookingEnvelope
  property_count: 2
  slug: fleetkeep-co-uk-booking-envelope
- name: BookingList
  property_count: 1
  slug: fleetkeep-co-uk-booking-list
- name: BookingStatusEnvelope
  property_count: 1
  slug: fleetkeep-co-uk-booking-status-envelope
- name: BookingStatusWrite
  property_count: 2
  slug: fleetkeep-co-uk-booking-status-write
- name: BookingWrite
  property_count: 8
  slug: fleetkeep-co-uk-booking-write
- name: DefectCompletion
  property_count: 4
  slug: fleetkeep-co-uk-defect-completion
- name: DefectEvent
  property_count: 12
  slug: fleetkeep-co-uk-defect-event
- name: DefectInput
  property_count: 6
  slug: fleetkeep-co-uk-defect-input
- name: DefectList
  property_count: 2
  slug: fleetkeep-co-uk-defect-list
- name: DriverGuidanceEnvelope
  property_count: 1
  slug: fleetkeep-co-uk-driver-guidance-envelope
- name: EquipmentInput
  property_count: 13
  slug: fleetkeep-co-uk-equipment-input
- name: EquipmentPreset
  property_count: 5
  slug: fleetkeep-co-uk-equipment-preset
- name: EquipmentRecord
  property_count: 17
  slug: fleetkeep-co-uk-equipment-record
- name: EquipmentTemplateInput
  property_count: 5
  slug: fleetkeep-co-uk-equipment-template-input
- name: EquipmentTemplateResult
  property_count: 6
  slug: fleetkeep-co-uk-equipment-template-result
- name: EquipmentUpdateInput
  property_count: 14
  slug: fleetkeep-co-uk-equipment-update-input
- name: OutboundPreview
  property_count: 9
  slug: fleetkeep-co-uk-outbound-preview
- name: ProfileEnvelope
  property_count: 1
  slug: fleetkeep-co-uk-profile-envelope
- name: PublicAccountExport
  property_count: 19
  slug: fleetkeep-co-uk-public-account-export
- name: ReminderSettings
  property_count: 2
  slug: fleetkeep-co-uk-reminder-settings
- name: ReminderSettingsWrite
  property_count: 2
  slug: fleetkeep-co-uk-reminder-settings-write
- name: SpreadsheetPayload
  property_count: 0
  slug: fleetkeep-co-uk-spreadsheet-payload
- name: TollForwardingSetup
  property_count: 8
  slug: fleetkeep-co-uk-toll-forwarding-setup
- name: TollImportPreview
  property_count: 10
  slug: fleetkeep-co-uk-toll-import-preview
- name: TollImportResult
  property_count: 6
  slug: fleetkeep-co-uk-toll-import-result
- name: TollOperations
  property_count: 3
  slug: fleetkeep-co-uk-toll-operations
- name: TrackingVehicle
  property_count: 29
  slug: fleetkeep-co-uk-tracking-vehicle
- name: VehicleImportPreview
  property_count: 8
  slug: fleetkeep-co-uk-vehicle-import-preview
- name: VehicleImportResult
  property_count: 4
  slug: fleetkeep-co-uk-vehicle-import-result
- name: VehicleReminderMobileResult
  property_count: 3
  slug: fleetkeep-co-uk-vehicle-reminder-mobile-result
- name: VehicleReminderRecipients
  property_count: 2
  slug: fleetkeep-co-uk-vehicle-reminder-recipients
- name: VehicleReminderSettings
  property_count: 3
  slug: fleetkeep-co-uk-vehicle-reminder-settings
- name: Vehicle
  property_count: 19
  slug: fleetkeep-co-uk-vehicle
- name: WalkaroundHistory
  property_count: 3
  slug: fleetkeep-co-uk-walkaround-history
jsonld:
- class_count: 87
  name: Fleetkeep Co Uk Context
  property_count: 307
  slug: fleetkeep-co-uk-context
layout: provider
modified: '2026-11-08'
name: Fleetkeep
nav: Providers
network: true
overview: 'Fleetkeep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Bookings API, Charging Prices API, and 17 more. Tagged areas include Fleet Management, UK Business, Vehicle Maintenance, Compliance, and Software-as-a-Service.


  The Fleetkeep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fleetkeep''s developer surface includes API reference, authentication, pricing, support, and 24 more developer resources.'
plans:
- name: Fleetkeep Plans Pricing
  plan_count: 2
  slug: fleetkeep-co-uk-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Fleetkeep API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 6
    warn: 9
  slug: fleetkeep-co-uk-rules
scopes:
- name: Fleetkeep Scopes
  scope_count: 16
  slug: fleetkeep-co-uk-scopes
  summary_line: 16 scopes · authorizationCode
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.66
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 78.6
    developer_ergonomics: 25.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fleetkeep-co-uk/fleetkeep-co-uk-2026-12-08T205841.png
security:
- kind: authentication
  name: Fleetkeep Authentication
  slug: fleetkeep-co-uk-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fleetkeep Domain Security
  slug: fleetkeep-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fleetkeep Vulnerability Disclosure
  slug: fleetkeep-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: fleetkeep-co-uk-add-vehicle-with-photo
  slug: fleetkeep-co-uk-add-vehicle-with-photo
  url: https://artifacts.apis.io/fleetkeep-co-uk/skills/fleetkeep-co-uk-add-vehicle-with-photo.md
- name: fleetkeep-co-uk-apply-equipment-template
  slug: fleetkeep-co-uk-apply-equipment-template
  url: https://artifacts.apis.io/fleetkeep-co-uk/skills/fleetkeep-co-uk-apply-equipment-template.md
- name: fleetkeep-co-uk-create-and-email-booking
  slug: fleetkeep-co-uk-create-and-email-booking
  url: https://artifacts.apis.io/fleetkeep-co-uk/skills/fleetkeep-co-uk-create-and-email-booking.md
- name: fleetkeep-co-uk-manage-defects
  slug: fleetkeep-co-uk-manage-defects
  url: https://artifacts.apis.io/fleetkeep-co-uk/skills/fleetkeep-co-uk-manage-defects.md
slug: fleetkeep-co-uk
tags:
- Fleet Management
- UK Business
- Vehicle Maintenance
- Compliance
- Software-as-a-Service
website: https://fleetkeep.co.uk/
---
