---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Moirai Labs Agentic Access
  operation_count: 36
  slug: moirailabs-com-agentic-access
  summary_line: 36 operations · 13 acting
api_count: 1
apis:
- description: A2A 1.0 agent ("A2A-compatible analytics and contract intelligence agent", version 0.1.0) with 11 skills — analytics.cohorts/metrics/methods/methods_by_cohorts/transactions, reports.daily/weekly/month
  name: Moirai Agents API (A2A + MCP)
  slug: moirai-agents-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The analytics-controller API from Moirai Labs — 7 operation(s) for analytics-controller.
  name: Moirai Labs Analytics Controller API
  phrasing_intents:
  - id: getTokenAnalysis
    intent: Get token info for a contract
    question: How do I see which tokens are on a contract I registered?
  - id: getProductDashboard
    intent: Get a product analytics dashboard
    question: How do I get a product analytics dashboard for a contract?
  - id: getProductMetrics
    intent: Calculate product metrics
    question: What are the total transactions, unique wallets, DAU, MAU and retention for a contract?
  - id: getMethodAnalysis
    intent: Calculate method usage on a contract
    question: Which contract methods are used most?
  - id: getDashboardAnalytics
    intent: Get the legacy analytics dashboard
    question: What does the legacy dashboard load endpoint return for a contract?
  - id: getCohortAnalysis
    intent: Calculate cohort analysis for a contract
    question: How do I calculate cohort retention for a contract?
  - id: getCohortTransactions
    intent: Get cohort transaction data
    question: Can I see cohort transaction history for a contract?
  phrasing_ops: 7
  slug: moirailabs-com-analytics-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The analytics-invocation-controller API from Moirai Labs — 4 operation(s) for analytics-invocation-controller.
  name: Moirai Labs Analytics Invocation Controller API
  phrasing_intents:
  - id: create
    intent: Submit a durable analytics calculation
    question: How do I start a long-running analytics calculation that persists?
  - id: cancel
    intent: Cancel an analytics invocation
    question: How do I stop an analytics calculation that is still running?
  - id: status
    intent: Check an analytics invocation's status
    question: Has my analytics calculation finished yet?
  - id: result
    intent: Get an analytics invocation's stored result
    question: Where do I fetch the result of a finished analytics calculation?
  phrasing_ops: 4
  slug: moirailabs-com-analytics-invocation-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The contract-info-controller API from Moirai Labs — 6 operation(s) for contract-info-controller.
  name: Moirai Labs Contract Info Controller API
  phrasing_intents:
  - id: registerContract
    intent: Register a contract for analytics
    question: How do I register a smart contract so analytics start tracking it?
  - id: getContract
    intent: Get a registered contract
    question: What information is stored for a contract I registered?
  - id: fetchDataContract
    intent: Fetch recent blockchain data for a contract
    question: How do I pull the latest transaction data for a contract?
  - id: getUserContracts
    intent: List all my registered contracts
    question: Which contracts have I registered for analytics?
  - id: getContractStatus
    intent: Check a contract's sync status
    question: Is my contract's data up to date with the blockchain?
  - id: deleteContract
    intent: Delete a contract from analytics
    question: How do I stop analytics on a contract?
  phrasing_ops: 6
  slug: moirailabs-com-contract-info-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The functions-controller API from Moirai Labs — 1 operation(s) for functions-controller.
  name: Moirai Labs Functions Controller API
  phrasing_intents:
  - id: getTokensBalance
    intent: Check token balances on a chain
    question: How much token balance does a wallet have on a given chain?
  phrasing_ops: 1
  slug: moirailabs-com-functions-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The plan-controller API from Moirai Labs — 3 operation(s) for plan-controller.
  name: Moirai Labs Plan Controller API
  phrasing_intents:
  - id: getPlan
    intent: Get a billing plan
    question: What is the price and period of a particular billing plan?
  - id: updatePlan
    intent: Update a billing plan
    question: How do I change the price or period of an existing plan?
  - id: deletePlan
    intent: Delete a billing plan
    question: How do I remove a billing plan?
  - id: getAllPlans
    intent: List all billing plans
    question: Which billing plans exist in my account?
  - id: createPlan
    intent: Create a billing plan
    question: How do I add a new billing plan?
  - id: getActivePlans
    intent: List active billing plans
    question: What plans are currently active?
  phrasing_ops: 6
  slug: moirailabs-com-plan-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The report-controller API from Moirai Labs — 1 operation(s) for report-controller.
  name: Moirai Labs Report Controller API
  phrasing_intents:
  - id: getReports
    intent: Get daily reports for a contract
    question: How do I pull the daily report for a contract address?
  phrasing_ops: 1
  slug: moirailabs-com-report-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The subscription-controller API from Moirai Labs — 2 operation(s) for subscription-controller.
  name: Moirai Labs Subscription Controller API
  phrasing_intents:
  - id: getSubscription
    intent: Get a subscription
    question: What plan and status does a subscription have?
  - id: updateSubscription
    intent: Change a subscription's plan or dates
    question: How do I change the plan a subscription is on?
  - id: createSubscription
    intent: Create a subscription
    question: How do I sign a user up for a plan?
  phrasing_ops: 3
  slug: moirailabs-com-subscription-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The user-info-controller API from Moirai Labs — 3 operation(s) for user-info-controller.
  name: Moirai Labs User Info Controller API
  phrasing_intents:
  - id: getUser
    intent: Get a user's profile
    question: How do I look up a user's profile by UUID?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's company or country?
  - id: createUser
    intent: Create a new user
    question: How do I register a new user with the backend?
  - id: getRegistrationStatus
    intent: Check if a user is registered
    question: Has a user already registered with the backend?
  phrasing_ops: 4
  slug: moirailabs-com-user-info-controller-api
- baseURL: https://api.moirailabs.com/api/v1
  baseurl_source: declared
  description: The wallet-profiling-controller API from Moirai Labs — 4 operation(s) for wallet-profiling-controller.
  name: Moirai Labs Wallet Profiling Controller API
  phrasing_intents:
  - id: simpleProfile
    intent: Get a simple wallet profile
    question: Can I get a basic profile for a wallet address on a chain?
  - id: enrichedProfile
    intent: Get an enriched wallet profile
    question: Can I get a richer profile for a wallet address?
  - id: getRequestStatus
    intent: Check a wallet profiling request
    question: Has my wallet profiling request finished?
  - id: getCurrentQuota
    intent: Check my wallet profiling quota
    question: How many wallet profiling requests do I have left?
  phrasing_ops: 4
  slug: moirailabs-com-wallet-profiling-controller-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/moirailabs-com/capabilities/moirailabs-com-capability-edges.yml
  title: Moirai Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/moirailabs-com-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://moirailabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://moirailabs.com/a2a
- group: commercial
  title: ''
  type: Pricing
  url: https://moirailabs.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://moirailabs.com/auth
- group: start
  title: ''
  type: Login
  url: https://moirailabs.com/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moirailabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moirailabs.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://moirailabs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://moirailabs.featurebase.app/en/help
- group: operate
  title: ''
  type: Roadmap
  url: https://moirailabs.featurebase.app/en/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moirailabs
- group: agent
  href: https://artifacts.apis.io/moirailabs-com/llms/moirailabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moirailabs-com-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://moirailabs.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/moirailabs-com/well-known/moirailabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moirailabs-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/moirailabs-com/well-known/moirailabs-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/moirailabs-com-security.txt
- group: other
  href: https://artifacts.apis.io/moirailabs-com/a2a/moirailabs-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moirailabs-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/moirailabs-com/mcp/moirailabs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moirailabs-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/moirailabs-com/mcp/moirailabs-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/moirailabs-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/moirailabs-com/authentication/moirailabs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moirailabs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/moirailabs-com/conventions/moirailabs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moirailabs-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/moirailabs-com/conventions/moirailabs-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/moirailabs-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/moirailabs-com/errors/moirailabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moirailabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moirailabs-com/lifecycle/moirailabs-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moirailabs-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/moirailabs-com/conformance/moirailabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moirailabs-com-conformance.yml
- group: operate
  href: https://artifacts.apis.io/moirailabs-com/rate-limits/moirailabs-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moirailabs-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moirailabs-com/plans/moirailabs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moirailabs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/moirailabs-com/data-model/moirailabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moirailabs-com-data-model.yml
- group: other
  href: https://artifacts.apis.io/moirailabs-com/overlays/moirailabs-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moirailabs-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/moirailabs-com/packages/moirailabs-com-packages.yml
  title: ''
  type: Packages
  url: packages/moirailabs-com-packages.yml
- group: agent
  href: https://artifacts.apis.io/moirailabs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/moirailabs-com/agentic-access/moirailabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moirailabs-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moirailabs-com/security/moirailabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moirailabs-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moirailabs-com/security/moirailabs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/moirailabs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/moirailabs-com/security/moirailabs-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/moirailabs-com-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/moirailabs-com/regulatory/moirailabs-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/moirailabs-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://moirailabs.com/privacy
- group: commercial
  href: https://artifacts.apis.io/moirailabs-com/terms/moirailabs-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moirailabs-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moirailabs-com/privacy/moirailabs-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moirailabs-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moirailabs-com/eligibility/moirailabs-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moirailabs-com-eligibility.yml
created: '2026-09-19'
description: 'Moirai Labs is a smart-contract analytics platform for Web3 teams that turns raw EVM chain data (Ethereum, Polygon, Arbitrum, Optimism, Base, Linea) into product-grade metrics: cohort retention, method-level call breakdowns, daily reports, product dashboards and wallet profiling. The same credit-metered core is exposed three ways — a bearer-JWT REST API described by an OpenAPI 3.0.1 document with 36 operations (including durable, idempotent asynchronous analytics invocations), an A2A 1.0 agent ("Moirai Agents API", 11 skills, registered in the A2A Registry) and an MCP bridge on the agent host — alongside an OpenAI ai-plugin.json manifest, llms.txt and an RFC 9116 security.txt. Subscription plans meter contracts under analysis per 30-day period; the plan catalog is served anonymously by the API.'
finops:
- has_sources: true
  method: derived
  name: Moirai Labs Finops
  primary_unit: contracts
  service_category: ''
  slug: moirailabs-com-finops
  template: false
image: https://moirailabs.com/og-image.png
layout: provider
mcp_servers:
- description: 'Moirai Labs ships one remote MCP surface: an "MCP bridge" mounted on the A2A agent host at https://agent.moirailabs.com/a2a/v1/mcp, declared by the agent card as a vendor extension and by the /a2a pag'
  name: Moirai Labs MCP Server
  slug: moirailabs-com-mcp-yml
modified: '2026-09-19'
name: Moirai Labs
nav: Providers
network: true
overview: 'Moirai Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analytics Controller API, Analytics Invocation Controller API, Contract Info Controller API, and 7 more. Tagged areas include Company, Blockchain, Smart Contracts, Web3, and Analytics.


  The Moirai Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Moirai Labs'' developer surface includes documentation, pricing, signup flow, engineering blog, support, authentication, and 34 more developer resources.'
plans:
- name: Moirai Labs Plans Pricing
  plan_count: 5
  slug: moirailabs-com-plans-pricing
- name: Moirai Labs Price Estimates
  plan_count: 0
  slug: moirailabs-com-price-estimates
random_paper: 23
rate_limits:
- limit_count: 5
  name: Moirai Labs Rate Limits
  slug: moirailabs-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Moirai Labs API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: moirailabs-com-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 19.5
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.7
  coverage:
    artifact_dirs: 36
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 59.0
    developer_ergonomics: 18.0
    discoverability: 85.0
    operational_transparency: 47.6
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/moirailabs-com/moirailabs-com-2026-10-11T111210.png
security:
- kind: authentication
  name: Moirai Labs Authentication
  slug: moirailabs-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Moirai Labs Domain Security
  slug: moirailabs-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Moirai Labs Vulnerability Disclosure
  slug: moirailabs-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: moirailabs-com-async-analytics-invocation
  slug: moirailabs-com-async-analytics-invocation
  url: https://artifacts.apis.io/moirailabs-com/skills/moirailabs-com-async-analytics-invocation.md
- name: moirailabs-com-cohort-and-method-report
  slug: moirailabs-com-cohort-and-method-report
  url: https://artifacts.apis.io/moirailabs-com/skills/moirailabs-com-cohort-and-method-report.md
- name: moirailabs-com-register-contract
  slug: moirailabs-com-register-contract
  url: https://artifacts.apis.io/moirailabs-com/skills/moirailabs-com-register-contract.md
slug: moirailabs-com
tags:
- Company
- Blockchain
- Smart Contracts
- Web3
- Analytics
- Cohort Analysis
- Wallet Profiling
- Ethereum
- AI Agents
- A2A
- MCP
- Agent-Native
website: https://moirailabs.com/
---
