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
  href: https://artifacts.apis.io/bluelabs/security/bluelabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluelabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withbluelabs.ai
created: '2026-07-17'
description: BlueLabs (withbluelabs.ai) is an early-stage artificial intelligence company building toward "emotional intelligence at scale." Its core technology, Blue-JST, is described as a novel dual reward mechanism designed to balance relationships and utility — an approach grounded in reward modeling and reinforcement learning. The company is backed by Forerunner Ventures and is actively hiring research talent. As of this profile it publishes a single marketing site (built on Webflow) with no public API, developer documentation, or SDK surface; this record will be enriched as a developer- or agent-facing surface emerges.
image: https://cdn.prod.website-files.com/68775a207d67c3b7f2c29744/692f744a27dd446a5d0ee3df_blue-labs-webclip-image-256x256px.png
layout: provider
modified: '2026-07-18'
name: BlueLabs
nav: Providers
network: true
overview: BlueLabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Emotional Intelligence, Machine Learning, and Reinforcement Learning.
random_paper: 2
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluelabs/bluelabs-2026-07-25T203452.png
security:
- kind: domain-security
  name: BlueLabs Domain Security
  slug: bluelabs-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bluelabs
tags:
- Company
- Artificial Intelligence
- Emotional Intelligence
- Machine Learning
- Reinforcement Learning
- Research
website: https://withbluelabs.ai
---
