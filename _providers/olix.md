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
  href: https://artifacts.apis.io/olix/security/olix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/olix-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://olix.com/news
- group: company
  title: ''
  type: Website
  url: https://olix.com/
created: '2026-07-17'
description: Olix (OLIX Computing) is a stealth-stage hardware company building a new computing architecture that integrates SRAM with photonics to address the computational bottlenecks of large-scale AI deployment. The company positions its SRAM-plus-photonics design to surpass HBM-based architectures on throughput-per-megawatt and total cost of ownership while outperforming silicon-only alternatives on speed and latency as frontier-model demand compounds faster than today's infrastructure can scale. Backed by Creandum, Olix is currently pre-product and hiring across the US and UK; it publishes no public API, SDK, developer portal, or documentation at this time. This profile was surfaced as a Creandum portfolio company and added to the API Evangelist network as an enrichment lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/olix.png
layout: provider
modified: '2026-10-06'
name: Olix
nav: Providers
network: true
overview: 'Olix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Hardware, Semiconductors, and Photonics.


  Olix''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.48
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/olix/olix-2026-10-11T191158.png
security:
- kind: domain-security
  name: Olix Domain Security
  slug: olix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: olix
tags:
- Company
- Artificial Intelligence
- Hardware
- Semiconductors
- Photonics
- Computing
- AI Infrastructure
- Deep Tech
website: https://olix.com/
---
