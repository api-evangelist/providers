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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.finwiseapp.io
  baseurl_source: declared
  description: Beta REST API for a FinWise user's own accounts, balances, holdings, transactions, categories, merchants, tags, budgets and planned transactions, authenticated with a personal fw_ API key. Contract ge
  name: FinWise API
  slug: finwiseapp-io-api
- description: Hosted remote MCP server that connects AI assistants to a user's own FinWise profile over OAuth 2.0 (dynamic client registration, browser consent). View scopes are on by default; write scopes are opt-
  name: FinWise MCP Server
  slug: finwiseapp-io-mcp
artifact_total: 21
common:
- group: operate
  href: https://artifacts.apis.io/finwiseapp-io/rate-limits/finwiseapp-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finwiseapp-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/finwiseapp-io/plans/finwiseapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finwiseapp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/rules/finwiseapp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/finwiseapp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/json-ld/finwiseapp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finwiseapp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/vocabulary/finwiseapp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finwiseapp-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finwiseapp-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/data-model/finwiseapp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finwiseapp-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/finwiseapp-io/changelog/finwiseapp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finwiseapp-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/conventions/finwiseapp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finwiseapp-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://finwiseapp.io/security/report-a-vulnerability
- group: auth
  href: https://artifacts.apis.io/finwiseapp-io/authentication/finwiseapp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finwiseapp-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/finwiseapp-io/scopes/finwiseapp-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/finwiseapp-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/finwiseapp-io/lifecycle/finwiseapp-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/finwiseapp-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/lifecycle/finwiseapp-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finwiseapp-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/errors/finwiseapp-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finwiseapp-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finwiseapp-io/conformance/finwiseapp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finwiseapp-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/finwiseapp-io/overlays/finwiseapp-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finwiseapp-io-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/finwiseapp-io/llms/finwiseapp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finwiseapp-io-llms.txt
- group: build
  href: https://artifacts.apis.io/finwiseapp-io/mcp/finwiseapp-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/finwiseapp-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/finwiseapp-io/mcp/finwiseapp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finwiseapp-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/finwiseapp-io/well-known/finwiseapp-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finwiseapp-io-security.txt
- group: agent
  href: https://artifacts.apis.io/finwiseapp-io/well-known/finwiseapp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finwiseapp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/finwiseapp-io/hosts/finwiseapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/finwiseapp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/finwiseapp-io/integrations/finwiseapp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/finwiseapp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/finwiseapp-io/vendors/finwiseapp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/finwiseapp-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/finwiseapp-io/security/finwiseapp-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finwiseapp-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finwiseapp-io/security/finwiseapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finwiseapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finwiseapp.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://finwiseapp.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://finwiseapp.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://finwiseapp.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://finwiseapp.io/docs/hub/getting-started
- group: operate
  title: ''
  type: Support
  url: https://finwiseapp.io/help
- group: company
  title: ''
  type: Blog
  url: https://finwiseapp.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinWiseApp
- group: operate
  title: ''
  type: Roadmap
  url: https://finwise.featurebase.app/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://finwiseapp.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.finwiseapp.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.finwiseapp.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finwiseapp.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finwiseapp.io/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://finwiseapp.io/docs/api/changelog
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://finwiseapp.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://finwiseapp.io/security
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://finwiseapp.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://finwiseapp.io/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.finwiseapp.io/mcp
  - status: 200
    url: https://finwiseapp.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: FinWise (FinWiseApp, Corp., a Delaware corporation founded in Cape Town) is a personal-finance app for budgeting and net-worth tracking that links bank and investment accounts in South Africa (via Yodlee and Gathr), the US and Canada (via Plaid), with manual and CSV accounts elsewhere and multi-currency conversion. It publishes a beta REST API at api.finwiseapp.io, authenticated with personal fw_ API keys, for accounts, balances, holdings, transactions, categories, merchants, tags, budgets and planned transactions, and a hosted remote MCP server with OAuth 2.0 and dynamic client registration that lets Claude, ChatGPT, Grok and Cursor read and, with opt-in write scopes, update a user's own FinWise data. It cannot move money.
image: https://finwiseapp.io/api/og
json_schemas:
- name: GetAccountHoldingsResponse
  property_count: 2
  slug: finwiseapp-io-get-account-holdings-response
- name: PatchTransactionCategoriesRequest
  property_count: 10
  slug: finwiseapp-io-patch-transaction-categories-request
- name: PatchTransactionCategoriesResponse
  property_count: 14
  slug: finwiseapp-io-patch-transaction-categories-response
- name: PostAccountHoldingsRequest
  property_count: 5
  slug: finwiseapp-io-post-account-holdings-request
- name: PostAccountHoldingsResponse
  property_count: 16
  slug: finwiseapp-io-post-account-holdings-response
- name: PostTransactionsIdUnarchiveResponse
  property_count: 26
  slug: finwiseapp-io-post-transactions-id-unarchive-response
jsonld:
- class_count: 7
  name: Finwiseapp Io Context
  property_count: 49
  slug: finwiseapp-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.finwiseapp.io over streamable HTTP requiring OAuth; 18 tools listed.
  name: FinWise
  slug: finwise
modified: '2026-12-25'
name: FinWise
nav: Providers
network: true
overview: 'FinWise is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Budgeting, Net Worth, Banking, and Open Banking.


  The FinWise catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FinWise''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 39 more developer resources.'
plans:
- name: FinWise Plans Pricing
  plan_count: 2
  slug: finwiseapp-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: FinWise Rate Limits
  slug: finwiseapp-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: FinWise API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: finwiseapp-io-rules
scopes:
- name: FinWise Scopes
  scope_count: 18
  slug: finwiseapp-io-scopes
  summary_line: 18 scopes
score:
  band: developing
  composite: 52.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 20.4
      score: 47.4
      weight: 0.15
    base: 48.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.31
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 57.6
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 47.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FinWise Authentication
  slug: finwiseapp-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FinWise Domain Security
  slug: finwiseapp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FinWise Vulnerability Disclosure
  slug: finwiseapp-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: recategorize-transactions
  slug: finwiseapp-io-recategorize-transactions
  url: https://artifacts.apis.io/finwiseapp-io/skills/finwiseapp-io-recategorize-transactions.md
- name: review-spending
  slug: finwiseapp-io-review-spending
  url: https://artifacts.apis.io/finwiseapp-io/skills/finwiseapp-io-review-spending.md
- name: set-budget
  slug: finwiseapp-io-set-budget
  url: https://artifacts.apis.io/finwiseapp-io/skills/finwiseapp-io-set-budget.md
- name: track-net-worth
  slug: finwiseapp-io-track-net-worth
  url: https://artifacts.apis.io/finwiseapp-io/skills/finwiseapp-io-track-net-worth.md
slug: finwiseapp-io
tags:
- Personal Finance
- Budgeting
- Net Worth
- Banking
- Open Banking
- MCP
- South Africa
- Fintech
website: https://finwiseapp.io/
---
