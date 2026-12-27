---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: FastDrop Agentic Access
  operation_count: 7
  slug: fastdrop-dev-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://fastdrop.dev
  baseurl_source: declared
  description: Liveness probes for the API itself
  name: FastDrop Health API
  slug: fastdrop-dev-health-api
- baseURL: https://fastdrop.dev
  baseurl_source: declared
  description: Model Context Protocol server over Streamable HTTP. JSON-RPC 2.0 bodies; see https://modelcontextprotocol.io
  name: FastDrop MCP API
  slug: fastdrop-dev-mcp-api
- baseURL: https://fastdrop.dev
  baseurl_source: declared
  description: MCP Registry OpenAPI-compatible server list with FastDrop liveness metadata added under _meta
  name: FastDrop Subregistry API
  slug: fastdrop-dev-subregistry-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/fastdrop-dev/capabilities/fastdrop-dev-capability-edges.yml
  title: FastDrop Business Capability Map
  type: CapabilityMap
  url: capabilities/fastdrop-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastdrop-dev/agentic-access/fastdrop-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastdrop-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fastdrop-dev/rules/fastdrop-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/fastdrop-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/fastdrop-dev/json-ld/fastdrop-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fastdrop-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/fastdrop-dev/vocabulary/fastdrop-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastdrop-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fastdrop-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fastdrop-dev/data-model/fastdrop-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fastdrop-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/fastdrop-dev/errors/fastdrop-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastdrop-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastdrop-dev/conformance/fastdrop-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastdrop-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastdrop-dev/well-known/fastdrop-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastdrop-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastdrop-dev/hosts/fastdrop-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastdrop-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastdrop-dev/vendors/fastdrop-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastdrop-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastdrop.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastdrop.dev/privacy
- group: auth
  href: https://artifacts.apis.io/fastdrop-dev/scopes/fastdrop-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fastdrop-dev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fastdrop-dev/authentication/fastdrop-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastdrop-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fastdrop-dev/security/fastdrop-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastdrop-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastdrop.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://fastdrop.dev/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fastdrop.dev/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://fastdrop.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://fastdrop.dev/app/submit
created: '2026-11-08'
description: FastDrop operates fastdrop.dev, a launch board and liveness layer for agent‑ready software. It discovers MCP endpoints, probes them for available tools, and lets AI agents discover, submit, and vote over MCP integrations. The platform provides a searchable catalog of products, a do‑follow backlink service, and public documentation for developers to integrate their tools with AI agents.
image: https://fastdrop.dev/og.png
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: fastdrop-dev-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: fastdrop-dev-json-rpc-response
- name: ServerEntry
  property_count: 2
  slug: fastdrop-dev-server-entry
- name: ServerList
  property_count: 2
  slug: fastdrop-dev-server-list
jsonld:
- class_count: 8
  name: Fastdrop Dev Context
  property_count: 23
  slug: fastdrop-dev-context
layout: provider
modified: '2026-11-08'
name: FastDrop
nav: Providers
network: true
overview: 'FastDrop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, MCP API, and Subregistry API. Tagged areas include Company, Launch board, MCP, Artificial Intelligence, and Developer Tools.


  The FastDrop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FastDrop''s developer surface includes authentication, documentation, pricing, signup flow, and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: FastDrop API Rules
  rule_count: 67
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 2
  slug: fastdrop-dev-rules
scopes:
- name: FastDrop Scopes
  scope_count: 2
  slug: fastdrop-dev-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 43.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.22
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 71.0
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 43.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FastDrop Authentication
  slug: fastdrop-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: FastDrop Domain Security
  slug: fastdrop-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: fastdrop-dev-mcp
  slug: fastdrop-dev-mcp
  url: https://artifacts.apis.io/fastdrop-dev/skills/fastdrop-dev-mcp.md
slug: fastdrop-dev
tags:
- Company
- Launch board
- MCP
- Artificial Intelligence
- Developer Tools
- Platform
website: https://fastdrop.dev/
---
