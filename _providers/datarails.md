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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Datarails Agentic Access
  operation_count: 5
  slug: datarails-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: REST file-upload endpoint used to push a CSV or Excel file into a Datarails Filebox. Authenticated with HTTP Basic using a base64-encoded Datarails sync user (which must not have MFA enabled). The tar
  name: Datarails Data Gateway Service (DGS)
  slug: data-gateway-service
- baseURL: https://mcp.datarails.com/mcp
  baseurl_source: declared
  description: The Health API from Datarails — 1 operation(s) for health.
  name: Datarails Health API
  phrasing_intents:
  - id: health_health_get
    intent: Check the health of the MCP server
    question: Is the Datarails MCP server up and responding?
  phrasing_ops: 1
  slug: datarails-health-api
- baseURL: https://mcp.datarails.com/mcp
  baseurl_source: declared
  description: The Ready API from Datarails — 1 operation(s) for ready.
  name: Datarails Ready API
  phrasing_intents:
  - id: ready_ready_get
    intent: Check that the Ready API is up
    question: Is the Ready API responding?
  phrasing_ops: 1
  slug: datarails-ready-api
- baseURL: https://mcp.datarails.com/mcp
  baseurl_source: declared
  description: The .well Known API from Datarails — 2 operation(s) for .well known.
  name: Datarails .well Known API
  phrasing_intents:
  - id: protected_resource_metadata__well_known_oauth_protected_resource_get
    intent: Get the OAuth protected resource metadata
    question: Where is the OAuth protected resource metadata document?
  - id: openid_configuration__well_known_openid_configuration_get
    intent: Get the OpenID configuration
    question: Where is the OpenID configuration document?
  phrasing_ops: 2
  slug: datarails-well-known-api
- baseURL: https://app.datarails.com/api/v1
  baseurl_source: declared
  description: The Oauth API from Datarails — 1 operation(s) for oauth.
  name: Datarails OAUTH API
  phrasing_intents:
  - id: oauth_callback_oauth_callback_get
    intent: Handle the OAuth callback
    question: What happens after the user logs in and comes back to my app?
  phrasing_ops: 1
  slug: datarails-oauth-api
artifact_total: 35
collections:
- collection_type: open
  name: Datarails Finance OS MCP Server
  slug: open-datarails-financeos-mcp
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.datarails.com/feed/
- group: agent
  href: https://artifacts.apis.io/datarails/mcp/datarails-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/datarails-mcp.yml
- group: other
  href: https://artifacts.apis.io/datarails/overlays/datarails-financeos-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/datarails-financeos-mcp-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Datarails/dr-claude-code-plugins-re/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Datarails/dr-claude-code-plugins-re/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Datarails/dr-claude-code-plugins-re/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.datarails.com/
- group: build
  title: ''
  type: Integrations
  url: https://support.datarails.com/hc/en-us/categories/10319624281500-Integrations
- group: docs
  title: ''
  type: Documentation
  url: https://support.datarails.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://support.datarails.com/hc/en-us/articles/14616773038620-Data-Gateway-Service-DGS-API-Documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://support.datarails.com/hc/en-us/articles/25873904696860-Getting-Started-with-Datarails-on-Claude-Desktop
- group: operate
  title: ''
  type: Support
  url: https://support.datarails.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.datarails.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Datarails
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datarails.com/datarails-pricing/
- group: start
  title: ''
  type: Login
  url: https://auth.datarails.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datarails.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datarails.com/terms-of-service/
- group: commercial
  title: ''
  type: AITerms
  url: https://www.datarails.com/datarails-ai-terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://datarails.statuspage.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.datarails.com/
- group: auth
  href: https://artifacts.apis.io/datarails/security/datarails-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datarails-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/datarails/security/datarails-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datarails-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/datarails/authentication/datarails-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datarails-authentication.yml
- group: auth
  href: https://artifacts.apis.io/datarails/scopes/datarails-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/datarails-scopes.yml
- group: agent
  href: https://artifacts.apis.io/datarails/well-known/datarails-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datarails-well-known.yml
- group: agent
  href: https://artifacts.apis.io/datarails/llms/datarails-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datarails-llms.txt
- group: agent
  href: https://artifacts.apis.io/datarails/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/datarails/agentic-access/datarails-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datarails-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/datarails/conventions/datarails-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datarails-conventions.yml
- group: design
  href: https://artifacts.apis.io/datarails/conformance/datarails-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datarails-conformance.yml
- group: design
  href: https://artifacts.apis.io/datarails/errors/datarails-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datarails-problem-types.yml
- group: design
  href: https://artifacts.apis.io/datarails/lifecycle/datarails-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/datarails-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/datarails/changelog/datarails-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/datarails-changelog.yml
- group: design
  href: https://artifacts.apis.io/datarails/data-model/datarails-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datarails-data-model.yml
- group: build
  href: https://artifacts.apis.io/datarails/packages/datarails-packages.yml
  title: ''
  type: Packages
  url: packages/datarails-packages.yml
- group: design
  href: https://artifacts.apis.io/datarails/components/datarails-components.yml
  title: ''
  type: Components
  url: components/datarails-components.yml
- group: operate
  href: https://artifacts.apis.io/datarails/rate-limits/datarails-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datarails-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/datarails/sandbox/datarails-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/datarails-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/datarails/plans/datarails-plans.yml
  title: ''
  type: Plans
  url: plans/datarails-plans.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.datarails.com/integrations/
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/datarails_stock/
- group: other
  href: https://artifacts.apis.io/datarails/privacy/datarails-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datarails-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datarails/compliance/datarails-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datarails-compliance.yml
- group: docs
  href: https://artifacts.apis.io/datarails/ai-preferences/datarails-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datarails-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datarails/data-license/datarails-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datarails-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datarails/dr-claude-code-plugins-re
created: '2026-08-01'
description: 'Datarails is an Excel-native financial planning and analysis (FP&A) platform for the office of the CFO, marketed as FinanceOS. It consolidates data from ERP, CRM, HRIS, billing and operational systems into a single finance data model, then lets finance teams budget, forecast, consolidate, report and build dashboards while continuing to work in Excel through the Datarails Flex add-in. Its API surface is deliberately narrow and unusually agent-first: the primary programmatic interface is a hosted Model Context Protocol server at mcp.datarails.com, secured with OAuth 2.1 and PKCE, exposing roughly two dozen read-only tools for discovering data models, profiling fields, running filtered queries and asynchronous aggregations, and extracting validated financials into Excel. Datarails also ships a first-party Claude Code plugin carrying nineteen published Agent Skills, plus connectors for ChatGPT, Microsoft 365 Copilot and Lovable. The only documented conventional REST operation is
  the Data Gateway Service file-upload endpoint used to push CSV and Excel files into a Filebox.'
finops:
- has_sources: true
  method: derived
  name: Datarails Finops
  primary_unit: ''
  service_category: ''
  slug: datarails-finops
  template: true
image: https://www.datarails.com/wp-content/uploads/2024/10/datarails-logo-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.datarails.com over HTTP; 25 tools listed.
  name: Datarails MCP Server
  slug: datarails-finance-os
modified: '2026-10-06'
name: Datarails
nav: Providers
network: true
overview: 'Datarails publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Health API, Ready API, .well Known API, and 2 more. Tagged areas include Company, FP&A, Financial Planning, Finance, and Accounting.


  The Datarails catalog on APIs.io includes 1 Spectral governance ruleset.


  Datarails'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 40 more developer resources.'
plans:
- name: Datarails Plans
  plan_count: 3
  slug: datarails-plans
random_paper: 29
rate_limits:
- limit_count: 1
  name: Datarails Rate Limits
  slug: datarails-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Datarails API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: datarails-rules
scopes:
- name: Datarails Scopes
  scope_count: 1
  slug: datarails-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    - against: base
      contribution: -0.59
      facet: open_source
      score: 48.3
      weight: 0.1
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.04
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 44.8
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 52.4
  open_source:
    applies: true
    score: 48.3
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/datarails/datarails-2026-08-07T164205.png
security:
- kind: authentication
  name: Datarails Authentication
  slug: datarails-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Datarails Domain Security
  slug: datarails-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Datarails Trust Center
  slug: datarails-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
skill_count: 19
skills:
- name: dr-anomalies-report
  slug: datarails-anomalies-report
  url: https://artifacts.apis.io/datarails/skills/datarails-anomalies-report.md
- name: dr-anomalies
  slug: datarails-anomalies
  url: https://artifacts.apis.io/datarails/skills/datarails-anomalies.md
- name: dr-audit
  slug: datarails-audit
  url: https://artifacts.apis.io/datarails/skills/datarails-audit.md
- name: dr-dashboard
  slug: datarails-dashboard
  url: https://artifacts.apis.io/datarails/skills/datarails-dashboard.md
- name: dr-departments
  slug: datarails-departments
  url: https://artifacts.apis.io/datarails/skills/datarails-departments.md
- name: dr-drilldown
  slug: datarails-drilldown
  url: https://artifacts.apis.io/datarails/skills/datarails-drilldown.md
- name: dr-expense-analysis
  slug: datarails-expense-analysis
  url: https://artifacts.apis.io/datarails/skills/datarails-expense-analysis.md
- name: dr-extract
  slug: datarails-extract
  url: https://artifacts.apis.io/datarails/skills/datarails-extract.md
- name: dr-financial-summary
  slug: datarails-financial-summary
  url: https://artifacts.apis.io/datarails/skills/datarails-financial-summary.md
- name: dr-forecast-variance
  slug: datarails-forecast-variance
  url: https://artifacts.apis.io/datarails/skills/datarails-forecast-variance.md
- name: dr-get-formula
  slug: datarails-get-formula
  url: https://artifacts.apis.io/datarails/skills/datarails-get-formula.md
- name: dr-insights
  slug: datarails-insights
  url: https://artifacts.apis.io/datarails/skills/datarails-insights.md
- name: dr-intelligence
  slug: datarails-intelligence
  url: https://artifacts.apis.io/datarails/skills/datarails-intelligence.md
- name: dr-profile
  slug: datarails-profile
  url: https://artifacts.apis.io/datarails/skills/datarails-profile.md
- name: dr-query
  slug: datarails-query
  url: https://artifacts.apis.io/datarails/skills/datarails-query.md
- name: dr-reconcile
  slug: datarails-reconciliation
  url: https://artifacts.apis.io/datarails/skills/datarails-reconciliation.md
- name: dr-revenue-trends
  slug: datarails-revenue-trends
  url: https://artifacts.apis.io/datarails/skills/datarails-revenue-trends.md
- name: dr-tables
  slug: datarails-tables
  url: https://artifacts.apis.io/datarails/skills/datarails-tables.md
- name: dr-test
  slug: datarails-test
  url: https://artifacts.apis.io/datarails/skills/datarails-test.md
slug: datarails
tags:
- Company
- FP&A
- Financial Planning
- Finance
- Accounting
- Budgeting
- Forecasting
- Business Intelligence
- Reporting
- Data Integration
- MCP
- Artificial Intelligence
- Excel
- Software-as-a-Service
website: https://www.datarails.com/
---
