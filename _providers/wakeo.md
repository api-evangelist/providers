---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    auth_clarity: negotiable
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Wakeo Agentic Access
  operation_count: 10
  slug: wakeo-agentic-access
  summary_line: 10 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wakeo.co
  baseurl_source: declared
  description: Register and manage tracked shipments / transport orders across sea, air, road, rail, and parcel. (Modeled.)
  name: Wakeo Shipments API
  slug: wakeo-shipments-api
- baseURL: https://api.wakeo.co
  baseurl_source: declared
  description: Predictive ETAs, positions, and milestone events for a tracked shipment. (Modeled.)
  name: Wakeo Tracking API
  slug: wakeo-tracking-api
- baseURL: https://api.wakeo.co
  baseurl_source: declared
  description: Subscriptions that push tracking and ETA updates to a customer endpoint. (Modeled.)
  name: Wakeo Webhooks API
  slug: wakeo-webhooks-api
artifact_total: 14
collections:
- collection_type: open
  name: Wakeo Visibility Shipments API
  slug: open-wakeo-shipments-api
- collection_type: open
  name: Wakeo Visibility Shipments Tracking API
  slug: open-wakeo-tracking-api
- collection_type: open
  name: Wakeo Visibility Shipments Webhooks API
  slug: open-wakeo-webhooks-api
- collection_type: open
  name: Wakeo Visibility API (Modeled)
  slug: open-wakeo
common:
- group: other
  href: https://artifacts.apis.io/wakeo/capabilities/wakeo-capability-edges.yml
  title: Wakeo Business Capability Map
  type: CapabilityMap
  url: capabilities/wakeo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wakeo/agentic-access/wakeo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wakeo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wakeo/security/wakeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wakeo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wakeo/authentication/wakeo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wakeo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wakeo
- group: company
  title: ''
  type: Website
  url: https://wakeo.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wakeo.co/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/wakeo/plans/wakeo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wakeo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wakeo/rate-limits/wakeo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wakeo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wakeo/finops/wakeo-finops.yml
  title: ''
  type: FinOps
  url: finops/wakeo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://wakeo.co/blog/
created: '2026-07-12'
description: Wakeo is a Paris-based SaaS platform for real-time multimodal supply-chain visibility across sea, air, road, rail, and parcel. It combines carrier, telematics, and AIS tracking data with data-science predictions to deliver predictive door-to-door ETAs, milestone events, congestion and disruption alerts, carbon-footprint reporting, and route reliability scoring. Wakeo's REST API and webhooks let customers pull transport orders and push enriched ETAs and tracking updates into a TMS, ERP, or MRP. The API is enterprise and customer-provisioned - the reference at docs.wakeo.co is behind a password wall and access is granted by Wakeo Customer Success or support@wakeo.co.
finops:
- has_sources: true
  method: generated
  name: Wakeo Finops
  primary_unit: ''
  service_category: Supply Chain Visibility
  slug: wakeo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wakeo.png
layout: provider
modified: '2026-07-12'
name: Wakeo
nav: Providers
network: true
overview: 'Wakeo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Shipments API, Tracking API, and Webhooks API. Tagged areas include Supply Chain, Transportation Visibility, Real-Time Visibility, Multi-Modal, and Logistics.


  The Wakeo catalog on APIs.io includes 1 Spectral governance ruleset.


  Wakeo''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Wakeo Plans Pricing
  plan_count: 1
  slug: wakeo-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Wakeo Rate Limits
  slug: wakeo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Wakeo API Rules
  rule_count: 62
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 1
  slug: wakeo-rules
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.51
      facet: regulatory
      mean: 17.9
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 21.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 34.7
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wakeo/wakeo-2026-09-02T170501.png
security:
- kind: authentication
  name: Wakeo Authentication
  slug: wakeo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Wakeo Domain Security
  slug: wakeo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wakeo
tags:
- Supply Chain
- Transportation Visibility
- Real-Time Visibility
- Multi-Modal
- Logistics
- Shipment Tracking
- ETA
- Freight
- Supply Chain Visibility
- Software-as-a-Service
website: https://wakeo.co
---
