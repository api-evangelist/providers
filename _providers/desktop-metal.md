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
- baseURL: https://www.desktopmetal.com
  baseurl_source: spec
  description: 'Live Platform provisions and manages Desktop Metal AM systems and users, and Live Monitor surfaces real-time fleet, printer, and furnace data (job/event status, time reporting, consumable usage, OEE) '
  name: Printer Fleet & Live Suite
  slug: printer-fleet-live-suite
- baseURL: https://www.desktopmetal.com
  baseurl_source: spec
  description: Build preparation and slicing software for Desktop Metal printers. The legacy Fabricate and Fabricate MFG desktop applications have been replaced and upgraded by Live Studio (cloud build preparation f
  name: Fabricate Software
  slug: fabricate-software
- baseURL: https://www.desktopmetal.com
  baseurl_source: spec
  description: Qualified metal, polymer, composite, ceramic, sand, and wood material portfolio for Desktop Metal's binder jet, Bound Metal Deposition, and DLP/polymer systems, with associated material parameters and
  name: Materials
  slug: materials
artifact_total: 8
collections:
- collection_type: open
  name: Desktop Metal
  slug: open-desktop-metal
common:
- group: company
  title: ''
  type: Blog
  url: https://www.desktopmetal.com/press
- group: auth
  href: https://artifacts.apis.io/desktop-metal/security/desktop-metal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desktop-metal-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/desktop-metal
- group: company
  title: ''
  type: Website
  url: https://www.desktopmetal.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.desktopmetal.com/products/live-suite
- group: commercial
  href: https://artifacts.apis.io/desktop-metal/plans/desktop-metal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/desktop-metal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/desktop-metal/rate-limits/desktop-metal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/desktop-metal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/desktop-metal/finops/desktop-metal-finops.yml
  title: ''
  type: FinOps
  url: finops/desktop-metal-finops.yml
created: '2026-06-20'
description: Desktop Metal designs and manufactures additive manufacturing (3D printing) hardware and software for metal and polymer parts, including binder jet and Bound Metal Deposition printers, sintering furnaces, materials, and the cloud/desktop Live Suite software (Live Platform, Live Studio, Live Build, Live Sinter, Live Monitor) that replaced the legacy Fabricate applications. As of April 2025 Desktop Metal is a subsidiary of Nano Dimension. No public or partner developer API is documented; the surfaces below are product features rather than published HTTP APIs.
finops:
- has_sources: true
  method: generated
  name: Desktop Metal Finops
  primary_unit: ''
  service_category: Manufacturing
  slug: desktop-metal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/desktop-metal.png
layout: provider
modified: '2026-10-06'
name: Desktop Metal
nav: Providers
network: true
overview: 'Desktop Metal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Printer Fleet & Live Suite, Fabricate Software, and Materials. Tagged areas include 3D Printing, Metals, Hardware, and Manufacturing Software.


  Desktop Metal''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: Desktop Metal Plans Pricing
  plan_count: 1
  slug: desktop-metal-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Desktop Metal Rate Limits
  slug: desktop-metal-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 16.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 35.8
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/desktop-metal/desktop-metal-2026-06-20T175940.png
security:
- kind: domain-security
  name: Desktop Metal Domain Security
  slug: desktop-metal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: desktop-metal
tags:
- 3D Printing
- Metals
- Hardware
- Manufacturing Software
website: https://www.desktopmetal.com
---
