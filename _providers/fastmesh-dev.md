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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Polymorphic 5-domain deterministic ad creative compiler, vector SVG renderer, and policy pre-flight API.
  name: Ad-Anything API
  slug: ad-anything-api
- baseURL: https://ad.fastmesh.dev
  baseurl_source: declared
  description: 'Deterministic ad creative compilation engine covering public landing page hook dissection (SSRF-safe with 7d-30d verified-hit archive caching), 30+ platform-compliant ad scripts (Meta, TikTok, Google '
  name: Ad-Anything API API
  slug: ad-anything-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/rules/fastmesh-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/fastmesh-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/json-ld/fastmesh-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fastmesh-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/vocabulary/fastmesh-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastmesh-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/data-model/fastmesh-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fastmesh-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/conventions/fastmesh-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fastmesh-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/conventions/fastmesh-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fastmesh-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/errors/fastmesh-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastmesh-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastmesh-dev/conformance/fastmesh-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastmesh-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastmesh-dev/llms/fastmesh-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastmesh-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/fastmesh-dev/mcp/fastmesh-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fastmesh-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/fastmesh-dev/hosts/fastmesh-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fastmesh-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fastmesh-dev/security/fastmesh-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastmesh-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastmesh.dev/
created: '2026-12-24'
description: 'Apex Platform Genome Radar is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: CompileRequest
  property_count: 15
  slug: fastmesh-dev-compile-request
- name: CompileResponse
  property_count: 18
  slug: fastmesh-dev-compile-response
- name: HealthResponse
  property_count: 7
  slug: fastmesh-dev-health-response
- name: PreflightRequest
  property_count: 7
  slug: fastmesh-dev-preflight-request
- name: SvgRequest
  property_count: 12
  slug: fastmesh-dev-svg-request
- name: WebhookResult
  property_count: 12
  slug: fastmesh-dev-webhook-result
jsonld:
- class_count: 12
  name: Fastmesh Dev Context
  property_count: 64
  slug: fastmesh-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at ad.fastmesh.dev.
  name: Apex Platform Genome Radar MCP Server
  slug: fastmesh-dev-mcp-yml
modified: '2026-12-24'
name: Apex Platform Genome Radar
nav: Providers
network: true
overview: 'Apex Platform Genome Radar publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Ad-Anything API API, and 1 more. Tagged areas include Company.


  The Apex Platform Genome Radar catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Apex Platform Genome Radar API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: fastmesh-dev-rules
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.28
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Apex Platform Genome Radar Domain Security
  slug: fastmesh-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fastmesh-dev
tags:
- Company
website: https://fastmesh.dev/
---
