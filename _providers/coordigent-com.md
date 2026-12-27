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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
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
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Coordigent Agentic Access
  operation_count: 19
  slug: coordigent-com-agentic-access
  summary_line: 19 operations · 7 acting
api_count: 1
apis:
- description: The JSON API the coord daemon serves on the developer's own machine over a Unix socket (~/.tower/daemon.sock, e.g. GET /v1/hello, /v1/snapshot, /v1/sessions/:sid/messages, /v1/runs), and coord api, wh
  name: Coordigent Local API
  slug: local-api
- baseURL: /
  baseurl_source: spec
  description: The Agents API from Coordigent — 1 operation(s) for agents.
  name: Coordigent Agents API
  slug: coordigent-com-agents-api
- baseURL: /
  baseurl_source: spec
  description: The Events API from Coordigent — 1 operation(s) for events.
  name: Coordigent Events API
  slug: coordigent-com-events-api
- baseURL: /
  baseurl_source: spec
  description: The Items API from Coordigent — 3 operation(s) for items.
  name: Coordigent Items API
  slug: coordigent-com-items-api
- baseURL: /
  baseurl_source: spec
  description: The Me API from Coordigent — 1 operation(s) for me.
  name: Coordigent Me API
  slug: coordigent-com-me-api
- baseURL: /
  baseurl_source: spec
  description: The Projects API from Coordigent — 3 operation(s) for projects.
  name: Coordigent Projects API
  slug: coordigent-com-projects-api
- baseURL: /
  baseurl_source: spec
  description: The Stream API from Coordigent — 1 operation(s) for stream.
  name: Coordigent Stream API
  slug: coordigent-com-stream-api
- baseURL: /
  baseurl_source: spec
  description: The Threads API from Coordigent — 2 operation(s) for threads.
  name: Coordigent Threads API
  slug: coordigent-com-threads-api
- baseURL: /
  baseurl_source: spec
  description: The Webhooks API from Coordigent — 3 operation(s) for webhooks.
  name: Coordigent Webhooks API
  slug: coordigent-com-webhooks-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/coordigent-com/capabilities/coordigent-com-capability-edges.yml
  title: Coordigent Business Capability Map
  type: CapabilityMap
  url: capabilities/coordigent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coordigent-com/agentic-access/coordigent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coordigent-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coordigent-com/rate-limits/coordigent-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coordigent-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coordigent-com/rules/coordigent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/coordigent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/coordigent-com/json-ld/coordigent-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coordigent-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/coordigent-com/vocabulary/coordigent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coordigent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coordigent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/coordigent-com/cli/coordigent-com-cli.yml
  title: ''
  type: CLI
  url: cli/coordigent-com-cli.yml
- group: design
  href: https://artifacts.apis.io/coordigent-com/conventions/coordigent-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coordigent-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/coordigent-com/conventions/coordigent-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coordigent-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coordigent-com/scopes/coordigent-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coordigent-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/coordigent-com/lifecycle/coordigent-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/coordigent-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coordigent-com/lifecycle/coordigent-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coordigent-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coordigent-com/errors/coordigent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coordigent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coordigent-com/conformance/coordigent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coordigent-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/coordigent-com/overlays/coordigent-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coordigent-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coordigent-com/llms/coordigent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coordigent-com-llms.txt
- group: build
  href: https://artifacts.apis.io/coordigent-com/mcp/coordigent-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coordigent-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coordigent-com/mcp/coordigent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coordigent-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/coordigent-com/well-known/coordigent-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coordigent-com-security.txt
- group: agent
  href: https://artifacts.apis.io/coordigent-com/well-known/coordigent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coordigent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coordigent-com/hosts/coordigent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coordigent-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coordigent-com/integrations/coordigent-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coordigent-com-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/coordigent-com/packages/coordigent-com-packages.yml
  title: ''
  type: SDKs
  url: packages/coordigent-com-packages.yml
- group: build
  href: https://artifacts.apis.io/coordigent-com/packages/coordigent-com-packages.yml
  title: ''
  type: Packages
  url: packages/coordigent-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/coordigent-com/authentication/coordigent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coordigent-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coordigent.com/
- group: auth
  href: https://artifacts.apis.io/coordigent-com/security/coordigent-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coordigent-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coordigent-com/security/coordigent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coordigent-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://coordigent.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://coordigent.com/docs/get-started/install
- group: docs
  title: ''
  type: APIReference
  url: https://coordigent.com/docs/reference/local-api
- group: operate
  title: ''
  type: Support
  url: https://coordigent.com/docs/support
- group: operate
  title: ''
  type: Contact
  url: https://coordigent.com/contact
- group: start
  title: ''
  type: Login
  url: https://coordigent.com/?view=sign-in
- group: auth
  title: ''
  type: Security
  url: https://coordigent.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coordigent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coordigent.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://coordigent.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/coordigent-com/terms/coordigent-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coordigent-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coordigent-com/privacy/coordigent-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coordigent-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coordigent-com/eligibility/coordigent-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coordigent-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coordigent-com/ai-preferences/coordigent-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coordigent-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coordigent-com/data-license/coordigent-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coordigent-com-data-license.yml
created: '2026-11-04'
description: Coordigent coordinates the AI coding agents a team runs on the same repository. It is a model-agnostic MCP server (coord-mcp) plus a command-line tool (coord) that connects to Claude Code, Codex, Cursor, VS Code, Windsurf and Kiro through MCP and client hooks, so every agent sees which files other sessions hold, is warned before edits overlap, and can message or hand off work to another agent. The team sees the same picture in the terminal, editor extension, Mac app and web dashboard; a hosted MCP server and a local API are documented.
image: https://coordigent.com/brand-marks/og-1200x630.png
jsonld:
- class_count: 1
  name: Coordigent Com Context
  property_count: 0
  slug: coordigent-com-context
layout: provider
mcp_servers:
- description: Coordigent's own MCP server (coord-mcp), offered hosted at https://coordigent.com/mcp over Streamable HTTP with a bearer agent token, and locally over stdio through the npm package `coordigent` (npx -
  name: Coordigent MCP Server
  slug: coordigent-mcp-server
modified: '2026-11-04'
name: Coordigent
nav: Providers
network: true
overview: 'Coordigent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Events API, Items API, and 6 more. Tagged areas include Company, AI Agents, Coding Agents, MCP, and Developer Tools.


  The Coordigent catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coordigent''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, support, and 38 more developer resources.'
plans:
- name: Coordigent Plans Pricing
  plan_count: 0
  slug: coordigent-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: Coordigent Rate Limits
  slug: coordigent-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coordigent API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 6
    warn: 1
  slug: coordigent-com-rules
scopes:
- name: Coordigent Scopes
  scope_count: 9
  slug: coordigent-com-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.69
  coverage:
    artifact_dirs: 34
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 47.9
    developer_ergonomics: 67.4
    discoverability: 76.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coordigent Authentication
  slug: coordigent-com-authentication
  summary_line: http · 5 schemes
- kind: domain-security
  name: Coordigent Domain Security
  slug: coordigent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coordigent Vulnerability Disclosure
  slug: coordigent-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: coordigent-context
  slug: coordigent-com-coordigent-context
  url: https://artifacts.apis.io/coordigent-com/skills/coordigent-com-coordigent-context.md
slug: coordigent-com
tags:
- Company
- AI Agents
- Coding Agents
- MCP
- Developer Tools
- Agent Coordination
- CLI
website: https://coordigent.com/
---
