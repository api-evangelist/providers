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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Activity Log API from Fund That Flip — 2 operation(s) for activity log.
  name: Fund That Flip Activity Log API
  phrasing_intents:
  - id: v1.workspace.activity-log.list
    intent: List activity in a workspace
    question: Who changed projects or closed deals in my workspace recently?
  - id: v1.workspace.activity-log.filters
    intent: List activity log filters
    question: Which projects, users and activity types can I filter the activity log by?
  phrasing_ops: 2
  slug: fund-that-flip-activity-log-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Attachment Upload API from Fund That Flip — 1 operation(s) for attachment upload.
  name: Fund That Flip Attachment Upload API
  phrasing_intents:
  - id: v1.workspace.upload-intent.create
    intent: Request a signed URL to upload a file
    question: How do I upload a file to a workspace before I send it?
  phrasing_ops: 1
  slug: fund-that-flip-attachment-upload-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Company API from Fund That Flip — 4 operation(s) for company.
  name: Fund That Flip Company API
  phrasing_intents:
  - id: v1.workspace.companies.list
    intent: List companies in a workspace
    question: Which vendors, contractors and suppliers are in my workspace?
  - id: v1.workspace.companies.list.category
    intent: List companies in a company category
    question: What companies are in a particular company category?
  - id: v1.workspace.companies.create
    intent: Add a company
    question: How do I add a new vendor or contractor to my workspace?
  - id: v1.workspace.companies.update
    intent: Update a company
    question: Can I change a company's address or phone number?
  - id: v1.workspace.companies.delete
    intent: Delete a company
    question: How do I remove a company from my workspace?
  phrasing_ops: 5
  slug: fund-that-flip-company-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: 'The Company: Categories API from Fund That Flip — 3 operation(s) for company: categories.'
  name: 'Fund That Flip Company: Categories API'
  phrasing_intents:
  - id: v1.workspace.companies.categories.list
    intent: List company categories
    question: What vendor categories have I set up for my companies?
  - id: v1.workspace.companies.categories.create
    intent: Create a company category
    question: How do I group vendors into categories like General Contractors or Lenders?
  - id: v1.workspace.companies.categories.update
    intent: Rename a company category
    question: Can I rename an existing company category?
  - id: v1.workspace.companies.categories.delete
    intent: Delete a company category
    question: Can I remove a company category I no longer use?
  phrasing_ops: 4
  slug: fund-that-flip-company-categories-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Expense Accounts API from Fund That Flip — 3 operation(s) for expense accounts.
  name: Fund That Flip Expense Accounts API
  phrasing_intents:
  - id: v1.workspace.expense-accounts.list
    intent: List expense accounts
    question: Which checking accounts or credit cards are set up to track expenses?
  - id: v1.workspace.expense-accounts.create
    intent: Create an expense account
    question: How do I add a new credit card or bank account to track expenses?
  - id: v1.workspace.expense-accounts.update
    intent: Rename an expense account
    question: Can I rename an existing expense account?
  - id: v1.workspace.expense-accounts.delete
    intent: Delete an expense account
    question: How do I remove an expense account I no longer use?
  phrasing_ops: 4
  slug: fund-that-flip-expense-accounts-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Project API from Fund That Flip — 3 operation(s) for project.
  name: Fund That Flip Project API
  slug: fund-that-flip-project-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: 'The Project Expenses: Categories API from Fund That Flip — 1 operation(s) for project expenses: categories.'
  name: 'Fund That Flip Project Expenses: Categories API'
  phrasing_intents:
  - id: v1.project.expense-categories.list
    intent: List a project's expense categories
    question: What expense categories are set up for a FlipperForce project?
  phrasing_ops: 1
  slug: fund-that-flip-project-expenses-categories-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: 'The Project Expenses: Line Items API from Fund That Flip — 2 operation(s) for project expenses: line items.'
  name: 'Fund That Flip Project Expenses: Line Items API'
  phrasing_intents:
  - id: v1.project.expense-line-items.list
    intent: List a project's expense line items
    question: How do I pull every expense line item from a FlipperForce project?
  - id: v1.project.expense-line-items.show
    intent: Get one expense line item
    question: How do I look up a single expense line item in a project?
  - id: v1.project.expense-line-items.update
    intent: Update an expense line item
    question: How do I change the amount or vendor on an existing expense line item?
  - id: v1.project.expense-line-items.delete
    intent: Delete an expense line item
    question: How do I remove a single expense line item from a project?
  phrasing_ops: 4
  slug: fund-that-flip-project-expenses-line-items-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: 'The Project Expenses: Transactions API from Fund That Flip — 3 operation(s) for project expenses: transactions.'
  name: 'Fund That Flip Project Expenses: Transactions API'
  phrasing_intents:
  - id: v1.project.expense-transactions.list
    intent: List a project's expense transactions
    question: Which expenses have no receipt yet in my project?
  - id: v1.project.expense-transactions.create
    intent: Record an expense transaction with line items
    question: How do I record a contractor's invoice as an expense transaction?
  - id: v1.project.expense-transactions.show
    intent: Show an expense transaction
    question: What line items make up a specific expense transaction?
  - id: v1.project.expense-transactions.update
    intent: Update an expense transaction
    question: Can I change the total tax on an existing expense transaction?
  - id: v1.project.expense-transactions.delete
    intent: Delete an expense transaction
    question: Can I delete an expense transaction and its line items?
  phrasing_ops: 5
  slug: fund-that-flip-project-expenses-transactions-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Project Income API from Fund That Flip — 3 operation(s) for project income.
  name: Fund That Flip Project Income API
  phrasing_intents:
  - id: v1.project.income.list
    intent: List a project's income
    question: How much income has a project made so far?
  - id: v1.project.income.create
    intent: Add an income record
    question: How do I record a rental payment received on a project?
  - id: v1.project.income.show
    intent: Get one income record
    question: What amount and date are on a specific income record?
  - id: v1.project.income.update
    intent: Update an income record
    question: Can I change the amount on an income record?
  - id: v1.project.income.delete
    intent: Delete a project income record
    question: How do I remove a single income line from a FlipperForce project?
  phrasing_ops: 5
  slug: fund-that-flip-project-income-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: 'The Project Photo Log: Photos API from Fund That Flip — 3 operation(s) for project photo log: photos.'
  name: 'Fund That Flip Project Photo Log: Photos API'
  phrasing_intents:
  - id: v1.project.photo-log.list
    intent: List a project's photo log
    question: What photos have been logged in a project's photo log?
  - id: v1.project.photo-log.create
    intent: Add a photo to a project's photo log
    question: How do I add a photo to a project's photo log from an upload intent?
  - id: v1.project.photo-log.update
    intent: Update a photo log entry
    question: Can I change the description of a photo already logged in a project?
  - id: v1.project.photo-log.destroy
    intent: Delete a photo from a project's photo log
    question: How do I remove a photo from a project's photo log?
  phrasing_ops: 4
  slug: fund-that-flip-project-photo-log-photos-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Project Receipts API from Fund That Flip — 3 operation(s) for project receipts.
  name: Fund That Flip Project Receipts API
  phrasing_intents:
  - id: v1.project.receipts.list
    intent: List receipts in a project
    question: Which receipts have been uploaded to a FlipperForce project?
  - id: v1.project.receipts.create
    intent: Store a receipt file in a project
    question: How do I save a receipt photo to a FlipperForce project?
  - id: v1.project.receipts.update
    intent: Update a project receipt
    question: Can I change the issue date on a receipt in a project?
  - id: v1.project.receipts.delete
    intent: Delete a project receipt
    question: How do I remove a receipt from a project?
  phrasing_ops: 4
  slug: fund-that-flip-project-receipts-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The Project Updates API from Fund That Flip — 3 operation(s) for project updates.
  name: Fund That Flip Project Updates API
  phrasing_intents:
  - id: v1.project.updates.list
    intent: List a project's updates
    question: What progress updates have been posted for a FlipperForce project?
  - id: v1.project.updates.create
    intent: Post a project progress update
    question: How do I post a daily progress update to keep lenders aligned?
  - id: v1.project.updates.update
    intent: Edit a project update
    question: Can I correct a typo in an existing project update?
  - id: v1.project.updates.destroy
    intent: Delete a project update
    question: How do I remove a progress update from a project?
  phrasing_ops: 4
  slug: fund-that-flip-project-updates-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: 'The Project Updates: Photos API from Fund That Flip — 2 operation(s) for project updates: photos.'
  name: 'Fund That Flip Project Updates: Photos API'
  phrasing_intents:
  - id: v1.project.updates.photos.create
    intent: Attach a photo to a progress update
    question: How do I add a photo to a project progress update?
  - id: v1.project.updates.photos.destroy
    intent: Remove a photo from a progress update
    question: How do I take a photo off a progress update but keep it in documents?
  phrasing_ops: 2
  slug: fund-that-flip-project-updates-photos-api
- baseURL: https://tools.flipperforce.com/api/v1
  baseurl_source: declared
  description: The User API from Fund That Flip — 1 operation(s) for user.
  name: Fund That Flip User API
  phrasing_intents:
  - id: v1.user.account
    intent: Get my user account details
    question: Which workspaces and permissions does my user account have?
  phrasing_ops: 1
  slug: fund-that-flip-user-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/fund-that-flip/capabilities/fund-that-flip-capability-edges.yml
  title: Fund That Flip Business Capability Map
  type: CapabilityMap
  url: capabilities/fund-that-flip-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fund-that-flip/overlays/fund-that-flip-flipperforce-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fund-that-flip-flipperforce-public-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/fund-that-flip/security/fund-that-flip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fund-that-flip-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fund-that-flip/authentication/fund-that-flip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fund-that-flip-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.upright.us/
- group: start
  title: ''
  type: Portal
  url: https://www.flipperforce.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.flipperforce.com/en/
- group: docs
  title: ''
  type: APIReference
  url: https://tools.flipperforce.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flipperforce.com/house-flipping-blog/new-public-api
- group: operate
  title: ''
  type: Support
  url: https://help.flipperforce.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.upright.us/en
- group: company
  title: ''
  type: Blog
  url: https://learn.upright.us/real-estate-investing-blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FundThatFlip
- group: commercial
  title: ''
  type: Pricing
  url: https://flipperforce.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://tools.flipperforce.com/register
- group: start
  title: ''
  type: Login
  url: https://tools.flipperforce.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flipperforce.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upright.us/legal
- group: build
  href: https://artifacts.apis.io/fund-that-flip/packages/fund-that-flip-packages.yml
  title: ''
  type: Packages
  url: packages/fund-that-flip-packages.yml
- group: agent
  href: https://artifacts.apis.io/fund-that-flip/llms/fund-that-flip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fund-that-flip-llms.txt
- group: design
  href: https://artifacts.apis.io/fund-that-flip/conformance/fund-that-flip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fund-that-flip-conformance.yml
- group: design
  href: https://artifacts.apis.io/fund-that-flip/errors/fund-that-flip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fund-that-flip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fund-that-flip/lifecycle/fund-that-flip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fund-that-flip-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fund-that-flip/conventions/fund-that-flip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fund-that-flip-conventions.yml
- group: operate
  href: https://artifacts.apis.io/fund-that-flip/changelog/fund-that-flip-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fund-that-flip-changelog.yml
- group: design
  href: https://artifacts.apis.io/fund-that-flip/data-model/fund-that-flip-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fund-that-flip-data-model.yml
- group: agent
  href: https://artifacts.apis.io/fund-that-flip/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fund-that-flip/plans/fund-that-flip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fund-that-flip-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fund-that-flip/rate-limits/fund-that-flip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fund-that-flip-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/fund-that-flip/privacy/fund-that-flip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fund-that-flip-privacy-policy.yml
created: '2026-08-16'
description: Fund That Flip is a Cleveland- and New York-based real estate fintech founded in 2014 that lends to residential redevelopers and offers passive income opportunities to accredited investors, having originated more than $2.6B in short-term hard money, fix-and-flip, new construction and DSCR loans. In 2022 it acquired FlipperForce, a web-based project management, deal analysis, rehab estimating and job-costing platform for house flippers and builders, and in September 2023 the combined lending and software business rebranded as Upright (upright.us). The company's developer surface is the FlipperForce Public API — an OpenAPI 3.1 documented REST API at tools.flipperforce.com/api/v1 covering projects, expenses, income, receipts, photo logs, project updates, companies, expense accounts and the workspace activity log.
finops:
- has_sources: true
  method: derived
  name: Fund That Flip Finops
  primary_unit: 1 user
  service_category: ''
  slug: fund-that-flip-finops
  template: false
image: https://cdn.prod.website-files.com/64b99dfa2be98253c176ca3b/64fa2106537c70e46a8afb34_apple-touch-icon.png
layout: provider
modified: '2026-08-16'
name: Fund That Flip
nav: Providers
network: true
overview: 'Fund That Flip publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Activity Log API, Attachment Upload API, Company API, and 12 more. Tagged areas include Company, Real Estate, Lending, Construction, and Project Management.


  The Fund That Flip catalog on APIs.io includes 1 Spectral governance ruleset.


  Fund That Flip''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
plans:
- name: Fund That Flip Plans Pricing
  plan_count: 6
  slug: fund-that-flip-plans-pricing
- name: Fund That Flip Price Estimates
  plan_count: 0
  slug: fund-that-flip-price-estimates
random_paper: 19
rate_limits:
- limit_count: 0
  name: Fund That Flip Rate Limits
  slug: fund-that-flip-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Fund That Flip API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: fund-that-flip-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.98
  coverage:
    artifact_dirs: 31
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 56.1
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 52.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fund-that-flip/fund-that-flip-2026-08-17T080937.png
security:
- kind: authentication
  name: Fund That Flip Authentication
  slug: fund-that-flip-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fund That Flip Domain Security
  slug: fund-that-flip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: audit-workspace-activity
  slug: fund-that-flip-audit-workspace-activity
  url: https://artifacts.apis.io/fund-that-flip/skills/fund-that-flip-audit-workspace-activity.md
- name: create-and-track-project
  slug: fund-that-flip-create-and-track-project
  url: https://artifacts.apis.io/fund-that-flip/skills/fund-that-flip-create-and-track-project.md
- name: publish-progress-update
  slug: fund-that-flip-publish-progress-update
  url: https://artifacts.apis.io/fund-that-flip/skills/fund-that-flip-publish-progress-update.md
- name: record-expenses-and-receipts
  slug: fund-that-flip-record-expenses-and-receipts
  url: https://artifacts.apis.io/fund-that-flip/skills/fund-that-flip-record-expenses-and-receipts.md
slug: fund-that-flip
tags:
- Company
- Real Estate
- Lending
- Construction
- Project Management
- Financial Services
- Investing
- Fintech
- PropTech
- Accounting
website: https://www.upright.us/
---
