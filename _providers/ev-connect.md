---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    auth_clarity: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Manage charging stations and charge points (EVSE) - registration, status, health, and availability - within the EV Connect charge point management platform. Endpoints and base URL are not publicly doc
  name: EV Connect Stations / Charge Points API
  slug: stations-charge-points
- description: Start, stop, and retrieve charging sessions and transaction records, including energy delivered and usage tracked in real time. Endpoints and base URL are not publicly documented; access is partner/sa
  name: EV Connect Sessions API
  slug: sessions
- description: Inspect connectors on a charge point - type, power level, and live availability/status. Endpoints and base URL are not publicly documented; access is partner/sales-gated via the EV Connect API Gateway
  name: EV Connect Connectors API
  slug: connectors
- description: Manage drivers and their charging accounts, enabling custom driver apps, coupons pushed at plug-in, and loyalty-program tie-ins. Endpoints and base URL are not publicly documented; access is partner/s
  name: EV Connect Drivers API
  slug: drivers
- description: Configure charging pricing, tariffs, and payment handling that govern how sessions are billed across a network. Endpoints and base URL are not publicly documented; access is partner/sales-gated via th
  name: EV Connect Pricing / Plans API
  slug: pricing-plans
- description: Event notifications for charging lifecycle changes (e.g., session start, stop, and station status). EV Connect markets event-driven integrations, but no public webhook event catalog or payloads are do
  name: EV Connect Webhooks
  slug: webhooks
artifact_total: 12
collections:
- collection_type: open
  name: EV Connect API Platform
  slug: open-ev-connect
common:
- group: auth
  href: https://artifacts.apis.io/ev-connect/security/ev-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ev-connect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ev-connect/security/ev-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ev-connect-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evconnect
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ev-connect
- group: company
  title: ''
  type: Website
  url: https://www.evconnect.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.evconnect.com/platform/
- group: commercial
  href: https://artifacts.apis.io/ev-connect/plans/ev-connect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ev-connect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ev-connect/rate-limits/ev-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ev-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ev-connect/finops/ev-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/ev-connect-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.evconnect.com/blog/
created: '2026-06-21'
description: EV Connect is an EV charging network and charge-station management platform (a CPMS / charge point management system) now part of Schneider Electric. Its API Platform exposes open, standards-based APIs through an API Gateway so operators can white-label driver apps and integrate charging into commerce, loyalty, fleet, and energy systems, backed by OCPP station certification and OCPI roaming. Developer documentation and credentials are partner/sales-gated; no public base URL, endpoints, or authentication details are published.
finops:
- has_sources: true
  method: generated
  name: EV Connect Finops
  primary_unit: ''
  service_category: EV Charging and Energy Management
  slug: ev-connect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ev-connect.png
layout: provider
modified: '2026-06-21'
name: EV Connect
nav: Providers
network: true
overview: 'EV Connect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Stations / Charge Points API, Sessions API, Connectors API, and 3 more. Tagged areas include EV Charging, Charge Point Management, CPMS, Mobility, and Energy.


  EV Connect''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: EV Connect Plans Pricing
  plan_count: 1
  slug: ev-connect-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: EV Connect Rate Limits
  slug: ev-connect-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 13.2
      score: 13.1
      weight: 0.15
    base: 21.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.21
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 15.8
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ev-connect/ev-connect-2026-07-25T213703.png
security:
- kind: domain-security
  name: EV Connect Domain Security
  slug: ev-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: EV Connect Vulnerability Disclosure
  slug: ev-connect-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ev-connect
tags:
- EV Charging
- Charge Point Management
- CPMS
- Mobility
- Energy
- OCPP
- OCPI
website: https://www.evconnect.com
---
