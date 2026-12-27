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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Core REST API for generating price quotes for truckload shipments, tendering loads to Uber Freight''s carrier network, and cancelling tenders. Returns guaranteed spot rates with expiration timestamps. '
  name: Uber Freight Loads API
  slug: uber-freight-loads-api
- description: Scheduling API implementing the Scheduling Standards Consortium (SSC) Technical Standard for automated dock appointment booking across Uber Freight's TMS network of 1,500+ facilities. Enables carriers
  name: Uber Freight Scheduling API
  slug: uber-freight-scheduling-api
- description: Provides real-time shipment visibility from pickup through delivery across Uber Freight's carrier network. Used by TMS integrations with Oracle Transportation Management, SAP, Blue Yonder, and BluJay.
  name: Uber Freight Real-Time Tracking API
  slug: uber-freight-real-time-tracking-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/uber-freight/security/uber-freight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uber-freight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uberfreight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.uberfreight.com/get-started
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/uber
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uber-freight/
- group: company
  title: ''
  type: Blog
  url: https://www.uberfreight.com/en-US/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uberfreight.com/en-US/partners/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://uber.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://x.com/UberFreight
- group: commercial
  href: https://artifacts.apis.io/uber-freight/plans/uber-freight-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uber-freight-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uber-freight/rate-limits/uber-freight-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uber-freight-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uber-freight/finops/uber-freight-finops.yml
  title: ''
  type: FinOps
  url: finops/uber-freight-finops.yml
created: '2026-06-13'
description: Uber Freight is a digital freight brokerage platform providing 24/7 access to truckload freight with instant quoting and booking, real-time shipment visibility, lane management, and carrier network pricing. Its REST APIs enable shippers and TMS platforms to generate price quotes, tender loads, cancel tenders, and automate facility scheduling — all backed by a network of 50,000+ carriers across the U.S. and Europe. API access uses OAuth 2.0 client credentials and requires approval of the freight.loads scope through the Uber developer portal.
finops:
- has_sources: false
  method: generated
  name: Uber Freight Finops
  primary_unit: ''
  service_category: ''
  slug: uber-freight-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uber-freight.png
layout: provider
modified: '2026-06-13'
name: Uber Freight
nav: Providers
network: true
overview: 'Uber Freight is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Freight, Logistics, Trucking, Shipping, and Transportation.


  Uber Freight''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Uber Freight Plans Pricing
  plan_count: 2
  slug: uber-freight-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: Uber Freight Rate Limits
  slug: uber-freight-rate-limits
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 26.2
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uber-freight/uber-freight-2026-06-20T195933.png
security:
- kind: domain-security
  name: Uber Freight Domain Security
  slug: uber-freight-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: uber-freight
tags:
- Freight
- Logistics
- Trucking
- Shipping
- Transportation
- Supply Chain
- Truckload
- Carrier Network
- TMS
- Digital Freight Broker
website: https://www.uberfreight.com/
---
