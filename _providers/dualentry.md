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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for programmatic access to an organization's accounting data across setup (accounts, items, classifications), master data (companies, customers, vendors), transactions (invoices, bills, journ
  name: DualEntry Public API
  slug: dualentry-public-api
artifact_total: 8
asyncapis:
- description: ''
  name: Dualentry Webhooks
  slug: dualentry-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/dualentry/plans/dualentry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dualentry-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.dualentry.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dualentry.com/developers/guides/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dualentry.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dualentry.com/developers/api/resources-v2/invoices/list-invoicev2-records
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dualentry.com/developers/guides/quickstart-first-api-call
- group: company
  title: ''
  type: Blog
  url: https://www.dualentry.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dualentry.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.dualentry.com/
- group: start
  title: ''
  type: Login
  url: https://app.dualentry.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dualentry.com/legal/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dualentry.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dualentry
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dualentry.com/
- group: agent
  href: https://artifacts.apis.io/dualentry/mcp/dualentry-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dualentry-mcp.yml
- group: build
  href: https://artifacts.apis.io/dualentry/cli/dualentry-cli.yml
  title: ''
  type: CLI
  url: cli/dualentry-cli.yml
- group: build
  href: https://artifacts.apis.io/dualentry/packages/dualentry-packages.yml
  title: ''
  type: Packages
  url: packages/dualentry-packages.yml
- group: start
  href: https://artifacts.apis.io/dualentry/sandbox/dualentry-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dualentry-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dualentry/asyncapi/dualentry-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dualentry-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/dualentry/authentication/dualentry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dualentry-authentication.yml
- group: design
  href: https://artifacts.apis.io/dualentry/conventions/dualentry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dualentry-conventions.yml
- group: operate
  href: https://artifacts.apis.io/dualentry/rate-limits/dualentry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dualentry-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dualentry/errors/dualentry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dualentry-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dualentry/lifecycle/dualentry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dualentry-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/dualentry/changelog/dualentry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dualentry-changelog.yml
- group: design
  href: https://artifacts.apis.io/dualentry/conformance/dualentry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dualentry-conformance.yml
- group: design
  href: https://artifacts.apis.io/dualentry/data-model/dualentry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dualentry-data-model.yml
- group: auth
  href: https://artifacts.apis.io/dualentry/security/dualentry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dualentry-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dualentry/llms/dualentry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dualentry-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dualentry/terms/dualentry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dualentry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dualentry/privacy/dualentry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dualentry-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dualentry/compliance/dualentry-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dualentry-compliance.yml
- group: other
  href: https://artifacts.apis.io/dualentry/eligibility/dualentry-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dualentry-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dualentry/ai-preferences/dualentry-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dualentry-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dualentry/data-license/dualentry-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dualentry-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dualentry/plugin-cursor
created: '2026-07-17'
description: DualEntry is an AI-native ERP (enterprise resource planning) platform for finance and accounting teams, positioned as a modern replacement for NetSuite, QuickBooks, and Xero. It covers core financials (general ledger, accounts payable and receivable, cash management, bank and account reconciliation, tax, and month-end close), advanced accounting (ASC 606 revenue recognition, subscription billing, prepaid amortization, fixed-asset and multi-book depreciation), and enterprise scale (multi-entity consolidation, multi-currency, intercompany journal entries, budgeting, and reporting), layered with AI automation for categorization, anomaly detection, OCR document capture, and continuous close. Developers integrate through the DualEntry Public API (V1 and V2 REST), a hosted MCP server for AI assistants, a first-party Python CLI, and signed webhooks. The company raised a $90M Series A and is backed by GV, Khosla Ventures, and Lightspeed Venture Partners.
finops:
- has_sources: true
  method: derived
  name: DualEntry Finops
  primary_unit: ''
  service_category: ''
  slug: dualentry-finops
  template: true
image: https://cdn.prod.website-files.com/66bf861737ab5a556a15c52b/671944f8d88d82c212724765_DualEntry.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.dualentry.com over HTTP.
  name: DualEntry MCP Server
  slug: dualentry
modified: '2026-07-18'
name: DualEntry
nav: Providers
network: true
overview: 'DualEntry is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Accounting, ERP, and Finance.


  The DualEntry catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  DualEntry''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 29 more developer resources.'
plans:
- name: DualEntry Plans Pricing
  plan_count: 3
  slug: dualentry-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: DualEntry Rate Limits
  slug: dualentry-rate-limits
score:
  band: developing
  composite: 51.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 49.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.11
  coverage:
    artifact_dirs: 31
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 36.5
    discoverability: 75.0
    operational_transparency: 54.8
  previous_composite: 51.1
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dualentry/dualentry-2026-07-25T212448.png
security:
- kind: authentication
  name: DualEntry Authentication
  slug: dualentry-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: DualEntry Domain Security
  slug: dualentry-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dualentry
tags:
- Company
- Artificial Intelligence
- Accounting
- ERP
- Finance
- Financial Operations
- Bookkeeping
- Revenue Recognition
- Fintech
website: https://www.dualentry.com
---
