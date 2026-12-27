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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 3
  name: Ledger Investing Agentic Access
  operation_count: 32
  slug: ledger-investing-agentic-access
  summary_line: 32 operations · 17 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.korra.com/analytics/
  baseurl_source: declared
  description: Cashflow models composed from a fitted development model and tail model.
  name: Ledger Investing Cashflow Models API
  phrasing_intents:
  - id: listCashflowModels
    intent: List cashflow models
    question: Which cashflow models have I saved?
  - id: createCashflowModel
    intent: Compose a cashflow model
    question: How do I combine a fitted development model and a fitted tail model into a cashflow model?
  - id: listCashflowModelTypes
    intent: List cashflow model types
    question: What types of cashflow models can I create?
  - id: getCashflowModel
    intent: Retrieve a cashflow model
    question: How do I look up one cashflow model by id?
  - id: deleteCashflowModel
    intent: Delete a cashflow model
    question: How do I delete a cashflow model?
  - id: predictCashflowModel
    intent: Predict cashflows from a model
    question: How do I project future cashflows from a cashflow model?
  phrasing_ops: 6
  slug: ledger-investing-cashflow-models-api
- baseURL: https://api.korra.com/analytics/
  baseurl_source: declared
  description: Bayesian loss development models (ChainLadder, TraditionalChainLadder, ManualATA, MeyersCRC, GMCL).
  name: Ledger Investing Development Models API
  phrasing_intents:
  - id: listDevelopmentModels
    intent: List fitted loss development models
    question: Which Bayesian loss development models have I fitted?
  - id: fitDevelopmentModel
    intent: Fit a Bayesian loss development model
    question: How do I fit a Bayesian model to a loss triangle?
  - id: listDevelopmentModelTypes
    intent: List available development model types
    question: What model types can I fit against a triangle?
  - id: getDevelopmentModel
    intent: Retrieve a fitted development model
    question: How do I inspect a fitted development model?
  - id: deleteDevelopmentModel
    intent: Delete a fitted development model
    question: How do I delete a fitted development model?
  - id: predictDevelopmentModel
    intent: Predict from a fitted development model
    question: How do I run predictions with a fitted development model?
  - id: terminateDevelopmentModel
    intent: Terminate a running development model task
    question: How do I stop a development model task that is still running?
  phrasing_ops: 7
  slug: ledger-investing-development-models-api
- baseURL: https://api.korra.com/analytics/
  baseurl_source: declared
  description: Forecasting models (AR1, SSM, TraditionalGCC).
  name: Ledger Investing Forecast Models API
  phrasing_intents:
  - id: listForecastModels
    intent: List fitted forecast models
    question: Which Bayesian loss models have I fitted?
  - id: fitForecastModel
    intent: Fit a Bayesian loss model
    question: How do I fit a Bayesian model to a loss triangle?
  - id: listForecastModelTypes
    intent: List available forecast model types
    question: What model types can I fit?
  - id: getForecastModel
    intent: Retrieve a fitted forecast model
    question: How do I inspect a fitted loss model?
  - id: deleteForecastModel
    intent: Delete a fitted forecast model
    question: How do I delete a fitted loss model?
  - id: predictForecastModel
    intent: Predict from a fitted forecast model
    question: How do I predict losses with a fitted model?
  - id: terminateForecastModel
    intent: Cancel a running forecast model task
    question: How do I stop a forecast model that is still running?
  phrasing_ops: 7
  slug: ledger-investing-forecast-models-api
- baseURL: https://api.korra.com/analytics/
  baseurl_source: declared
  description: Tail development models (GeneralizedBondy, Sherman, ClassicalPowerTransformTail).
  name: Ledger Investing Tail Models API
  phrasing_intents:
  - id: listTailModels
    intent: List fitted tail models
    question: Which fitted tail models do I have?
  - id: fitTailModel
    intent: Fit a tail model to a triangle
    question: How do I fit a Bayesian tail model to a loss triangle?
  - id: listTailModelTypes
    intent: List available tail model types
    question: What tail model types can I fit?
  - id: getTailModel
    intent: Retrieve a fitted tail model
    question: How do I look up one fitted tail model?
  - id: deleteTailModel
    intent: Delete a fitted tail model
    question: How do I delete a fitted tail model?
  - id: predictTailModel
    intent: Predict from a fitted tail model
    question: How do I predict future losses from a fitted tail model?
  - id: terminateTailModel
    intent: Terminate a running tail model task
    question: How do I stop a tail model task that is still running?
  phrasing_ops: 7
  slug: ledger-investing-tail-models-api
- baseURL: https://api.korra.com/analytics/
  baseurl_source: declared
  description: Poll the status of asynchronous fit and predict tasks.
  name: Ledger Investing Tasks API
  phrasing_intents:
  - id: getTask
    intent: Check the status of a remote task
    question: Has my remote Bayesian fit or predict task finished?
  phrasing_ops: 1
  slug: ledger-investing-tasks-api
- baseURL: https://api.korra.com/analytics/
  baseurl_source: declared
  description: Upload, list, retrieve and delete insurance loss triangles.
  name: Ledger Investing Triangles API
  phrasing_intents:
  - id: listTriangles
    intent: List loss triangles
    question: Which loss triangles does my account have?
  - id: createTriangle
    intent: Upload a loss triangle
    question: How do I upload a loss triangle from my data?
  - id: getTriangle
    intent: Download a loss triangle
    question: How do I download a triangle's data?
  - id: deleteTriangle
    intent: Delete a loss triangle
    question: How do I delete a triangle I no longer need?
  phrasing_ops: 4
  slug: ledger-investing-triangles-api
artifact_total: 23
collections:
- collection_type: open
  name: Ledger Analytics Cashflow Models API
  slug: open-ledger-investing-cashflow-models-api
- collection_type: open
  name: Ledger Analytics Cashflow Models Development Models API
  slug: open-ledger-investing-development-models-api
- collection_type: open
  name: Ledger Analytics Cashflow Models Forecast Models API
  slug: open-ledger-investing-forecast-models-api
- collection_type: open
  name: Ledger Analytics Cashflow Models Tail Models API
  slug: open-ledger-investing-tail-models-api
- collection_type: open
  name: Ledger Analytics Cashflow Models Tasks API
  slug: open-ledger-investing-tasks-api
- collection_type: open
  name: Ledger Analytics Cashflow Models Triangles API
  slug: open-ledger-investing-triangles-api
common:
- group: commercial
  href: https://artifacts.apis.io/ledger-investing/plans/ledger-investing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledger-investing-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ledger-investing/overview
- group: other
  href: https://artifacts.apis.io/ledger-investing/capabilities/ledger-investing-capability-edges.yml
  title: Ledger Investing Business Capability Map
  type: CapabilityMap
  url: capabilities/ledger-investing-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ledger-investing/overlays/ledger-investing-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ledger-investing-analytics-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/LedgerInvesting/ledger-analytics/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/LedgerInvesting/ledger-analytics/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/LedgerInvesting/ledger-analytics/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/ledger-investing/agentic-access/ledger-investing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ledger-investing-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.ledgerinvesting.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ledger-investing-ledger-analytics.readthedocs-hosted.com/en/stable/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://ledger-investing-ledger-analytics.readthedocs-hosted.com/en/stable/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://ledger-investing-ledger-analytics.readthedocs-hosted.com/en/stable/api/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://ledger-investing-ledger-analytics.readthedocs-hosted.com/en/stable/quickstart.html
- group: commercial
  title: ''
  type: Pricing
  url: https://ledger-investing-ledger-analytics.readthedocs-hosted.com/en/stable/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://ledger-investing-ledger-analytics.readthedocs-hosted.com/en/stable/apikeys.html
- group: operate
  title: ''
  type: Support
  url: https://www.ledgerinvesting.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.ledgerinvesting.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LedgerInvesting
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/LedgerInvesting/ledger-analytics
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ledgerinvesting.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ledgerinvesting.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.korra.com
- group: auth
  title: ''
  type: Security
  url: https://trust.korra.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ledger-investing
- group: company
  title: ''
  type: Twitter
  url: https://x.com/LedgerInvesting
- group: build
  href: https://artifacts.apis.io/ledger-investing/packages/ledger-investing-packages.yml
  title: ''
  type: Packages
  url: packages/ledger-investing-packages.yml
- group: build
  href: https://artifacts.apis.io/ledger-investing/packages/ledger-investing-packages.yml
  title: ''
  type: SDKs
  url: packages/ledger-investing-packages.yml
- group: auth
  href: https://artifacts.apis.io/ledger-investing/authentication/ledger-investing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ledger-investing-authentication.yml
- group: design
  href: https://artifacts.apis.io/ledger-investing/conventions/ledger-investing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ledger-investing-conventions.yml
- group: design
  href: https://artifacts.apis.io/ledger-investing/errors/ledger-investing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ledger-investing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ledger-investing/lifecycle/ledger-investing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ledger-investing-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ledger-investing/conformance/ledger-investing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledger-investing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ledger-investing/well-known/ledger-investing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledger-investing-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ledger-investing/security/ledger-investing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledger-investing-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ledger-investing/security/ledger-investing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ledger-investing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ledger-investing/security/ledger-investing-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ledger-investing-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/ledger-investing/mcp/ledger-investing-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ledger-investing-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ledger-investing/llms/ledger-investing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledger-investing-llms.txt
- group: agent
  href: https://artifacts.apis.io/ledger-investing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ledger-investing/changelog/ledger-investing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ledger-investing-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/ledger-investing/terms/ledger-investing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ledger-investing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ledger-investing/privacy/ledger-investing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ledger-investing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ledger-investing/eligibility/ledger-investing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ledger-investing-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ledger-investing/data-license/ledger-investing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ledger-investing-data-license.yml
created: '2026-07-17'
description: Ledger Investing is a New York-based specialist broking and advisory firm for casualty insurance-linked securities (ILS), connecting insurers, reinsurers and fronting carriers to institutional capital markets investors. The firm originates casualty risk, structures off-balance-sheet solutions, brokes and distributes the resulting securities, and supports secondary trading, having securitized more than $2.5 billion of casualty premium across 170+ transactions since graduating Y Combinator in 2017. Its wholly owned SaaS subsidiary Korra Tech, LLC operates the Korra open data and analytics platform for the reinsurance and ILS market, whose Ledger Analytics API gives actuaries programmatic remote-compute access to Bayesian loss development, tail and forecasting models over insurance loss triangles, alongside the open-source Bermuda (loss triangle manipulation) and BayesBlend (Bayesian model stacking) Python libraries. Other subsidiaries include Ledger Capital Markets, LLC (SEC-registered
  broker-dealer, FINRA/SIPC member) and Ledger Risk Markets, LLC (licensed reinsurance intermediary).
finops:
- has_sources: true
  method: derived
  name: Ledger Investing Finops
  primary_unit: ''
  service_category: ''
  slug: ledger-investing-finops
  template: true
image: https://www.ledgerinvesting.com/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: Ledger Investing
nav: Providers
network: true
overview: 'Ledger Investing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cashflow Models API, Development Models API, Forecast Models API, and 3 more. Tagged areas include Company, Insurance Tech, Insurance, Reinsurance, and Insurance-Linked Securities.


  The Ledger Investing catalog on APIs.io includes 1 Spectral governance ruleset.


  Ledger Investing''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, engineering blog, and 37 more developer resources.'
plans:
- name: Ledger Investing Plans Pricing
  plan_count: 1
  slug: ledger-investing-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Ledger Investing API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 2
    warn: 1
  slug: ledger-investing-rules
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 16.6
      score: 33.0
      weight: 0.15
    - against: base
      contribution: -3.19
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 56.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.6
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 55.6
    developer_ergonomics: 65.7
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 25.0
  previous_composite: 56.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ledger-investing/ledger-investing-2026-07-25T224810.png
security:
- kind: authentication
  name: Ledger Investing Authentication
  slug: ledger-investing-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ledger Investing Domain Security
  slug: ledger-investing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ledger Investing Vulnerability Disclosure
  slug: ledger-investing-vulnerability-disclosure
  summary_line: security.txt
- kind: trust-center
  name: Ledger Investing Trust Center
  slug: ledger-investing-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2
skill_count: 3
skills:
- name: Build a Ledger Analytics cashflow model from a development and tail model
  slug: ledger-investing-build-cashflow-model
  url: https://artifacts.apis.io/ledger-investing/skills/ledger-investing-build-cashflow-model.md
- name: Fit a loss development model on a Ledger Analytics triangle
  slug: ledger-investing-fit-loss-development-model
  url: https://artifacts.apis.io/ledger-investing/skills/ledger-investing-fit-loss-development-model.md
- name: Predict from a fitted Ledger Analytics model and retrieve the result triangle
  slug: ledger-investing-predict-and-retrieve-triangle
  url: https://artifacts.apis.io/ledger-investing/skills/ledger-investing-predict-and-retrieve-triangle.md
slug: ledger-investing
tags:
- Company
- Insurance Tech
- Insurance
- Reinsurance
- Insurance-Linked Securities
- Actuarial
- Analytics
- Capital Markets
- Data Science
- Financial Services
website: https://www.ledgerinvesting.com/
---
