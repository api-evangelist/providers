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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 125
  human_in_the_loop: 16
  name: GoRunner Agentic Access
  operation_count: 220
  slug: gorunner-io-agentic-access
  summary_line: 220 operations · 125 acting · 16 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: Stored credentials a step references by id.
  name: GoRunner Connections API
  slug: gorunner-io-connections-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: The operations GoRunner's own builder uses moment to moment — presence heartbeats, the test-event listener, step testing, and step-data lookups. Documented because every route the server serves is doc
  name: GoRunner Editor Internals API
  slug: gorunner-io-editor-internals-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: 'The partner''s customer accounts and their workspaces: upsert by the partner''s id, suspend, resume, delete, restore.'
  name: 'GoRunner Embed: accounts API'
  slug: gorunner-io-embed-accounts-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: 'AI app sign-in: the partner''s half of connecting ChatGPT, Claude, VS Code, Cursor or Claude Code to a customer account by signing in (the switch `mcpSignIn`, MCP sign-in, and Platform › Embed › What c'
  name: 'GoRunner Embed: AI apps API'
  slug: gorunner-io-embed-ai-apps-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: 'The partner''s people: memberships with a role per workspace, and the person everywhere.'
  name: 'GoRunner Embed: people API'
  slug: gorunner-io-embed-people-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: 'What the partner''s customers have in the product: templates to install, the connections the partner manages for them, their workflows, runs and usage.'
  name: 'GoRunner Embed: product API'
  slug: gorunner-io-embed-product-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: 'Login codes and the embedded frame''s session: bootstrap, exchange, narrow, sign out.'
  name: 'GoRunner Embed: sign-in API'
  slug: gorunner-io-embed-sign-in-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: Organize workflows.
  name: GoRunner Folders API
  slug: gorunner-io-folders-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: Publish, run, version and test a workflow.
  name: GoRunner Lifecycle API
  slug: gorunner-io-lifecycle-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: The catalog a definition is written in.
  name: GoRunner Pieces API
  slug: gorunner-io-pieces-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: Read what happened, and cancel, delete or approve runs.
  name: GoRunner Runs API
  slug: gorunner-io-runs-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: Is this installation up, and can it do its work. No token.
  name: GoRunner Service API
  slug: gorunner-io-service-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: Reusable starting points.
  name: GoRunner Templates API
  slug: gorunner-io-templates-api
- baseURL: https://api.gorunner.io
  baseurl_source: declared
  description: Author, read and organize workflows.
  name: GoRunner Workflows API
  slug: gorunner-io-workflows-api
artifact_total: 39
common:
- group: agent
  href: https://artifacts.apis.io/gorunner-io/agentic-access/gorunner-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gorunner-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gorunner-io/rate-limits/gorunner-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gorunner-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gorunner-io/plans/gorunner-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gorunner-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/rules/gorunner-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gorunner-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/json-ld/gorunner-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gorunner-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gorunner-io/vocabulary/gorunner-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gorunner-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gorunner-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/data-model/gorunner-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gorunner-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/components/gorunner-io-components.yml
  title: ''
  type: Components
  url: components/gorunner-io-components.yml
- group: operate
  href: https://artifacts.apis.io/gorunner-io/changelog/gorunner-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gorunner-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/conventions/gorunner-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gorunner-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/conventions/gorunner-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gorunner-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/gorunner-io/sandbox/gorunner-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gorunner-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/gorunner-io/scopes/gorunner-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gorunner-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/gorunner-io/lifecycle/gorunner-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gorunner-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/lifecycle/gorunner-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gorunner-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/errors/gorunner-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gorunner-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/errors/gorunner-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gorunner-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gorunner-io/conformance/gorunner-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gorunner-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/gorunner-io/overlays/gorunner-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/gorunner-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/gorunner-io/llms/gorunner-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gorunner-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gorunner-io/mcp/gorunner-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gorunner-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gorunner-io/mcp/gorunner-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gorunner-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gorunner-io/well-known/gorunner-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gorunner-io-security.txt
- group: agent
  href: https://artifacts.apis.io/gorunner-io/well-known/gorunner-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gorunner-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gorunner-io/hosts/gorunner-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gorunner-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gorunner-io/integrations/gorunner-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gorunner-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gorunner-io/vendors/gorunner-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gorunner-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gorunner-io/packages/gorunner-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gorunner-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gorunner-io/packages/gorunner-io-packages.yml
  title: ''
  type: Packages
  url: packages/gorunner-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/gorunner-io/authentication/gorunner-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gorunner-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://gorunner.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gorunner.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gorunner.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gorunner.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gorunner.io/api/get-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gorunner.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gorunner.io
- group: commercial
  title: ''
  type: Pricing
  url: https://gorunner.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.gorunner.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.gorunner.io
- group: operate
  title: ''
  type: Support
  url: https://gorunner.io/contact
- group: auth
  title: ''
  type: Security
  url: https://gorunner.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gorunner.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gorunner.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gorunnerio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@gorunner-io
- group: other
  title: ''
  type: X
  url: https://x.com/gorunnerio
- group: auth
  href: https://artifacts.apis.io/gorunner-io/security/gorunner-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gorunner-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gorunner-io/security/gorunner-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gorunner-io-domain-security.yml
created: '2026-12-25'
description: GoRunner is a workflow automation platform where the AI app you already use (ChatGPT, Claude or a code editor, via MCP) drafts and tests workflows that GoRunner then publishes, runs and monitors, with human approval steps, webhook triggers, connectors to common apps and any API, a REST API, an embeddable edition and a self-hosted Docker install. GoRunner is provided by AC Süppmayer GmbH, Saarbrücken, Germany (per its Impressum).
image: https://gorunner.io/og/home.jpg
json_schemas:
- name: ConnectionResource
  property_count: 23
  slug: gorunner-io-connection-resource
- name: EmbedAccountInput
  property_count: 6
  slug: gorunner-io-embed-account-input
- name: EmbedAccount
  property_count: 18
  slug: gorunner-io-embed-account
- name: EmbedConnectionInput
  property_count: 6
  slug: gorunner-io-embed-connection-input
- name: EmbedRun
  property_count: 12
  slug: gorunner-io-embed-run
- name: EmbedTokenInput
  property_count: 7
  slug: gorunner-io-embed-token-input
- name: EmbedToken
  property_count: 13
  slug: gorunner-io-embed-token
- name: Run
  property_count: 60
  slug: gorunner-io-run
- name: TemplateResource
  property_count: 29
  slug: gorunner-io-template-resource
- name: TemplateRow
  property_count: 28
  slug: gorunner-io-template-row
- name: WfWorkflowRun
  property_count: 21
  slug: gorunner-io-wf-workflow-run
- name: Workflow
  property_count: 28
  slug: gorunner-io-workflow
jsonld:
- class_count: 120
  name: Gorunner Io Context
  property_count: 368
  slug: gorunner-io-context
layout: provider
mcp_servers:
- description: 'GoRunner provides two hosted, first-party MCP servers over streamable HTTP. The build server (/mcp/build) lets an AI app (ChatGPT, Claude, Cursor, Claude Code, Codex, etc.) search apps, read schemas, '
  name: GoRunner MCP servers
  slug: gorunner-mcp-servers
modified: '2026-12-25'
name: GoRunner
nav: Providers
network: true
overview: 'GoRunner publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Connections API, Editor Internals API, Embed: accounts API, and 11 more. Tagged areas include Company, Workflow Automation, AI Agents, MCP, and Integration.


  The GoRunner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GoRunner''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 43 more developer resources.'
plans:
- name: GoRunner Plans Pricing
  plan_count: 8
  slug: gorunner-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: GoRunner Rate Limits
  slug: gorunner-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: GoRunner API Rules
  rule_count: 61
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 14
  slug: gorunner-io-rules
scopes:
- name: GoRunner Scopes
  scope_count: 12
  slug: gorunner-io-scopes
  summary_line: 12 scopes
score:
  band: exemplar
  composite: 78.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 69.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 78.1
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 82.2
    developer_ergonomics: 69.2
    discoverability: 85.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: GoRunner Authentication
  slug: gorunner-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GoRunner Domain Security
  slug: gorunner-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: GoRunner Vulnerability Disclosure
  slug: gorunner-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: build-and-publish-workflow
  slug: gorunner-io-build-and-publish-workflow
  url: https://artifacts.apis.io/gorunner-io/skills/gorunner-io-build-and-publish-workflow.md
- name: diagnose-failed-run
  slug: gorunner-io-diagnose-failed-run
  url: https://artifacts.apis.io/gorunner-io/skills/gorunner-io-diagnose-failed-run.md
- name: run-workflow
  slug: gorunner-io-run-workflow
  url: https://artifacts.apis.io/gorunner-io/skills/gorunner-io-run-workflow.md
slug: gorunner-io
tags:
- Company
- Workflow Automation
- AI Agents
- MCP
- Integration
- Low-Code
- Self-Hosted
- Developer Tools
website: https://gorunner.io/
---
