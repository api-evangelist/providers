---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Scorecard Agentic Access
  operation_count: 35
  slug: scorecard-agentic-access
  summary_line: 35 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api2.scorecard.io/api/v2
  baseurl_source: declared
  description: The Metrics API from Scorecard — 1 operation(s) for metrics.
  name: Scorecard Metrics API
  phrasing_intents:
  - id: getMetric
    intent: Get a metric definition
    question: What does a particular metric measure and how is it evaluated?
  - id: updateMetric
    intent: Update a metric's definition
    question: How do I change how a metric is evaluated or what it outputs?
  - id: deleteMetric
    intent: Delete a metric
    question: How do I remove a metric so it stops showing up in monitors?
  phrasing_ops: 3
  slug: scorecard-metrics-api
- baseURL: https://api2.scorecard.io/api/v2
  baseurl_source: declared
  description: The Projects API from Scorecard — 5 operation(s) for projects.
  name: Scorecard Projects API
  phrasing_intents:
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: listProjects
    intent: List projects
    question: Which projects exist in my Scorecard account?
  - id: listTestsets
    intent: List testsets in a project
    question: What testsets are in one of my projects?
  - id: createTestset
    intent: Create a testset in a project
    question: How do I create a testset of test cases for a project?
  - id: listMetrics
    intent: List metrics in a project
    question: Which metrics are configured for a project?
  - id: createMetric
    intent: Create a metric for a project
    question: How do I create a metric to evaluate system outputs?
  - id: listRuns
    intent: List runs in a project
    question: What runs have been run in a project?
  - id: createRun
    intent: Create a run in a project
    question: How do I run a testset against a system version?
  phrasing_ops: 10
  slug: scorecard-projects-api
- baseURL: https://api2.scorecard.io/api/v2
  baseurl_source: declared
  description: The Records API from Scorecard — 5 operation(s) for records.
  name: Scorecard Records API
  phrasing_intents:
  - id: deleteRecord
    intent: Delete a record
    question: How do I delete a record from Scorecard?
  - id: listAnnotations
    intent: List ratings and comments on a record
    question: What ratings and comments have been left on a record?
  - id: listRecordTags
    intent: List tags on a record
    question: Which tags are applied to a record?
  - id: createRecordTag
    intent: Tag a record
    question: How do I tag a record with a keyword?
  - id: deleteRecordTag
    intent: Remove a tag from a record
    question: How do I remove a tag from a record?
  - id: upsertScore
    intent: Set or update a record's score
    question: How do I set a score on a record for a metric?
  phrasing_ops: 6
  slug: scorecard-records-api
- baseURL: https://api2.scorecard.io/api/v2
  baseurl_source: declared
  description: The Runs API from Scorecard — 2 operation(s) for runs.
  name: Scorecard Runs API
  phrasing_intents:
  - id: getRun
    intent: Get a test run
    question: What happened in a particular test run?
  - id: createRecord
    intent: Score a test case in a run
    question: How do I record the actual and expected outputs of a test case?
  - id: listRecords
    intent: List records scored in a run
    question: Which records were scored in a test run?
  phrasing_ops: 3
  slug: scorecard-runs-api
- baseURL: https://api2.scorecard.io/api/v2
  baseurl_source: declared
  description: The Systems API from Scorecard — 3 operation(s) for systems.
  name: Scorecard Systems API
  phrasing_intents:
  - id: getSystem
    intent: Get a system definition
    question: How do I look up a system definition by ID?
  - id: updateSystem
    intent: Update a system definition
    question: How do I rename a system definition?
  - id: deleteSystem
    intent: Delete a system definition
    question: How do I delete a system definition without touching its versions?
  - id: getSystemVersion
    intent: Get a system version
    question: How do I look up a system version by ID?
  - id: upsertSystemVersion
    intent: Create or update a system version
    question: How do I create a new version of a system?
  phrasing_ops: 5
  slug: scorecard-systems-api
- baseURL: https://api2.scorecard.io/api/v2
  baseurl_source: declared
  description: The Test Cases API from Scorecard — 2 operation(s) for test cases.
  name: Scorecard Test Cases API
  phrasing_intents:
  - id: getTestcase
    intent: Get a test case
    question: How do I fetch one test case by ID?
  - id: updateTestcase
    intent: Replace a test case
    question: How do I replace an existing test case's data?
  - id: deleteTestcases
    intent: Delete several test cases
    question: How do I delete multiple test cases at once?
  phrasing_ops: 3
  slug: scorecard-test-cases-api
- baseURL: https://api2.scorecard.io/api/v2
  baseurl_source: declared
  description: The Test Sets API from Scorecard — 2 operation(s) for test sets.
  name: Scorecard Test Sets API
  phrasing_intents:
  - id: getTestset
    intent: Get a test set
    question: What schema and field mappings does a test set use?
  - id: updateTestset
    intent: Update a test set's schema and mappings
    question: How do I change the schema of a test set?
  - id: deleteTestset
    intent: Delete a test set
    question: How do I delete a test set?
  - id: listTestcases
    intent: List test cases in a test set
    question: What test cases are in a test set?
  - id: createTestcases
    intent: Add test cases to a test set
    question: How do I add new test cases to a test set?
  phrasing_ops: 5
  slug: scorecard-test-sets-api
artifact_total: 25
collections:
- collection_type: open
  name: Scorecard Metrics API
  slug: open-scorecard-metrics-api
- collection_type: open
  name: Scorecard Metrics Projects API
  slug: open-scorecard-projects-api
- collection_type: open
  name: Scorecard Metrics Records API
  slug: open-scorecard-records-api
- collection_type: open
  name: Scorecard Metrics Runs API
  slug: open-scorecard-runs-api
- collection_type: open
  name: Scorecard Metrics Systems API
  slug: open-scorecard-systems-api
- collection_type: open
  name: Scorecard Metrics Testcases API
  slug: open-scorecard-testcases-api
- collection_type: open
  name: Scorecard Metrics Testsets API
  slug: open-scorecard-testsets-api
common:
- group: commercial
  href: https://artifacts.apis.io/scorecard/plans/scorecard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scorecard-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/scorecard/capabilities/scorecard-capability-edges.yml
  title: Scorecard Business Capability Map
  type: CapabilityMap
  url: capabilities/scorecard-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/scorecard/overlays/scorecard-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/scorecard-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/scorecard/security/scorecard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/scorecard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/scorecard/security/scorecard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorecard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scorecard.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.scorecard.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.scorecard.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.scorecard.io/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.scorecard.io/intro/sdk-quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.scorecard.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scorecard.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getscorecard.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scorecard.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.scorecard.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scorecard-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.scorecard.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.scorecard.io/changelog
- group: auth
  title: ''
  type: Compliance
  url: https://trust.scorecard.io/
- group: agent
  href: https://artifacts.apis.io/scorecard/mcp/scorecard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scorecard-mcp.yml
- group: build
  href: https://artifacts.apis.io/scorecard/packages/scorecard-packages.yml
  title: ''
  type: Packages
  url: packages/scorecard-packages.yml
- group: build
  href: https://artifacts.apis.io/scorecard/packages/scorecard-packages.yml
  title: ''
  type: SDKs
  url: packages/scorecard-packages.yml
- group: agent
  href: https://artifacts.apis.io/scorecard/llms/scorecard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scorecard-llms.txt
- group: auth
  href: https://artifacts.apis.io/scorecard/authentication/scorecard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scorecard-authentication.yml
- group: design
  href: https://artifacts.apis.io/scorecard/conventions/scorecard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/scorecard-conventions.yml
- group: design
  href: https://artifacts.apis.io/scorecard/errors/scorecard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scorecard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scorecard/lifecycle/scorecard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/scorecard-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/scorecard/conformance/scorecard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scorecard-conformance.yml
- group: design
  href: https://artifacts.apis.io/scorecard/data-model/scorecard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scorecard-data-model.yml
- group: agent
  href: https://artifacts.apis.io/scorecard/agentic-access/scorecard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scorecard-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/scorecard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/scorecard/terms/scorecard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scorecard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scorecard/privacy/scorecard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scorecard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/scorecard/eligibility/scorecard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/scorecard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/scorecard/ai-preferences/scorecard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/scorecard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/scorecard/data-license/scorecard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scorecard-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scorecard-ai/scorecard-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/scorecard-ai/scorecard-claude-plugin
created: '2026-07-17'
description: Scorecard is a simulation and evaluation platform for building, testing, and deploying frontier AI agents. Teams run their agents through thousands of realistic scenarios, judge outputs with configurable AI, human, and heuristic metrics, and ship new capabilities with confidence. The platform organizes work into Projects, Testsets, Testcases, Metrics, Runs, Records, Scores, and Systems, and exposes a REST API (bearer API keys prefixed ak_) plus official Python, TypeScript/Node, and Go SDKs, a hosted MCP server, tracing integrations for LangChain, the Vercel AI SDK, and the Claude Agent SDK, and a GitHub Actions integration for evals in CI. Scorecard was founded to solve AI agent evaluation at scale and is backed by Kindred Ventures.
finops:
- has_sources: true
  method: derived
  name: Scorecard Finops
  primary_unit: subscription
  service_category: ''
  slug: scorecard-finops
  template: false
image: https://cdn.prod.website-files.com/68012f5eeeda4ace0fca1c46/680be2472e0c42225eb5c6fb_bb737b32df1d17f3492808c99d78bb0b_scorecard-open-graph.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.scorecard.io over HTTP.
  name: Scorecard MCP Server
  slug: scorecard-ai
modified: '2026-07-21'
name: Scorecard
nav: Providers
network: true
overview: 'Scorecard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Metrics API, Projects API, Records API, and 4 more. Tagged areas include Company, Artificial Intelligence, Agents, Evaluation, and Testing.


  The Scorecard catalog on APIs.io includes 1 Spectral governance ruleset.


  Scorecard''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 31 more developer resources.'
plans:
- name: Scorecard Plans Pricing
  plan_count: 3
  slug: scorecard-plans-pricing
- name: Scorecard Price Estimates
  plan_count: 0
  slug: scorecard-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Scorecard API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 10
  slug: scorecard-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 59.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.11
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 58.0
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/scorecard/scorecard-2026-08-17T081735.png
security:
- kind: authentication
  name: Scorecard Authentication
  slug: scorecard-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Scorecard Domain Security
  slug: scorecard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Scorecard Trust Center
  slug: scorecard-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Build a Scorecard evaluation testset
  slug: scorecard-build-testset
  url: https://artifacts.apis.io/scorecard/skills/scorecard-build-testset.md
- name: Run a Scorecard evaluation and record scores
  slug: scorecard-run-and-score
  url: https://artifacts.apis.io/scorecard/skills/scorecard-run-and-score.md
slug: scorecard
tags:
- Company
- Artificial Intelligence
- Agents
- Evaluation
- Testing
- LLM
- Observability
- Simulation
- Developer Tools
- MCP
website: https://www.scorecard.io/
---
