---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cosy/security/cosy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cosyrobo.com
- group: company
  title: ''
  type: Blog
  url: https://www.cosyrobo.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.cosyrobo.com/contact/
created: '2026-07-17'
description: COSY (CosyRobo) is a retail-technology robotics company that builds autonomous inventory robots for physical stores. Its flagship robot, SCOUT, roams store aisles using AI and machine vision to scan shelves, map products, audit stock levels, and check planogram compliance, feeding the results into a cloud-based management system so retailers can reduce out-of-stocks and improve on-shelf availability. Backed by 500 Global, the company was added to the API Evangelist network as a portfolio lead; it publishes a marketing website but does not currently expose a public developer API, documentation, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cosy.png
layout: provider
modified: '2026-07-18'
name: COSY
nav: Providers
network: true
overview: 'COSY is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Retail, Inventory, and Machine Vision.


  COSY''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.96
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cosy/cosy-2026-07-25T210458.png
security:
- kind: domain-security
  name: COSY Domain Security
  slug: cosy-domain-security
  summary_line: TLSv1.3
slug: cosy
tags:
- Company
- Robotics
- Retail
- Inventory
- Machine Vision
- Artificial Intelligence
- Autonomous Robots
website: https://cosyrobo.com
---
