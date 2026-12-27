---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 62.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 1
  name: Finta Agentic Access
  operation_count: 134
  slug: finta-agentic-access
  summary_line: 134 operations · 69 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Compute totals for one category and its descendants, as a single figure or grouped by merchant or month
  name: Finta Aggregations API
  slug: finta-aggregations-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Finta Agent automations, the saved prompts Finta Agent runs on a schedule or when someone runs one
  name: Finta Automations API
  slug: finta-automations-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: List your chart of accounts categories and add Finta's standard ones
  name: Finta Categories API
  slug: finta-categories-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Retrieve company metadata
  name: Finta Company API
  slug: finta-company-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: List the departments available to the authenticated company
  name: Finta Departments API
  slug: finta-departments-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Send questions, feedback and bug reports to Finta support, and read the company's support tickets and Finta support's replies
  name: Finta Feedback API
  slug: finta-feedback-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Upload files, find files attached to the company's records, and retrieve short-lived download links.
  name: Finta Files API
  slug: finta-files-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Discover vendor compliance filing records and yearly progress.
  name: Finta Forms API
  slug: finta-forms-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: What Finta needs from the company, from its Finta inbox, and how each item gets done
  name: Finta Inbox API
  slug: finta-inbox-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: List the authenticated company's integrations and their connection status
  name: Finta Integrations API
  slug: finta-integrations-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: 'Invoices the company sent, and the bank deposits that paid them. Recording an invoice books its revenue; Finta doesn''t send invoices to customers. Amounts are in cents (e.g. `amount_cents: 49900` = $4'
  name: Finta Invoices API
  slug: finta-invoices-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: 'Journal entries are the accounting records that transactions create. A single $499 AWS charge becomes two journal entries: debit Software $499, credit Cash $499 (double-entry bookkeeping). Use journal'
  name: Finta Journal Entries API
  slug: finta-journal-entries-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Key metrics month by month, such as cash, runway, MRR, revenue growth, gross margin and net income. Each metric is either point in time, read on a date, or over a period.
  name: Finta Metrics API
  slug: finta-metrics-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Answer the onboarding questionnaire, follow Finta's decision, and connect the company's banks until it's onboarded
  name: Finta Onboarding API
  slug: finta-onboarding-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Discover observed counterparties for category-scoped financial queries.
  name: Finta Parties API
  slug: finta-parties-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: The plans Finta offers, what the company pays, and how much of each plan limit it has used.
  name: Finta Plans & billing API
  slug: finta-plans-billing-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Reconciling an account's period confirms Finta's balance matches the statement's ending balance, and locks the period's transactions. Each account has one reconciliation per period (the calendar month
  name: Finta Reconciliation API
  slug: finta-reconciliation-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: 'Financial statements: income statement, balance sheet, and cash flow. Each report returns the complete statement for a single period. You cannot filter to one category or request multiple periods in o'
  name: Finta Reports API
  slug: finta-reports-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Explore recurring revenue and booked sales, and manage Revenue customers, products and sale assignments.
  name: Finta Revenue API
  slug: finta-revenue-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Company automation rule definitions.
  name: Finta Rules API
  slug: finta-rules-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Create, read, edit and delete spreadsheet documents, worksheets, cell ranges and embedded charts. Existing Sheets access includes tag-filtered financial formulas, including Other, without separate Das
  name: Finta Sheets API
  slug: finta-sheets-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Company-defined transaction labels managed in Settings that break categories down further, such as Vercel and Webshare under Infrastructure. Each transaction has at most one tag; untagged amounts appe
  name: Finta Tags API
  slug: finta-tags-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Credit amounts and claim progress by type, jurisdiction, and tax year
  name: Finta Tax Credits API
  slug: finta-tax-credits-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Discover income-tax and Delaware franchise-tax filing records and available PDFs.
  name: Finta Taxes API
  slug: finta-taxes-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: Retrieve company members and manage invitations
  name: Finta Team API
  slug: finta-team-api
- baseURL: https://app.finta.com/api/v1
  baseurl_source: declared
  description: 'Transactions are what your bank shows you: a single line like "AWS charged you $499." Most API consumers want transactions. For accounting-level detail, see Journal Entries. Amounts are in cents (e.g.'
  name: Finta Transactions API
  slug: finta-transactions-api
artifact_total: 43
common:
- group: agent
  href: https://artifacts.apis.io/finta/agentic-access/finta-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finta-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/finta/plans/finta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finta-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finta/rules/finta-rules.yml
  title: ''
  type: Spectral
  url: rules/finta-rules.yml
- group: design
  href: https://artifacts.apis.io/finta/json-ld/finta-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finta-context.jsonld
- group: design
  href: https://artifacts.apis.io/finta/vocabulary/finta-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finta-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finta/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finta/data-model/finta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finta-data-model.yml
- group: build
  href: https://artifacts.apis.io/finta/cli/finta-cli.yml
  title: ''
  type: CLI
  url: cli/finta-cli.yml
- group: operate
  href: https://artifacts.apis.io/finta/changelog/finta-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finta-changelog.yml
- group: design
  href: https://artifacts.apis.io/finta/conventions/finta-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finta-conventions.yml
- group: design
  href: https://artifacts.apis.io/finta/conventions/finta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finta-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finta/authentication/finta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finta-authentication.yml
- group: design
  href: https://artifacts.apis.io/finta/errors/finta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finta/conformance/finta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finta-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finta/llms/finta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finta-llms.txt
- group: agent
  href: https://artifacts.apis.io/finta/mcp/finta-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/finta-mcp.yml
- group: agent
  href: https://artifacts.apis.io/finta/well-known/finta-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finta-well-known.yml
- group: other
  href: https://artifacts.apis.io/finta/hosts/finta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finta-hosts.yml
- group: other
  href: https://artifacts.apis.io/finta/vendors/finta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finta-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.finta.com
- group: auth
  title: ''
  type: Security
  url: https://app.finta.com/settings/security
- group: start
  title: ''
  type: Login
  url: https://app.finta.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.finta.com/docs/changelog
- group: auth
  href: https://artifacts.apis.io/finta/security/finta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.finta.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.finta.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://www.finta.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.finta.com/docs/welcome
- group: commercial
  title: ''
  type: Pricing
  url: https://www.finta.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.finta.com/docs/checklist
- group: company
  title: ''
  type: Blog
  url: https://www.finta.com/founders
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.finta.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.finta.com/privacy
created: '2026-12-16'
description: Finta provides automated bookkeeping and tax filing services tailored for early‑stage startups. The platform simplifies accounting, integrates with tools like Stripe and Brex, and offers expert tax guidance, R&D credit assistance, and dedicated support via Slack. Founded by Andy Wang, Finta aims to reduce the administrative burden on founders, enabling them to focus on building their businesses while ensuring compliance with US tax regulations.
image: https://www.finta.com/content-assets/2400x1260/089de1fe12/og.png
json_schemas:
- name: Automation
  property_count: 18
  slug: finta-automation
- name: File
  property_count: 20
  slug: finta-file
- name: Onboarding
  property_count: 9
  slug: finta-onboarding
- name: ReportExport
  property_count: 15
  slug: finta-report-export
- name: TaxCredit
  property_count: 14
  slug: finta-tax-credit
- name: Transaction
  property_count: 32
  slug: finta-transaction
jsonld:
- class_count: 120
  name: Finta Context
  property_count: 335
  slug: finta-context
layout: provider
mcp_servers:
- description: Remote MCP server at demo.finta.com.
  name: Finta MCP Server
  slug: finta-mcp-yml
modified: '2026-12-16'
name: Finta
nav: Providers
network: true
overview: 'Finta publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Aggregations API, Automations API, Categories API, and 23 more. Tagged areas include Accounting, Tax Filing, Bookkeeping, Financial Dashboard, and Integration.


  The Finta catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Finta''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: Finta Plans Pricing
  plan_count: 3
  slug: finta-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Finta API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 5
    warn: 13
  slug: finta-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.54
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 70.9
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Finta Authentication
  slug: finta-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Finta Domain Security
  slug: finta-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: finta-connect-integration
  slug: finta-connect-integration
  url: https://artifacts.apis.io/finta/skills/finta-connect-integration.md
- name: finta-invoice-create-and-retrieve
  slug: finta-invoice-create-and-retrieve
  url: https://artifacts.apis.io/finta/skills/finta-invoice-create-and-retrieve.md
- name: finta-onboard-new-user
  slug: finta-onboard-new-user
  url: https://artifacts.apis.io/finta/skills/finta-onboard-new-user.md
- name: finta-upload-transactions
  slug: finta-upload-transactions
  url: https://artifacts.apis.io/finta/skills/finta-upload-transactions.md
slug: finta
tags:
- Accounting
- Tax Filing
- Bookkeeping
- Financial Dashboard
- Integration
website: https://www.finta.com/
---
