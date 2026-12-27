---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.buxfer.com/api
  baseurl_source: declared
  description: List accounts and balances.
  name: Buxfer Accounts API
  slug: buxfer-accounts-api
- baseURL: https://www.buxfer.com/api
  baseurl_source: declared
  description: Obtain an ephemeral API token.
  name: Buxfer Authentication API
  slug: buxfer-authentication-api
- baseURL: https://www.buxfer.com/api
  baseurl_source: declared
  description: Tags, budgets, reminders.
  name: Buxfer Organization API
  slug: buxfer-organization-api
- baseURL: https://www.buxfer.com/api
  baseurl_source: declared
  description: Groups, contacts and loans for shared expenses.
  name: Buxfer Social API
  slug: buxfer-social-api
- baseURL: https://www.buxfer.com/api
  baseurl_source: declared
  description: Create, edit, delete, list and import transactions.
  name: Buxfer Transactions API
  slug: buxfer-transactions-api
artifact_total: 17
collections:
- collection_type: open
  name: Buxfer Accounts API
  slug: open-buxfer-accounts-api
- collection_type: open
  name: Buxfer Accounts Authentication API
  slug: open-buxfer-authentication-api
- collection_type: open
  name: Buxfer Accounts Organization API
  slug: open-buxfer-organization-api
- collection_type: open
  name: Buxfer Accounts Social API
  slug: open-buxfer-social-api
- collection_type: open
  name: Buxfer Accounts Transactions API
  slug: open-buxfer-transactions-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.buxfer.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.buxfer.com/
- group: other
  href: https://artifacts.apis.io/buxfer/overlays/buxfer-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/buxfer-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/buxfer/security/buxfer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/buxfer-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.buxfer.com/help/security
- group: agent
  href: https://artifacts.apis.io/buxfer/well-known/buxfer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buxfer-well-known.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.buxfer.com/help/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.buxfer.com/help/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.buxfer.com/help/api
- group: operate
  title: ''
  type: Support
  url: https://www.buxfer.com/help/
- group: company
  title: ''
  type: Blog
  url: https://blog.buxfer.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buxfer.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.buxfer.com/signup/
- group: start
  title: ''
  type: Login
  url: https://www.buxfer.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buxfer.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buxfer.com/privacy/
- group: auth
  href: https://artifacts.apis.io/buxfer/authentication/buxfer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buxfer-authentication.yml
- group: design
  href: https://artifacts.apis.io/buxfer/conventions/buxfer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buxfer-conventions.yml
- group: design
  href: https://artifacts.apis.io/buxfer/data-model/buxfer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buxfer-data-model.yml
- group: design
  href: https://artifacts.apis.io/buxfer/errors/buxfer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buxfer-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buxfer/conformance/buxfer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buxfer-conformance.yml
- group: design
  href: https://artifacts.apis.io/buxfer/lifecycle/buxfer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buxfer-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/buxfer/mcp/buxfer-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/buxfer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/buxfer/llms/buxfer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buxfer-llms.txt
- group: agent
  href: https://artifacts.apis.io/buxfer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/buxfer/security/buxfer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buxfer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/buxfer/terms/buxfer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buxfer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buxfer/privacy/buxfer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buxfer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buxfer/compliance/buxfer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/buxfer-compliance.yml
- group: other
  href: https://artifacts.apis.io/buxfer/eligibility/buxfer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buxfer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buxfer/ai-preferences/buxfer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buxfer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buxfer/data-license/buxfer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buxfer-data-license.yml
created: '2026-07-17'
description: Buxfer is a personal finance and money management platform that consolidates bank, investment and retirement accounts in one place. It connects to 20,000+ banks across 70+ countries, tracks assets in 100+ currencies, and provides budgeting with real-time alerts, expense forecasting, net-worth projection, automatic transaction tagging with custom rules, investment and retirement planning, shared-expense groups, and encrypted cloud backups to Dropbox, Google Drive or OneDrive. Buxfer exposes a JSON HTTP API for reading accounts, transactions, tags, budgets, reminders, groups, contacts and loans, and for creating, editing and deleting transactions and uploading statements. Authentication uses a login call that returns an ephemeral token passed on every subsequent request. Buxfer is a Y Combinator company.
image: https://www.buxfer.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Buxfer
nav: Providers
network: true
overview: 'Buxfer publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Authentication API, Organization API, and 2 more. Tagged areas include Company, Personal Finance, Money Management, Budgeting, and Banking.


  The Buxfer catalog on APIs.io includes 1 Spectral governance ruleset.


  Buxfer''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 25 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Buxfer API Rules
  rule_count: 63
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 1
  slug: buxfer-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 20.4
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.53
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 15.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 35.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buxfer/buxfer-2026-07-25T204124.png
security:
- kind: authentication
  name: Buxfer Authentication
  slug: buxfer-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Buxfer Domain Security
  slug: buxfer-domain-security
  summary_line: TLSv1.2 · HSTS
- kind: trust-center
  name: Buxfer Trust Center
  slug: buxfer-trust-center
  summary_line: ISO 27001, PCI DSS
skill_count: 3
skills:
- name: Import a bank statement into Buxfer
  slug: buxfer-import-statement
  url: https://artifacts.apis.io/buxfer/skills/buxfer-import-statement.md
- name: Record an expense in Buxfer
  slug: buxfer-record-expense
  url: https://artifacts.apis.io/buxfer/skills/buxfer-record-expense.md
- name: Review Buxfer budgets and recent spending
  slug: buxfer-review-budgets
  url: https://artifacts.apis.io/buxfer/skills/buxfer-review-budgets.md
slug: buxfer
tags:
- Company
- Personal Finance
- Money Management
- Budgeting
- Banking
- Fintech
- Financial Data
- Transaction
- Investment
- Expense Tracking
website: https://www.buxfer.com/
---
