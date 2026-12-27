---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 34.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Amortization API from LendAPI — 1 operation(s) for amortization.
  name: LendAPI Amortization API
  phrasing_intents:
  - id: lendapi-amortization
    intent: Calculate a loan's amortization schedule
    question: How much of each loan payment goes to principal versus interest?
  phrasing_ops: 1
  slug: lendapi-amortization-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Application API from LendAPI — 3 operation(s) for application.
  name: LendAPI Application API
  phrasing_intents:
  - id: create-application
    intent: Apply for a loan
    question: How do I apply for a loan with my name, email and SSN?
  - id: get-an-application
    intent: Check an application's status
    question: Has my application been approved or declined?
  - id: put_application
    intent: Update an application's data
    question: Can I change the variables on an application I already submitted?
  phrasing_ops: 3
  slug: lendapi-application-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Credit Risk API from LendAPI — 1 operation(s) for credit risk.
  name: LendAPI Credit Risk API
  phrasing_intents:
  - id: integrated-function
    intent: Score a loan application with a machine learning model
    question: How do I get a subprime risk score for a loan application?
  phrasing_ops: 1
  slug: lendapi-credit-risk-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Decision API from LendAPI — 3 operation(s) for decision.
  name: LendAPI Decision API
  phrasing_intents:
  - id: list-decision-versions
    intent: List versions of a decision tree
    question: Which versions of a decision tree have been published?
  - id: list-decision-parameters
    intent: List the parameters a decision needs
    question: What parameters does a decision require for a given version?
  - id: run-decision
    intent: Run a decision tree
    question: How do I run a decision tree with my own parameters?
  phrasing_ops: 3
  slug: lendapi-decision-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Decisions API from LendAPI — 1 operation(s) for decisions.
  name: LendAPI Decisions API
  phrasing_intents:
  - id: list-all-decision-trees
    intent: List decision trees
    question: Which decision trees exist under my tenant?
  phrasing_ops: 1
  slug: lendapi-decisions-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Get App Credit Report API from LendAPI — 1 operation(s) for get app credit report.
  name: LendAPI Get App Credit Report API
  phrasing_intents:
  - id: get-an-application-1
    intent: Get an application's credit report
    question: Has the rules engine approved my application?
  phrasing_ops: 1
  slug: lendapi-get-app-credit-report-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Outcomes API from LendAPI — 1 operation(s) for outcomes.
  name: LendAPI Outcomes API
  phrasing_intents:
  - id: list-outcomes-by-action
    intent: List outcomes tied to an action
    question: Which outcomes are tied to a particular action?
  phrasing_ops: 1
  slug: lendapi-outcomes-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Page Submit API from LendAPI — 1 operation(s) for page submit.
  name: LendAPI Page Submit API
  phrasing_intents:
  - id: post_page-submit
    intent: Submit a product referral page
    question: How do I submit a referral code from a product studio tab?
  phrasing_ops: 1
  slug: lendapi-page-submit-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Pricing Engine API from LendAPI — 3 operation(s) for pricing engine.
  name: LendAPI Pricing Engine API
  phrasing_intents:
  - id: list-pricing-engine-versions
    intent: List versions of a pricing engine
    question: What versions of a pricing engine are available?
  - id: list-pricing-engine-parameters
    intent: List a pricing engine version's parameters
    question: Which parameters does a specific pricing engine version need?
  - id: run-pricing-engine
    intent: Run a pricing engine with parameters
    question: How do I price a product using a pricing engine?
  phrasing_ops: 3
  slug: lendapi-pricing-engine-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Pricing Engines API from LendAPI — 1 operation(s) for pricing engines.
  name: LendAPI Pricing Engines API
  phrasing_intents:
  - id: list-all-pricing-engines
    intent: List pricing engines
    question: Which pricing engines are available for my tenant?
  phrasing_ops: 1
  slug: lendapi-pricing-engines-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Sub Tenant API from LendAPI — 2 operation(s) for sub tenant.
  name: LendAPI Sub Tenant API
  phrasing_intents:
  - id: get-sub-tenant
    intent: Get a sub tenant
    question: What information is stored for one of my sub tenants?
  - id: create-sub-tenant
    intent: Create a sub tenant
    question: How do I create a sub tenant for my tenant?
  phrasing_ops: 2
  slug: lendapi-sub-tenant-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Sub Tenants API from LendAPI — 1 operation(s) for sub tenants.
  name: LendAPI Sub Tenants API
  phrasing_intents:
  - id: list-all-sub-tenants
    intent: List sub-tenants of the parent tenant
    question: Which sub-tenants belong to my parent tenant?
  phrasing_ops: 1
  slug: lendapi-sub-tenants-api
- baseURL: https://app.lendapi.com/api/v1/
  baseurl_source: declared
  description: The Variable API from LendAPI — 1 operation(s) for variable.
  name: LendAPI Variable API
  phrasing_intents:
  - id: create-a-variable
    intent: Create a variable
    question: How do I create a variable for my tenant?
  phrasing_ops: 1
  slug: lendapi-variable-api
artifact_total: 36
asyncapis:
- description: ''
  name: Lendapi Webhooks
  slug: lendapi-webhooks
collections:
- collection_type: open
  name: lendapi Amortization API
  slug: open-lendapi-amortization-api
- collection_type: open
  name: lendapi Amortization Application API
  slug: open-lendapi-application-api
- collection_type: open
  name: lendapi Amortization Credit Risk API
  slug: open-lendapi-credit-risk-api
- collection_type: open
  name: lendapi Amortization Decision API
  slug: open-lendapi-decision-api
- collection_type: open
  name: lendapi Amortization Decisions API
  slug: open-lendapi-decisions-api
- collection_type: open
  name: lendapi Amortization Get App Credit Report API
  slug: open-lendapi-get-app-credit-report-api
- collection_type: open
  name: lendapi Amortization Outcomes API
  slug: open-lendapi-outcomes-api
- collection_type: open
  name: lendapi Amortization Page Submit API
  slug: open-lendapi-page-submit-api
- collection_type: open
  name: lendapi Amortization Pricing Engine API
  slug: open-lendapi-pricing-engine-api
- collection_type: open
  name: lendapi Amortization Pricing Engines API
  slug: open-lendapi-pricing-engines-api
- collection_type: open
  name: lendapi Amortization Sub Tenant API
  slug: open-lendapi-sub-tenant-api
- collection_type: open
  name: lendapi Amortization Sub Tenants API
  slug: open-lendapi-sub-tenants-api
- collection_type: open
  name: lendapi Amortization Variable API
  slug: open-lendapi-variable-api
common:
- group: commercial
  href: https://artifacts.apis.io/lendapi/plans/lendapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lendapi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/lendapi/capabilities/lendapi-capability-edges.yml
  title: LendAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/lendapi-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://lendapi.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.lendapi.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lendapi.com/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.lendapi.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lendapi.com/academy
- group: operate
  title: ''
  type: Support
  url: https://www.lendapi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.lendapi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LendAPI
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lendapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.lendapi.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lendapi.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lendapi.com/privacy-notice
- group: auth
  title: ''
  type: Compliance
  url: https://www.lendapi.com/blog/lendapi-achieves-soc-2-type-2-compliance
- group: docs
  href: https://artifacts.apis.io/lendapi/openapi/_original/lendapi-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/lendapi-openapi.json
- group: other
  href: https://artifacts.apis.io/lendapi/overlays/lendapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lendapi-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/lendapi/authentication/lendapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lendapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/lendapi/conventions/lendapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lendapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/lendapi/errors/lendapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lendapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lendapi/lifecycle/lendapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lendapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lendapi/conformance/lendapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lendapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/lendapi/data-model/lendapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lendapi-data-model.yml
- group: start
  href: https://artifacts.apis.io/lendapi/sandbox/lendapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lendapi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lendapi/asyncapi/lendapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lendapi-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/lendapi/mcp/lendapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lendapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lendapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lendapi/llms/lendapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lendapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/lendapi/well-known/lendapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lendapi-well-known.yml
- group: build
  href: https://artifacts.apis.io/lendapi/packages/lendapi-packages.yml
  title: ''
  type: Packages
  url: packages/lendapi-packages.yml
- group: auth
  href: https://artifacts.apis.io/lendapi/security/lendapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lendapi-domain-security.yml
- group: other
  title: ''
  type: Marketplace
  url: https://www.lendapi.com/marketplace
- group: other
  title: ''
  type: Customers
  url: https://www.lendapi.com/customers
- group: other
  title: ''
  type: Events
  url: https://www.lendapi.com/events
- group: other
  title: ''
  type: Podcast
  url: https://www.lendapi.com/podcast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lendapi/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LendAPI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@LendAPI
- group: commercial
  href: https://artifacts.apis.io/lendapi/terms/lendapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lendapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lendapi/privacy/lendapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lendapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lendapi/compliance/lendapi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lendapi-compliance.yml
- group: other
  href: https://artifacts.apis.io/lendapi/eligibility/lendapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lendapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lendapi/ai-preferences/lendapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lendapi-ai-preferences.yml
created: '2026-07-17'
description: 'LendAPI is a no-code / low-code loan origination and digital account-opening platform for banks, credit unions, fintechs and embedded-finance programs. Its Product Studio lets teams assemble a lending product -- application form, underwriting logic, pricing and servicing -- without writing code, backed by a versioned decision engine, a versioned pricing engine, DocAI document processing, UnderwriteAI and ARC AI scoring, KYC/KYB verification, two-way SMS, virtual cards and the Embarc loan management system. A marketplace of pre-integrated data partners covers credit bureaus, identity verification, open banking, cash-flow analytics and income verification. The REST API documented at developer.lendapi.com exposes the same primitives programmatically: create and advance applications, run decisions and pricing, manage tenant-defined variables and sub-tenants, pull bureau credit reports, compute amortization schedules and score credit risk. LendAPI is SOC 2 Type 2 attested and serves
  use cases across point-of-sale finance, buy-now-pay-later, auto lending, fix-and-flip, retail in-store lending and embedded finance.'
finops:
- has_sources: true
  method: derived
  name: LendAPI Finops
  primary_unit: ''
  service_category: ''
  slug: lendapi-finops
  template: true
image: https://files.readme.io/8262098-Logo_Black.png
layout: provider
mcp_servers:
- description: Remote MCP server at developer.lendapi.com over HTTP; 20 tools listed.
  name: LendAPI MCP Server
  slug: lendapi
modified: '2026-07-19'
name: LendAPI
nav: Providers
network: true
overview: 'LendAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Amortization API, Application API, Credit Risk API, and 10 more. Tagged areas include Company, Lending, Loan Origination, Financial Services, and Fintech.


  The LendAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  LendAPI''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: LendAPI Plans Pricing
  plan_count: 2
  slug: lendapi-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LendAPI API Rules
  rule_count: 44
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 6
  slug: lendapi-rules
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 16.6
      score: 26.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.89
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 59.1
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 54.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lendapi/lendapi-2026-07-25T224857.png
security:
- kind: authentication
  name: LendAPI Authentication
  slug: lendapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: LendAPI Domain Security
  slug: lendapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Manage LendAPI sub-tenants and loan math
  slug: lendapi-manage-sub-tenants
  url: https://artifacts.apis.io/lendapi/skills/lendapi-manage-sub-tenants.md
- name: Originate a loan application with LendAPI
  slug: lendapi-originate-application
  url: https://artifacts.apis.io/lendapi/skills/lendapi-originate-application.md
- name: Run a LendAPI decision tree and pricing engine
  slug: lendapi-run-decision-and-pricing
  url: https://artifacts.apis.io/lendapi/skills/lendapi-run-decision-and-pricing.md
slug: lendapi
tags:
- Company
- Lending
- Loan Origination
- Financial Services
- Fintech
- Embedded Finance
- Underwriting
- Decision Engine
- Credit
- Banking
- Account Opening
- KYC
- KYB
- Buy Now Pay Later
- Point-of-Sale
website: https://lendapi.com/
---
