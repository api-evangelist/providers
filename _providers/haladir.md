---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/haladir/security/haladir-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/haladir-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.haladir.com/security
- group: auth
  href: https://artifacts.apis.io/haladir/security/haladir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haladir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://haladir.com/
- group: company
  title: ''
  type: Blog
  url: https://haladir.com/blog/seed-round
- group: operate
  title: ''
  type: Support
  url: mailto:support@haladir.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/haladir/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Haladirofficial
created: '2026-07-17'
description: Haladir is a Y Combinator-backed startup building a decisional AI platform for logistics operations. Describing itself as "the decisional AI layer for logistics," Haladir unifies fragmented operational data from existing warehouse management (WMS), transportation management (TMS), and order management (OMS) systems into a single operational graph, then applies constraint-optimization solvers and machine-learning models to automate supply chain decisions across routing, picking, labor allocation, and inventory. Its approach treats large language models as formalization tools that translate messy operational rules into precise constraints for traditional solvers, rather than as decision-makers. Target customers include third-party logistics providers (3PLs), contract logistics providers, distributors, and shippers managing global supply chains. The company has raised $4.3M in seed funding led by BoxGroup and Susa Ventures. This profile currently exposes no public API or developer
  documentation; it is tracked in the API Evangelist network as a company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/haladir.png
layout: provider
modified: '2026-07-19'
name: Haladir
nav: Providers
network: true
overview: 'Haladir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Supply Chain, Artificial Intelligence, and Machine Learning.


  Haladir''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.2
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
    operational_transparency: 9.5
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haladir/haladir-2026-08-07T170044.png
security:
- kind: domain-security
  name: Haladir Domain Security
  slug: haladir-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Haladir Vulnerability Disclosure
  slug: haladir-vulnerability-disclosure
  summary_line: contact published
slug: haladir
tags:
- Company
- Logistics
- Supply Chain
- Artificial Intelligence
- Machine Learning
- Optimization
- Warehouse Management
- Y Combinator
website: https://haladir.com/
---
