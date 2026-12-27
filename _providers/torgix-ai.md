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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Torgix Agentic Access
  operation_count: 293
  slug: torgix-ai-agentic-access
  summary_line: 293 operations · 70 acting
api_count: 1
apis:
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Activities API
  slug: torgix-ai-activities-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Which requirements apply to which asset, and whether each is satisfied. Read-only.
  name: Torgix Asset Compliance Requirements API
  slug: torgix-ai-asset-compliance-requirements-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Photo metadata per asset (name, type, size, caption). The image itself is not served by the API. Read-only.
  name: Torgix Asset Photos API
  slug: torgix-ai-asset-photos-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create, update, delete.
  name: Torgix Assets API
  slug: torgix-ai-assets-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: The account audit log, for pulling into a SIEM. Filter by created_at, cursor by id. Read-only.
  name: Torgix Audit Events API
  slug: torgix-ai-audit-events-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'EV charging sessions: state of charge in and out, kWh added, duration. Fed by Samsara; post one for a charger that is not connected. Create only (append log).'
  name: Torgix Charge Logs API
  slug: torgix-ai-charge-logs-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'Small-tool checkouts: what left the shop, where it went, when it came back, what was charged. Read-only.'
  name: Torgix Checkouts API
  slug: torgix-ai-checkouts-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create, update, delete.
  name: Torgix Compliance API
  slug: torgix-ai-compliance-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: State compliance requirements the account tracks, with authority, cadence and verification status. Read-only.
  name: Torgix Compliance Requirements API
  slug: torgix-ai-compliance-requirements-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: The per-asset inputs True Cost is computed from (purchase, salvage, finance, insurance, storage). Create, update, delete.
  name: Torgix Cost Inputs API
  slug: torgix-ai-cost-inputs-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Computed True Cost rows per asset, including the CFO fields; read-only because they are derived. Read-only.
  name: Torgix Costs API
  slug: torgix-ai-costs-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create, update, delete.
  name: Torgix Customer Contacts API
  slug: torgix-ai-customer-contacts-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Customers API
  slug: torgix-ai-customers-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Document metadata; the storage path is not exposed and uploads go through the app. Read-only.
  name: Torgix Documents API
  slug: torgix-ai-documents-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create only (append log).
  name: Torgix Downtime API
  slug: torgix-ai-downtime-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'People for labor costing: position, pay basis, burden. Includes pay fields; issue keys accordingly. Create, update, delete.'
  name: Torgix Employees API
  slug: torgix-ai-employees-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: The Events API from Torgix — 1 operation(s) for events.
  name: Torgix Events API
  slug: torgix-ai-events-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Diagnostic trouble codes per asset (OBD-II, J1939, J1587) from telematics, import, or manual entry. Post one to record a code read off the machine. Create only (append log).
  name: Torgix Faults API
  slug: torgix-ai-faults-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: AI fleet briefs generated for the account, by date. Read-only.
  name: Torgix Fleet Briefs API
  slug: torgix-ai-fleet-briefs-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create only (append log).
  name: Torgix Fuel Logs API
  slug: torgix-ai-fuel-logs-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'Geofences (points of interest) defined in the telematics provider: circle (center and radius in meters) or polygon (points as [lat, lon] pairs). active is false once removed at the provider. Read-only'
  name: Torgix Geofences API
  slug: torgix-ai-geofences-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Idle events derived from telematics. Read-only.
  name: Torgix Idle Time API
  slug: torgix-ai-idle-time-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Defects raised on vehicle checks synced from the telematics provider, with the provider repair status (OPEN, DEFERRED, CLOSED_REPAIRED and so on). The check itself is in inspections. Read-only. Read-o
  name: Torgix Inspection Defects API
  slug: torgix-ai-inspection-defects-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Inspection checklists defined by the account. Read-only.
  name: Torgix Inspection Templates API
  slug: torgix-ai-inspection-templates-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create only (append log).
  name: Torgix Inspections API
  slug: torgix-ai-inspections-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create, update, delete.
  name: Torgix Insurance API
  slug: torgix-ai-insurance-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Inventory API
  slug: torgix-ai-inventory-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Inventory Usage API
  slug: torgix-ai-inventory-usage-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create, update, delete.
  name: Torgix Issues API
  slug: torgix-ai-issues-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create, update, delete.
  name: Torgix Locations API
  slug: torgix-ai-locations-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'Completed service history. Append-only: a log is a record of work already done. Create only (append log).'
  name: Torgix Maintenance API
  slug: torgix-ai-maintenance-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'One row per asset per day: engine hours, idle, odometer, fuel, PTO and regen hours, payload. Fed by Samsara, Motive or Rovi. Read-only.'
  name: Torgix Meter Daily API
  slug: torgix-ai-meter-daily-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create only (append log).
  name: Torgix Meter Readings API
  slug: torgix-ai-meter-readings-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: AI briefs generated per module and record. Read-only.
  name: Torgix Module Briefs API
  slug: torgix-ai-module-briefs-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Parts API
  slug: torgix-ai-parts-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Parts Orders API
  slug: torgix-ai-parts-orders-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Preventive maintenance schedules per asset (interval, last done, next due). Read-only.
  name: Torgix Pm Schedules API
  slug: torgix-ai-pm-schedules-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create only (append log).
  name: Torgix Project Assets API
  slug: torgix-ai-project-assets-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Projects API
  slug: torgix-ai-projects-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: NHTSA recalls, OEM bulletins and manual notices matched to an asset, with a status workflow. Create only (append log).
  name: Torgix Recalls API
  slug: torgix-ai-recalls-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: The Reference API from Torgix — 1 operation(s) for reference.
  name: Torgix Reference API
  slug: torgix-ai-reference-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Rentable items and services with their rates. Read-only.
  name: Torgix Rental Catalog API
  slug: torgix-ai-rental-catalog-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Rental classes an asset can belong to (rate setup follows the rental billing release). Read-only.
  name: Torgix Rental Classes API
  slug: torgix-ai-rental-classes-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Deliveries and pickups scheduled against a rental contract. Read-only.
  name: Torgix Rental Logistics API
  slug: torgix-ai-rental-logistics-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Rentals API
  slug: torgix-ai-rentals-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: The stops on a road call, each tied to a work order with its share of the trip cost. Read-only.
  name: Torgix Service Trip Stops API
  slug: torgix-ai-service-trip-stops-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Job-site repair trips by a service truck, costed by miles and mechanic time. Read-only.
  name: Torgix Service Trips API
  slug: torgix-ai-service-trips-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Alerts the telematics provider triggered (speeding, idling, geofence arrive or leave, maintenance fault, tamper and so on), matched to the asset. Read-only. Read-only.
  name: Torgix Telematics Alerts API
  slug: torgix-ai-telematics-alerts-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Latest GPS and engine snapshot per asset, fed by the connected telematics provider. Read-only.
  name: Torgix Telematics API
  slug: torgix-ai-telematics-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create only (append log).
  name: Torgix Tire Readings API
  slug: torgix-ai-tire-readings-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: The Torgix API API from Torgix — 1 operation(s) for torgix api.
  name: Torgix Torgix API
  slug: torgix-ai-torgix-api-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'One row per journey from the connected telematics provider: start and end time, place, address and geofence, distance in miles, top and average speed in mph, drive and idle seconds, odometer, engine h'
  name: Torgix Trips API
  slug: torgix-ai-trips-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Users API
  slug: torgix-ai-users-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Parts orders placed through Commerce Connect vendors, with totals and status. Read-only.
  name: Torgix Vendor Orders API
  slug: torgix-ai-vendor-orders-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Read-only.
  name: Torgix Warranties API
  slug: torgix-ai-warranties-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: 'AI warranty verdict per work order: covered items, exclusions, rationale, confidence. Read-only.'
  name: Torgix Warranty Assessments API
  slug: torgix-ai-warranty-assessments-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Warranty products the account sells or tracks. Read-only.
  name: Torgix Warranty Skus API
  slug: torgix-ai-warranty-skus-api
- baseURL: https://app.torgix.ai/v1
  baseurl_source: declared
  description: Create, update, delete.
  name: Torgix Work Orders API
  slug: torgix-ai-work-orders-api
artifact_total: 69
asyncapis:
- description: ''
  name: Torgix Ai Webhooks
  slug: torgix-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/torgix-ai/capabilities/torgix-ai-capability-edges.yml
  title: Torgix Business Capability Map
  type: CapabilityMap
  url: capabilities/torgix-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/torgix-ai/agentic-access/torgix-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/torgix-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/torgix-ai/plans/torgix-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/torgix-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/rules/torgix-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/torgix-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/json-ld/torgix-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/torgix-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/torgix-ai/vocabulary/torgix-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/torgix-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/asyncapi/torgix-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/torgix-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/data-model/torgix-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/torgix-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/conventions/torgix-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/torgix-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/conventions/torgix-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/torgix-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/errors/torgix-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/torgix-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/torgix-ai/conformance/torgix-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/torgix-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/torgix-ai/llms/torgix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/torgix-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/torgix-ai/well-known/torgix-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/torgix-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/torgix-ai/hosts/torgix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/torgix-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://torgix.ai/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://torgix.ai/legal/privacy.html
- group: auth
  href: https://artifacts.apis.io/torgix-ai/scopes/torgix-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/torgix-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/torgix-ai/authentication/torgix-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/torgix-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/torgix-ai/security/torgix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/torgix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://torgix.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://torgix.ai/api.html
- group: docs
  title: ''
  type: APIReference
  url: https://torgix.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://torgix.ai/quickstart.html
- group: commercial
  title: ''
  type: Pricing
  url: https://torgix.ai/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://torgix.ai/contact.html
created: '2026-11-26'
description: Torgix provides AI‑driven equipment intelligence that calculates the true cost per hour of heavy machinery by aggregating repairs, parts, fuel, idle time, and warranty data. The platform offers fleet‑wide dashboards, predictive maintenance alerts, and integration with existing CMMS tools, helping owners and operators reduce downtime and optimize asset utilization across construction, environmental services, marine, aviation, and motorsports industries.
image: https://torgix.ai/assets/og-image.png?v=20261030
json_schemas:
- name: BatchRequest
  property_count: 1
  slug: torgix-ai-batch-request
- name: BatchResponse
  property_count: 2
  slug: torgix-ai-batch-response
- name: EventList
  property_count: 3
  slug: torgix-ai-event-list
jsonld:
- class_count: 5
  name: Torgix Ai Context
  property_count: 11
  slug: torgix-ai-context
layout: provider
modified: '2026-11-26'
name: Torgix
nav: Providers
network: true
overview: 'Torgix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Activities API, Asset Compliance Requirements API, Asset Photos API, and 55 more. Tagged areas include Artificial Intelligence, Equipment, Maintenance, Fleet Management, and Construction.


  The Torgix catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Torgix''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, and 20 more developer resources.'
plans:
- name: Torgix Plans Pricing
  plan_count: 7
  slug: torgix-ai-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Torgix API Rules
  rule_count: 67
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 13
  slug: torgix-ai-rules
scopes:
- name: Torgix Scopes
  scope_count: 3
  slug: torgix-ai-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.1
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 74.4
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 58
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Torgix Authentication
  slug: torgix-ai-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Torgix Domain Security
  slug: torgix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: torgix-ai
tags:
- Artificial Intelligence
- Equipment
- Maintenance
- Fleet Management
- Construction
website: https://torgix.ai/
---
