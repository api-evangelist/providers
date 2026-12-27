---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 203
  human_in_the_loop: 9
  name: GVNR by Instruxi Agentic Access
  operation_count: 405
  slug: gvnr-io-agentic-access
  summary_line: 405 operations · 203 acting · 9 human-in-the-loop
api_count: 4
apis:
- description: Remote streamable-HTTP MCP server that gives Claude, ChatGPT, Codex, Grok, Gemini, Cursor and other AI apps tools for a GVNR / Enforcer workspace, including the gvnr tool profile for plans, tasks, han
  name: GVNR / Enforcer MCP Server
  slug: mcp-server
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The a2a API from GVNR by Instruxi, for a2a.
  name: GVNR by Instruxi A2a API
  slug: gvnr-io-a2a-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The a2a-public API from GVNR by Instruxi, for a2a-public.
  name: GVNR by Instruxi A2a Public API
  slug: gvnr-io-a2a-public-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The access API from GVNR by Instruxi, for access.
  name: GVNR by Instruxi Access API
  slug: gvnr-io-access-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The accounts API from GVNR by Instruxi, for accounts.
  name: GVNR by Instruxi Accounts API
  slug: gvnr-io-accounts-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The agents API from GVNR by Instruxi, for agents.
  name: GVNR by Instruxi Agents API
  slug: gvnr-io-agents-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The annotations API from GVNR by Instruxi, for annotations.
  name: GVNR by Instruxi Annotations API
  slug: gvnr-io-annotations-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The apply API from GVNR by Instruxi, for apply.
  name: GVNR by Instruxi Apply API
  slug: gvnr-io-apply-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The approvals API from GVNR by Instruxi, for approvals.
  name: GVNR by Instruxi Approvals API
  slug: gvnr-io-approvals-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The chain-heads API from GVNR by Instruxi, for chain-heads.
  name: GVNR by Instruxi Chain Heads API
  slug: gvnr-io-chain-heads-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The document API from GVNR by Instruxi, for document.
  name: GVNR by Instruxi Document API
  slug: gvnr-io-document-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The edges API from GVNR by Instruxi, for edges.
  name: GVNR by Instruxi Edges API
  slug: gvnr-io-edges-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The emails API from GVNR by Instruxi, for emails.
  name: GVNR by Instruxi Emails API
  slug: gvnr-io-emails-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The epochs API from GVNR by Instruxi, for epochs.
  name: GVNR by Instruxi Epochs API
  slug: gvnr-io-epochs-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The facets API from GVNR by Instruxi, for facets.
  name: GVNR by Instruxi Facets API
  slug: gvnr-io-facets-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The files API from GVNR by Instruxi, for files.
  name: GVNR by Instruxi Files API
  slug: gvnr-io-files-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The governance API from GVNR by Instruxi, for governance.
  name: GVNR by Instruxi Governance API
  slug: gvnr-io-governance-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The governor-rules API from GVNR by Instruxi, for governor-rules.
  name: GVNR by Instruxi Governor Rules API
  slug: gvnr-io-governor-rules-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The graph API from GVNR by Instruxi, for graph.
  name: GVNR by Instruxi Graph API
  slug: gvnr-io-graph-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The graph-import API from GVNR by Instruxi, for graph-import.
  name: GVNR by Instruxi Graph Import API
  slug: gvnr-io-graph-import-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The graph-templates API from GVNR by Instruxi, for graph-templates.
  name: GVNR by Instruxi Graph Templates API
  slug: gvnr-io-graph-templates-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The graphs API from GVNR by Instruxi, for graphs.
  name: GVNR by Instruxi Graphs API
  slug: gvnr-io-graphs-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The guest API from GVNR by Instruxi, for guest.
  name: GVNR by Instruxi Guest API
  slug: gvnr-io-guest-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The harness-profiles API from GVNR by Instruxi, for harness-profiles.
  name: GVNR by Instruxi Harness Profiles API
  slug: gvnr-io-harness-profiles-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The ingest API from GVNR by Instruxi, for ingest.
  name: GVNR by Instruxi Ingest API
  slug: gvnr-io-ingest-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The insights API from GVNR by Instruxi, for insights.
  name: GVNR by Instruxi Insights API
  slug: gvnr-io-insights-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The installs API from GVNR by Instruxi, for installs.
  name: GVNR by Instruxi Installs API
  slug: gvnr-io-installs-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The judgment API from GVNR by Instruxi, for judgment.
  name: GVNR by Instruxi Judgment API
  slug: gvnr-io-judgment-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The links API from GVNR by Instruxi, for links.
  name: GVNR by Instruxi Links API
  slug: gvnr-io-links-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The models API from GVNR by Instruxi, for models.
  name: GVNR by Instruxi Models API
  slug: gvnr-io-models-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The nodes API from GVNR by Instruxi, for nodes.
  name: GVNR by Instruxi Nodes API
  slug: gvnr-io-nodes-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The observations API from GVNR by Instruxi, for observations.
  name: GVNR by Instruxi Observations API
  slug: gvnr-io-observations-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The plan-links-public API from GVNR by Instruxi, for plan-links-public.
  name: GVNR by Instruxi Plan Links Public API
  slug: gvnr-io-plan-links-public-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The projects API from GVNR by Instruxi, for projects.
  name: GVNR by Instruxi Projects API
  slug: gvnr-io-projects-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The proof API from GVNR by Instruxi, for proof.
  name: GVNR by Instruxi Proof API
  slug: gvnr-io-proof-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The query API from GVNR by Instruxi, for query.
  name: GVNR by Instruxi Query API
  slug: gvnr-io-query-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The receipts API from GVNR by Instruxi, for receipts.
  name: GVNR by Instruxi Receipts API
  slug: gvnr-io-receipts-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The review API from GVNR by Instruxi, for review.
  name: GVNR by Instruxi Review API
  slug: gvnr-io-review-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The routing API from GVNR by Instruxi, for routing.
  name: GVNR by Instruxi Routing API
  slug: gvnr-io-routing-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The rules API from GVNR by Instruxi, for rules.
  name: GVNR by Instruxi Rules API
  slug: gvnr-io-rules-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The runs API from GVNR by Instruxi, for runs.
  name: GVNR by Instruxi Runs API
  slug: gvnr-io-runs-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The sessions API from GVNR by Instruxi, for sessions.
  name: GVNR by Instruxi Sessions API
  slug: gvnr-io-sessions-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The settings API from GVNR by Instruxi, for settings.
  name: GVNR by Instruxi Settings API
  slug: gvnr-io-settings-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The sharing API from GVNR by Instruxi, for sharing.
  name: GVNR by Instruxi Sharing API
  slug: gvnr-io-sharing-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The skills API from GVNR by Instruxi, for skills.
  name: GVNR by Instruxi Skills API
  slug: gvnr-io-skills-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The stream API from GVNR by Instruxi, for stream.
  name: GVNR by Instruxi Stream API
  slug: gvnr-io-stream-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The summaries API from GVNR by Instruxi, for summaries.
  name: GVNR by Instruxi Summaries API
  slug: gvnr-io-summaries-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The telemetry API from GVNR by Instruxi, for telemetry.
  name: GVNR by Instruxi Telemetry API
  slug: gvnr-io-telemetry-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The tools API from GVNR by Instruxi, for tools.
  name: GVNR by Instruxi Tools API
  slug: gvnr-io-tools-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The traverse API from GVNR by Instruxi, for traverse.
  name: GVNR by Instruxi Traverse API
  slug: gvnr-io-traverse-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The validation API from GVNR by Instruxi, for validation.
  name: GVNR by Instruxi Validation API
  slug: gvnr-io-validation-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The views API from GVNR by Instruxi, for views.
  name: GVNR by Instruxi Views API
  slug: gvnr-io-views-api
- baseURL: https://api.instruxi.dev/api/v1/graph
  baseurl_source: declared
  description: The work API from GVNR by Instruxi, for work.
  name: GVNR by Instruxi Work API
  slug: gvnr-io-work-api
- baseURL: https://api.instruxi.dev/api/v1/governance
  baseurl_source: declared
  description: The Exports API from GVNR by Instruxi, for exports.
  name: GVNR by Instruxi Exports API
  slug: gvnr-io-exports-api
artifact_total: 77
common:
- group: build
  href: https://artifacts.apis.io/gvnr-io/integrations/gvnr-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gvnr-io-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/gvnr-io/agentic-access/gvnr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gvnr-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gvnr-io/rate-limits/gvnr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gvnr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gvnr-io/plans/gvnr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gvnr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gvnr-io/rules/gvnr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gvnr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gvnr-io/json-ld/gvnr-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gvnr-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gvnr-io/vocabulary/gvnr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gvnr-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gvnr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gvnr-io/data-model/gvnr-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gvnr-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/gvnr-io/cli/gvnr-io-cli.yml
  title: ''
  type: CLI
  url: cli/gvnr-io-cli.yml
- group: design
  href: https://artifacts.apis.io/gvnr-io/conventions/gvnr-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gvnr-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gvnr-io/conventions/gvnr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gvnr-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gvnr-io/scopes/gvnr-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gvnr-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/gvnr-io/errors/gvnr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gvnr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gvnr-io/conformance/gvnr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gvnr-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/gvnr-io/mcp/gvnr-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gvnr-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gvnr-io/mcp/gvnr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gvnr-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gvnr-io/well-known/gvnr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gvnr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gvnr-io/hosts/gvnr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gvnr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/gvnr-io/vendors/gvnr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gvnr-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gvnr-io/packages/gvnr-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gvnr-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gvnr-io/packages/gvnr-io-packages.yml
  title: ''
  type: Packages
  url: packages/gvnr-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/gvnr-io/authentication/gvnr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gvnr-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gvnr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.instruxi.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.instruxi.dev/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.instruxi.dev/docs/guides/first-api-call
- group: commercial
  title: ''
  type: Pricing
  url: https://gvnr.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.instruxi.dev/gvnr/start
- group: start
  title: ''
  type: Login
  url: https://app.gvnr.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gvnr.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gvnr.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/instruxi-io
- group: operate
  title: ''
  type: Support
  url: mailto:support@instruxi.io
- group: auth
  href: https://artifacts.apis.io/gvnr-io/security/gvnr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gvnr-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gvnr.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://gvnr.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://gvnr.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://gvnr.io/privacy
created: '2026-12-25'
description: 'GVNR is Instruxi''s shared-plan and agent-governance product: one plan that every AI on a team (ChatGPT, Claude, Gemini, Copilot, coding agents) works from, with tasks handed between people and agents, guest links for clients, hash-chained receipts of who did what, and spend limits that pause a run and ask a person before it carries on. Under the hood GVNR is the Governor and Graph services of Instruxi''s Enforcer platform, exposed as REST APIs at api.instruxi.dev and as a remote, OAuth-protected MCP server, and delivered to coding agents through Instruxi''s enforcer plugin for Claude Code, Codex, Cursor, Gemini CLI and Grok.'
image: https://framerusercontent.com/images/z8Wia3ckadopNXDTuw9crzxgRCg.png
json_schemas:
- name: AttributeSessionRequest
  property_count: 4
  slug: gvnr-io-attribute-session-request
- name: enforcer-governance_internal_proofbundle.Bundle
  property_count: 14
  slug: gvnr-io-enforcer-governance-internal-proofbundle-bundle
- name: internal_annotations.CreateAnnotationRequest
  property_count: 6
  slug: gvnr-io-internal-annotations-create-annotation-request
- name: internal_approvals.CreateApprovalRequest
  property_count: 4
  slug: gvnr-io-internal-approvals-create-approval-request
- name: internal_chainheads.WellKnownKeys
  property_count: 6
  slug: gvnr-io-internal-chainheads-well-known-keys
- name: internal_graphs.CreateGraphRequest
  property_count: 13
  slug: gvnr-io-internal-graphs-create-graph-request
- name: internal_graphs.CreateInviteRequest
  property_count: 7
  slug: gvnr-io-internal-graphs-create-invite-request
- name: internal_graphs.UpdateGraphRequest
  property_count: 18
  slug: gvnr-io-internal-graphs-update-graph-request
- name: internal_judgmentsettings.UpdateSettingsRequest
  property_count: 9
  slug: gvnr-io-internal-judgmentsettings-update-settings-request
- name: internal_nodes.NodeInput
  property_count: 11
  slug: gvnr-io-internal-nodes-node-input
- name: internal_nodes.UpdateNodeRequest
  property_count: 10
  slug: gvnr-io-internal-nodes-update-node-request
- name: internal_tenantrules.CreateGovernorRuleRequest
  property_count: 10
  slug: gvnr-io-internal-tenantrules-create-governor-rule-request
jsonld:
- class_count: 120
  name: Gvnr Io Context
  property_count: 266
  slug: gvnr-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.instruxi.dev requiring OAuth; 82 tools listed.
  name: GVNR / Enforcer MCP Server
  slug: gvnr-enforcer-mcp-server
modified: '2026-12-25'
name: GVNR by Instruxi
nav: Providers
network: true
overview: 'GVNR by Instruxi publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including A2a API, A2a Public API, Access API, and 51 more. Tagged areas include Company, AI Agents, Agent Governance, Spend Management, and MCP.


  The GVNR by Instruxi catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GVNR by Instruxi''s developer surface includes CLI, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: GVNR by Instruxi Plans Pricing
  plan_count: 2
  slug: gvnr-io-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 7
  name: GVNR by Instruxi Rate Limits
  slug: gvnr-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: GVNR by Instruxi API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 15
  slug: gvnr-io-rules
scopes:
- name: GVNR by Instruxi Scopes
  scope_count: 75
  slug: gvnr-io-scopes
  summary_line: 75 scopes
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.48
      facet: regulatory
      mean: 15.1
      score: 45.0
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 45.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 32.5
    developer_ergonomics: 62.2
    discoverability: 73.3
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 53
      marker_coverage: 100.0
      total: 53
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: GVNR by Instruxi Authentication
  slug: gvnr-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: GVNR by Instruxi Domain Security
  slug: gvnr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: run-a-plan-with-agents
  slug: gvnr-io-run-a-plan-with-agents
  url: https://artifacts.apis.io/gvnr-io/skills/gvnr-io-run-a-plan-with-agents.md
- name: see-what-agents-did
  slug: gvnr-io-see-what-agents-did
  url: https://artifacts.apis.io/gvnr-io/skills/gvnr-io-see-what-agents-did.md
slug: gvnr-io
tags:
- Company
- AI Agents
- Agent Governance
- Spend Management
- MCP
- Workflows
- Audit Trail
- Collaboration
website: https://gvnr.io/
---
