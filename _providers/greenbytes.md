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
common:
- group: other
  href: https://artifacts.apis.io/greenbytes/hosts/greenbytes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greenbytes-hosts.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
coverage:
  checked: '2026-11-25'
  detail: GreenBytes was acquired by Oracle in 2014 and its former domain green-bytes.com now redirects to Oracle Support contact page, so no API surface of its own remains.
  evidence:
  - status: 200
    url: http://www.green-bytes.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: GreenBytes was a data-storage and desktop-virtualization company (patented VDI IO-offload and inline data deduplication) backed by Battery Ventures, and was acquired by Oracle in June 2014. Its product line was absorbed into Oracle and the former green-bytes.com domain now redirects to Oracle Support. The company has no independent, active developer portal, OpenAPI definition, or public API surface, so the enrichment pipeline found no real API artifacts to add. It is retained in the API Evangelist network as a historical Battery Ventures portfolio-lead stub.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/greenbytes.png
layout: provider
modified: '2026-11-25'
name: GreenBytes
nav: Providers
network: true
overview: GreenBytes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Virtualization, Data Deduplication, and VDI.
random_paper: 0
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 0.0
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
slug: greenbytes
tags:
- Company
- Storage
- Virtualization
- Data Deduplication
- VDI
- Acquired
- Defunct
---
