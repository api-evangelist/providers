---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
created: '2026-07-17'
description: Diligent Software is an entry harvested from Battery Ventures' public "list of all companies" (https://www.battery.com/list-of-all-companies/), where it is marked with an asterisk denoting an EXITED investment. Battery publishes only the company name for this entry — no URL, no sector, no description, and no acquisition or IPO detail — so the underlying company could not be positively identified during enrichment. It appears to be a legacy/defunct or long-since-acquired enterprise software investment rather than an operating API provider. The only live host at diligentsoftware.com is an unrelated single-proprietor custom .NET software consultancy in Liberty Hill, Texas (Peter Stephens), whose static site has not been updated since February 2014; it is NOT treated as this company. This profile is explicitly NOT Diligent Corporation, the GRC/board-management vendor at diligent.com — that company is catalogued separately in the network as diligent-boards (developer.diligent.com,
  HighBond/Entities/ESG/Workflow APIs) — and it is NOT Diligent AI (godiligent.ai), the KYC/AML compliance API catalogued as diligent. No developer portal, documentation, OpenAPI, SDK, package, well-known surface, or event surface was found for this entry. No artifacts were produced because none exist to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/diligent-software.png
layout: provider
modified: '2026-07-20'
name: Diligent Software
nav: Providers
network: true
overview: Diligent Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Battery Ventures, Unidentified, and Software.
random_paper: 8
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.67
  coverage:
    artifact_dirs: 0
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 1.7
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
slug: diligent-software
tags:
- Company
- Battery Ventures
- Unidentified
- Software
---
