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
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kick's programmatic surface — a hosted MCP server and CLI executing against the Kick REST API under the same auth, workspace, permission, and audit checks as the web app. No public OpenAPI is publishe
  name: Kick MCP & REST API
  slug: kick-mcp-rest-api
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kick.co/resources/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.kick.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kick.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kick.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kick.co/ai/developer-tools/mcp/tool-reference.md
- group: start
  title: ''
  type: Quickstart
  url: https://docs.kick.co/ai/mcp/mcp-quickstart.md
- group: company
  title: ''
  type: Blog
  url: https://www.kick.co/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kick.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://use.kick.co/register
- group: start
  title: ''
  type: Login
  url: https://use.kick.co/login
- group: operate
  title: ''
  type: Support
  url: https://docs.kick.co/troubleshooting/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kick.co/legal#terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kick.co/legal#privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kick.co/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.kick.co/changelog
- group: agent
  href: https://artifacts.apis.io/kick/mcp/kick-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kick-mcp.yml
- group: build
  href: https://artifacts.apis.io/kick/cli/kick-cli.yml
  title: ''
  type: CLI
  url: cli/kick-cli.yml
- group: build
  href: https://artifacts.apis.io/kick/packages/kick-packages.yml
  title: ''
  type: Packages
  url: packages/kick-packages.yml
- group: agent
  href: https://artifacts.apis.io/kick/well-known/kick-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kick-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kick/scopes/kick-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/kick-scopes.yml
- group: auth
  href: https://artifacts.apis.io/kick/authentication/kick-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kick-authentication.yml
- group: design
  href: https://artifacts.apis.io/kick/conventions/kick-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kick-conventions.yml
- group: operate
  href: https://artifacts.apis.io/kick/changelog/kick-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kick-changelog.yml
- group: design
  href: https://artifacts.apis.io/kick/lifecycle/kick-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kick-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/kick/conformance/kick-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kick-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kick/llms/kick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kick-llms.txt
- group: auth
  href: https://artifacts.apis.io/kick/security/kick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kick-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kick/terms/kick-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kick-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kick/privacy/kick-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kick-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kick/eligibility/kick-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kick-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kick/ai-preferences/kick-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kick-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kick/data-license/kick-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kick-data-license.yml
created: '2026-07-17'
description: Kick is a self-driving, agentic bookkeeping platform for business owners and accounting firms — "an agentic ledger that does your books with you." It auto-categorizes bank and card transactions in real time (via Plaid), surfaces commonly missed deductions, supports customizable categorization rules, classes, multi-entity journal entries, reconciliation, and tax-ready financials (P&L, balance sheet, cash flow, tax package). Kick exposes a hosted, OAuth-secured Model Context Protocol (MCP) server at use.kick.co/mcp and a first-party CLI (@kickfinance/cli), letting AI agents in Claude, ChatGPT, and Gemini query and safely write to the books with preview-first confirmation. Backed by Felicis and General Catalyst.
image: https://use.kick.co/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at use.kick.co over HTTP; 39 tools listed.
  name: Kick
  slug: kick
modified: '2026-10-06'
name: Kick
nav: Providers
network: true
overview: 'Kick is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bookkeeping, Accounting, Finance, and Fintech.


  Kick''s developer surface includes documentation, API reference, quickstart, engineering blog, pricing, signup flow, support, and 25 more developer resources.'
random_paper: 18
scopes:
- name: Kick Scopes
  scope_count: 2
  slug: kick-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.05
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 37.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kick/kick-2026-07-25T223718.png
security:
- kind: authentication
  name: Kick Authentication
  slug: kick-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Kick Domain Security
  slug: kick-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kick
tags:
- Company
- Bookkeeping
- Accounting
- Finance
- Fintech
- MCP
- AI Agents
- Small Business
website: https://www.kick.co
---
