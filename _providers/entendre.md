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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 1
  name: Entendre Agentic Access
  operation_count: 122
  slug: entendre-agentic-access
  summary_line: 122 operations · 74 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote MCP server for using Entendre from AI clients, advertised in the provider's /.well-known/api-catalog; tools/list requires an OAuth access token (anonymous call returns 401 invalid_token).
  name: Entendre MCP Server
  slug: entendre-mcp-server
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Check whether a period is ready to close, then close or reopen it.
  name: Entendre Accounting Periods API
  slug: entendre-accounting-periods-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Create and post accruals, inspect their status and reverse eligible entries.
  name: Entendre Accruals API
  slug: entendre-accruals-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Create agents, schedule their work and inspect their runs.
  name: Entendre Agents API
  slug: entendre-agents-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Inspect asset tax lots, remaining quantities and cost basis.
  name: Entendre Asset Tax Lots API
  slug: entendre-asset-tax-lots-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Inspect asset acquisitions, remaining quantities and cost basis.
  name: Entendre Assets API
  slug: entendre-assets-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: View assets, liabilities and equity as of a reporting date.
  name: Entendre Balance Sheet API
  slug: entendre-balance-sheet-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Match deposits to invoices and manage the resulting cash applications.
  name: Entendre Cash Application API
  slug: entendre-cash-application-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Classify transactions in a batch, post eligible entries and inspect the results.
  name: Entendre Classification API
  slug: entendre-classification-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Manage your firm’s client relationships.
  name: Entendre Client API
  slug: entendre-client-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: View asset positions at the end of a reporting period.
  name: Entendre Closing Positions API
  slug: entendre-closing-positions-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Connect providers, manage authorization and disconnect.
  name: Entendre Connections API
  slug: entendre-connections-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Read and configure the organization cost-basis method and lot-tracking scope.
  name: Entendre Cost Basis API
  slug: entendre-cost-basis-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Upload documents, check processing status and link supporting evidence to transactions.
  name: Entendre Documents API
  slug: entendre-documents-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Review financial insights for your selected reporting context.
  name: Entendre Financial Insights API
  slug: entendre-financial-insights-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Map ledger accounts and legal entities to your ERP. Import legal entities, tags and chart of accounts.
  name: Entendre GL Mapping API
  slug: entendre-gl-mapping-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: View revenue, expenses and net income for a reporting period.
  name: Entendre Income Statement API
  slug: entendre-income-statement-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Create and post journal entries, correct eligible entries and sync posted journals to a connected general ledger.
  name: Entendre Journals API
  slug: entendre-journals-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Manage your chart of accounts and find accounts for journal entries.
  name: Entendre Ledger Accounts API
  slug: entendre-ledger-accounts-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Manage the legal entities used in your accounting records.
  name: Entendre Legal Entities API
  slug: entendre-legal-entities-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Read, search and maintain the memory files your agents use.
  name: Entendre Memory API
  slug: entendre-memory-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Read your organization profile and find members for agent assignments.
  name: Entendre Organization API
  slug: entendre-organization-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Read accounting purpose assignments and set the realized gain or loss account.
  name: Entendre Purpose Accounts API
  slug: entendre-purpose-accounts-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Review realized gains and losses from asset dispositions.
  name: Entendre Realized Gains & Losses API
  slug: entendre-realized-gains-losses-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Request information, documents or connections from a client.
  name: Entendre Request API
  slug: entendre-request-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Run asset revaluations for an accounting period and check their results.
  name: Entendre Revaluation API
  slug: entendre-revaluation-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Review asset dispositions and their proceeds, cost basis and gains or losses.
  name: Entendre Schedule of Dispositions API
  slug: entendre-schedule-of-dispositions-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Read and update your firm settings.
  name: Entendre Settings API
  slug: entendre-settings-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Manage wallets, exchange accounts, bank accounts and other transaction sources.
  name: Entendre Sources API
  slug: entendre-sources-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Create and manage tags to classify your records.
  name: Entendre Tags API
  slug: entendre-tags-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Invite team members and manage their access to your firm.
  name: Entendre Team API
  slug: entendre-team-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Find transactions, inspect their details and create manual records.
  name: Entendre Transactions API
  slug: entendre-transactions-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Review treasury balances by asset and source.
  name: Entendre Treasury Balances API
  slug: entendre-treasury-balances-api
- baseURL: https://api.entendre.finance
  baseurl_source: declared
  description: Review ledger account balances and debit and credit totals.
  name: Entendre Trial Balance API
  slug: entendre-trial-balance-api
artifact_total: 53
common:
- group: agent
  href: https://artifacts.apis.io/entendre/agentic-access/entendre-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entendre-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/entendre/rate-limits/entendre-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/entendre-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/entendre/plans/entendre-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entendre-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/entendre/rules/entendre-rules.yml
  title: ''
  type: Spectral
  url: rules/entendre-rules.yml
- group: design
  href: https://artifacts.apis.io/entendre/json-ld/entendre-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/entendre-context.jsonld
- group: design
  href: https://artifacts.apis.io/entendre/vocabulary/entendre-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entendre-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/entendre/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/entendre/data-model/entendre-data-model.yml
  title: ''
  type: DataModel
  url: data-model/entendre-data-model.yml
- group: build
  href: https://artifacts.apis.io/entendre/cli/entendre-cli.yml
  title: ''
  type: CLI
  url: cli/entendre-cli.yml
- group: operate
  href: https://artifacts.apis.io/entendre/changelog/entendre-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/entendre-changelog.yml
- group: design
  href: https://artifacts.apis.io/entendre/conventions/entendre-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/entendre-conventions.yml
- group: design
  href: https://artifacts.apis.io/entendre/conventions/entendre-conventions.yml
  title: ''
  type: Conventions
  url: conventions/entendre-conventions.yml
- group: operate
  href: https://artifacts.apis.io/entendre/lifecycle/entendre-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/entendre-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/entendre/lifecycle/entendre-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/entendre-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/entendre/errors/entendre-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/entendre-error-codes.yml
- group: design
  href: https://artifacts.apis.io/entendre/errors/entendre-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entendre-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entendre/conformance/entendre-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entendre-conformance.yml
- group: other
  href: https://artifacts.apis.io/entendre/overlays/entendre-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/entendre-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/entendre/llms/entendre-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entendre-llms.txt
- group: build
  href: https://artifacts.apis.io/entendre/mcp/entendre-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/entendre-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/entendre/mcp/entendre-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entendre-mcp.yml
- group: agent
  href: https://artifacts.apis.io/entendre/well-known/entendre-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entendre-well-known.yml
- group: other
  href: https://artifacts.apis.io/entendre/hosts/entendre-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entendre-hosts.yml
- group: build
  href: https://artifacts.apis.io/entendre/integrations/entendre-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/entendre-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/entendre/vendors/entendre-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entendre-vendors.yml
- group: build
  href: https://artifacts.apis.io/entendre/packages/entendre-packages.yml
  title: ''
  type: SDKs
  url: packages/entendre-packages.yml
- group: build
  href: https://artifacts.apis.io/entendre/packages/entendre-packages.yml
  title: ''
  type: Packages
  url: packages/entendre-packages.yml
- group: auth
  href: https://artifacts.apis.io/entendre/scopes/entendre-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/entendre-scopes.yml
- group: auth
  href: https://artifacts.apis.io/entendre/authentication/entendre-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entendre-authentication.yml
- group: auth
  href: https://artifacts.apis.io/entendre/security/entendre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entendre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entendre.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://entendre.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://entendre.ai/docs/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://entendre.ai/docs/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://entendre.ai/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://entendre.ai/product-updates/
- group: commercial
  title: ''
  type: Pricing
  url: https://entendre.ai/pricing/
- group: operate
  title: ''
  type: Support
  url: https://entendre.ai/contact/
- group: start
  title: ''
  type: Login
  url: https://app.entendre.finance
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EntendreFinance
- group: agent
  title: ''
  type: LLMsTxt
  url: https://entendre.ai/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entendre.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entendre.ai/privacy/
- group: other
  title: ''
  type: X
  url: https://x.com/entendreai
created: '2026-12-15'
description: 'Entendre, a MoonPay company, is an accounting platform for crypto and fiat finance teams. Its AI agents automate bookkeeping, reconciliation, classification and financial reporting across exchanges, custodians, wallets, banks, payroll providers and ERPs, producing audit-ready income statements, balance sheets, trial balances, realized gains and tax lots, and syncing journals to QuickBooks Online, Xero, NetSuite, Campfire and DualEntry. The product is available through a web app, a public REST API, a CLI, an MCP server for AI clients, and chat integrations such as Slack and Microsoft Teams. Surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by basis-set-ventures).'
image: https://entendre.ai/meta/entendre.png
json_schemas:
- name: Agent
  property_count: 24
  slug: entendre-agent
- name: Connection
  property_count: 27
  slug: entendre-connection
- name: FinancialInsight
  property_count: 0
  slug: entendre-financial-insight
- name: JournalEntry
  property_count: 28
  slug: entendre-journal-entry
- name: Transaction
  property_count: 17
  slug: entendre-transaction
- name: V1CashApplication
  property_count: 24
  slug: entendre-v1-cash-application
jsonld:
- class_count: 105
  name: Entendre Context
  property_count: 497
  slug: entendre-context
layout: provider
mcp_servers:
- description: 'Official remote MCP server for using Entendre from AI clients (Claude, ChatGPT, Cursor). It exposes a code-mode tool surface of three meta-tools that discover the Entendre REST API operations and run '
  name: Entendre MCP Server
  slug: entendre-mcp-server
modified: '2026-12-15'
name: Entendre
nav: Providers
network: true
overview: 'Entendre publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Accounting Periods API, Accruals API, Agents API, and 31 more. Tagged areas include Company, Accounting, Cryptocurrency, Finance Operations, and Bookkeeping.


  The Entendre catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Entendre''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 37 more developer resources.'
plans:
- name: Entendre Plans Pricing
  plan_count: 3
  slug: entendre-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Entendre Rate Limits
  slug: entendre-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Entendre API Rules
  rule_count: 71
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 17
  slug: entendre-rules
scopes:
- name: Entendre Scopes
  scope_count: 3
  slug: entendre-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 64.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.2
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 11.7
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 83.8
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Entendre Authentication
  slug: entendre-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Entendre Domain Security
  slug: entendre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: entendre-cash-application
  slug: entendre-cash-application
  url: https://artifacts.apis.io/entendre/skills/entendre-cash-application.md
- name: entendre-classify-transactions
  slug: entendre-classify-transactions
  url: https://artifacts.apis.io/entendre/skills/entendre-classify-transactions.md
- name: entendre-journals-erp-sync
  slug: entendre-journals-erp-sync
  url: https://artifacts.apis.io/entendre/skills/entendre-journals-erp-sync.md
- name: entendre-month-end-close
  slug: entendre-month-end-close
  url: https://artifacts.apis.io/entendre/skills/entendre-month-end-close.md
slug: entendre
tags:
- Company
- Accounting
- Cryptocurrency
- Finance Operations
- Bookkeeping
- Reconciliation
- Financial Reporting
- AI Agents
- MCP
website: https://entendre.ai/
---
