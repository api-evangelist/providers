---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: Matternet's proprietary cloud platform that receives customer delivery requests, generates routes, and commands, controls, and monitors all operating Matternet assets. A consistent internal Hasura-pow
  name: Matternet Cloud Software Platform
  slug: matternet-cloud-platform
- description: Operator-facing logistics surface for requesting deliveries and tracking payload chain-of-custody across hospital, laboratory, and pharmacy workflows. Matternet has referenced a secure medical drone d
  name: Matternet Logistics Integration
  slug: matternet-logistics-integration
artifact_total: 7
collections:
- collection_type: open
  name: Matternet Cloud Platform API
  slug: open-matternet
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.matternet.com/newsroom?format=rss
- group: auth
  href: https://artifacts.apis.io/matternet/security/matternet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matternet-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/matternet-inc
- group: company
  title: ''
  type: Website
  url: https://www.matternet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.matternet.com/our-system
- group: commercial
  href: https://artifacts.apis.io/matternet/plans/matternet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matternet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/matternet/rate-limits/matternet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matternet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/matternet/finops/matternet-finops.yml
  title: ''
  type: FinOps
  url: finops/matternet-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.matternet.com/newsroom
- group: other
  title: ''
  type: ProductPage
  url: https://www.matternet.com/our-system-landing-station
created: '2026-06-20'
description: Matternet designs, builds, and operates autonomous urban drone-logistics networks for healthcare and on-demand delivery. The integrated system pairs the FAA type-certified M2 aircraft with the Matternet Station and a proprietary cloud Software Platform that routes, commands, and monitors flights. Telemetry streams from drones and stations to the cloud over an MQTT broker (HiveMQ) as protobuf messages, and a consistent internal Hasura-powered GraphQL data layer serves Matternet's operator and client applications. As of this profile, Matternet does not publish a public or self-serve developer API; integrations are delivered through partner and operator engagements.
finops:
- has_sources: true
  method: generated
  name: Matternet Finops
  primary_unit: ''
  service_category: Logistics and Delivery
  slug: matternet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/matternet.png
layout: provider
modified: '2026-10-06'
name: Matternet
nav: Providers
network: true
overview: 'Matternet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Cloud Software Platform and Logistics Integration. Tagged areas include Drone Delivery, Logistics, Healthcare, Autonomous, and UAS.


  Matternet''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Matternet Plans Pricing
  plan_count: 1
  slug: matternet-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Matternet Rate Limits
  slug: matternet-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 18.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/matternet/matternet-2026-06-20T185042.png
security:
- kind: domain-security
  name: Matternet Domain Security
  slug: matternet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matternet
tags:
- Drone Delivery
- Logistics
- Healthcare
- Autonomous
- UAS
- Telemetry
website: https://www.matternet.com/
---
