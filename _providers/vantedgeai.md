---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 3
  name: VantedgeAI Agentic Access
  operation_count: 68
  slug: vantedgeai-agentic-access
  summary_line: 68 operations · 34 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Hosted Model Context Protocol server (Streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration) exposing FundOS deal, LP, data room, DDQ, risk, fund accounting, compliance and hedge fund o
  name: FundOS MCP Server
  slug: fundos-mcp-server
- description: 'REST API that generates fund documents from inline data without a FundOS account: Schedule K-1 drafts, ODD/DDQ completion, document red-flag analysis, European waterfall and IRR/MOIC/WAL pricer. Acces'
  name: FundOS Stateless Document API
  slug: stateless-document-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Admin-only configuration — security, branding, SSO, NDA
  name: VantedgeAI Admin API
  slug: vantedgeai-admin-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Stripe subscription management and plan upgrades
  name: VantedgeAI Billing API
  slug: vantedgeai-billing-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Deal room lifecycle — create, manage members, close
  name: VantedgeAI Deal Rooms API
  slug: vantedgeai-dealrooms-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: DocuSign, Slack, Google Drive, Dropbox, OneDrive, Carta, Zoom
  name: VantedgeAI Integrations API
  slug: vantedgeai-integrations-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Model Context Protocol server — AI agent tool calls, SSE stream, and resource discovery
  name: VantedgeAI MCP API
  slug: vantedgeai-mcp-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Organization (tenant) management
  name: VantedgeAI Organizations API
  slug: vantedgeai-organizations-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Granular per-user, per-folder access control
  name: VantedgeAI Permissions API
  slug: vantedgeai-permissions-api
- baseURL: https://fundos.vantedgeai.com
  baseurl_source: declared
  description: The Q&A API from VantedgeAI, for q&a.
  name: VantedgeAI Q&A API
  slug: vantedgeai-q-a-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Q&A thread management and assignment workflows
  name: VantedgeAI QA API
  slug: vantedgeai-qa-api
- baseURL: https://fundos.vantedgeai.com
  baseurl_source: declared
  description: The Rooms API from VantedgeAI, for rooms.
  name: VantedgeAI Rooms API
  slug: vantedgeai-rooms-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: AI-powered full-text search across document contents
  name: VantedgeAI Search API
  slug: vantedgeai-search-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: DocuSign eSignature envelope workflows
  name: VantedgeAI Signatures API
  slug: vantedgeai-signatures-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: DocSend-style shareable links with analytics
  name: VantedgeAI Tracked Links API
  slug: vantedgeai-trackedlinks-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Incoming webhook handlers (Stripe, DocuSign)
  name: VantedgeAI Webhooks API
  slug: vantedgeai-webhooks-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Document engagement, viewer stats, and alerts
  name: VantedgeAI Analytics API
  slug: vantedgeai-analytics-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Immutable audit trail of all user actions
  name: VantedgeAI Audit Log API
  slug: vantedgeai-audit-log-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Authentication — JWT login, logout, MFA, refresh
  name: VantedgeAI Auth API
  slug: vantedgeai-auth-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Document upload, download, streaming, and metadata
  name: VantedgeAI Documents API
  slug: vantedgeai-documents-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: Folder hierarchy within deal rooms
  name: VantedgeAI Folders API
  slug: vantedgeai-folders-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: In-app and email notification management
  name: VantedgeAI Notifications API
  slug: vantedgeai-notifications-api
- baseURL: https://my-vdr.vercel.app
  baseurl_source: declared
  description: User management, invitations, and role assignment
  name: VantedgeAI Users API
  slug: vantedgeai-users-api
artifact_total: 52
asyncapis:
- description: ''
  name: Vantedgeai Webhooks
  slug: vantedgeai-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/vantedgeai/agentic-access/vantedgeai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vantedgeai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vantedgeai/rate-limits/vantedgeai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vantedgeai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vantedgeai/plans/vantedgeai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vantedgeai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/rules/vantedgeai-rules.yml
  title: ''
  type: Spectral
  url: rules/vantedgeai-rules.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/json-ld/vantedgeai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vantedgeai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vantedgeai/vocabulary/vantedgeai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vantedgeai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vantedgeai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/asyncapi/vantedgeai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vantedgeai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/data-model/vantedgeai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vantedgeai-data-model.yml
- group: build
  href: https://artifacts.apis.io/vantedgeai/cli/vantedgeai-cli.yml
  title: ''
  type: CLI
  url: cli/vantedgeai-cli.yml
- group: operate
  href: https://artifacts.apis.io/vantedgeai/changelog/vantedgeai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vantedgeai-changelog.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/conventions/vantedgeai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vantedgeai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/conventions/vantedgeai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vantedgeai-conventions.yml
- group: start
  href: https://artifacts.apis.io/vantedgeai/sandbox/vantedgeai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vantedgeai-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://fundos.vantedgeai.com/trust
- group: auth
  href: https://artifacts.apis.io/vantedgeai/scopes/vantedgeai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vantedgeai-scopes.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/lifecycle/vantedgeai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vantedgeai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/errors/vantedgeai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vantedgeai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/errors/vantedgeai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vantedgeai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vantedgeai/conformance/vantedgeai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vantedgeai-conformance.yml
- group: other
  href: https://artifacts.apis.io/vantedgeai/overlays/vantedgeai-fundos-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vantedgeai-fundos-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vantedgeai/llms/vantedgeai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vantedgeai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vantedgeai/llms/vantedgeai-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vantedgeai-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/vantedgeai/mcp/vantedgeai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/vantedgeai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vantedgeai/mcp/vantedgeai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vantedgeai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vantedgeai/well-known/vantedgeai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vantedgeai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vantedgeai/hosts/vantedgeai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vantedgeai-hosts.yml
- group: build
  href: https://artifacts.apis.io/vantedgeai/integrations/vantedgeai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vantedgeai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vantedgeai/vendors/vantedgeai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vantedgeai-vendors.yml
- group: build
  href: https://artifacts.apis.io/vantedgeai/packages/vantedgeai-packages.yml
  title: ''
  type: SDKs
  url: packages/vantedgeai-packages.yml
- group: build
  href: https://artifacts.apis.io/vantedgeai/packages/vantedgeai-packages.yml
  title: ''
  type: Packages
  url: packages/vantedgeai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://fundos.vantedgeai.com/security
- group: auth
  href: https://artifacts.apis.io/vantedgeai/authentication/vantedgeai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vantedgeai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vantedgeai/security/vantedgeai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vantedgeai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vantedgeai/security/vantedgeai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vantedgeai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vantedgeai/security/vantedgeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vantedgeai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vantedgeai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vantedgeai.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vantedgeai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://fundos.vantedgeai.com/api/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fundos.vantedgeai.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://fundos.vantedgeai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://fundos.vantedgeai.com/login
- group: company
  title: ''
  type: Blog
  url: https://fundos.vantedgeai.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fundos.vantedgeai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fundos.vantedgeai.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/8vdx1
- group: operate
  title: ''
  type: Support
  url: https://fundos.vantedgeai.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://fundos.vantedgeai.com/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fundos.vantedgeai.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://fundos.vantedgeai.com/privacy
created: '2026-12-24'
description: 'VantedgeAI, Inc. (Vantedge; formerly Kela, with kela.com kept as a legacy alias) builds FundOS, fund operations software for private equity, venture capital, private credit and hedge fund managers: deal and LP CRM, virtual data rooms, ODD/DDQ answering, fund accounting and CFO center, investor portal, risk and compliance. AI agents prepare the work and a person approves every consequential action. Developers reach it through a hosted MCP server with OAuth dynamic client registration, a bearer-authenticated REST API with a published OpenAPI, signed webhooks, and a provisioned Stateless Document API for K-1, ODD/DDQ, waterfall and pricer documents. Backed by Y Combinator.'
image: https://fundos.vantedgeai.com/static/img/og-card.png
json_schemas:
- name: APIResponse
  property_count: 4
  slug: vantedgeai-apiresponse
jsonld:
- class_count: 17
  name: Vantedgeai Context
  property_count: 69
  slug: vantedgeai-context
layout: provider
mcp_servers:
- description: Remote MCP server at fundos.vantedgeai.com over streamable HTTP requiring OAuth; 115 tools listed.
  name: VantedgeAI MCP Server
  slug: fundos
modified: '2026-12-24'
name: VantedgeAI
nav: Providers
network: true
overview: 'VantedgeAI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Admin API, Billing API, Deal Rooms API, and 20 more. Tagged areas include Company, Fund Administration, Private Equity, Venture Capital, and Virtual Data Room.


  The VantedgeAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VantedgeAI''s developer surface includes CLI, changelog, sandbox, authentication, documentation, getting-started guide, API reference, and 44 more developer resources.'
plans:
- name: VantedgeAI Plans Pricing
  plan_count: 1
  slug: vantedgeai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: VantedgeAI Rate Limits
  slug: vantedgeai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: VantedgeAI API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 7
  slug: vantedgeai-rules
scopes:
- name: VantedgeAI Scopes
  scope_count: 13
  slug: vantedgeai-scopes
  summary_line: 13 scopes
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.57
      facet: regulatory
      mean: 15.1
      score: 52.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.1
  coverage:
    artifact_dirs: 31
    catalog_earned: 75.2
    catalog_earned_first_party: 16.0
    catalog_gap: 39.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 66.8
    developer_ergonomics: 80.8
    discoverability: 75.0
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 90.5
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 52.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VantedgeAI Authentication
  slug: vantedgeai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: VantedgeAI Domain Security
  slug: vantedgeai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VantedgeAI Vulnerability Disclosure
  slug: vantedgeai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: VantedgeAI Trust Center
  slug: vantedgeai-trust-center
  summary_line: SOC 2 Type I
skill_count: 16
skills:
- name: fundos-capital-calls
  slug: vantedgeai-fundos-capital-calls
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-fundos-capital-calls.md
- name: fundos-covenants
  slug: vantedgeai-fundos-covenants
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-fundos-covenants.md
- name: fundos-fund-admin
  slug: vantedgeai-fundos-fund-admin
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-fundos-fund-admin.md
- name: fundos-lp-reporting
  slug: vantedgeai-fundos-lp-reporting
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-fundos-lp-reporting.md
- name: fundos-vdr
  slug: vantedgeai-fundos-vdr
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-fundos-vdr.md
- name: fundos-waterfall
  slug: vantedgeai-fundos-waterfall
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-fundos-waterfall.md
- name: fundos
  slug: vantedgeai-fundos
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-fundos.md
- name: consultant-map
  slug: vantedgeai-gp-consultant-map
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-consultant-map.md
- name: daily-brief
  slug: vantedgeai-gp-daily-brief
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-daily-brief.md
- name: deal-pipeline
  slug: vantedgeai-gp-deal-pipeline
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-deal-pipeline.md
- name: get-tasks
  slug: vantedgeai-gp-get-tasks
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-get-tasks.md
- name: inbox-triage
  slug: vantedgeai-gp-inbox-triage
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-inbox-triage.md
- name: lp-crm
  slug: vantedgeai-gp-lp-crm
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-lp-crm.md
- name: vantedge-tool-map
  slug: vantedgeai-gp-tool-map
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-tool-map.md
- name: velocity
  slug: vantedgeai-gp-velocity
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-velocity.md
- name: who-knows-whom
  slug: vantedgeai-gp-who-knows-whom
  url: https://artifacts.apis.io/vantedgeai/skills/vantedgeai-gp-who-knows-whom.md
slug: vantedgeai
tags:
- Company
- Fund Administration
- Private Equity
- Venture Capital
- Virtual Data Room
- Investor Relations
- MCP
- Financial Services
- AI Agents
website: https://www.vantedgeai.com/
---
