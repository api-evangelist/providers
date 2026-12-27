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
    agent_skills: verified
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
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 46.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LeanLaw operates a remote Model Context Protocol server at https://api.leanlaw.io/mcp that lets an AI assistant work with a firm's clients, matters, time entries, expenses, fixed fees and invoices. It
  name: LeanLaw MCP Server
  slug: leanlaw-mcp
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The Client API from LeanLaw — 3 operation(s) for client.
  name: LeanLaw Client API
  phrasing_intents:
  - id: ListClients
    intent: List clients
    question: Which clients are in my firm's client list?
  - id: CreateClient
    intent: Create a client
    question: How do I add a new client to my firm?
  - id: GetClient
    intent: Get a client
    question: What are the details of one client?
  - id: UpdateClient
    intent: Update a client
    question: How do I change a client's name or reference?
  - id: DeleteClient
    intent: Delete a client
    question: How do I permanently remove a client?
  - id: GetClientBalances
    intent: Get a client's invoice balances
    question: What are a client's outstanding invoice balances?
  phrasing_ops: 6
  slug: leanlaw-client-api
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The Codes API from LeanLaw — 1 operation(s) for codes.
  name: LeanLaw Codes API
  phrasing_intents:
  - id: GetCodes
    intent: List LEDES codesets and codes
    question: What LEDES codesets and codes are available for billing?
  phrasing_ops: 1
  slug: leanlaw-codes-api
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The Expense API from LeanLaw — 2 operation(s) for expense.
  name: LeanLaw Expense API
  phrasing_intents:
  - id: ListExpenses
    intent: List expenses
    question: Which expenses have been entered for a client?
  - id: CreateExpense
    intent: Record a new expense
    question: How do I record a timekeeper's billable expense?
  - id: GetExpense
    intent: Get an expense
    question: What amount and date are on a specific expense?
  - id: UpdateExpense
    intent: Update an unbilled expense
    question: Can I change the amount on an expense that has already been billed?
  - id: DeleteExpense
    intent: Delete an unbilled expense
    question: Can I delete an expense that has already been billed?
  phrasing_ops: 5
  slug: leanlaw-expense-api
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The FixedFee API from LeanLaw — 2 operation(s) for fixedfee.
  name: LeanLaw Fixed Fee API
  phrasing_intents:
  - id: ListFixedFees
    intent: List fixed fees
    question: Which fixed fees have been entered on my matter?
  - id: CreateFixedFee
    intent: Add a fixed fee
    question: How do I add a one-time fixed fee for a matter?
  - id: GetFixedFee
    intent: Get a fixed fee
    question: What amount and date are on a specific fixed fee?
  - id: UpdateFixedFee
    intent: Update a fixed fee
    question: Can I change the amount of a fixed fee that hasn't been billed yet?
  - id: DeleteFixedFee
    intent: Delete a fixed fee
    question: Can I delete a fixed fee that was already billed?
  phrasing_ops: 5
  slug: leanlaw-fixedfee-api
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The Invoice API from LeanLaw — 1 operation(s) for invoice.
  name: LeanLaw Invoice API
  phrasing_intents:
  - id: ListInvoices
    intent: List invoices
    question: Which invoices are still unpaid?
  phrasing_ops: 1
  slug: leanlaw-invoice-api
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The Matter API from LeanLaw — 2 operation(s) for matter.
  name: LeanLaw Matter API
  phrasing_intents:
  - id: ListMatters
    intent: List matters
    question: Which matters do I have open?
  - id: CreateMatter
    intent: Create a matter
    question: How do I open a new matter for a client?
  - id: GetMatter
    intent: Get a matter
    question: What are the details of a specific matter?
  - id: UpdateMatter
    intent: Update a matter
    question: Can I change the responsible attorney on a matter?
  - id: DeleteMatter
    intent: Delete a matter
    question: Can I permanently delete a matter?
  phrasing_ops: 5
  slug: leanlaw-matter-api
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The PracticeArea API from LeanLaw — 2 operation(s) for practicearea.
  name: LeanLaw Practice Area API
  phrasing_intents:
  - id: ListPracticeAreas
    intent: List practice areas
    question: What practice areas are set up in my firm?
  - id: CreatePracticeArea
    intent: Create a practice area
    question: How do I add a new practice area like Family Law?
  - id: UpdatePracticeArea
    intent: Update a practice area
    question: Can I rename an existing practice area?
  - id: DeletePracticeArea
    intent: Delete a practice area
    question: Can I delete a practice area that is still assigned to matters?
  phrasing_ops: 4
  slug: leanlaw-practicearea-api
- baseURL: https://api.leanlaw.io
  baseurl_source: declared
  description: The User API from LeanLaw — 2 operation(s) for user.
  name: LeanLaw User API
  phrasing_intents:
  - id: ListUsers
    intent: List users in the account
    question: Who are the users in my account?
  - id: UpdateUser
    intent: Update a user's custom fields
    question: Can I change a user's custom fields through the API?
  phrasing_ops: 2
  slug: leanlaw-user-api
- baseURL: https://api.leanlaw.io/mcp
  baseurl_source: declared
  description: The Custom Field API from LeanLaw — 1 operation(s) for custom field.
  name: LeanLaw Custom Field API
  phrasing_intents:
  - id: ListCustomFields
    intent: List custom field definitions
    question: What custom fields have I defined across all entity types?
  phrasing_ops: 1
  slug: leanlaw-custom-field-api
- baseURL: https://api.leanlaw.io/mcp
  baseurl_source: declared
  description: The Time entry API from LeanLaw — 2 operation(s) for time entry.
  name: LeanLaw Time entry API
  phrasing_intents:
  - id: ListTimeEntries
    intent: List time entries
    question: How do I pull time entries for a client?
  - id: CreateTimeEntry
    intent: Record a time entry
    question: How do I log hours worked on a matter?
  - id: GetTimeEntry
    intent: Get a time entry
    question: How do I look up one time entry?
  - id: UpdateTimeEntry
    intent: Edit a time entry
    question: Can I change the hours on a time entry?
  - id: DeleteTimeEntry
    intent: Delete a time entry
    question: Can I delete a time entry?
  phrasing_ops: 5
  slug: leanlaw-time-entry-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/leanlaw/capabilities/leanlaw-capability-edges.yml
  title: LeanLaw Business Capability Map
  type: CapabilityMap
  url: capabilities/leanlaw-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/leanlaw/overlays/leanlaw-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/leanlaw-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.leanlaw.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.leanlaw.io/start
- group: docs
  title: ''
  type: Documentation
  url: https://platform.leanlaw.io/start
- group: docs
  title: ''
  type: APIReference
  url: https://platform.leanlaw.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.leanlaw.io/start
- group: operate
  title: ''
  type: Support
  url: https://support.leanlaw.co/
- group: company
  title: ''
  type: Blog
  url: https://www.leanlaw.co/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leanlaw
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leanlaw.co/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.leanlaw.co/leanlaw-trial/
- group: start
  title: ''
  type: Login
  url: https://next.myleanlaw.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leanlaw.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leanlaw.co/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://leanlaw.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://platform.leanlaw.io/changelog
- group: design
  href: https://artifacts.apis.io/leanlaw/lifecycle/leanlaw-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leanlaw-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/leanlaw/plans/leanlaw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leanlaw-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leanlaw/rate-limits/leanlaw-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leanlaw-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/leanlaw/authentication/leanlaw-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leanlaw-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leanlaw/scopes/leanlaw-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leanlaw-scopes.yml
- group: agent
  href: https://artifacts.apis.io/leanlaw/well-known/leanlaw-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leanlaw-well-known.yml
- group: design
  href: https://artifacts.apis.io/leanlaw/conformance/leanlaw-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leanlaw-conformance.yml
- group: auth
  href: https://artifacts.apis.io/leanlaw/security/leanlaw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leanlaw-domain-security.yml
- group: build
  href: https://artifacts.apis.io/leanlaw/packages/leanlaw-packages.yml
  title: ''
  type: Packages
  url: packages/leanlaw-packages.yml
- group: agent
  href: https://artifacts.apis.io/leanlaw/llms/leanlaw-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leanlaw-llms.txt
- group: agent
  href: https://artifacts.apis.io/leanlaw/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/leanlaw/terms/leanlaw-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leanlaw-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leanlaw/privacy/leanlaw-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leanlaw-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leanlaw/eligibility/leanlaw-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leanlaw-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leanlaw/ai-preferences/leanlaw-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leanlaw-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leanlaw/data-license/leanlaw-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leanlaw-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leanlaw/agent-skills
created: '2026-08-25'
description: LeanLaw is legal billing and revenue-operations software for small and mid-sized law firms, built natively on QuickBooks Online. It runs the full law-firm revenue lifecycle — time and expense tracking, matter management, trust/IOLTA accounting, flat-fee and contingency billing, invoicing, e-payments, LEDES output and compensation reporting — and keeps a real-time two-way sync with QuickBooks Online so invoices, payments, trust deposits and expenses post automatically. LeanLaw publishes a public REST API (v2) at api.leanlaw.io covering clients, matters, time entries, expenses, fixed fees, invoices, practice areas, custom fields, users and LEDES billing codes, with an OpenAPI 3.0.4 specification, a Zudoku-powered developer portal at platform.leanlaw.io, and a remote MCP server for AI assistants that is currently in private beta.
finops:
- has_sources: true
  method: derived
  name: LeanLaw Finops
  primary_unit: user
  service_category: ''
  slug: leanlaw-finops
  template: false
image: https://www.leanlaw.co/images/og-default.png
layout: provider
modified: '2026-08-25'
name: LeanLaw
nav: Providers
network: true
overview: 'LeanLaw publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Client API, Codes API, Expense API, and 8 more. Tagged areas include Legal, Legal Billing, Law Firms, Time Tracking, and Billing.


  The LeanLaw catalog on APIs.io includes 1 Spectral governance ruleset.


  LeanLaw''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 27 more developer resources.'
plans:
- name: LeanLaw Plans Pricing
  plan_count: 4
  slug: leanlaw-plans-pricing
- name: LeanLaw Price Estimates
  plan_count: 0
  slug: leanlaw-price-estimates
random_paper: 20
rate_limits:
- limit_count: 0
  name: LeanLaw Rate Limits
  slug: leanlaw-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: LeanLaw API Rules
  rule_count: 51
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 1
  slug: leanlaw-rules
scopes:
- name: LeanLaw Scopes
  scope_count: 17
  slug: leanlaw-scopes
  summary_line: 17 scopes · authorization_code/refresh_token
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 19.5
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.22
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 58.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/leanlaw/leanlaw-2026-09-02T150231.png
security:
- kind: authentication
  name: LeanLaw Authentication
  slug: leanlaw-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: LeanLaw Domain Security
  slug: leanlaw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: leanlaw-log-billable-time
  slug: leanlaw-log-billable-time
  url: https://artifacts.apis.io/leanlaw/skills/leanlaw-log-billable-time.md
- name: leanlaw-open-client-matter
  slug: leanlaw-open-client-matter
  url: https://artifacts.apis.io/leanlaw/skills/leanlaw-open-client-matter.md
slug: leanlaw
tags:
- Legal
- Legal Billing
- Law Firms
- Time Tracking
- Billing
- Invoicing
- Accounting
- Trust Accounting
- Practice Management
- QuickBooks
- Payments
- Legal Tech
- Software-as-a-Service
website: https://www.leanlaw.co/
---
