---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Fleetbase Agentic Access
  operation_count: 46
  slug: fleetbase-agentic-access
  summary_line: 46 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Customer and facilitator contacts.
  name: Fleetbase Contacts API
  slug: fleetbase-contacts-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Drivers and their assignments.
  name: Fleetbase Drivers API
  slug: fleetbase-drivers-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Groupings of drivers and vehicles.
  name: Fleetbase Fleets API
  slug: fleetbase-fleets-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Create, dispatch, and manage delivery orders.
  name: Fleetbase Orders API
  slug: fleetbase-orders-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Addressable geocoded locations.
  name: Fleetbase Places API
  slug: fleetbase-places-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Pricing rules and delivery quotes.
  name: Fleetbase Service Rates API
  slug: fleetbase-service-rates-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Tracking status and telemetry.
  name: Fleetbase Tracking API
  slug: fleetbase-tracking-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Vehicles in the fleet.
  name: Fleetbase Vehicles API
  slug: fleetbase-vehicles-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Event subscription endpoints.
  name: Fleetbase Webhooks API
  slug: fleetbase-webhooks-api
- baseURL: https://api.fleetbase.io/v1
  baseurl_source: declared
  description: Service-area geofences.
  name: Fleetbase Zones API
  slug: fleetbase-zones-api
artifact_total: 28
collections:
- collection_type: open
  name: Fleetbase Contacts API
  slug: open-fleetbase-contacts-api
- collection_type: open
  name: Fleetbase Contacts Drivers API
  slug: open-fleetbase-drivers-api
- collection_type: open
  name: Fleetbase Contacts Fleets API
  slug: open-fleetbase-fleets-api
- collection_type: open
  name: Fleetbase Contacts Orders API
  slug: open-fleetbase-orders-api
- collection_type: open
  name: Fleetbase Contacts Places API
  slug: open-fleetbase-places-api
- collection_type: open
  name: Fleetbase Contacts Service Rates API
  slug: open-fleetbase-service-rates-api
- collection_type: open
  name: Fleetbase Contacts Tracking API
  slug: open-fleetbase-tracking-api
- collection_type: open
  name: Fleetbase Contacts Vehicles API
  slug: open-fleetbase-vehicles-api
- collection_type: open
  name: Fleetbase Contacts Webhooks API
  slug: open-fleetbase-webhooks-api
- collection_type: open
  name: Fleetbase Contacts Zones API
  slug: open-fleetbase-zones-api
- collection_type: open
  name: Fleetbase API
  slug: open-fleetbase
common:
- group: other
  href: https://artifacts.apis.io/fleetbase/capabilities/fleetbase-capability-edges.yml
  title: Fleetbase Business Capability Map
  type: CapabilityMap
  url: capabilities/fleetbase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fleetbase/agentic-access/fleetbase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fleetbase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fleetbase/security/fleetbase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fleetbase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fleetbase/authentication/fleetbase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fleetbase-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fleetbase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fleetbase
- group: company
  title: ''
  type: Website
  url: https://www.fleetbase.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fleetbase.io
- group: commercial
  href: https://artifacts.apis.io/fleetbase/plans/fleetbase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fleetbase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fleetbase/rate-limits/fleetbase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fleetbase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fleetbase/finops/fleetbase-finops.yml
  title: ''
  type: FinOps
  url: finops/fleetbase-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://fleetbase.io/blog
created: '2026-06-21'
description: Fleetbase is an open-source, modular logistics and supply chain operating system (LSOS) for managing orders, drivers, vehicles, fleets, and last-mile delivery. Its RESTful API at https://api.fleetbase.io/v1 exposes orders, places, contacts, drivers, vehicles, fleets, zones, service rates, tracking, and webhooks, available both self-hosted under AGPL-3.0 and as a managed Fleetbase Cloud offering.
finops:
- has_sources: true
  method: generated
  name: Fleetbase Finops
  primary_unit: ''
  service_category: Logistics and Supply Chain
  slug: fleetbase-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fleetbase.png
layout: provider
modified: '2026-06-21'
name: Fleetbase
nav: Providers
network: true
overview: 'Fleetbase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Contacts API, Drivers API, Fleets API, and 7 more. Tagged areas include Logistics, Fleet Management, Supply Chain, Last Mile Delivery, and Open Source.


  The Fleetbase catalog on APIs.io includes 1 Spectral governance ruleset.


  Fleetbase''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Fleetbase Plans Pricing
  plan_count: 4
  slug: fleetbase-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Fleetbase Rate Limits
  slug: fleetbase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Fleetbase API Rules
  rule_count: 66
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 3
  slug: fleetbase-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.37
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.6
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fleetbase/fleetbase-2026-07-25T214733.png
security:
- kind: authentication
  name: Fleetbase Authentication
  slug: fleetbase-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fleetbase Domain Security
  slug: fleetbase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fleetbase
tags:
- Logistics
- Fleet Management
- Supply Chain
- Last Mile Delivery
- Open Source
website: https://www.fleetbase.io
---
