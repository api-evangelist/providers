---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: workonit Agentic Access
  operation_count: 28
  slug: workonit-ai-agentic-access
  summary_line: 28 operations · 22 acting
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for AI agents such as Claude and ChatGPT. Without sign-in it exposes read-only catalog tools describing the workonit sites, apps and AI workers; connecting at the /mc
  name: workonit MCP Server
  slug: workonit-mcp
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Approvals API from workonit, for approvals.
  name: workonit Approvals API
  slug: workonit-ai-approvals-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Companies API from workonit, for companies.
  name: workonit Companies API
  slug: workonit-ai-companies-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Connection API from workonit, for connection.
  name: workonit Connection API
  slug: workonit-ai-connection-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Customers API from workonit, for customers.
  name: workonit Customers API
  slug: workonit-ai-customers-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Issues API from workonit, for issues.
  name: workonit Issues API
  slug: workonit-ai-issues-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Links API from workonit, for links.
  name: workonit Links API
  slug: workonit-ai-links-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Payments API from workonit, for payments.
  name: workonit Payments API
  slug: workonit-ai-payments-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Presenter API from workonit, for presenter.
  name: workonit Presenter API
  slug: workonit-ai-presenter-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Recruiting API from workonit, for recruiting.
  name: workonit Recruiting API
  slug: workonit-ai-recruiting-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Requests API from workonit, for requests.
  name: workonit Requests API
  slug: workonit-ai-requests-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Social API from workonit, for social.
  name: workonit Social API
  slug: workonit-ai-social-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The State API from workonit, for state.
  name: workonit State API
  slug: workonit-ai-state-api
- baseURL: https://www.workonit.ai/api/ext
  baseurl_source: declared
  description: The Subscriptions API from workonit, for subscriptions.
  name: workonit Subscriptions API
  slug: workonit-ai-subscriptions-api
artifact_total: 33
asyncapis:
- description: ''
  name: Workonit Ai Webhooks
  slug: workonit-ai-webhooks
common:
- group: build
  href: https://artifacts.apis.io/workonit-ai/packages/workonit-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/workonit-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/workonit-ai/packages/workonit-ai-packages.yml
  title: ''
  type: Packages
  url: packages/workonit-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/workonit-ai/agentic-access/workonit-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workonit-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/workonit-ai/rate-limits/workonit-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workonit-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workonit-ai/plans/workonit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workonit-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/rules/workonit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/workonit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/json-ld/workonit-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workonit-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/workonit-ai/vocabulary/workonit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workonit-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/workonit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/asyncapi/workonit-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/workonit-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/data-model/workonit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workonit-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/workonit-ai/cli/workonit-ai-cli.yml
  title: ''
  type: CLI
  url: cli/workonit-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/conventions/workonit-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/workonit-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/conventions/workonit-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workonit-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/workonit-ai/sandbox/workonit-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/workonit-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/workonit-ai/scopes/workonit-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workonit-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/workonit-ai/lifecycle/workonit-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/workonit-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/lifecycle/workonit-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workonit-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/errors/workonit-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workonit-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workonit-ai/conformance/workonit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workonit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/workonit-ai/llms/workonit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workonit-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/workonit-ai/mcp/workonit-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/workonit-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/workonit-ai/mcp/workonit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workonit-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workonit-ai/well-known/workonit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workonit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/workonit-ai/hosts/workonit-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/workonit-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/workonit-ai/integrations/workonit-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/workonit-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/workonit-ai/vendors/workonit-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/workonit-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/workonit-ai/authentication/workonit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workonit-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.workonit.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.workonit.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.workonit.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workonit.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workonit.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workonit.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workonitapp
- group: auth
  href: https://artifacts.apis.io/workonit-ai/security/workonit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workonit-ai-domain-security.yml
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.workonit.ai/accessibility-statement
- group: other
  title: ''
  type: Subprocessors
  url: https://www.workonit.ai/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.workonit.ai/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.workonit.ai/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.workonit.ai/privacy-policy
created: '2026-12-24'
description: 'workonit (operated by Work On It Ltd., וורק און איט בע"מ, Israel) is a Hebrew-first business operations platform staffed by AI workers: AI agents that join a team and run its apps for HR, attendance and payroll, customers, leads and sales, inventory, deliveries, tasks and projects, marketing, forms and expenses. Developers integrate through a signed, key-authenticated server-to-server REST API (payments and subscriptions, issues, customers, approvals, recruiting, account state, social posts and media, link clicks and company files) with signed event webhooks, an official npm SDK and CLI, and a remote MCP server for AI agents that is anonymous for catalog lookups and OAuth-protected for account work.'
image: https://www.workonit.ai/og-ai.png
json_schemas:
- name: CompanyFile
  property_count: 3
  slug: workonit-ai-company-file
- name: Connection
  property_count: 6
  slug: workonit-ai-connection
- name: PaymentStatus
  property_count: 7
  slug: workonit-ai-payment-status
- name: SocialImport
  property_count: 6
  slug: workonit-ai-social-import
- name: SocialMediaUpload
  property_count: 5
  slug: workonit-ai-social-media-upload
- name: StateWrite
  property_count: 0
  slug: workonit-ai-state-write
jsonld:
- class_count: 29
  name: Workonit Ai Context
  property_count: 84
  slug: workonit-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.workonit.ai over streamable HTTP; 3 tools listed.
  name: workonit MCP Server
  slug: ai-workonit-mcp
modified: '2026-12-24'
name: workonit
nav: Providers
network: true
overview: 'workonit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Approvals API, Companies API, Connection API, and 11 more. Tagged areas include Company, AI Agents, AI Workers, Business Operations, and Human Resources.


  The workonit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  workonit''s developer surface includes CLI, sandbox, authentication, documentation, pricing, and 36 more developer resources.'
plans:
- name: workonit Plans Pricing
  plan_count: 1
  slug: workonit-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: workonit Rate Limits
  slug: workonit-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: workonit API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 4
  slug: workonit-ai-rules
scopes:
- name: workonit Scopes
  scope_count: 12
  slug: workonit-ai-scopes
  summary_line: 12 scopes
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.62
      facet: regulatory
      mean: 19.5
      score: 43.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.32
  coverage:
    artifact_dirs: 29
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 68.5
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 43.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: workonit Authentication
  slug: workonit-ai-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: workonit Domain Security
  slug: workonit-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: workonit-collect-payment
  slug: workonit-ai-collect-payment
  url: https://artifacts.apis.io/workonit-ai/skills/workonit-ai-collect-payment.md
- name: workonit-issue-inbox
  slug: workonit-ai-issue-inbox
  url: https://artifacts.apis.io/workonit-ai/skills/workonit-ai-issue-inbox.md
- name: workonit-subscription-billing
  slug: workonit-ai-subscription-billing
  url: https://artifacts.apis.io/workonit-ai/skills/workonit-ai-subscription-billing.md
slug: workonit-ai
tags:
- Company
- AI Agents
- AI Workers
- Business Operations
- Human Resources
- Payroll
- CRM
- Payments
- MCP
- Israel
website: https://www.workonit.ai/
---
