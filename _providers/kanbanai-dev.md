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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kanban AI provides AI‑enhanced kanban board functionality via its MCP and documented endpoints.
  name: Kanban AI
  slug: kanban-ai
- description: 'kanbanai-dev API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: kanbanai-dev API
  slug: kanbanai-dev-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/kanbanai-dev/capabilities/kanbanai-dev-capability-edges.yml
  title: kanbanai-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/kanbanai-dev-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/kanbanai-dev/rules/kanbanai-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/kanbanai-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/kanbanai-dev/json-ld/kanbanai-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kanbanai-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/kanbanai-dev/vocabulary/kanbanai-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kanbanai-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kanbanai-dev/data-model/kanbanai-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kanbanai-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://kanbanai.dev/privacy-policy
- group: design
  href: https://artifacts.apis.io/kanbanai-dev/conformance/kanbanai-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kanbanai-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kanbanai-dev/llms/kanbanai-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kanbanai-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/kanbanai-dev/mcp/kanbanai-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/kanbanai-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/kanbanai-dev/mcp/kanbanai-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kanbanai-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/kanbanai-dev/well-known/kanbanai-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kanbanai-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/kanbanai-dev/well-known/kanbanai-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kanbanai-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/kanbanai-dev/hosts/kanbanai-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kanbanai-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/kanbanai-dev/vendors/kanbanai-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kanbanai-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kanbanai.dev/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kanbanai.dev/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://kanbanai.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://kanbanai.dev/docs
- group: auth
  href: https://artifacts.apis.io/kanbanai-dev/security/kanbanai-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kanbanai-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kanbanai-dev/security/kanbanai-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanbanai-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kanbanai.dev/
coverage:
  checked: '2026-11-13'
  detail: MCP endpoint https://kanbanai.dev/api/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://kanbanai.dev/api/mcp
  reason: auth-required
  state: gated
created: '2026-11-13'
description: Kanban AI provides an AI‑powered kanban board and task planning web app for builders and small teams. It offers kanban columns, sprints, comments, and an AI sidebar that can suggest task breakdowns, next steps, and dynamic weekly task management. The service includes collaboration features such as email invitations and read‑only public links, and integrates with MCP‑compatible tools like Claude and Cursor.
image: https://kanbanai.dev/og-image.png
json_schemas:
- name: PostApiMcpRequest
  property_count: 1
  slug: kanbanai-dev-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 3
  slug: kanbanai-dev-post-api-mcp-response
jsonld:
- class_count: 2
  name: Kanbanai Dev Context
  property_count: 1
  slug: kanbanai-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at kanbanai.dev.
  name: kanbanai-dev MCP Server
  slug: kanbanai-dev-mcp-yml
modified: '2026-11-13'
name: kanbanai-dev
nav: Providers
network: true
overview: 'kanbanai-dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Kanban, Project Management, and AI Assistance.


  The kanbanai-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  kanbanai-dev''s developer surface includes documentation and 20 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: kanbanai-dev API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: kanbanai-dev-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 22.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kanbanai-dev/kanbanai-dev-2026-12-08T222410.png
security:
- kind: domain-security
  name: kanbanai-dev Domain Security
  slug: kanbanai-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: kanbanai-dev Vulnerability Disclosure
  slug: kanbanai-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kanbanai-dev
tags:
- Kanban
- Project Management
- AI Assistance
website: https://kanbanai.dev/
---
