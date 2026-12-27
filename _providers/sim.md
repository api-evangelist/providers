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
  - scopes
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
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 213
  human_in_the_loop: 6
  name: Sim Agentic Access
  operation_count: 371
  slug: sim-agentic-access
  summary_line: 371 operations · 213 acting · 6 human-in-the-loop
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (Streamable HTTP) that exposes the Sim API v2 operations to AI apps through operation-discovery, read, write and code-execution tools, authenticated with OAuth or '
  name: Sim MCP
  slug: sim-mcp
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Give named members items on top of their permission group, and read what decided each member’s access.
  name: Sim Access Grants API
  slug: sim-access-grants-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Request access and review changes to organization permissions and member credit limits.
  name: Sim Access Requests API
  slug: sim-access-requests-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Query the organization audit trail with Enterprise authorization.
  name: Sim Audit Logs API
  slug: sim-audit-logs-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Inspect billing standing, credit allowance, storage quota, and usage history.
  name: Sim Billing API
  slug: sim-billing-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Inspect workflow blocks, built-in tools, and knowledge-base connector types.
  name: Sim Catalog API
  slug: sim-catalog-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Discover providers, create service-account credentials, connect or reconnect OAuth accounts, disconnect credentials, and list connections without secret material.
  name: Sim Credentials API
  slug: sim-credentials-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Create and manage code-backed tools that agents can call.
  name: Sim Custom Tools API
  slug: sim-custom-tools-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Create, upload, download, organize, share, version, and delete workspace files.
  name: Sim Files API
  slug: sim-files-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Create and organize knowledge bases, ingest documents, and search indexed content.
  name: Sim Knowledge Bases API
  slug: sim-knowledge-bases-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Query workflow execution logs and retrieve complete run diagnostics.
  name: Sim Logs API
  slug: sim-logs-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Register and manage Model Context Protocol servers.
  name: Sim MCP Servers API
  slug: sim-mcp-servers-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Read API availability and the calling credential’s type and expiry.
  name: Sim Meta API
  slug: sim-meta-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Discover organizations and manage their members and invitations.
  name: Sim Organizations API
  slug: sim-organizations-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Manage organization permission groups, their restrictions, and membership.
  name: Sim Permission Groups API
  slug: sim-permission-groups-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Create and manage the reusable dependency sets that Function blocks execute against.
  name: Sim Sandboxes API
  slug: sim-sandboxes-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Manage workspace and personal secrets; writes return metadata, and visible workspace values may appear in lists.
  name: Sim Secrets API
  slug: sim-secrets-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Create and manage reusable instruction documents for agents.
  name: Sim Skills API
  slug: sim-skills-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Manage tables, columns, rows, views, runs, folders, imports, and exports.
  name: Sim Tables API
  slug: sim-tables-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Inspect, resume, and cancel workflow runs.
  name: Sim Workflow Runs API
  slug: sim-workflow-runs-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Manage and execute workflow definitions, folders, deployment versions, and portable imports and exports.
  name: Sim Workflows API
  slug: sim-workflows-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Portable workflow configuration, workspace forks, push and pull, and durable operation status.
  name: Sim Workspace Sync API
  slug: sim-workspace-sync-api
- baseURL: https://www.sim.ai
  baseurl_source: declared
  description: Read workspace metadata and its effective member roster.
  name: Sim Workspaces API
  slug: sim-workspaces-api
artifact_total: 44
asyncapis:
- description: ''
  name: Sim Webhooks
  slug: sim-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/sim/agentic-access/sim-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sim-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sim/rate-limits/sim-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sim-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sim/plans/sim-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sim-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sim/rules/sim-rules.yml
  title: ''
  type: Spectral
  url: rules/sim-rules.yml
- group: design
  href: https://artifacts.apis.io/sim/json-ld/sim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sim-context.jsonld
- group: design
  href: https://artifacts.apis.io/sim/vocabulary/sim-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sim-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sim/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sim/asyncapi/sim-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sim-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sim/data-model/sim-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sim-data-model.yml
- group: build
  href: https://artifacts.apis.io/sim/cli/sim-cli.yml
  title: ''
  type: CLI
  url: cli/sim-cli.yml
- group: operate
  href: https://artifacts.apis.io/sim/changelog/sim-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sim-changelog.yml
- group: design
  href: https://artifacts.apis.io/sim/conventions/sim-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sim-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sim.ai
- group: auth
  href: https://artifacts.apis.io/sim/security/sim-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sim-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sim.ai/security
- group: design
  href: https://artifacts.apis.io/sim/lifecycle/sim-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sim-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sim/errors/sim-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sim-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sim/conformance/sim-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sim-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sim/llms/sim-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sim-llms.txt
- group: build
  href: https://artifacts.apis.io/sim/mcp/sim-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sim-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sim/mcp/sim-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sim-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sim/well-known/sim-sim-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sim-sim-security.txt
- group: auth
  href: https://artifacts.apis.io/sim/well-known/sim-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sim-security.txt
- group: agent
  href: https://artifacts.apis.io/sim/well-known/sim-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sim-well-known.yml
- group: other
  href: https://artifacts.apis.io/sim/hosts/sim-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sim-hosts.yml
- group: build
  href: https://artifacts.apis.io/sim/integrations/sim-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sim-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sim/vendors/sim-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sim-vendors.yml
- group: build
  href: https://artifacts.apis.io/sim/packages/sim-packages.yml
  title: ''
  type: SDKs
  url: packages/sim-packages.yml
- group: build
  href: https://artifacts.apis.io/sim/packages/sim-packages.yml
  title: ''
  type: Packages
  url: packages/sim-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sim.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sim.ai
- group: auth
  href: https://artifacts.apis.io/sim/scopes/sim-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sim-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sim/authentication/sim-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sim-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sim/security/sim-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sim-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sim/security/sim-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sim-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sim.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sim.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sim.ai/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sim.ai/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.sim.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sim.ai/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simstudioai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/simstudioai/sim
- group: start
  title: ''
  type: Login
  url: https://www.sim.ai/login
- group: start
  title: ''
  type: SignUp
  url: https://www.sim.ai/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sim.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sim.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sim.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sim.ai/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.sim.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.sim.ai/subprocessors
created: '2026-12-23'
description: Sim (Sim Studio, Inc., Y Combinator-backed) is an open-source (Apache 2.0) platform that translates company workflows into background AI agents. Teams build agents visually, conversationally or as TypeScript code, connect integrations and every major LLM, and run them on Sim Cloud or self-hosted. The Sim API v2 at www.sim.ai/api/v2 runs and manages workflows, runs, logs, files, tables, knowledge bases, credentials, MCP servers and organizations, with a remote Sim MCP server and the sim CLI exposing the same operations to agents.
image: https://www.sim.ai/_landing/home.BkX-5scS_Pq9Vi.jpg
json_schemas:
- name: Get source catalog response
  property_count: 1
  slug: sim-resources-get-source-catalog-response
- name: Apply workflow source response
  property_count: 1
  slug: sim-workflows-apply-workflow-source-response
- name: Apply workspace source response
  property_count: 1
  slug: sim-workflows-apply-workspace-source-response
- name: Create workflow from source dry run response
  property_count: 1
  slug: sim-workflows-create-workflow-from-source-dry-run-response
- name: Create workflow from source response
  property_count: 1
  slug: sim-workflows-create-workflow-from-source-response
- name: Plan workspace source response
  property_count: 1
  slug: sim-workflows-plan-workspace-source-response
jsonld:
- class_count: 120
  name: Sim Context
  property_count: 204
  slug: sim-context
layout: provider
mcp_servers:
- description: Official remote MCP server for Sim. It exposes the Sim API v2 JSON operations to AI apps (Claude, Codex, Cursor and other remote-MCP clients) through operation-discovery tools, separate read and write
  name: Sim MCP
  slug: sim-mcp
modified: '2026-12-23'
name: Sim
nav: Providers
network: true
overview: 'Sim publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Access Grants API, Access Requests API, Audit Logs API, and 20 more. Tagged areas include Company, AI Agents, Workflow Automation, Open Source, and MCP.


  The Sim catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sim''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 44 more developer resources.'
plans:
- name: Sim Plans Pricing
  plan_count: 4
  slug: sim-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 13
  name: Sim Rate Limits
  slug: sim-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Sim API Rules
  rule_count: 75
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 19
  slug: sim-rules
scopes:
- name: Sim Scopes
  scope_count: 9
  slug: sim-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: exemplar
  composite: 80.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.55
      facet: regulatory
      mean: 15.1
      score: 52.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 69.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 85.2
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: Sim Authentication
  slug: sim-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sim Domain Security
  slug: sim-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sim Vulnerability Disclosure
  slug: sim-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Sim Trust Center
  slug: sim-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I
skill_count: 3
skills:
- name: sim-inspect-logs
  slug: sim-inspect-logs
  url: https://artifacts.apis.io/sim/skills/sim-inspect-logs.md
- name: sim-run-workflow
  slug: sim-run-workflow
  url: https://artifacts.apis.io/sim/skills/sim-run-workflow.md
- name: sim-search-knowledge
  slug: sim-search-knowledge
  url: https://artifacts.apis.io/sim/skills/sim-search-knowledge.md
slug: sim
tags:
- Company
- AI Agents
- Workflow Automation
- Open Source
- MCP
- LLM
- Integration
- Knowledge Base
- Low-Code
website: https://sim.ai
---
