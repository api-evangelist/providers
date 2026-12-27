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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Hundredth Run Agentic Access
  operation_count: 3
  slug: hundredthrun-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://hundredthrun-compute-desk.pages.dev
  baseurl_source: declared
  description: The GPU prices API from Hundredth Run — 3 operation(s) for gpu prices.
  name: Hundredth Run GPU prices API
  slug: hundredthrun-gpu-prices-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/hundredthrun/agentic-access/hundredthrun-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hundredthrun-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hundredthrun/rules/hundredthrun-rules.yml
  title: ''
  type: Spectral
  url: rules/hundredthrun-rules.yml
- group: design
  href: https://artifacts.apis.io/hundredthrun/json-ld/hundredthrun-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hundredthrun-context.jsonld
- group: design
  href: https://artifacts.apis.io/hundredthrun/vocabulary/hundredthrun-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hundredthrun-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hundredthrun/data-model/hundredthrun-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hundredthrun-data-model.yml
- group: design
  href: https://artifacts.apis.io/hundredthrun/conformance/hundredthrun-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hundredthrun-conformance.yml
- group: other
  href: https://artifacts.apis.io/hundredthrun/hosts/hundredthrun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hundredthrun-hosts.yml
- group: other
  href: https://artifacts.apis.io/hundredthrun/vendors/hundredthrun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hundredthrun-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hundredthrun/security/hundredthrun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hundredthrun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hundredthrun-compute-desk.pages.dev
- group: docs
  title: ''
  type: Documentation
  url: https://hundredthrun-compute-desk.pages.dev/open-data
- group: docs
  title: ''
  type: APIReference
  url: https://hundredthrun-compute-desk.pages.dev/api/v1/openapi.json
created: '2026-11-12'
description: Hundredth Run provides a public, keyless JSON API that aggregates GPU cloud rental prices from 26 providers. The service lists on‑demand and reserved pricing for GPUs such as H100, H200, B200, A100, and L40S, with source links and last‑checked dates. Data is updated daily and includes confidence scores for each price entry.
json_schemas:
- name: GpuSummary
  property_count: 8
  slug: hundredthrun-gpu-summary
- name: ModelEstimate
  property_count: 7
  slug: hundredthrun-model-estimate
- name: PriceRow
  property_count: 18
  slug: hundredthrun-price-row
jsonld:
- class_count: 3
  name: Hundredthrun Context
  property_count: 28
  slug: hundredthrun-context
layout: provider
modified: '2026-11-12'
name: Hundredth Run
nav: Providers
network: true
overview: 'Hundredth Run publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: GPU prices API. Tagged areas include Company, GPU, Pricing, and Data.


  The Hundredth Run catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hundredth Run''s developer surface includes documentation, API reference, and 10 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Hundredth Run API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: hundredthrun-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 27.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hundredthrun/hundredthrun-2026-12-08T215441.png
security:
- kind: domain-security
  name: Hundredth Run Domain Security
  slug: hundredthrun-domain-security
  summary_line: TLSv1.3
slug: hundredthrun
tags:
- Company
- GPU
- Pricing
- Data
website: https://hundredthrun-compute-desk.pages.dev
---
