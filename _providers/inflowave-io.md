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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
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
  score: 44.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Remote Model Context Protocol server exposing the Inflowave platform (CRM leads and pipelines, conversations, SMS and calls, email, websites, links, publishing, Meta and Google ads, competitor intel, '
  name: Inflowave MCP Server
  slug: inflowave-mcp-server
- baseURL: https://api.inflowave.io
  baseurl_source: declared
  description: 'Direct REST access to an Inflowave agency with the same ifw_ API key used for the MCP server, sent as Authorization: Bearer or X-API-Key, for leads, pipelines and opportunities, SMS, email, form submi'
  name: Inflowave REST API
  slug: inflowave-rest-api
- description: Beta platform for building code agents in Python or Node that run in isolated Inflowave sandboxes and are sold to buyers in the Inflowave agent marketplace. Developers use the inflowave-agent / @inflo
  name: Inflowave Code Agents (Agent Runner)
  slug: inflowave-agent-runner
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/inflowave-io/rate-limits/inflowave-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inflowave-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inflowave-io/plans/inflowave-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inflowave-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inflowave-io/rules/inflowave-io-rules.yml
  title: ''
  type: Spectral
  url: rules/inflowave-io-rules.yml
- group: design
  href: https://artifacts.apis.io/inflowave-io/json-ld/inflowave-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inflowave-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/inflowave-io/vocabulary/inflowave-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inflowave-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/inflowave-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/inflowave-io/data-model/inflowave-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inflowave-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/inflowave-io/cli/inflowave-io-cli.yml
  title: ''
  type: CLI
  url: cli/inflowave-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/inflowave-io/changelog/inflowave-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/inflowave-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/inflowave-io/conventions/inflowave-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inflowave-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/inflowave-io/conventions/inflowave-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inflowave-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inflowave-io/security/inflowave-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/inflowave-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/inflowave-io/security/inflowave-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/inflowave-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inflowave-io/authentication/inflowave-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inflowave-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inflowave-io/scopes/inflowave-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/inflowave-io-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://inflowave.io/developers/api-versioning#deprecations
- group: design
  href: https://artifacts.apis.io/inflowave-io/lifecycle/inflowave-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/inflowave-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/inflowave-io/conformance/inflowave-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inflowave-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inflowave-io/llms/inflowave-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inflowave-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/inflowave-io/llms/inflowave-io-help-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inflowave-io-help-llms.txt
- group: build
  href: https://artifacts.apis.io/inflowave-io/mcp/inflowave-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/inflowave-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/inflowave-io/mcp/inflowave-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/inflowave-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/inflowave-io/well-known/inflowave-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inflowave-io-security.txt
- group: auth
  href: https://artifacts.apis.io/inflowave-io/well-known/inflowave-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inflowave-io-help-security.txt
- group: auth
  href: https://artifacts.apis.io/inflowave-io/well-known/inflowave-io-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inflowave-io-app-security.txt
- group: auth
  href: https://artifacts.apis.io/inflowave-io/well-known/inflowave-io-agents-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inflowave-io-agents-security.txt
- group: auth
  href: https://artifacts.apis.io/inflowave-io/well-known/inflowave-io-agencies-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/inflowave-io-agencies-security.txt
- group: agent
  href: https://artifacts.apis.io/inflowave-io/well-known/inflowave-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inflowave-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/inflowave-io/hosts/inflowave-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inflowave-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/inflowave-io/integrations/inflowave-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/inflowave-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/inflowave-io/vendors/inflowave-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inflowave-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/inflowave-io/packages/inflowave-io-packages.yml
  title: ''
  type: SDKs
  url: packages/inflowave-io-packages.yml
- group: build
  href: https://artifacts.apis.io/inflowave-io/packages/inflowave-io-packages.yml
  title: ''
  type: Packages
  url: packages/inflowave-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://inflowave.io/status
- group: auth
  href: https://artifacts.apis.io/inflowave-io/security/inflowave-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/inflowave-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/inflowave-io/security/inflowave-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inflowave-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inflowave.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://agents.inflowave.io/developers/agents
- group: docs
  title: ''
  type: Documentation
  url: https://help.inflowave.io/documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://help.inflowave.io/knowledge-base/onboarding
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.inflowave.io/knowledge-base
- group: operate
  title: ''
  type: Support
  url: https://inflowave.io/support
- group: company
  title: ''
  type: Blog
  url: https://inflowave.io/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/inflowave
- group: operate
  title: ''
  type: Roadmap
  url: https://inflowave.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://inflowave.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://inflowave.io/register
- group: start
  title: ''
  type: Login
  url: https://app.inflowave.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inflowave.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inflowave.io/privacy
- group: build
  title: ''
  type: Integrations
  url: https://inflowave.io/integrations
- group: company
  title: ''
  type: About
  url: https://inflowave.io/about
- group: other
  title: ''
  type: Subprocessors
  url: https://inflowave.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://inflowave.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://inflowave.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://inflowave.io/subprocessors
- group: other
  title: ''
  type: ExitAssistance
  url: https://inflowave.io/subprocessors
created: '2026-12-25'
description: 'Inflowave is the CRM marketing agencies run their clients on: one login covers each client''s inbox across Instagram, Facebook, WhatsApp, SMS, email and calls, plus CRM pipelines, workflow automation, AI agents, booking, forms, quotes and invoices, websites and funnels, Meta and Google ads management and reporting, and white-label client workspaces. Developers reach it through a remote MCP server (OAuth or agency-scoped ifw_ API keys) that exposes the full platform to Claude, ChatGPT, Cursor and other agents, a REST API on api.inflowave.io accepting the same key, and a beta code-agent SDK and CLI (Python and Node) for building agents that run in Inflowave sandboxes.'
image: https://inflowave.io/images/og/inflowave_preview.png?v=20260606
json_schemas:
- name: GetApiV2LeadsResponse
  property_count: 2
  slug: inflowave-io-get-api-v2-leads-response
jsonld:
- class_count: 2
  name: Inflowave Io Context
  property_count: 3
  slug: inflowave-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.inflowave.io over streamable HTTP requiring an API key; 537 tools listed.
  name: Inflowave MCP Server
  slug: inflowave-mcp-server
modified: '2026-12-25'
name: Inflowave
nav: Providers
network: true
overview: 'Inflowave is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 2 more. Tagged areas include Company, CRM, Marketing Agencies, Marketing Automation, and Social Media.


  The Inflowave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Inflowave''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, support, engineering blog, and 50 more developer resources.'
plans:
- name: Inflowave Plans Pricing
  plan_count: 4
  slug: inflowave-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Inflowave Rate Limits
  slug: inflowave-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Inflowave API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: inflowave-io-rules
scopes:
- name: Inflowave Scopes
  scope_count: 26
  slug: inflowave-io-scopes
  summary_line: 26 scopes
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.74
      facet: regulatory
      mean: 15.1
      score: 66.7
      weight: 0.15
    base: 55.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 72.1
    discoverability: 90.0
    operational_transparency: 83.3
  provenance:
    conformance: derived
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
    score: 66.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Inflowave Authentication
  slug: inflowave-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Inflowave Domain Security
  slug: inflowave-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Inflowave Vulnerability Disclosure
  slug: inflowave-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Inflowave Trust Center
  slug: inflowave-io-trust-center
  summary_line: trust center published
skill_count: 6
skills:
- name: build-workflow
  slug: inflowave-io-build-workflow
  url: https://artifacts.apis.io/inflowave-io/skills/inflowave-io-build-workflow.md
- name: create-workspace
  slug: inflowave-io-create-workspace
  url: https://artifacts.apis.io/inflowave-io/skills/inflowave-io-create-workspace.md
- name: form-insights
  slug: inflowave-io-form-insights
  url: https://artifacts.apis.io/inflowave-io/skills/inflowave-io-form-insights.md
- name: growth-radar
  slug: inflowave-io-growth-radar
  url: https://artifacts.apis.io/inflowave-io/skills/inflowave-io-growth-radar.md
- name: weekly-recap
  slug: inflowave-io-weekly-recap
  url: https://artifacts.apis.io/inflowave-io/skills/inflowave-io-weekly-recap.md
- name: workflow-doctor
  slug: inflowave-io-workflow-doctor
  url: https://artifacts.apis.io/inflowave-io/skills/inflowave-io-workflow-doctor.md
slug: inflowave-io
tags:
- Company
- CRM
- Marketing Agencies
- Marketing Automation
- Social Media
- Instagram
- Messaging
- Advertising
- White Label
- MCP
- AI Agents
website: https://inflowave.io/
---
