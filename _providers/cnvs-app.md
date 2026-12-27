---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: cnvs.app Agentic Access
  operation_count: 37
  slug: cnvs-app-agentic-access
  summary_line: 37 operations · 19 acting
api_count: 1
apis:
- baseURL: https://cnvs.app
  baseurl_source: declared
  description: Endpoints designed for LLM consumption — schematic SVG previews and clean JSON snapshots.
  name: cnvs.app AI Facing API
  slug: cnvs-app-ai-facing-api
- baseURL: https://cnvs.app
  baseurl_source: declared
  conformant_ops: 0
  description: Create, read and delete boards.
  name: cnvs.app Boards API
  slug: cnvs-app-boards-api
- baseURL: https://cnvs.app
  baseurl_source: declared
  conformant_ops: 1
  description: Service-level discovery documents for AI agents and MCP clients.
  name: cnvs.app Discovery API
  slug: cnvs-app-discovery-api
- baseURL: https://cnvs.app
  baseurl_source: declared
  description: Add / update / move / delete draw-board items (texts, strokes, images, links). Mirrors MCP tools one-to-one.
  name: cnvs.app Items API
  slug: cnvs-app-items-api
- baseURL: https://cnvs.app
  baseurl_source: declared
  description: 'Todo-mode kanban board: mode switch, columns, tasks, row (lane) titles, and shared column width. Mirrors the MCP kanban tools one-to-one (`set_board_mode`, `create_column`, `create_task`, `move_task`,'
  name: cnvs.app Kanban API
  slug: cnvs-app-kanban-api
- baseURL: https://cnvs.app
  baseurl_source: declared
  description: The Reads API from cnvs.app — 2 operation(s) for reads.
  name: cnvs.app Reads API
  slug: cnvs-app-reads-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/cnvs-app/capabilities/cnvs-app-capability-edges.yml
  title: cnvs.app Business Capability Map
  type: CapabilityMap
  url: capabilities/cnvs-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cnvs-app/agentic-access/cnvs-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cnvs-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cnvs-app/rate-limits/cnvs-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cnvs-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cnvs-app/plans/cnvs-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cnvs-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cnvs-app/rules/cnvs-app-rules.yml
  title: ''
  type: Spectral
  url: rules/cnvs-app-rules.yml
- group: design
  href: https://artifacts.apis.io/cnvs-app/json-ld/cnvs-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cnvs-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/cnvs-app/vocabulary/cnvs-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cnvs-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cnvs-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cnvs-app/data-model/cnvs-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cnvs-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/cnvs-app/conventions/cnvs-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cnvs-app-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://cnvs.app/about/#security
- group: operate
  href: https://artifacts.apis.io/cnvs-app/lifecycle/cnvs-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cnvs-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cnvs-app/lifecycle/cnvs-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cnvs-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cnvs-app/errors/cnvs-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cnvs-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cnvs-app/conformance/cnvs-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cnvs-app-conformance.yml
- group: other
  href: https://artifacts.apis.io/cnvs-app/overlays/cnvs-app-http-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cnvs-app-http-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cnvs-app/llms/cnvs-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cnvs-app-llms.txt
- group: build
  href: https://artifacts.apis.io/cnvs-app/mcp/cnvs-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cnvs-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cnvs-app/mcp/cnvs-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cnvs-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cnvs-app/well-known/cnvs-app-whenmeet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnvs-app-whenmeet-security.txt
- group: auth
  href: https://artifacts.apis.io/cnvs-app/well-known/cnvs-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnvs-app-security.txt
- group: auth
  href: https://artifacts.apis.io/cnvs-app/well-known/cnvs-app-mcpfinder-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnvs-app-mcpfinder-security.txt
- group: auth
  href: https://artifacts.apis.io/cnvs-app/well-known/cnvs-app-maxcv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnvs-app-maxcv-security.txt
- group: auth
  href: https://artifacts.apis.io/cnvs-app/well-known/cnvs-app-free-sign-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cnvs-app-free-sign-security.txt
- group: agent
  href: https://artifacts.apis.io/cnvs-app/well-known/cnvs-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cnvs-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/cnvs-app/hosts/cnvs-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cnvs-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/cnvs-app/vendors/cnvs-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cnvs-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/cnvs-app/packages/cnvs-app-packages.yml
  title: ''
  type: SDKs
  url: packages/cnvs-app-packages.yml
- group: build
  href: https://artifacts.apis.io/cnvs-app/packages/cnvs-app-packages.yml
  title: ''
  type: Packages
  url: packages/cnvs-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/cnvs-app/authentication/cnvs-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cnvs-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cnvs-app/security/cnvs-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cnvs-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cnvs-app/security/cnvs-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnvs-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cnvs.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cnvs.app/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://cnvs.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://cnvs.app/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://cnvs.app/pricing/
- group: operate
  title: ''
  type: Support
  url: https://cnvs.app/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cnvs.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cnvs.app/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cnvs.app/llms.txt
- group: commercial
  href: https://artifacts.apis.io/cnvs-app/terms/cnvs-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cnvs-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cnvs-app/privacy/cnvs-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cnvs-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cnvs-app/eligibility/cnvs-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cnvs-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cnvs-app/ai-preferences/cnvs-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cnvs-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cnvs-app/data-license/cnvs-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cnvs-app-data-license.yml
created: '2026-11-04'
description: cnvs.app is a free, no-signup, real-time collaborative whiteboard in the browser, operated by Coder AI (coderai.dev). Users open a canvas, share the link and draw and write together with WebSocket sync; any board can switch to a kanban todo mode, render Mermaid diagrams from text, and install as a PWA with offline access to cached boards. It exposes a public Model Context Protocol (MCP) endpoint at https://cnvs.app/mcp and a REST API so AI assistants such as Claude can read and edit the same live board as humans.
image: https://cnvs.app/og.png
json_schemas:
- name: AddImageRequest
  property_count: 8
  slug: cnvs-app-add-image-request
- name: AddTextRequest
  property_count: 8
  slug: cnvs-app-add-text-request
- name: BoardImportContent
  property_count: 7
  slug: cnvs-app-board-import-content
- name: BoardSnapshot
  property_count: 7
  slug: cnvs-app-board-snapshot
- name: CreateBoardResponse
  property_count: 6
  slug: cnvs-app-create-board-response
- name: Task
  property_count: 11
  slug: cnvs-app-task
jsonld:
- class_count: 18
  name: Cnvs App Context
  property_count: 38
  slug: cnvs-app-context
layout: provider
mcp_servers:
- description: 'Official public remote MCP server for cnvs.app. Live probe on 2026-11-04: GET /mcp returned a discovery stub (name cnvs-mcp 0.1.0, protocolVersion 2025-06-18, transport streamable-http); JSON-RPC init'
  name: cnvs.app MCP server
  slug: cnvs-app-mcp-server
modified: '2026-11-04'
name: cnvs.app
nav: Providers
network: true
overview: 'cnvs.app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including AI Facing API, Boards API, Discovery API, and 3 more. Tagged areas include Company, Whiteboard, Collaboration, Real-Time, and Kanban.


  The cnvs.app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  cnvs.app''s developer surface includes authentication, documentation, API reference, pricing, support, and 41 more developer resources.'
plans:
- name: cnvs.app Plans Pricing
  plan_count: 1
  slug: cnvs-app-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 7
  name: cnvs.app Rate Limits
  slug: cnvs-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: cnvs.app API Rules
  rule_count: 69
  severity_counts:
    error: 54
    hint: 0
    info: 6
    warn: 9
  slug: cnvs-app-rules
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.29
  coverage:
    artifact_dirs: 33
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 72.3
    developer_ergonomics: 55.8
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: cnvs.app Authentication
  slug: cnvs-app-authentication
  summary_line: none/apiKey · 3 schemes
- kind: domain-security
  name: cnvs.app Domain Security
  slug: cnvs-app-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: cnvs.app Vulnerability Disclosure
  slug: cnvs-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: cnvs-whiteboard
  slug: cnvs-app-cnvs-whiteboard
  url: https://artifacts.apis.io/cnvs-app/skills/cnvs-app-cnvs-whiteboard.md
- name: mcp-listen
  slug: cnvs-app-mcp-listen
  url: https://artifacts.apis.io/cnvs-app/skills/cnvs-app-mcp-listen.md
- name: cnvs-app-read-and-annotate-a-board
  slug: cnvs-app-read-and-annotate-a-board
  url: https://artifacts.apis.io/cnvs-app/skills/cnvs-app-read-and-annotate-a-board.md
- name: cnvs-app-run-a-kanban-board
  slug: cnvs-app-run-a-kanban-board
  url: https://artifacts.apis.io/cnvs-app/skills/cnvs-app-run-a-kanban-board.md
slug: cnvs-app
tags:
- Company
- Whiteboard
- Collaboration
- Real-Time
- Kanban
- MCP
- AI Agents
- Diagramming
website: https://cnvs.app/
---
