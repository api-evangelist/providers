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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Cargoson Agentic Access
  operation_count: 5
  slug: cargoson-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: Cargoson can deliver real-time event notifications (shipment status updates, booking confirmations, shipment changes) to a customer-configured endpoint URL, set up under Settings > Integrations > Webh
  name: Cargoson Webhooks
  slug: webhooks
- baseURL: https://www.cargoson.com/api/v1
  baseurl_source: declared
  description: List carrier services available on the account.
  name: Cargoson Carriers API
  slug: cargoson-carriers-api
- baseURL: https://www.cargoson.com/api/v1
  baseurl_source: declared
  description: Retrieve live freight rate quotes across activated carriers.
  name: Cargoson Price Requests API
  slug: cargoson-price-requests-api
- baseURL: https://www.cargoson.com/api/v1
  baseurl_source: declared
  description: Create shipment queries and direct bookings, retrieve labels.
  name: Cargoson Shipments API
  slug: cargoson-shipments-api
- baseURL: https://www.cargoson.com/api/v1
  baseurl_source: declared
  description: Retrieve booking, transport, and tracking details.
  name: Cargoson Transports & Tracking API
  slug: cargoson-transports-tracking-api
artifact_total: 18
collections:
- collection_type: open
  name: Cargoson Carriers API
  slug: open-cargoson-carriers-api
- collection_type: open
  name: Cargoson Carriers Price Requests API
  slug: open-cargoson-price-requests-api
- collection_type: open
  name: Cargoson Carriers Shipments API
  slug: open-cargoson-shipments-api
- collection_type: open
  name: Cargoson Carriers Transports & Tracking API
  slug: open-cargoson-transports-tracking-api
- collection_type: open
  name: Cargoson API
  slug: open-cargoson
common:
- group: other
  href: https://artifacts.apis.io/cargoson/capabilities/cargoson-capability-edges.yml
  title: Cargoson Business Capability Map
  type: CapabilityMap
  url: capabilities/cargoson-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cargoson/agentic-access/cargoson-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cargoson-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cargoson/security/cargoson-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cargoson-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cargoson/security/cargoson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargoson-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cargoson/authentication/cargoson-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cargoson-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cargoson
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cargoson
- group: company
  title: ''
  type: Website
  url: https://www.cargoson.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cargoson.com/en/integrations
- group: commercial
  href: https://artifacts.apis.io/cargoson/plans/cargoson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cargoson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cargoson/rate-limits/cargoson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cargoson-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cargoson/finops/cargoson-finops.yml
  title: ''
  type: FinOps
  url: finops/cargoson-finops.yml
created: '2026-06-21'
description: Cargoson is an Estonian B2B cloud transport management software (TMS) platform for manufacturers and wholesalers. Its unified REST API lets shippers request freight rates, book shipments, generate labels, and track deliveries across 2,000+ carriers using one set of endpoints, authentication, and data formats. Cargoson is carrier-neutral; customers contract directly with their own carriers and upload their own freight rates.
finops:
- has_sources: true
  method: generated
  name: Cargoson Finops
  primary_unit: ''
  service_category: Logistics and Transport Management
  slug: cargoson-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cargoson.png
layout: provider
modified: '2026-06-21'
name: Cargoson
nav: Providers
network: true
overview: 'Cargoson publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Carriers API, Price Requests API, Shipments API, and 2 more. Tagged areas include Transport Management, TMS, Freight, Shipping, and Logistics.


  The Cargoson catalog on APIs.io includes 1 Spectral governance ruleset.


  Cargoson''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Cargoson Plans Pricing
  plan_count: 4
  slug: cargoson-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Cargoson Rate Limits
  slug: cargoson-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Cargoson API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: cargoson-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 20.4
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.04
  coverage:
    artifact_dirs: 15
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 22.1
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 28.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 18.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cargoson/cargoson-2026-07-25T204610.png
security:
- kind: authentication
  name: Cargoson Authentication
  slug: cargoson-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cargoson Domain Security
  slug: cargoson-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cargoson Vulnerability Disclosure
  slug: cargoson-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cargoson
tags:
- Transport Management
- TMS
- Freight
- Shipping
- Logistics
- Carrier
website: https://www.cargoson.com/
---
