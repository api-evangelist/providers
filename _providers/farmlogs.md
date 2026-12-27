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
  - '{''url'': ''https://www.farmlogs.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.bushelpowered.com/farmers — a different registrable domain (farmlogs.com -> bushelpowered.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: Field boundary mapping and per-field record-keeping, the original core of FarmLogs. This capability now lives inside Bushel Farm (formerly Bushel Farm/FarmLogs); no self-serve public REST reference, b
  name: FarmLogs Fields
  slug: fields
- description: In-season multispectral satellite imagery used to spot yield threats, stress, and management issues field-by-field. A marquee FarmLogs feature historically; no openly documented public imagery API end
  name: FarmLogs Satellite Imagery / NDVI
  slug: satellite-imagery
- description: 'Field-level rainfall and weather tracking with season-over-season comparisons. Bushel Farm continues to market a "Stop Checking Your Rain Gauges" rainfall feature descended from FarmLogs, but exposes '
  name: FarmLogs Weather & Rainfall
  slug: weather
- description: 'Yield tracking, cost-of-production, and field/crop/farm-level profit-and-loss calculations. Bushel Farm''s marketing page notes production records can be shared "into your ERP or database using an API '
  name: FarmLogs Yield & Profitability
  slug: yield-and-profitability
- description: Field activity logging and in-field scouting notes, plus machine/equipment activity ingested from John Deere Operations Center and Climate FieldView integrations. These are inbound partner integration
  name: FarmLogs Activities & Scouting
  slug: activities-and-scouting
artifact_total: 10
collections:
- collection_type: open
  name: FarmLogs API
  slug: open-farmlogs
common:
- group: auth
  href: https://artifacts.apis.io/farmlogs/security/farmlogs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/farmlogs-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/farmlogs
- group: company
  title: ''
  type: Website
  url: https://www.farmlogs.com
- group: docs
  title: ''
  type: Documentation
  url: https://bushelpowered.com/solutions/farm-management/
- group: commercial
  href: https://artifacts.apis.io/farmlogs/plans/farmlogs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/farmlogs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/farmlogs/rate-limits/farmlogs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/farmlogs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/farmlogs/finops/farmlogs-finops.yml
  title: ''
  type: FinOps
  url: finops/farmlogs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://bushelpowered.com/blog
created: '2026-07-03'
description: FarmLogs was a farm management platform founded in 2011 (by Jesse Vollmar and Brad Koch, operating as AgriSight Inc.) offering field mapping, in-season satellite imagery, weather/rainfall tracking, yield estimation, and profitability tools for row-crop farmers. FarmLogs was acquired by Bushel in June 2021, and in March 2023 Bushel retired the FarmLogs brand in favor of "Bushel Farm," the next generation of its farm management software. As of this review, farmlogs.com 301-redirects to bushelfarm.com, which itself redirects to bushelpowered.com - the standalone FarmLogs product and website no longer exist. Bushel does publish a public API, but it is for a separate product line (Bushel Fulfillment and Bushel Production, covering grain contracts and scale-ticket data for grain merchandising) rather than for the FarmLogs-lineage farm-management capabilities (fields, imagery, weather, yield). No self-serve, openly documented public API exists for the farm-management product as of
  the review date.
finops:
- has_sources: true
  method: generated
  name: FarmLogs Finops
  primary_unit: ''
  service_category: Software as a Service
  slug: farmlogs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/farmlogs.png
layout: provider
modified: '2026-07-03'
name: FarmLogs
nav: Providers
network: true
overview: 'FarmLogs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Fields, Satellite Imagery / NDVI, Weather & Rainfall, and 2 more. Tagged areas include Agriculture, Farm Management, Precision Agriculture, Satellite Imagery, and Acquired.


  FarmLogs'' developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: FarmLogs Plans Pricing
  plan_count: 1
  slug: farmlogs-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: FarmLogs Rate Limits
  slug: farmlogs-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.04
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/farmlogs/farmlogs-2026-07-25T214231.png
security:
- kind: domain-security
  name: FarmLogs Domain Security
  slug: farmlogs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: farmlogs
tags:
- Agriculture
- Farm Management
- Precision Agriculture
- Satellite Imagery
- Acquired
- Discontinued Brand
website: https://www.farmlogs.com
---
