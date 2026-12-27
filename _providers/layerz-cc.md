---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Layerz provides a REST API for finance data, models, items, lists, sources, and computations as documented in the API reference.
  name: Layerz REST API
  slug: layerz-rest-api
- description: 'Layerz API as documented publicly: 52 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Layerz API
  slug: layerz-cc-api
artifact_total: 17
common:
- group: operate
  href: https://artifacts.apis.io/layerz-cc/rate-limits/layerz-cc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/layerz-cc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/layerz-cc/plans/layerz-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/layerz-cc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/layerz-cc/rules/layerz-cc-rules.yml
  title: ''
  type: Spectral
  url: rules/layerz-cc-rules.yml
- group: design
  href: https://artifacts.apis.io/layerz-cc/json-ld/layerz-cc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/layerz-cc-context.jsonld
- group: design
  href: https://artifacts.apis.io/layerz-cc/vocabulary/layerz-cc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/layerz-cc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/layerz-cc/data-model/layerz-cc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/layerz-cc-data-model.yml
- group: auth
  href: https://artifacts.apis.io/layerz-cc/authentication/layerz-cc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/layerz-cc-authentication.yml
- group: design
  href: https://artifacts.apis.io/layerz-cc/conformance/layerz-cc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/layerz-cc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/layerz-cc/llms/layerz-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layerz-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/layerz-cc/mcp/layerz-cc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/layerz-cc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/layerz-cc/well-known/layerz-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layerz-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/layerz-cc/hosts/layerz-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layerz-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/layerz-cc/vendors/layerz-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layerz-cc-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://layerz.cc/trust
- group: start
  title: ''
  type: Login
  url: https://layerz.cc/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/layerzlabs
- group: docs
  title: ''
  type: APIReference
  url: https://layerz.cc/docs/reference/formulas
- group: start
  title: ''
  type: GettingStarted
  url: https://layerz.cc/docs/get-started/quickstart-mcp
- group: auth
  href: https://artifacts.apis.io/layerz-cc/security/layerz-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layerz-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layerz.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://layerz.cc/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://layerz.cc/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layerz.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layerz.cc/privacy
- group: company
  title: ''
  type: Blog
  url: https://layerz.cc/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/layerzlabs/slides-for-claude
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/layerzlabs/cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/layerzlabs/layerz-mcp
coverage:
  checked: '2026-11-15'
  detail: Documentation is public HTML but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://layerz.cc/docs/api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Layerz provides an AI‑native spreadsheet platform that enables fractional CFOs, finance teams, and financial advisors to automate monthly closes, build board packs, and maintain auditable financial models. Users import existing Excel files, connect their preferred AI assistants (Claude, ChatGPT, Grok, etc.), and export live .xlsx files while every change is versioned and traced to its source.
image: https://layerz.cc/opengraph-image?ec848b2e8e594db9
json_schemas:
- name: GetModelsIdComputeResponse
  property_count: 5
  slug: layerz-cc-get-models-id-compute-response
- name: GetModelsIdSnapshotResponse
  property_count: 9
  slug: layerz-cc-get-models-id-snapshot-response
- name: GetModelsResponse
  property_count: 1
  slug: layerz-cc-get-models-response
- name: PatchModelsIdItemsUidRequest
  property_count: 40
  slug: layerz-cc-patch-models-id-items-uid-request
- name: PatchModelsIdRequest
  property_count: 4
  slug: layerz-cc-patch-models-id-request
- name: PostMappingSetsIdMappingsRequest
  property_count: 5
  slug: layerz-cc-post-mapping-sets-id-mappings-request
- name: PostModelsIdItemsRequest
  property_count: 40
  slug: layerz-cc-post-models-id-items-request
- name: PostModelsRequest
  property_count: 8
  slug: layerz-cc-post-models-request
jsonld:
- class_count: 15
  name: Layerz Cc Context
  property_count: 62
  slug: layerz-cc-context
layout: provider
mcp_servers:
- description: Remote MCP server at layerz.cc.
  name: Layerz MCP Server
  slug: layerz-cc-mcp-yml
modified: '2026-11-15'
name: Layerz
nav: Providers
network: true
overview: 'Layerz is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Spreadsheets, Artificial Intelligence, CFO, and FP&A.


  The Layerz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Layerz''s developer surface includes authentication, API reference, getting-started guide, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Layerz Plans Pricing
  plan_count: 3
  slug: layerz-cc-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Layerz Rate Limits
  slug: layerz-cc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Layerz API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: layerz-cc-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 42.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 48.1
    discoverability: 66.7
    operational_transparency: 23.8
  previous_composite: 44.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layerz-cc/layerz-cc-2026-12-08T224051.png
security:
- kind: authentication
  name: Layerz Authentication
  slug: layerz-cc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Layerz Domain Security
  slug: layerz-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layerz-cc
tags:
- Finance
- Spreadsheets
- Artificial Intelligence
- CFO
- FP&A
website: https://layerz.cc/
---
