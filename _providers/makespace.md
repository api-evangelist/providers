---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://makespace.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.clutter.com/ — a different registrable domain (makespace.com -> clutter.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/makespace/security/makespace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makespace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://makespace.com
created: '2026-07-17'
description: 'makespace was a New York-founded, full-service consumer storage company (professional pickup, packing, digital photo cataloging, and on-demand redelivery) added to the API Evangelist network as a slow-ventures portfolio-lead stub for enrichment. As of this enrichment pass the makespace.com domain 301-redirects to clutter.com, the storage brand now operated as Clutter by Iron Mountain, and the company exposes no public developer program, OpenAPI/AsyncAPI specification, SDKs, MCP server, or documented API surface. This profile records the honest result of the pipeline: identity plus a live domain-security probe, with no API artifacts available to harvest.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/makespace.png
layout: provider
modified: '2026-07-20'
name: makespace
nav: Providers
network: true
overview: makespace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Consumer, Logistics, and Moving.
random_paper: 18
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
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
  previous_composite: 2.9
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/makespace/makespace-2026-07-25T225953.png
security:
- kind: domain-security
  name: makespace Domain Security
  slug: makespace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: makespace
tags:
- Company
- Storage
- Consumer
- Logistics
- Moving
- Warehousing
website: https://makespace.com
---
