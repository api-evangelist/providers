---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Flipturn Agentic Access
  operation_count: 26
  slug: flipturn-agentic-access
  summary_line: 26 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: RFID cards and vehicle MAC IDs used to authorize charging.
  name: Flipturn Access IDs API
  slug: flipturn-access-ids-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Alerts raised by the platform.
  name: Flipturn Alerts API
  slug: flipturn-alerts-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Uptime, error, and utilization statistics.
  name: Flipturn Charger Health API
  slug: flipturn-charger-health-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Individual charger detail lookups.
  name: Flipturn Chargers API
  slug: flipturn-chargers-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Historical and in-progress charging sessions.
  name: Flipturn Charging Sessions API
  slug: flipturn-charging-sessions-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Scheduled vehicle departure times synced from a TMS.
  name: Flipturn Departure Times API
  slug: flipturn-departure-times-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Charger error records.
  name: Flipturn Errors API
  slug: flipturn-errors-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Scheduled maintenance windows for chargers.
  name: Flipturn Maintenance Windows API
  slug: flipturn-maintenance-windows-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Raw OCPP protocol messages for a charger.
  name: Flipturn OCPP Messages API
  slug: flipturn-ocpp-messages-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: OCPP ReserveNow / CancelReservation port reservations.
  name: Flipturn Reservations API
  slug: flipturn-reservations-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Cost and capacity power limits for a site.
  name: Flipturn Site Power Limits API
  slug: flipturn-site-power-limits-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Sites, their chargers and ports, and current status.
  name: Flipturn Sites API
  slug: flipturn-sites-api
- baseURL: https://api.getflipturn.com/api
  baseurl_source: declared
  description: Electric vehicles and their associated access IDs.
  name: Flipturn Vehicles API
  slug: flipturn-vehicles-api
artifact_total: 35
collections:
- collection_type: open
  name: Flipturn Access IDs API
  slug: open-flipturn-access-ids-api
- collection_type: open
  name: Flipturn Access IDs Alerts API
  slug: open-flipturn-alerts-api
- collection_type: open
  name: Flipturn Access IDs Charger Health API
  slug: open-flipturn-charger-health-api
- collection_type: open
  name: Flipturn Access IDs Chargers API
  slug: open-flipturn-chargers-api
- collection_type: open
  name: Flipturn Access IDs Charging Sessions API
  slug: open-flipturn-charging-sessions-api
- collection_type: open
  name: Flipturn Access IDs Departure Times API
  slug: open-flipturn-departure-times-api
- collection_type: open
  name: Flipturn Access IDs Errors API
  slug: open-flipturn-errors-api
- collection_type: open
  name: Flipturn Access IDs Maintenance Windows API
  slug: open-flipturn-maintenance-windows-api
- collection_type: open
  name: Flipturn Access IDs OCPP Messages API
  slug: open-flipturn-ocpp-messages-api
- collection_type: open
  name: Flipturn Access IDs Reservations API
  slug: open-flipturn-reservations-api
- collection_type: open
  name: Flipturn Access IDs Site Power Limits API
  slug: open-flipturn-site-power-limits-api
- collection_type: open
  name: Flipturn Access IDs Sites API
  slug: open-flipturn-sites-api
- collection_type: open
  name: Flipturn Access IDs Vehicles API
  slug: open-flipturn-vehicles-api
common:
- group: other
  href: https://artifacts.apis.io/flipturn/overlays/flipturn-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flipturn-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: http://www.getflipturn.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.getflipturn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.getflipturn.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.getflipturn.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.getflipturn.com/authorization.md
- group: auth
  href: https://artifacts.apis.io/flipturn/authentication/flipturn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flipturn-authentication.yml
- group: design
  href: https://artifacts.apis.io/flipturn/conventions/flipturn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flipturn-conventions.yml
- group: operate
  href: https://artifacts.apis.io/flipturn/rate-limits/flipturn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flipturn-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/flipturn/errors/flipturn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flipturn-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/flipturn/llms/flipturn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flipturn-llms.txt
- group: agent
  href: https://artifacts.apis.io/flipturn/mcp/flipturn-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/flipturn-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flipturn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/flipturn/agentic-access/flipturn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flipturn-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flipturn/lifecycle/flipturn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flipturn-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getflipturn.com/
- group: design
  href: https://artifacts.apis.io/flipturn/conformance/flipturn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flipturn-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getflipturn.com/product/security
- group: auth
  href: https://artifacts.apis.io/flipturn/security/flipturn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flipturn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flipturn/security/flipturn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipturn-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://www.getflipturn.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.getflipturn.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.getflipturn.com/getdemo
- group: start
  title: ''
  type: Login
  url: https://cloud.getflipturn.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getflipturn.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getflipturn.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/flipturn/terms/flipturn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flipturn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flipturn/privacy/flipturn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flipturn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flipturn/compliance/flipturn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/flipturn-compliance.yml
- group: other
  href: https://artifacts.apis.io/flipturn/eligibility/flipturn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flipturn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flipturn/data-license/flipturn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flipturn-data-license.yml
created: '2026-07-17'
description: Flipturn is an EV charging management platform that gives businesses and fleet operators one system to monitor chargers, manage energy costs, run fleet charging operations, control access, and handle payments and billing. Its software layer sits on top of OCPP 1.6 and 2.0.1 chargers (with OCPI support for roaming partners) and serves delivery fleets, transit agencies, multifamily housing, dealerships, workplaces, hospitality, retail, parking, and valet. Flipturn also publishes a JSON REST API, secured with a bearer API key, that exposes sites, chargers and ports, charging sessions, charger health and uptime, access IDs (RFID cards and vehicles), vehicles, alerts, charger errors, raw OCPP messages, port reservations, site power limits, vehicle departure times, and maintenance windows — designed for integrating charging data with ticketing platforms, data warehouses, and transportation management systems. Flipturn is backed by Accel and CRV.
image: https://cdn.prod.website-files.com/64b825ce3428b050ac90c545/6a0deea6bb9839d3ec28999f_Opengraph_hi-res.avif
layout: provider
modified: '2026-07-19'
name: Flipturn
nav: Providers
network: true
overview: 'Flipturn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Access IDs API, Alerts API, Charger Health API, and 10 more. Tagged areas include Company, EV Charging, Electric Vehicles, Fleet Management, and Energy.


  The Flipturn catalog on APIs.io includes 1 Spectral governance ruleset.


  Flipturn''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 24 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 2
  name: Flipturn Rate Limits
  slug: flipturn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Flipturn API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 5
  slug: flipturn-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.2
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 42.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.69
  coverage:
    artifact_dirs: 31
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 16.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/flipturn/flipturn-2026-07-25T214806.png
security:
- kind: authentication
  name: Flipturn Authentication
  slug: flipturn-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Flipturn Domain Security
  slug: flipturn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Flipturn Trust Center
  slug: flipturn-trust-center
  summary_line: SOC 2, GDPR
skill_count: 3
skills:
- name: Export Flipturn charging sessions to a data warehouse
  slug: flipturn-export-charging-sessions
  url: https://artifacts.apis.io/flipturn/skills/flipturn-export-charging-sessions.md
- name: Monitor Flipturn charger health, errors, and alerts
  slug: flipturn-monitor-charger-health
  url: https://artifacts.apis.io/flipturn/skills/flipturn-monitor-charger-health.md
- name: Sync a fleet of vehicles and RFID cards into Flipturn
  slug: flipturn-sync-fleet-access-ids
  url: https://artifacts.apis.io/flipturn/skills/flipturn-sync-fleet-access-ids.md
slug: flipturn
tags:
- Company
- EV Charging
- Electric Vehicles
- Fleet Management
- Energy
- Charging Infrastructure
- OCPP
- OCPI
- Mobility
- REST API
website: http://www.getflipturn.com
---
