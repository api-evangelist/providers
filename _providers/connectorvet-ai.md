---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    mcp_registry_listing: listed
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: connectorvet Agentic Access
  operation_count: 4
  slug: connectorvet-ai-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mcp.connectorvet.ai
  baseurl_source: declared
  description: The Check API from connectorvet, for check.
  name: connectorvet Check API
  slug: connectorvet-ai-check-api
- baseURL: https://mcp.connectorvet.ai
  baseurl_source: declared
  description: The History API from connectorvet, for history.
  name: connectorvet History API
  slug: connectorvet-ai-history-api
- baseURL: https://mcp.connectorvet.ai
  baseurl_source: declared
  description: The Report API from connectorvet, for report.
  name: connectorvet Report API
  slug: connectorvet-ai-report-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/connectorvet-ai/agentic-access/connectorvet-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/connectorvet-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/connectorvet-ai/rules/connectorvet-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/connectorvet-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/connectorvet-ai/json-ld/connectorvet-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/connectorvet-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/connectorvet-ai/vocabulary/connectorvet-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/connectorvet-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/connectorvet-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/connectorvet-ai/data-model/connectorvet-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/connectorvet-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/connectorvet-ai/authentication/connectorvet-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/connectorvet-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/connectorvet-ai/errors/connectorvet-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/connectorvet-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/connectorvet-ai/conformance/connectorvet-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/connectorvet-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/connectorvet-ai/llms/connectorvet-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectorvet-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/connectorvet-ai/mcp/connectorvet-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/connectorvet-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/connectorvet-ai/well-known/connectorvet-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/connectorvet-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/connectorvet-ai/hosts/connectorvet-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/connectorvet-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/connectorvet-ai/vendors/connectorvet-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/connectorvet-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://connectorvet.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://connectorvet.ai/status
- group: auth
  title: ''
  type: Security
  url: https://connectorvet.ai/servers/c/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://connectorvet.ai/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://connectorvet.ai/servers/c/media
- group: start
  title: ''
  type: Login
  url: https://connectorvet.ai/signin
- group: other
  title: ''
  type: Leadership
  url: https://connectorvet.ai/buy/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/connectorvet
- group: auth
  href: https://artifacts.apis.io/connectorvet-ai/security/connectorvet-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectorvet-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://connectorvet.ai
- group: docs
  title: ''
  type: Documentation
  url: https://connectorvet.ai/guides
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.connectorvet.ai/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://connectorvet.ai/llms.txt
- group: other
  title: ''
  type: AIcatalog
  url: https://connectorvet.ai/.well-known/ai-catalog.json
created: '2026-12-19'
description: ConnectorVet provides a free MCP readiness checking service for remote AI model servers, grading tools from Claude, ChatGPT, GitHub Copilot, and Gemini. It offers monitoring starting at $39/month, with detailed guides on sign‑in paths, error handling, and security scanning. The platform scans for tool poisoning and helps make MCP servers agent‑ready, delivering actionable fixes and continuous monitoring.
image: https://connectorvet.ai/og/brand.png
json_schemas:
- name: Result
  property_count: 20
  slug: connectorvet-ai-result
- name: Verdict
  property_count: 0
  slug: connectorvet-ai-verdict
jsonld:
- class_count: 4
  name: Connectorvet Ai Context
  property_count: 31
  slug: connectorvet-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.connectorvet.ai.
  name: connectorvet MCP Server
  slug: connectorvet-ai-mcp-yml
modified: '2026-12-19'
name: connectorvet
nav: Providers
network: true
overview: 'connectorvet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Check API, History API, and Report API. Tagged areas include Company, Artificial Intelligence, Monitoring, Security, and MCP.


  The connectorvet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  connectorvet''s developer surface includes authentication, documentation, API reference, and 25 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: connectorvet API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: connectorvet-ai-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.43
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 60.1
    developer_ergonomics: 29.7
    discoverability: 78.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: connectorvet Authentication
  slug: connectorvet-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: connectorvet Domain Security
  slug: connectorvet-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: connectorvet-ai-check-and-get-report
  slug: connectorvet-ai-check-and-get-report
  url: https://artifacts.apis.io/connectorvet-ai/skills/connectorvet-ai-check-and-get-report.md
slug: connectorvet-ai
tags:
- Company
- Artificial Intelligence
- Monitoring
- Security
- MCP
website: https://connectorvet.ai
---
