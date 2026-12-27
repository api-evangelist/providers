---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: CNC Compass Agentic Access
  operation_count: 3
  slug: cnccompass-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://cnccompass.com
  baseurl_source: declared
  description: The Mcp API from CNC Compass — 1 operation(s) for mcp.
  name: CNC Compass MCP API
  slug: cnccompass-com-mcp-api
- baseURL: https://cnccompass.com
  baseurl_source: declared
  description: The Search API from CNC Compass — 1 operation(s) for search.
  name: CNC Compass Search API
  slug: cnccompass-com-search-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/cnccompass-com/capabilities/cnccompass-com-capability-edges.yml
  title: CNC Compass Business Capability Map
  type: CapabilityMap
  url: capabilities/cnccompass-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cnccompass-com/agentic-access/cnccompass-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cnccompass-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cnccompass-com/rate-limits/cnccompass-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cnccompass-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cnccompass-com/rules/cnccompass-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cnccompass-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cnccompass-com/json-ld/cnccompass-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cnccompass-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/cnccompass-com/vocabulary/cnccompass-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cnccompass-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cnccompass-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cnccompass-com/data-model/cnccompass-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cnccompass-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/cnccompass-com/conventions/cnccompass-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cnccompass-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cnccompass-com/lifecycle/cnccompass-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cnccompass-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cnccompass-com/lifecycle/cnccompass-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cnccompass-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cnccompass-com/errors/cnccompass-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cnccompass-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cnccompass-com/conformance/cnccompass-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cnccompass-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/cnccompass-com/overlays/cnccompass-com-search-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cnccompass-com-search-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cnccompass-com/llms/cnccompass-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cnccompass-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cnccompass-com/mcp/cnccompass-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cnccompass-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cnccompass-com/mcp/cnccompass-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cnccompass-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/cnccompass-com/hosts/cnccompass-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnccompass-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cnccompass-com/vendors/cnccompass-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnccompass-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cnccompass-com/authentication/cnccompass-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cnccompass-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cnccompass-com/security/cnccompass-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnccompass-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cnccompass.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cnccompass.com/#agents
- group: docs
  title: ''
  type: APIReference
  url: https://cnccompass.com/api/openapi.json
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cnccompass.com/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cnccompass.com/privacy/
- group: other
  href: https://artifacts.apis.io/cnccompass-com/privacy/cnccompass-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cnccompass-com-privacy-policy.yml
created: '2026-11-04'
description: 'CNC Compass (cnccompass.com) is a CNC sourcing index: describe a machined part and it returns a structured brief, the published CNC suppliers that fit it, and the evidence behind each match. Supplier records come from public company pages and marketplace listings, mostly Chinese machining, turning, milling, stamping and sheet-metal suppliers, and a record is marked Verified only after human review, with each fact keeping its source. Alongside a supplier directory and engineering guides (materials, tolerances, audits, certificates, lead times, Incoterms), it offers machine access: a public read-only Search API (/api/search, anonymous per-IP quota, optional X-Api-Key), an OpenAPI description, a remote MCP server at /mcp with tools search_suppliers, get_supplier and list_facets, an llms.txt and a /.well-known/ai-access.json access manifest.'
image: https://cnccompass.com/images/og-default.png
json_schemas:
- name: SearchRequest
  property_count: 8
  slug: cnccompass-com-search-request
- name: SearchResponse
  property_count: 12
  slug: cnccompass-com-search-response
jsonld:
- class_count: 7
  name: Cnccompass Com Context
  property_count: 38
  slug: cnccompass-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at cnccompass.com over streamable HTTP; 3 tools listed.
  name: CNC Compass
  slug: cnc-compass
modified: '2026-11-04'
name: CNC Compass
nav: Providers
network: true
overview: 'CNC Compass publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: MCP API and Search API. Tagged areas include Company, CNC Machining, Manufacturing, Supplier Search, and Sourcing.


  The CNC Compass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CNC Compass'' developer surface includes authentication, documentation, API reference, and 24 more developer resources.'
plans:
- name: CNC Compass Plans Pricing
  plan_count: 0
  slug: cnccompass-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: CNC Compass Rate Limits
  slug: cnccompass-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: CNC Compass API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: cnccompass-com-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.66
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CNC Compass Authentication
  slug: cnccompass-com-authentication
  summary_line: apiKey/anonymous · 2 schemes
- kind: domain-security
  name: CNC Compass Domain Security
  slug: cnccompass-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: find-cnc-suppliers
  slug: cnccompass-com-find-cnc-suppliers
  url: https://artifacts.apis.io/cnccompass-com/skills/cnccompass-com-find-cnc-suppliers.md
slug: cnccompass-com
tags:
- Company
- CNC Machining
- Manufacturing
- Supplier Search
- Sourcing
- Procurement
- MCP
- SERP
website: https://cnccompass.com/
---
