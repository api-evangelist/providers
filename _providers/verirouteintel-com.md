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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/verirouteintel-com/hosts/verirouteintel-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verirouteintel-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/verirouteintel-com/security/verirouteintel-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verirouteintel-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verirouteintel.com/
coverage:
  checked: '2026-10-31'
  detail: OpenAPI at https://api.verirouteintel.com/openapi.json is unrelated to Veriroute Intel.
  evidence:
  - status: 200
    url: https://api.verirouteintel.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 'verirouteintel-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: GetApiV1ReportsUsageResponse
  property_count: 6
  slug: verirouteintel-com-get-api-v1-reports-usage-response
- name: PostApiV1JobsRequest
  property_count: 5
  slug: verirouteintel-com-post-api-v1-jobs-request
- name: PostApiV1LrnRequest
  property_count: 5
  slug: verirouteintel-com-post-api-v1-lrn-request
- name: PostApiV1LrnResponse
  property_count: 7
  slug: verirouteintel-com-post-api-v1-lrn-response
- name: PostApiV1SpamReportRequest
  property_count: 4
  slug: verirouteintel-com-post-api-v1-spam-report-request
- name: PostApiV1TrustResponse
  property_count: 8
  slug: verirouteintel-com-post-api-v1-trust-response
jsonld:
- class_count: 30
  name: Verirouteintel Com Context
  property_count: 59
  slug: verirouteintel-com-context
layout: provider
modified: '2026-10-31'
name: verirouteintel-com
nav: Providers
network: true
overview: 'verirouteintel-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The verirouteintel-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: verirouteintel-com API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: verirouteintel-com-rules
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 30.5
    catalog_earned_first_party: 0.0
    catalog_gap: 84.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 19.4
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: verirouteintel-com Domain Security
  slug: verirouteintel-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: verirouteintel-com
tags:
- Company
website: https://verirouteintel.com/
---
