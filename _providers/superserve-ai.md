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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 3
  name: Superserve Agentic Access
  operation_count: 99
  slug: superserve-ai-agentic-access
  summary_line: 99 operations · 52 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Activity API from Superserve — 1 operation(s) for activity.
  name: Superserve Activity API
  slug: superserve-ai-activity-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Billing API from Superserve — 28 operation(s) for billing.
  name: Superserve Billing API
  slug: superserve-ai-billing-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Exec API from Superserve — 5 operation(s) for exec.
  name: Superserve Exec API
  slug: superserve-ai-exec-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Files API from Superserve — 3 operation(s) for files.
  name: Superserve Files API
  slug: superserve-ai-files-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The RBAC API from Superserve — 11 operation(s) for rbac.
  name: Superserve RBAC API
  slug: superserve-ai-rbac-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Sandboxes API from Superserve — 15 operation(s) for sandboxes.
  name: Superserve Sandboxes API
  slug: superserve-ai-sandboxes-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Secrets API from Superserve — 5 operation(s) for secrets.
  name: Superserve Secrets API
  slug: superserve-ai-secrets-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Snapshots API from Superserve — 3 operation(s) for snapshots.
  name: Superserve Snapshots API
  slug: superserve-ai-snapshots-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The System API from Superserve — 1 operation(s) for system.
  name: Superserve System API
  slug: superserve-ai-system-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Templates API from Superserve — 5 operation(s) for templates.
  name: Superserve Templates API
  slug: superserve-ai-templates-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Volume Attachments API from Superserve — 2 operation(s) for volume attachments.
  name: Superserve Volume Attachments API
  slug: superserve-ai-volume-attachments-api
- baseURL: https://api.superserve.ai
  baseurl_source: declared
  description: The Volumes API from Superserve — 3 operation(s) for volumes.
  name: Superserve Volumes API
  slug: superserve-ai-volumes-api
artifact_total: 32
common:
- group: agent
  href: https://artifacts.apis.io/superserve-ai/agentic-access/superserve-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superserve-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/superserve-ai/rate-limits/superserve-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/superserve-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/superserve-ai/plans/superserve-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superserve-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/rules/superserve-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/superserve-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/json-ld/superserve-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superserve-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/superserve-ai/vocabulary/superserve-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superserve-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/superserve-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/data-model/superserve-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superserve-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/superserve-ai/cli/superserve-ai-cli.yml
  title: ''
  type: CLI
  url: cli/superserve-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/superserve-ai/changelog/superserve-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/superserve-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/conventions/superserve-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/superserve-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/conventions/superserve-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superserve-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/lifecycle/superserve-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/superserve-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/errors/superserve-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/superserve-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/errors/superserve-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superserve-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superserve-ai/conformance/superserve-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superserve-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/superserve-ai/overlays/superserve-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/superserve-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/superserve-ai/llms/superserve-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superserve-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/superserve-ai/a2a/superserve-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/superserve-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/superserve-ai/mcp/superserve-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/superserve-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/superserve-ai/mcp/superserve-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/superserve-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/superserve-ai/well-known/superserve-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superserve-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/superserve-ai/hosts/superserve-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superserve-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/superserve-ai/integrations/superserve-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/superserve-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/superserve-ai/vendors/superserve-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superserve-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/superserve-ai/packages/superserve-ai-packages.yml
  title: ''
  type: Packages
  url: packages/superserve-ai-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.superserve.ai`
- group: auth
  href: https://artifacts.apis.io/superserve-ai/authentication/superserve-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superserve-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/superserve-ai/security/superserve-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superserve-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superserve.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superserve.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.superserve.ai/api-reference/sandboxes/list-all-sandboxes
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superserve.ai/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.superserve.ai/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superserve.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superserve.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superserve.ai/terms-of-service/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superserve-ai
- group: build
  title: ''
  type: SDKs
  url: https://github.com/superserve-ai/superserve
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superserve.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/superserve.ai/trust/6ouhg1woewexrlytvw99e
- group: build
  title: ''
  type: CLI
  url: https://docs.superserve.ai/cli
- group: start
  title: ''
  type: Login
  url: https://console.superserve.ai/auth/signin
- group: company
  title: ''
  type: Twitter
  url: https://x.com/superserve_ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/super-serve-ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.superserve.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.superserve.ai/.well-known/skills/index.json
created: '2026-11-25'
description: Superserve (Superserve Inc., Y Combinator-backed) provides virtual machines and sandboxes for long-running AI agents, where agents build and run complex applications with persistent storage and programmable networking. Sandboxes can be paused, resumed and forked from snapshots, and are driven through a REST API, SDKs, a CLI and an MCP integration that plugs into coding agents and agent harnesses such as Claude Code, Codex, OpenCode, LangChain and Agno.
image: https://www.superserve.ai/cover.png
json_schemas:
- name: BillingPlanResponse
  property_count: 7
  slug: superserve-ai-billing-plan-response
- name: BillingSummaryResponse
  property_count: 26
  slug: superserve-ai-billing-summary-response
- name: CreateSandboxRequest
  property_count: 14
  slug: superserve-ai-create-sandbox-request
- name: PreviewTokenResponse
  property_count: 8
  slug: superserve-ai-preview-token-response
- name: SandboxListItem
  property_count: 21
  slug: superserve-ai-sandbox-list-item
- name: SandboxPatch
  property_count: 6
  slug: superserve-ai-sandbox-patch
jsonld:
- class_count: 106
  name: Superserve Ai Context
  property_count: 372
  slug: superserve-ai-context
layout: provider
mcp_servers:
- description: Official Superserve MCP server (@superserve/mcp) exposing Firecracker microVM sandbox primitives as MCP tools. Offered as a hosted Streamable HTTP endpoint and as a local stdio npx package; both authe
  name: Superserve MCP Server
  slug: superserve-mcp-server
modified: '2026-11-25'
name: Superserve
nav: Providers
network: true
overview: 'Superserve publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Activity API, Billing API, Exec API, and 9 more. Tagged areas include Company, AI Agents, Sandbox, Virtual Machines, and Code Execution.


  The Superserve catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Superserve''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 40 more developer resources.'
plans:
- name: Superserve Plans Pricing
  plan_count: 3
  slug: superserve-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 7
  name: Superserve Rate Limits
  slug: superserve-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Superserve API Rules
  rule_count: 60
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 16
  slug: superserve-ai-rules
score:
  band: exemplar
  composite: 67.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.82
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 78.7
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 67.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 83.3
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Superserve Authentication
  slug: superserve-ai-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Superserve Domain Security
  slug: superserve-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: broker-secrets
  slug: superserve-ai-broker-secrets
  url: https://artifacts.apis.io/superserve-ai/skills/superserve-ai-broker-secrets.md
- name: build-template
  slug: superserve-ai-build-template
  url: https://artifacts.apis.io/superserve-ai/skills/superserve-ai-build-template.md
- name: preview-a-port
  slug: superserve-ai-preview-a-port
  url: https://artifacts.apis.io/superserve-ai/skills/superserve-ai-preview-a-port.md
- name: run-code-in-sandbox
  slug: superserve-ai-run-code-in-sandbox
  url: https://artifacts.apis.io/superserve-ai/skills/superserve-ai-run-code-in-sandbox.md
- name: snapshot-and-fork
  slug: superserve-ai-snapshot-and-fork
  url: https://artifacts.apis.io/superserve-ai/skills/superserve-ai-snapshot-and-fork.md
- name: superserve
  slug: superserve-ai-superserve-provider-skill
  url: https://artifacts.apis.io/superserve-ai/skills/superserve-ai-superserve-provider-skill.md
slug: superserve-ai
tags:
- Company
- AI Agents
- Sandbox
- Virtual Machines
- Code Execution
- Developer Tools
- MCP
- Cloud Infrastructure
website: https://www.superserve.ai/
---
