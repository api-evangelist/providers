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
  band_gated_from: agent-native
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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Optibus Agentic Access
  operation_count: 58
  slug: optibus-agentic-access
  summary_line: 58 operations · 17 acting
api_count: 1
apis:
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing absences for drivers - i.e. periods where they are unavailable for work.
  name: Optibus Driver Absences API
  slug: optibus-driver-absences-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Driver App Notifications API from Optibus — 1 operation(s) for driver app notifications.
  name: Optibus Driver App Notifications API
  slug: optibus-driver-app-notifications-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing custom attributes for drivers - i.e. additional properties that can be set for drivers - including querying and updating their historical values.
  name: Optibus Driver Custom Attributes API
  slug: optibus-driver-custom-attributes-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing employment periods for drivers - i.e. periods where they are employed, hired, terminated, etc.
  name: Optibus Driver Employment Periods API
  slug: optibus-driver-employment-periods-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing driver groups.
  name: Optibus Driver Groups API
  slug: optibus-driver-groups-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for fetching volunteering periods for drivers - i.e. periods where a driver is willing to volunteer for extra work, such as on a rest day or for overtime.
  name: Optibus Driver Volunteering Periods API
  slug: optibus-driver-volunteering-periods-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing drivers.
  name: Optibus Drivers API
  slug: optibus-drivers-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: These API endpoints are deprecated and could be removed in a future version. Please use the corresponding new API endpoints instead, which should offer improved usability and extra functionality.
  name: Optibus Drivers (Deprecated) API
  slug: optibus-drivers-deprecated-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Event Webhooks API from Optibus — 1 operation(s) for event webhooks.
  name: Optibus Event Webhooks API
  slug: optibus-event-webhooks-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Operational Plan API from Optibus — 3 operation(s) for operational plan.
  name: Optibus Operational Plan API
  slug: optibus-operational-plan-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: These API endpoints are deprecated and could be removed in a future version. Please use GET /v2/operational-plan instead.
  name: Optibus Operational Plan (Deprecated) API
  slug: optibus-operational-plan-deprecated-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Payroll API from Optibus — 1 operation(s) for payroll.
  name: Optibus Payroll API
  slug: optibus-payroll-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Preferences API from Optibus — 2 operation(s) for preferences.
  name: Optibus Preferences API
  slug: optibus-preferences-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Private Hires API from Optibus — 4 operation(s) for private hires.
  name: Optibus Private Hires API
  slug: optibus-private-hires-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Regions API from Optibus — 1 operation(s) for regions.
  name: Optibus Regions API
  slug: optibus-regions-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: A roster describes the daily operator runs grouped into packages of (repeating) weekly work assignments.
  name: Optibus Roster API
  slug: optibus-roster-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for fetching sign-on/off times & deviations for drivers - i.e. the actual and expected sign-on and sign-off times for a driver and how much they deviate from each other.
  name: Optibus Signing Times API
  slug: optibus-signing-times-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for fetching computed statistics over a date range - per-task duty statistics (mirroring the duty side panel in the Ops UI) and the calculation limits that bound a single request.
  name: Optibus Statistics API
  slug: optibus-statistics-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Stops API from Optibus — 1 operation(s) for stops.
  name: Optibus Stops API
  slug: optibus-stops-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoint for ingesting normalized Tachograph activity data from the Data Team.
  name: Optibus Tacho Ingestion API
  slug: optibus-tacho-ingestion-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Tasks API from Optibus — 1 operation(s) for tasks.
  name: Optibus Tasks API
  slug: optibus-tasks-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing custom attributes for vehicles - i.e. additional properties that can be set for vehicles - including querying and updating their historical values.
  name: Optibus Vehicle Custom Attributes API
  slug: optibus-vehicle-custom-attributes-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing downtimes for vehicles - i.e. periods where they are unavailable for service.
  name: Optibus Vehicle Downtimes API
  slug: optibus-vehicle-downtimes-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: API endpoints for managing vehicles.
  name: Optibus Vehicles API
  slug: optibus-vehicles-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: These API endpoints are deprecated and could be removed in a future version. Please use the corresponding new API endpoints instead, which should offer improved usability and extra functionality.
  name: Optibus Vehicles (Deprecated) API
  slug: optibus-vehicles-deprecated-api
- baseURL: https://your-optibus-account.api.ops.optibus.co
  baseurl_source: declared
  description: The Work Entities API from Optibus — 2 operation(s) for work entities.
  name: Optibus Work Entities API
  slug: optibus-work-entities-api
artifact_total: 62
asyncapis:
- description: ''
  name: Optibus Operational Webhooks
  slug: optibus-operational-webhooks
collections:
- collection_type: open
  name: Optibus Operations Driver Absences API
  slug: open-optibus-driver-absences-api
- collection_type: open
  name: Optibus Operations Driver Absences Driver App Notifications API
  slug: open-optibus-driver-app-notifications-api
- collection_type: open
  name: Optibus Operations Driver Absences Driver Custom Attributes API
  slug: open-optibus-driver-custom-attributes-api
- collection_type: open
  name: Optibus Operations Driver Absences Driver Employment Periods API
  slug: open-optibus-driver-employment-periods-api
- collection_type: open
  name: Optibus Operations Driver Absences Driver Groups API
  slug: open-optibus-driver-groups-api
- collection_type: open
  name: Optibus Operations Driver Absences Driver Volunteering Periods API
  slug: open-optibus-driver-volunteering-periods-api
- collection_type: open
  name: Optibus Operations Driver Absences Drivers API
  slug: open-optibus-drivers-api
- collection_type: open
  name: Optibus Operations Driver Absences Drivers (Deprecated) API
  slug: open-optibus-drivers-deprecated-api
- collection_type: open
  name: Optibus Operations Driver Absences Event Webhooks API
  slug: open-optibus-event-webhooks-api
- collection_type: open
  name: Optibus Operations Driver Absences Operational Plan API
  slug: open-optibus-operational-plan-api
- collection_type: open
  name: Optibus Operations Driver Absences Operational Plan (Deprecated) API
  slug: open-optibus-operational-plan-deprecated-api
- collection_type: open
  name: Optibus Operations Driver Absences Payroll API
  slug: open-optibus-payroll-api
- collection_type: open
  name: Optibus Operations Driver Absences Preferences API
  slug: open-optibus-preferences-api
- collection_type: open
  name: Optibus Operations Driver Absences Private Hires API
  slug: open-optibus-private-hires-api
- collection_type: open
  name: Optibus Operations Driver Absences Regions API
  slug: open-optibus-regions-api
- collection_type: open
  name: Optibus Operations Driver Absences Roster API
  slug: open-optibus-roster-api
- collection_type: open
  name: Optibus Operations Driver Absences Signing Times API
  slug: open-optibus-signing-times-api
- collection_type: open
  name: Optibus Operations Driver Absences Statistics API
  slug: open-optibus-statistics-api
- collection_type: open
  name: Optibus Operations Driver Absences Stops API
  slug: open-optibus-stops-api
- collection_type: open
  name: Optibus Operations Driver Absences Tacho Ingestion API
  slug: open-optibus-tacho-ingestion-api
- collection_type: open
  name: Optibus Operations Driver Absences Tasks API
  slug: open-optibus-tasks-api
- collection_type: open
  name: Optibus Operations Driver Absences Vehicle Custom Attributes API
  slug: open-optibus-vehicle-custom-attributes-api
- collection_type: open
  name: Optibus Operations Driver Absences Vehicle Downtimes API
  slug: open-optibus-vehicle-downtimes-api
- collection_type: open
  name: Optibus Operations Driver Absences Vehicles API
  slug: open-optibus-vehicles-api
- collection_type: open
  name: Optibus Operations Driver Absences Vehicles (Deprecated) API
  slug: open-optibus-vehicles-deprecated-api
- collection_type: open
  name: Optibus Operations Driver Absences Work Entities API
  slug: open-optibus-work-entities-api
common:
- group: other
  href: https://artifacts.apis.io/optibus/capabilities/optibus-capability-edges.yml
  title: Optibus Business Capability Map
  type: CapabilityMap
  url: capabilities/optibus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/optibus/mcp/optibus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/optibus-mcp.yml
- group: other
  href: https://artifacts.apis.io/optibus/overlays/optibus-operations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/optibus-operations-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.ops.optibus.co/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.ops.optibus.co/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.ops.optibus.co/
- group: company
  title: ''
  type: Website
  url: https://www.optibus.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.optibus.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Optibus
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optibus.com/optibus-privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://optibus.com/contacts/
- group: auth
  title: ''
  type: Security
  url: https://optibus.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://optibus.com/security/
- group: auth
  href: https://artifacts.apis.io/optibus/security/optibus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/optibus-trust-center.yml
- group: design
  href: https://artifacts.apis.io/optibus/conformance/optibus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optibus-conformance.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optibus.co/
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.ops.optibus.co/#tag/Versioning
- group: design
  href: https://artifacts.apis.io/optibus/lifecycle/optibus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/optibus-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/optibus/changelog/optibus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/optibus-changelog.yml
- group: auth
  href: https://artifacts.apis.io/optibus/authentication/optibus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/optibus-authentication.yml
- group: design
  href: https://artifacts.apis.io/optibus/conventions/optibus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/optibus-conventions.yml
- group: auth
  href: https://artifacts.apis.io/optibus/security/optibus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optibus-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/optibus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/optibus/asyncapi/optibus-operational-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/optibus-operational-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/optibus/agentic-access/optibus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/optibus-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/optibus/llms/optibus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optibus-llms.txt
- group: other
  href: https://artifacts.apis.io/optibus/privacy/optibus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/optibus-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/optibus/deprecation/optibus-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/optibus-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/optibus/compliance/optibus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/optibus-compliance.yml
created: '2026-07-17'
description: Optibus is a cloud-native, end-to-end operating system for public transportation planning, scheduling, rostering and operations, used by transit agencies and operators in more than 3,000 cities. Its proprietary AI and optimization algorithms modernize network planning, vehicle and crew scheduling, driver rostering, fleet monitoring, payroll and depot management. The Optibus Operations API (OpenAPI 3.0.0, 58 operations) provides programmatic access to drivers, vehicles, absences, employment periods, operational plans, rosters, payroll and statistics, plus outbound HMAC-signed operational event webhooks, for integrating Optibus with external HR, payroll and fleet-management systems. Backed by Bessemer Venture Partners and Insight Partners.
image: https://optibus.com/file/2026/01/Thumbnail-HP.png
layout: provider
modified: '2026-07-20'
name: Optibus
nav: Providers
network: true
overview: 'Optibus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Driver Absences API, Driver App Notifications API, Driver Custom Attributes API, and 23 more. Tagged areas include Company, Vertical Software, Public Transportation, Transit, and Scheduling.


  The Optibus catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Optibus'' developer surface includes documentation, API reference, engineering blog, support, changelog, authentication, and 23 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Optibus API Rules
  rule_count: 63
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 10
  slug: optibus-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.76
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 58.3
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/optibus/optibus-2026-08-07T190805.png
security:
- kind: authentication
  name: Optibus Authentication
  slug: optibus-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Optibus Domain Security
  slug: optibus-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Optibus Trust Center
  slug: optibus-trust-center
  summary_line: ISO 27001:2022, SOC 2
skill_count: 4
skills:
- name: Manage vehicles and downtimes
  slug: optibus-manage-vehicles
  url: https://artifacts.apis.io/optibus/skills/optibus-manage-vehicles.md
- name: Read the operational plan and payroll
  slug: optibus-read-operational-plan
  url: https://artifacts.apis.io/optibus/skills/optibus-read-operational-plan.md
- name: Subscribe to operational webhooks
  slug: optibus-subscribe-webhooks
  url: https://artifacts.apis.io/optibus/skills/optibus-subscribe-webhooks.md
- name: Sync driver absences to an HR system
  slug: optibus-sync-driver-absences
  url: https://artifacts.apis.io/optibus/skills/optibus-sync-driver-absences.md
slug: optibus
tags:
- Company
- Vertical Software
- Public Transportation
- Transit
- Scheduling
- Fleet Management
- Mobility
- Optimization
- Workforce Management
website: https://www.optibus.com/
---
