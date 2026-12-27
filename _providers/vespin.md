---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 46.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Remote MCP server over streamable HTTP that lets an external agent (Claude Code, Codex, Cursor, VS Code, Claude, ChatGPT) work in a Vespin workspace as the signed-in user: read and create tasks, start'
  name: Vespin MCP
  slug: vespin-mcp
- baseURL: https://vespin.dev/api
  baseurl_source: declared
  description: The hosted procedures behind the Vespin app, addressed by route under https://vespin.dev/api (for example /api/workspaces and /api/tasks) and callable from the vespin CLI with `vespin api <method> <pa
  name: Vespin API
  slug: vespin-api
artifact_total: 12
common:
- group: build
  href: https://artifacts.apis.io/vespin/integrations/vespin-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vespin-integration-edges.yml
- group: design
  href: https://artifacts.apis.io/vespin/rules/vespin-rules.yml
  title: ''
  type: Spectral
  url: rules/vespin-rules.yml
- group: design
  href: https://artifacts.apis.io/vespin/json-ld/vespin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vespin-context.jsonld
- group: design
  href: https://artifacts.apis.io/vespin/vocabulary/vespin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vespin-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vespin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vespin/data-model/vespin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vespin-data-model.yml
- group: build
  href: https://artifacts.apis.io/vespin/cli/vespin-cli.yml
  title: ''
  type: CLI
  url: cli/vespin-cli.yml
- group: operate
  href: https://artifacts.apis.io/vespin/changelog/vespin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vespin-changelog.yml
- group: design
  href: https://artifacts.apis.io/vespin/conventions/vespin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vespin-conventions.yml
- group: design
  href: https://artifacts.apis.io/vespin/conventions/vespin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vespin-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vespin/authentication/vespin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vespin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vespin/scopes/vespin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vespin-scopes.yml
- group: design
  href: https://artifacts.apis.io/vespin/lifecycle/vespin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vespin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vespin/errors/vespin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vespin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vespin/conformance/vespin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vespin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vespin/llms/vespin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vespin-llms.txt
- group: build
  href: https://artifacts.apis.io/vespin/mcp/vespin-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vespin-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vespin/mcp/vespin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vespin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vespin/well-known/vespin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vespin-well-known.yml
- group: other
  href: https://artifacts.apis.io/vespin/hosts/vespin-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vespin-hosts.yml
- group: other
  href: https://artifacts.apis.io/vespin/vendors/vespin-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vespin-vendors.yml
- group: build
  href: https://artifacts.apis.io/vespin/packages/vespin-packages.yml
  title: ''
  type: SDKs
  url: packages/vespin-packages.yml
- group: build
  href: https://artifacts.apis.io/vespin/packages/vespin-packages.yml
  title: ''
  type: Packages
  url: packages/vespin-packages.yml
- group: auth
  href: https://artifacts.apis.io/vespin/security/vespin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vespin-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vespin.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://vespin.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://vespin.dev/docs/install
- group: operate
  title: ''
  type: ChangeLog
  url: https://vespin.dev/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReviewStage
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ReviewStage/vespin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vespin.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://vespin.dev/app
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://vespin.dev/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://vespin.dev/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://vespin.dev/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://vespin.dev/api/mcp
  - status: 200
    url: https://www.vespin.dev/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Vespin, built by Stage Inc. (Y Combinator), is an open-source (Apache-2.0) workspace where engineering teams and their coding agents work through tasks together: Claude Code, Codex, Cursor and Gemini agents run in cloud sandboxes or on the team''s own Mac and Linux machines, open pull requests, and raise decisions in a shared Inbox. Developers can drive a workspace programmatically through Vespin MCP, a remote OAuth-protected MCP server at vespin.dev/api/mcp, through the vespin CLI (npm package vespin) and its `vespin api` route caller, and through automation webhooks that start agents from external events.'
image: https://vespin.dev/apple-touch-icon.png
json_schemas:
- name: PostApiWorkspacesRequest
  property_count: 1
  slug: vespin-post-api-workspaces-request
jsonld:
- class_count: 1
  name: Vespin Context
  property_count: 1
  slug: vespin-context
layout: provider
mcp_servers:
- description: Remote MCP server at vespin.dev requiring OAuth; 119 tools listed.
  name: Vespin MCP
  slug: vespin-mcp
modified: '2026-12-24'
name: Vespin
nav: Providers
network: true
overview: 'Vespin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Coding Agents, AI Agents, Developer Tools, and MCP.


  The Vespin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vespin''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, and 30 more developer resources.'
plans:
- name: Vespin Plans Pricing
  plan_count: 0
  slug: vespin-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Vespin Rate Limits
  slug: vespin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Vespin API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: vespin-rules
scopes:
- name: Vespin Scopes
  scope_count: 5
  slug: vespin-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 34.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.9
  coverage:
    artifact_dirs: 27
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vespin Authentication
  slug: vespin-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Vespin Domain Security
  slug: vespin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: vespin
  slug: vespin-cli
  url: https://artifacts.apis.io/vespin/skills/vespin-cli.md
slug: vespin
tags:
- Company
- Coding Agents
- AI Agents
- Developer Tools
- MCP
- CLI
- Automation
- Open Source
- Pull Requests
- Workflows
website: https://vespin.dev/
---
