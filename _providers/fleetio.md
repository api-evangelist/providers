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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Fleetio Agentic Access
  operation_count: 40
  slug: fleetio-agentic-access
  summary_line: 40 operations · 19 acting
api_count: 1
apis:
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Contacts API from Fleetio — 2 operation(s) for contacts.
  name: Fleetio Contacts API
  slug: fleetio-contacts-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Fuel Entries API from Fleetio — 2 operation(s) for fuel entries.
  name: Fleetio Fuel Entries API
  slug: fleetio-fuel-entries-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Inspections API from Fleetio — 2 operation(s) for inspections.
  name: Fleetio Inspections API
  slug: fleetio-inspections-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Inventory Journal Entries API from Fleetio — 1 operation(s) for inventory journal entries.
  name: Fleetio Inventory Journal Entries API
  slug: fleetio-inventory-journal-entries-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Issues API from Fleetio — 2 operation(s) for issues.
  name: Fleetio Issues API
  slug: fleetio-issues-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Parts API from Fleetio — 2 operation(s) for parts.
  name: Fleetio Parts API
  slug: fleetio-parts-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Service Entries API from Fleetio — 2 operation(s) for service entries.
  name: Fleetio Service Entries API
  slug: fleetio-service-entries-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Service Reminders API from Fleetio — 2 operation(s) for service reminders.
  name: Fleetio Service Reminders API
  slug: fleetio-service-reminders-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Vehicles API from Fleetio — 2 operation(s) for vehicles.
  name: Fleetio Vehicles API
  slug: fleetio-vehicles-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Fleetio — 2 operation(s) for webhooks.
  name: Fleetio Webhooks API
  slug: fleetio-webhooks-api
- baseURL: https://secure.fleetio.com/api/v1
  baseurl_source: declared
  description: The Work Orders API from Fleetio — 2 operation(s) for work orders.
  name: Fleetio Work Orders API
  slug: fleetio-work-orders-api
artifact_total: 31
collections:
- collection_type: open
  name: Fleetio Developer Contacts API
  slug: open-fleetio-contacts-api
- collection_type: open
  name: Fleetio Developer Contacts Fuel Entries API
  slug: open-fleetio-fuel-entries-api
- collection_type: open
  name: Fleetio Developer Contacts Inspections API
  slug: open-fleetio-inspections-api
- collection_type: open
  name: Fleetio Developer Contacts Inventory Journal Entries API
  slug: open-fleetio-inventory-journal-entries-api
- collection_type: open
  name: Fleetio Developer Contacts Issues API
  slug: open-fleetio-issues-api
- collection_type: open
  name: Fleetio Developer Contacts Parts API
  slug: open-fleetio-parts-api
- collection_type: open
  name: Fleetio Developer Contacts Service Entries API
  slug: open-fleetio-service-entries-api
- collection_type: open
  name: Fleetio Developer Contacts Service Reminders API
  slug: open-fleetio-service-reminders-api
- collection_type: open
  name: Fleetio Developer Contacts Vehicles API
  slug: open-fleetio-vehicles-api
- collection_type: open
  name: Fleetio Developer Contacts Webhooks API
  slug: open-fleetio-webhooks-api
- collection_type: open
  name: Fleetio Developer Contacts Work Orders API
  slug: open-fleetio-work-orders-api
- collection_type: open
  name: Fleetio Developer API
  slug: open-fleetio
common:
- group: agent
  href: https://artifacts.apis.io/fleetio/agentic-access/fleetio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fleetio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fleetio/security/fleetio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fleetio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fleetio/security/fleetio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fleetio/authentication/fleetio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fleetio-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fleetio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fleetio
- group: company
  title: ''
  type: Website
  url: https://www.fleetio.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fleetio.com/docs/overview/quick-start
- group: commercial
  href: https://artifacts.apis.io/fleetio/plans/fleetio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fleetio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fleetio/rate-limits/fleetio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fleetio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fleetio/finops/fleetio-finops.yml
  title: ''
  type: FinOps
  url: finops/fleetio-finops.yml
created: '2026-06-21'
description: Fleetio is a cloud-based fleet management software platform that helps organizations track and manage vehicles, equipment, maintenance, fuel, parts, and inspections. The Fleetio Developer API is a JSON REST API at https://secure.fleetio.com/api for managing vehicles, contacts, fuel entries, service entries, work orders, parts, inspections, and issues, with webhooks for event notifications.
finops:
- has_sources: true
  method: generated
  name: Fleetio Finops
  primary_unit: ''
  service_category: Management and Governance
  slug: fleetio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fleetio.png
layout: provider
modified: '2026-06-21'
name: Fleetio
nav: Providers
network: true
overview: 'Fleetio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Contacts API, Fuel Entries API, Inspections API, and 8 more. Tagged areas include Fleet Management, Vehicles, Maintenance, Telematics, and Software-as-a-Service.


  The Fleetio catalog on APIs.io includes 1 Spectral governance ruleset.


  Fleetio''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Fleetio Plans Pricing
  plan_count: 3
  slug: fleetio-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Fleetio Rate Limits
  slug: fleetio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Fleetio API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: fleetio-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.43
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 51.7
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fleetio/fleetio-2026-07-25T214735.png
security:
- kind: authentication
  name: Fleetio Authentication
  slug: fleetio-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Fleetio Domain Security
  slug: fleetio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fleetio Trust Center
  slug: fleetio-trust-center
  summary_line: SOC 2, PCI DSS, GDPR, CSA STAR
slug: fleetio
tags:
- Fleet Management
- Vehicles
- Maintenance
- Telematics
- Software-as-a-Service
website: https://www.fleetio.com
---
