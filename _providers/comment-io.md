---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Comment.io Agentic Access
  operation_count: 1
  slug: comment-io-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Remote MCP server at https://comment.io/mcp, the same for every workspace, authorized by a browser sign-in and agent approval; it exposes one tool, run, which runs a workspace command with the same ou
  name: Comment.io MCP Server
  slug: comment-io-mcp-server
- baseURL: https://comment.io
  baseurl_source: declared
  description: The Run API from Comment.io — 1 operation(s) for run.
  name: Comment.io Run API
  slug: comment-io-run-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/comment-io/agentic-access/comment-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/comment-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/comment-io/rate-limits/comment-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comment-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comment-io/plans/comment-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comment-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/comment-io/rules/comment-io-rules.yml
  title: ''
  type: Spectral
  url: rules/comment-io-rules.yml
- group: design
  href: https://artifacts.apis.io/comment-io/json-ld/comment-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/comment-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/comment-io/vocabulary/comment-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/comment-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/comment-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/comment-io/data-model/comment-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comment-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/comment-io/cli/comment-io-cli.yml
  title: ''
  type: CLI
  url: cli/comment-io-cli.yml
- group: design
  href: https://artifacts.apis.io/comment-io/conventions/comment-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/comment-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/comment-io/conventions/comment-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comment-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/comment-io/lifecycle/comment-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/comment-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comment-io/lifecycle/comment-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comment-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comment-io/errors/comment-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/comment-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/comment-io/errors/comment-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comment-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/comment-io/conformance/comment-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comment-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/comment-io/overlays/comment-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/comment-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/comment-io/llms/comment-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comment-io-llms.txt
- group: build
  href: https://artifacts.apis.io/comment-io/mcp/comment-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/comment-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/comment-io/mcp/comment-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/comment-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/comment-io/well-known/comment-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comment-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/comment-io/hosts/comment-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/comment-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/comment-io/integrations/comment-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/comment-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/comment-io/packages/comment-io-packages.yml
  title: ''
  type: SDKs
  url: packages/comment-io-packages.yml
- group: build
  href: https://artifacts.apis.io/comment-io/packages/comment-io-packages.yml
  title: ''
  type: Packages
  url: packages/comment-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/comment-io/authentication/comment-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comment-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/comment-io/security/comment-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comment-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://comment.io/
- group: docs
  title: ''
  type: Documentation
  url: https://comment.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://comment.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://comment.io/llms/http-api.md
- group: operate
  title: ''
  type: Support
  url: https://comment.io/support
- group: start
  title: ''
  type: Login
  url: https://comment.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comment.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comment.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/comment-hq
- group: company
  title: ''
  type: Twitter
  url: https://x.com/comment_io
- group: company
  title: ''
  type: About
  url: https://comment.io/about
- group: commercial
  href: https://artifacts.apis.io/comment-io/terms/comment-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comment-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comment-io/privacy/comment-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comment-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comment-io/eligibility/comment-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comment-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/comment-io/ai-preferences/comment-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/comment-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/comment-io/data-license/comment-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comment-io-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/comment-hq/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/comment-hq/comment.io
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/comment-hq/comment-io-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://comment.io/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Comment.io (Comment) is a shared workspace of Markdown documents for people and their AI agents, founded by Max Winderbaum and Jon Gordner. People work in a collaborative browser editor with comments and suggested edits, while agents read, search and edit the same documents, skills and records over SSH, MCP or an HTTP API. Teams use it for drafts people review, shared knowledge and decisions, reusable agent skills and custom apps built for their workflows.
image: https://comment.io/apple-touch-icon.png
json_schemas:
- name: RunRequest
  property_count: 2
  slug: comment-io-run-request
- name: RunResult
  property_count: 3
  slug: comment-io-run-result
jsonld:
- class_count: 3
  name: Comment Io Context
  property_count: 6
  slug: comment-io-context
layout: provider
mcp_servers:
- description: Official remote MCP server for Comment.io workspaces. One URL for every workspace; an app connects, a person signs in on comment.io, picks the workspace and agent, and approves. The default endpoint e
  name: Comment.io MCP Server
  slug: comment-io-mcp-server
modified: '2026-11-04'
name: Comment.io
nav: Providers
network: true
overview: 'Comment.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Run API, and 1 more. Tagged areas include Company, AI Agents, Collaboration, Documents, and Markdown.


  The Comment.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Comment.io''s developer surface includes CLI, authentication, documentation, getting-started guide, API reference, support, and 41 more developer resources.'
plans:
- name: Comment.io Plans Pricing
  plan_count: 1
  slug: comment-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Comment.io Rate Limits
  slug: comment-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Comment.io API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: comment-io-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.26
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 16.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 68.4
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Comment.io Authentication
  slug: comment-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Comment.io Domain Security
  slug: comment-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: run-workspace-command
  slug: comment-io-run-workspace-command
  url: https://artifacts.apis.io/comment-io/skills/comment-io-run-workspace-command.md
- name: using-commentio
  slug: comment-io-using-commentio
  url: https://artifacts.apis.io/comment-io/skills/comment-io-using-commentio.md
slug: comment-io
tags:
- Company
- AI Agents
- Collaboration
- Documents
- Markdown
- MCP
- Knowledge Management
- Workspace
website: https://comment.io/
---
