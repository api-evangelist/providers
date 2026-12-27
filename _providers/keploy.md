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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted, remote Model Context Protocol server (streamable HTTP, bearer kep_ PAT auth) at https://api.keploy.io/client/v1/mcp. Probed live 2026-09-03: anonymous tools/list returns 7 gateway tools (searc'
  name: Keploy MCP Server
  slug: keploy-mcp-server
- description: Self-hosted REST API of the Keploy Kubernetes Proxy, an in-cluster control plane (Helm chart k8s-proxy) that drives eBPF/sidecar recording, auto-replay, deduplication, schema generation, and reports f
  name: Keploy Kubernetes Proxy REST API
  slug: keploy-kubernetes-proxy-rest-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The API Keys API from Keploy — 2 operation(s) for api keys.
  name: Keploy API Keys API
  phrasing_intents:
  - id: createAPIKey
    intent: Create an API key
    question: How do I generate a new API key for a CI script?
  - id: listAPIKeys
    intent: List API keys
    question: Which API keys have been issued in my Keploy account?
  - id: revokeAPIKey
    intent: Revoke an API key
    question: How do I disable an API key that leaked?
  phrasing_ops: 3
  slug: keploy-api-keys-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Apps API from Keploy — 3 operation(s) for apps.
  name: Keploy Apps API
  phrasing_intents:
  - id: listApps
    intent: List the tenant's apps
    question: Which apps does my tenant have registered?
  - id: createApp
    intent: Create an app
    question: How do I register a new app for test generation?
  - id: getApp
    intent: Get an app
    question: What endpoint and schema does a registered app use?
  - id: updateApp
    intent: Update an app
    question: How do I change an app's endpoint or schema?
  - id: deleteApp
    intent: Delete an app
    question: How do I remove an app from my tenant?
  - id: getSchemaCoverage
    intent: Get an app's schema coverage
    question: How much of my app's schema is covered by generated tests?
  phrasing_ops: 6
  slug: keploy-apps-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Branches API from Keploy — 2 operation(s) for branches.
  name: Keploy Branches API
  phrasing_intents:
  - id: listBranches
    intent: List branches on an app
    question: Which branches exist on my Keploy app?
  - id: createCIBranch
    intent: Find or create a CI branch
    question: How do I get a fresh branch for a CI run?
  phrasing_ops: 2
  slug: keploy-branches-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Clusters API from Keploy — 2 operation(s) for clusters.
  name: Keploy Clusters API
  phrasing_intents:
  - id: listClusters
    intent: List clusters
    question: Which clusters does my company have?
  - id: createCluster
    intent: Create a cluster
    question: How do I provision a new cluster?
  - id: listAppsByCluster
    intent: List apps in a cluster
    question: Which apps belong to a given cluster?
  phrasing_ops: 3
  slug: keploy-clusters-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Company API from Keploy — 2 operation(s) for company.
  name: Keploy Company API
  phrasing_intents:
  - id: getSubscription
    intent: Get the company subscription
    question: What subscription plan is my company on?
  - id: getUsage
    intent: Get company usage
    question: How much of our subscription quota have we used?
  phrasing_ops: 2
  slug: keploy-company-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Generation History API from Keploy — 2 operation(s) for generation history.
  name: Keploy Generation History API
  phrasing_intents:
  - id: listGenerationHistory
    intent: List generation history for an app
    question: How do I see every generation history entry for an app?
  - id: getGenerationHistoryDetails
    intent: Get details of one generation history entry
    question: How do I see the details of a single generation history job?
  phrasing_ops: 2
  slug: keploy-generation-history-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Jobs API from Keploy — 5 operation(s) for jobs.
  name: Keploy Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List test jobs
    question: Which test jobs have been run on my Keploy account?
  - id: getJob
    intent: Get a test job
    question: What is the status of one test job?
  - id: stopJob
    intent: Stop a running test job
    question: How do I stop a test job that is still running?
  - id: streamJobEvents
    intent: Stream events from a test job
    question: Can I watch a test job's events in real time?
  - id: getValidationResult
    intent: Get a test job's validation result
    question: Did my test job pass or fail its validations?
  phrasing_ops: 5
  slug: keploy-jobs-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Load Tests API from Keploy — 4 operation(s) for load tests.
  name: Keploy Load Tests API
  phrasing_intents:
  - id: startLoadTest
    intent: Start a load test
    question: How do I kick off a new load test for my application?
  - id: listLoadTestRuns
    intent: List load test runs for an app
    question: Which load test runs have been run on my application?
  - id: getLoadTestReport
    intent: Get a load test run's report
    question: Where do I get the results of a load test run?
  - id: stopLoadTest
    intent: Stop a running load test
    question: How do I stop a load test that is still running?
  - id: streamLoadTestEvents
    intent: Stream load test events
    question: Can I stream live events from a load test as it runs?
  phrasing_ops: 5
  slug: keploy-load-tests-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Recordings API from Keploy — 11 operation(s) for recordings.
  name: Keploy Recordings API
  phrasing_intents:
  - id: listAppsWithRecordings
    intent: List apps with network recordings
    question: Which proxy apps have recorded network traffic?
  - id: listRecordings
    intent: List test sets for an app
    question: What recording sessions exist for my app?
  - id: getRecording
    intent: Get recorded test cases in a session
    question: Can I fetch the recorded HTTP request and response pairs from a test set?
  - id: getGeneratedSchema
    intent: Get the auto-generated OpenAPI schema
    question: Can I get an OpenAPI schema auto-generated from recorded traffic?
  - id: listMocks
    intent: List mocks for a recording
    question: Which mocks are defined in a recording session?
  - id: createMock
    intent: Author a mock under a recording
    question: How do I add a new mock to a recording session?
  - id: getMock
    intent: Read one mock's canonical YAML
    question: What does the canonical YAML of a mock look like?
  - id: updateMock
    intent: Replace a mock's stored data
    question: How do I overwrite a mock's stored data?
  phrasing_ops: 16
  slug: keploy-recordings-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The SmartSet API from Keploy — 4 operation(s) for smartset.
  name: Keploy Smart Set API
  phrasing_intents:
  - id: listSmartTestCases
    intent: List smart test cases
    question: What smart test cases does my app maintain?
  - id: updateSmartTestCase
    intent: Edit a smart test case on a branch
    question: How do I change the description or assertions of a smart test case?
  - id: deleteSmartTestCase
    intent: Delete a smart test case on a branch
    question: How do I delete a smart test case from a branch?
  - id: setSmartTestCaseObsolete
    intent: Mark a smart test case obsolete
    question: How do I skip a smart test case in replay?
  - id: upsertSmartMock
    intent: Create or replace a smart-set mock
    question: How do I add a mock to the smart set?
  - id: deleteSmartMock
    intent: Delete a smart-set mock on a branch
    question: How do I remove a smart-set mock from a branch?
  phrasing_ops: 6
  slug: keploy-smartset-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Test Reports API from Keploy — 5 operation(s) for test reports.
  name: Keploy Test Reports API
  phrasing_intents:
  - id: listTestReports
    intent: List legacy test run reports
    question: Which legacy test runs failed in my CI?
  - id: getTestReport
    intent: Get a legacy test run report
    question: What counts and coverage did a legacy test run report show?
  - id: getTestReportFull
    intent: Get a fully inflated test run report
    question: Can I see per-test-case diffs and mock mismatches in one call?
  - id: listTestSetReports
    intent: List test sets within a legacy run
    question: Which test sets failed in a legacy test run?
  - id: listTestCaseReports
    intent: List test cases within a test set
    question: What did each test case in a test set report expect versus actual?
  phrasing_ops: 5
  slug: keploy-test-reports-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Test Runs API from Keploy — 6 operation(s) for test runs.
  name: Keploy Test Runs API
  phrasing_intents:
  - id: listTestRuns
    intent: List test runs for an app
    question: Which test runs were recorded for my app?
  - id: getTestRun
    intent: Get a test run
    question: How do I see the details of one test run?
  - id: normalizeTestRun
    intent: Normalize a test run
    question: How do I normalize a recorded test run?
  - id: listSuiteReports
    intent: List suite reports for a test run
    question: What suite reports came back from a test run?
  - id: getSuiteReport
    intent: Get a suite report
    question: How do I read one suite report from a test run?
  - id: normalizeSuiteReport
    intent: Normalize a suite report
    question: How do I normalize a suite report?
  phrasing_ops: 6
  slug: keploy-test-runs-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Test Suites API from Keploy — 6 operation(s) for test suites.
  name: Keploy Test Suites API
  phrasing_intents:
  - id: listTestSuites
    intent: List an app's test suites
    question: Which test suites does my app have?
  - id: createTestSuite
    intent: Create a test suite
    question: How do I create a new test suite for an app?
  - id: generateTestSuites
    intent: Generate test suites from an API URL
    question: Can AI generate test suites from my API's URL?
  - id: runTestSuites
    intent: Run test suites against a public URL
    question: How do I run my test suites against a public target URL?
  - id: bulkDeleteTestSuites
    intent: Delete several test suites at once
    question: Can I delete multiple test suites in one request?
  - id: getTestSuite
    intent: Get one test suite
    question: What steps and assertions does a specific test suite contain?
  - id: updateTestSuite
    intent: Update a test suite
    question: How do I edit an existing test suite?
  - id: deleteTestSuite
    intent: Delete a test suite
    question: How do I delete one test suite?
  phrasing_ops: 9
  slug: keploy-test-suites-api
- baseURL: https://api.keploy.io/client/v1
  baseurl_source: declared
  description: The Users API from Keploy — 1 operation(s) for users.
  name: Keploy Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the user behind my API key
    question: Which user does my API key belong to?
  phrasing_ops: 1
  slug: keploy-users-api
artifact_total: 27
common:
- group: operate
  href: https://artifacts.apis.io/keploy/rate-limits/keploy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keploy-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/keploy/capabilities/keploy-capability-edges.yml
  title: Keploy Business Capability Map
  type: CapabilityMap
  url: capabilities/keploy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/keploy/overlays/keploy-cloud-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keploy-cloud-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.keploy.io/
- group: auth
  href: https://artifacts.apis.io/keploy/security/keploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keploy-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://keploy.io/blog/sitemap.xml
- group: build
  href: https://artifacts.apis.io/keploy/packages/keploy-packages.yml
  title: ''
  type: Packages
  url: packages/keploy-packages.yml
- group: build
  href: https://artifacts.apis.io/keploy/packages/keploy-packages.yml
  title: ''
  type: SDKs
  url: packages/keploy-packages.yml
- group: agent
  href: https://artifacts.apis.io/keploy/llms/keploy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keploy-llms.txt
- group: design
  href: https://artifacts.apis.io/keploy/conformance/keploy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keploy-conformance.yml
- group: auth
  href: https://artifacts.apis.io/keploy/conformance/keploy-conformance.yml
  title: ''
  type: Compliance
  url: conformance/keploy-conformance.yml
- group: design
  href: https://artifacts.apis.io/keploy/lifecycle/keploy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keploy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/keploy/changelog/keploy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/keploy-changelog.yml
- group: build
  href: https://artifacts.apis.io/keploy/cli/keploy-cli.yml
  title: ''
  type: CLI
  url: cli/keploy-cli.yml
- group: commercial
  href: https://artifacts.apis.io/keploy/plans/keploy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keploy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/keploy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://keploy.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/keploy
- group: start
  title: ''
  type: SignUp
  url: https://app.keploy.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keploy.io/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://keploy.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://keploy.io/docs/server/installation/
- group: other
  href: https://artifacts.apis.io/keploy/privacy/keploy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keploy-privacy-policy.yml
created: '2026-07-03'
description: Open-source, AI-native testing platform that captures real production API traffic with eBPF and replays it in CI as deterministic tests, auto-generated mocks, and production-like sandboxes with zero code changes. Publishes a first-party OpenAPI 3.0.3 for its Cloud REST API, a hosted MCP server with a 112-tool catalog, llms.txt, and a Kubernetes Proxy REST API for in-cluster recording and replay.
finops:
- has_sources: true
  method: derived
  name: Keploy Finops
  primary_unit: user
  service_category: ''
  slug: keploy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keploy.png
layout: provider
mcp_servers:
- description: ''
  name: Keploy MCP Server
  slug: mcp
modified: '2026-09-03'
name: Keploy
nav: Providers
network: true
overview: 'Keploy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including API Keys API, Apps API, Branches API, and 13 more. Tagged areas include Testing & QA, API Testing, Integration/Regression Testing, Unit Test Generation, and Contract Testing.


  The Keploy catalog on APIs.io includes 1 Spectral governance ruleset.


  Keploy''s developer surface includes engineering blog, changelog, CLI, pricing, signup flow, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Keploy Plans Pricing
  plan_count: 4
  slug: keploy-plans-pricing
- name: Keploy Price Estimates
  plan_count: 0
  slug: keploy-price-estimates
random_paper: 20
rate_limits:
- limit_count: 1
  name: Keploy Rate Limits
  slug: keploy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Keploy API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: keploy-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.43
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 66.7
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 60.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/keploy/keploy-2026-07-25T223630.png
security:
- kind: authentication
  name: Keploy Authentication
  slug: keploy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Keploy Domain Security
  slug: keploy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: keploy-generate-and-run-api-tests
  slug: keploy-generate-and-run-api-tests
  url: https://artifacts.apis.io/keploy/skills/keploy-generate-and-run-api-tests.md
- name: keploy-manage-recordings-and-mocks
  slug: keploy-manage-recordings-and-mocks
  url: https://artifacts.apis.io/keploy/skills/keploy-manage-recordings-and-mocks.md
- name: keploy-run-load-tests
  slug: keploy-run-load-tests
  url: https://artifacts.apis.io/keploy/skills/keploy-run-load-tests.md
slug: keploy
tags:
- Testing & QA
- API Testing
- Integration/Regression Testing
- Unit Test Generation
- Contract Testing
- CI/CD
- Developer Tools
- AI / Agent Tooling
- eBPF / Observability
- Test Data & Mocking
- Testing
website: https://www.keploy.io/
---
