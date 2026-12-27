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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 3
  name: Fintable Agentic Access
  operation_count: 56
  slug: fintable-io-agentic-access
  summary_line: 56 operations · 24 acting · 3 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for AI assistants (Claude, ChatGPT, Codex, Grok). OAuth 2.0 with dynamic client registration is discovered from the protected-resource metadata; tools mirror the REST
  name: Fintable MCP Server
  slug: fintable-mcp
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Accounts API from Fintable, for accounts.
  name: Fintable Accounts API
  slug: fintable-io-accounts-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Categorizer API from Fintable, for categorizer.
  name: Fintable Categorizer API
  slug: fintable-io-categorizer-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Connections API from Fintable, for connections.
  name: Fintable Connections API
  slug: fintable-io-connections-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Docs API from Fintable, for docs.
  name: Fintable Docs API
  slug: fintable-io-docs-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Feedback API from Fintable, for feedback.
  name: Fintable Feedback API
  slug: fintable-io-feedback-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Guide API from Fintable, for guide.
  name: Fintable Guide API
  slug: fintable-io-guide-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Institutions API from Fintable, for institutions.
  name: Fintable Institutions API
  slug: fintable-io-institutions-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Integrations API from Fintable, for integrations.
  name: Fintable Integrations API
  slug: fintable-io-integrations-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Me API from Fintable, for me.
  name: Fintable Me API
  slug: fintable-io-me-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Openapi.json API from Fintable, for openapi.json.
  name: Fintable Openapi.json API
  slug: fintable-io-openapi-json-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Prices API from Fintable, for prices.
  name: Fintable Prices API
  slug: fintable-io-prices-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Rates API from Fintable, for rates.
  name: Fintable Rates API
  slug: fintable-io-rates-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Sync API from Fintable, for sync.
  name: Fintable Sync API
  slug: fintable-io-sync-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Transactions API from Fintable, for transactions.
  name: Fintable Transactions API
  slug: fintable-io-transactions-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Workspace API from Fintable, for workspace.
  name: Fintable Workspace API
  slug: fintable-io-workspace-api
- baseURL: https://fintable.io
  baseurl_source: declared
  description: The Workspaces API from Fintable, for workspaces.
  name: Fintable Workspaces API
  slug: fintable-io-workspaces-api
artifact_total: 37
common:
- group: agent
  href: https://artifacts.apis.io/fintable-io/agentic-access/fintable-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fintable-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fintable-io/rate-limits/fintable-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fintable-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fintable-io/plans/fintable-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fintable-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fintable-io/rules/fintable-io-rules.yml
  title: ''
  type: Spectral
  url: rules/fintable-io-rules.yml
- group: design
  href: https://artifacts.apis.io/fintable-io/json-ld/fintable-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fintable-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/fintable-io/vocabulary/fintable-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fintable-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fintable-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fintable-io/data-model/fintable-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fintable-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/fintable-io/conventions/fintable-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fintable-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fintable-io/sandbox/fintable-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fintable-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fintable-io/security/fintable-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fintable-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fintable-io/security/fintable-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fintable-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fintable-io/lifecycle/fintable-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fintable-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fintable-io/errors/fintable-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fintable-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fintable-io/conformance/fintable-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fintable-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fintable-io/llms/fintable-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintable-io-llms.txt
- group: build
  href: https://artifacts.apis.io/fintable-io/mcp/fintable-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/fintable-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fintable-io/mcp/fintable-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fintable-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fintable-io/well-known/fintable-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fintable-io-security.txt
- group: auth
  href: https://artifacts.apis.io/fintable-io/well-known/fintable-io-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fintable-io-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/fintable-io/well-known/fintable-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fintable-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fintable-io/hosts/fintable-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fintable-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fintable-io/integrations/fintable-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fintable-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fintable-io/vendors/fintable-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fintable-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fintable-io/scopes/fintable-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fintable-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/fintable-io/authentication/fintable-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fintable-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fintable-io/security/fintable-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fintable-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fintable-io/security/fintable-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintable-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintable.io/
- group: docs
  title: ''
  type: Documentation
  url: https://fintable.io/guide
- group: docs
  title: ''
  type: APIReference
  url: https://fintable.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://fintable.io/docs#getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://fintable.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://fintable.io/blog
- group: operate
  title: ''
  type: Support
  url: https://fintable.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://fintable.io/register
- group: start
  title: ''
  type: Login
  url: https://fintable.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fintable.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fintable.io/privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/fintableHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fintable
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC08qT8kk10P-3bHTkAFGD3g
- group: other
  title: ''
  type: Subprocessors
  url: https://fintable.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fintable.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://fintable.io/privacy-policy
created: '2026-12-25'
description: Fintable (operated by Fintable LLC, Kyiv, Ukraine) connects bank, credit card and brokerage accounts through open banking providers such as Plaid, GoCardless (Nordigen), SnapTrade and Akoya and syncs balances, transactions and investment holdings into Airtable, Google Sheets, Notion and Excel. Its first-party REST API (v2) exposes connections, accounts, transactions, holdings, the rules-based categorizer, sync and multi-tenant Workspaces with Personal Access Token or OAuth 2.0 + PKCE auth, alongside free unauthenticated public data endpoints for the institution directory, BIC lookup, ECB exchange rates and US stock prices. A remote MCP server at fintable.io/mcp mirrors the API one-to-one for Claude, ChatGPT, Codex and Grok.
image: https://fintable.io/images/home/opengraph-en.png
json_schemas:
- name: BicEntry
  property_count: 15
  slug: fintable-io-bic-entry
- name: InstitutionGroup
  property_count: 8
  slug: fintable-io-institution-group
- name: SyncSchedule
  property_count: 10
  slug: fintable-io-sync-schedule
- name: TransactionsPage
  property_count: 3
  slug: fintable-io-transactions-page
- name: WorkspaceInvitationList
  property_count: 1
  slug: fintable-io-workspace-invitation-list
- name: WorkspaceList
  property_count: 1
  slug: fintable-io-workspace-list
jsonld:
- class_count: 16
  name: Fintable Io Context
  property_count: 63
  slug: fintable-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at fintable.io over streamable HTTP requiring OAuth; 48 tools listed.
  name: Fintable MCP Server
  slug: fintable-mcp-server
modified: '2026-12-25'
name: Fintable
nav: Providers
network: true
overview: 'Fintable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Categorizer API, Connections API, and 14 more. Tagged areas include Company, Personal Finance, Open Banking, Bank Data Aggregation, and Spreadsheets.


  The Fintable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fintable''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 38 more developer resources.'
plans:
- name: Fintable Plans Pricing
  plan_count: 4
  slug: fintable-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 17
  name: Fintable Rate Limits
  slug: fintable-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Fintable API Rules
  rule_count: 43
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 3
  slug: fintable-io-rules
scopes:
- name: Fintable Scopes
  scope_count: 3
  slug: fintable-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.75
      facet: regulatory
      mean: 20.4
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.57
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.1
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fintable Authentication
  slug: fintable-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Fintable Domain Security
  slug: fintable-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fintable Vulnerability Disclosure
  slug: fintable-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Fintable Trust Center
  slug: fintable-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: fintable-categorize-transactions
  slug: fintable-io-categorize-transactions
  url: https://artifacts.apis.io/fintable-io/skills/fintable-io-categorize-transactions.md
- name: fintable-connect-bank
  slug: fintable-io-connect-bank
  url: https://artifacts.apis.io/fintable-io/skills/fintable-io-connect-bank.md
- name: fintable-read-transactions
  slug: fintable-io-read-transactions
  url: https://artifacts.apis.io/fintable-io/skills/fintable-io-read-transactions.md
slug: fintable-io
tags:
- Company
- Personal Finance
- Open Banking
- Bank Data Aggregation
- Spreadsheets
- Transaction
- MCP
- Fintech
website: https://fintable.io/
---
