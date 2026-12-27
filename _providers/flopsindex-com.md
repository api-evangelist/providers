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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: FLOPS Agentic Access
  operation_count: 23
  slug: flopsindex-com-agentic-access
  summary_line: 23 operations · 11 acting
api_count: 2
apis:
- description: FLOPS Ingestion API
  name: FLOPS Ingestion API
  slug: flops-ingestion-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The Catalog API from FLOPS — 1 operation(s) for catalog.
  name: FLOPS Catalog API
  slug: flopsindex-com-catalog-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The contributor API from FLOPS — 1 operation(s) for contributor.
  name: FLOPS Contributor API
  slug: flopsindex-com-contributor-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The Health API from FLOPS — 2 operation(s) for health.
  name: FLOPS Health API
  slug: flopsindex-com-health-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The Healthz API from FLOPS — 1 operation(s) for healthz.
  name: FLOPS Healthz API
  slug: flopsindex-com-healthz-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The Metrics API from FLOPS — 1 operation(s) for metrics.
  name: FLOPS Metrics API
  slug: flopsindex-com-metrics-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The public API from FLOPS — 3 operation(s) for public.
  name: FLOPS Public API
  slug: flopsindex-com-public-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The Readyz API from FLOPS — 1 operation(s) for readyz.
  name: FLOPS Readyz API
  slug: flopsindex-com-readyz-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The sla API from FLOPS — 1 operation(s) for sla.
  name: FLOPS Sla API
  slug: flopsindex-com-sla-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The Submit API from FLOPS — 11 operation(s) for submit.
  name: FLOPS Submit API
  slug: flopsindex-com-submit-api
- baseURL: https://api.flopsindex.com
  baseurl_source: declared
  description: The Verify API from FLOPS — 1 operation(s) for verify.
  name: FLOPS Verify API
  slug: flopsindex-com-verify-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/flopsindex-com/capabilities/flopsindex-com-capability-edges.yml
  title: FLOPS Business Capability Map
  type: CapabilityMap
  url: capabilities/flopsindex-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flopsindex-com/agentic-access/flopsindex-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flopsindex-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flopsindex-com/rules/flopsindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flopsindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flopsindex-com/json-ld/flopsindex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flopsindex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/flopsindex-com/vocabulary/flopsindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flopsindex-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flopsindex-com/data-model/flopsindex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flopsindex-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/flopsindex-com/errors/flopsindex-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flopsindex-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flopsindex-com/conformance/flopsindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flopsindex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flopsindex-com/llms/flopsindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flopsindex-com-llms.txt
- group: build
  href: https://artifacts.apis.io/flopsindex-com/mcp/flopsindex-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flopsindex-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flopsindex-com/mcp/flopsindex-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flopsindex-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flopsindex-com/well-known/flopsindex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flopsindex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flopsindex-com/hosts/flopsindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flopsindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flopsindex-com/vendors/flopsindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flopsindex-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flopsindex.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/flopsindex-com/security/flopsindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flopsindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flopsindex.com/
created: '2026-11-08'
description: FLOPS provides an independent GPU rental price index, tracking on‑demand, spot and DePIN rates for GPUs such as H100, H200, B200 and A100. Updated every six hours, the service offers a free API and MCP for AI agents, enabling transparent cost comparisons across providers and supporting capital allocation, procurement and risk assessment in the AI compute market.
image: http://static1.squarespace.com/static/6986146ea0fcc6219e1bc2a5/t/698614bbcd30586bb67a706b/1770394811196/flops_logo.png?format=1500wis.yml
json_schemas:
- name: CPUContractSubmission
  property_count: 25
  slug: flopsindex-com-cpucontract-submission
- name: CPUFleetSubmission
  property_count: 19
  slug: flopsindex-com-cpufleet-submission
- name: FacilitySubmission
  property_count: 13
  slug: flopsindex-com-facility-submission
- name: FleetCorrectionSubmission
  property_count: 15
  slug: flopsindex-com-fleet-correction-submission
- name: FleetSubmission
  property_count: 14
  slug: flopsindex-com-fleet-submission
- name: SMPITransaction
  property_count: 16
  slug: flopsindex-com-smpitransaction
jsonld:
- class_count: 16
  name: Flopsindex Com Context
  property_count: 79
  slug: flopsindex-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.flopsindex.com.
  name: FLOPS MCP Server
  slug: flopsindex-com-mcp-yml
modified: '2026-11-08'
name: FLOPS
nav: Providers
network: true
overview: 'FLOPS publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Catalog API, Contributor API, Health API, and 8 more. Tagged areas include GPU, Pricing, Artificial Intelligence, Compute, and Index.


  The FLOPS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: FLOPS API Rules
  rule_count: 36
  severity_counts:
    error: 29
    hint: 0
    info: 2
    warn: 5
  slug: flopsindex-com-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 15.1
      score: 8.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.83
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 57.9
    developer_ergonomics: 0.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flopsindex-com/flopsindex-com-2026-12-08T210008.png
security:
- kind: domain-security
  name: FLOPS Domain Security
  slug: flopsindex-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flopsindex-com
tags:
- GPU
- Pricing
- Artificial Intelligence
- Compute
- Index
website: https://flopsindex.com/
---
