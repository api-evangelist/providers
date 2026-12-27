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
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://tester.army/api/v1
  baseurl_source: declared
  description: The Groups API from Testerarmy — 5 operation(s) for groups.
  name: Testerarmy Groups API
  phrasing_intents:
  - id: getV1Groups
    intent: List test groups in a project
    question: Which test groups exist in my project?
  - id: postV1Groups
    intent: Create a test group
    question: How do I create a new test group in a project?
  - id: getV1GroupsByGroupId
    intent: Get a test group
    question: What is the name and run mode of a test group?
  - id: patchV1GroupsByGroupId
    intent: Update a test group
    question: How do I rename a test group?
  - id: deleteV1GroupsByGroupId
    intent: Delete a test group
    question: Can I delete a test group I no longer use?
  - id: postV1GroupsByGroupIdTests
    intent: Add a test to a test group
    question: How do I put an existing test into a test group?
  - id: deleteV1GroupsByGroupIdTestsByTestId
    intent: Remove a test from a test group
    question: How do I take a test out of a test group?
  - id: postV1GroupsByGroupIdRuns
    intent: Run all tests in a test group
    question: How do I trigger every runnable test in a group?
  phrasing_ops: 8
  slug: testerarmy-groups-api
- baseURL: https://tester.army/api/v1
  baseurl_source: declared
  description: The Projects API from Testerarmy — 13 operation(s) for projects.
  name: Testerarmy Projects API
  phrasing_intents:
  - id: getV1Projects
    intent: List projects
    question: Which projects does my team have access to?
  - id: postV1Projects
    intent: Create a project
    question: How do I create a new project for my team?
  - id: getV1ProjectsByProjectId
    intent: Get a project
    question: What are the details of one project?
  - id: patchV1ProjectsByProjectId
    intent: Update a project
    question: Can I rename a project or change its URL?
  - id: deleteV1ProjectsByProjectId
    intent: Delete a project
    question: How do I delete a project and everything in it?
  - id: postV1ProjectsByProjectIdPullRequestRuns
    intent: Trigger a dynamic PR run
    question: How do I kick off the dynamic pull request agent from CI?
  - id: getV1ProjectsByProjectIdEnvironments
    intent: List a project's environments
    question: What environments exist for my project?
  - id: postV1ProjectsByProjectIdEnvironments
    intent: Create a static project environment
    question: How do I add a static environment with a stable HTTPS URL?
  phrasing_ops: 20
  slug: testerarmy-projects-api
- baseURL: https://tester.army/api/v1
  baseurl_source: declared
  description: The Test Runs API from Testerarmy — 5 operation(s) for test runs.
  name: Testerarmy Test Runs API
  phrasing_intents:
  - id: getV1Runs
    intent: List test runs
    question: Which browser tests have run on my team's site recently?
  - id: getV1RunsById
    intent: Check a test run's status
    question: Has my browser test run finished yet?
  - id: postV1RunsByIdCancel
    intent: Cancel a test run
    question: How do I stop a browser test run that's still queued?
  - id: postV1BatchesByBatchIdCancel
    intent: Cancel all runs in a batch
    question: Can I cancel every test run in a group-run batch at once?
  - id: postV1BatchesByBatchIdRerun
    intent: Re-run a batch of tests
    question: How do I re-run all the tests from a batch that failed?
  phrasing_ops: 5
  slug: testerarmy-test-runs-api
- baseURL: https://tester.army/api/v1
  baseurl_source: declared
  description: The Tests API from Testerarmy — 3 operation(s) for tests.
  name: Testerarmy Tests API
  phrasing_intents:
  - id: getV1Tests
    intent: List a project's tests
    question: Which tests are defined in my project?
  - id: postV1Tests
    intent: Create a test
    question: How do I define a new automated test for a project?
  - id: getV1TestsByTestId
    intent: Get a test definition
    question: What steps and settings does a particular test have?
  - id: patchV1TestsByTestId
    intent: Update a test
    question: Can I change the steps of an existing test?
  - id: deleteV1TestsByTestId
    intent: Delete a test
    question: How do I remove a test I no longer need?
  - id: postV1TestsByTestIdRuns
    intent: Trigger a test run
    question: How do I run a saved test remotely with an API key?
  phrasing_ops: 6
  slug: testerarmy-tests-api
- baseURL: https://tester.army/api/v1
  baseurl_source: declared
  description: The Webhooks API from Testerarmy — 2 operation(s) for webhooks.
  name: Testerarmy Webhooks API
  phrasing_intents:
  - id: postV1WebhookByWebhookIdBySecret
    intent: Trigger a project webhook
    question: How do I trigger a project's webhook from a deployment?
  - id: postV1GroupsWebhookByWebhookIdBySecret
    intent: Trigger all tests in a group
    question: How do I kick off every runnable test in a group from a signed URL?
  phrasing_ops: 2
  slug: testerarmy-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Testerarmy Webhooks
  slug: testerarmy-webhooks
collections:
- collection_type: open
  name: TestArmy Groups API
  slug: open-testerarmy-groups-api
- collection_type: open
  name: TestArmy Groups Projects API
  slug: open-testerarmy-projects-api
- collection_type: open
  name: TestArmy Groups Test Runs API
  slug: open-testerarmy-test-runs-api
- collection_type: open
  name: TestArmy Groups Tests API
  slug: open-testerarmy-tests-api
- collection_type: open
  name: TestArmy Groups Webhooks API
  slug: open-testerarmy-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/testerarmy/plans/testerarmy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testerarmy-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://tester.army/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/testerarmy/capabilities/testerarmy-capability-edges.yml
  title: Testerarmy Business Capability Map
  type: CapabilityMap
  url: capabilities/testerarmy-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.tester.army/
- group: other
  href: https://artifacts.apis.io/testerarmy/overlays/testerarmy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/testerarmy-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/testerarmy/security/testerarmy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testerarmy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/testerarmy/authentication/testerarmy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/testerarmy-authentication.yml
- group: design
  href: https://artifacts.apis.io/testerarmy/errors/testerarmy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/testerarmy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/testerarmy/lifecycle/testerarmy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/testerarmy-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/testerarmy/conventions/testerarmy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/testerarmy-conventions.yml
- group: design
  href: https://artifacts.apis.io/testerarmy/conformance/testerarmy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/testerarmy-conformance.yml
- group: design
  href: https://artifacts.apis.io/testerarmy/data-model/testerarmy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/testerarmy-data-model.yml
- group: agent
  href: https://artifacts.apis.io/testerarmy/mcp/testerarmy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/testerarmy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/testerarmy/well-known/testerarmy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/testerarmy-well-known.yml
- group: build
  href: https://artifacts.apis.io/testerarmy/packages/testerarmy-packages.yml
  title: ''
  type: Packages
  url: packages/testerarmy-packages.yml
- group: build
  href: https://artifacts.apis.io/testerarmy/packages/testerarmy-packages.yml
  title: ''
  type: SDKs
  url: packages/testerarmy-packages.yml
- group: build
  href: https://artifacts.apis.io/testerarmy/cli/testerarmy-cli.yml
  title: ''
  type: CLI
  url: cli/testerarmy-cli.yml
- group: start
  href: https://artifacts.apis.io/testerarmy/sandbox/testerarmy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/testerarmy-sandbox.yml
- group: design
  href: https://artifacts.apis.io/testerarmy/asyncapi/testerarmy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/testerarmy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/testerarmy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/testerarmy/llms/testerarmy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/testerarmy-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tester.army/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tester.army/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tester.army/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tester.army/get-started/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://tester.army/pricing
- group: company
  title: ''
  type: Blog
  url: https://tester.army/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tester-army
- group: operate
  title: ''
  type: Support
  url: https://tester.army/discord
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tester.army/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tester.army/privacy
- group: commercial
  href: https://artifacts.apis.io/testerarmy/terms/testerarmy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/testerarmy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/testerarmy/privacy/testerarmy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/testerarmy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/testerarmy/eligibility/testerarmy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/testerarmy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/testerarmy/ai-preferences/testerarmy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/testerarmy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/testerarmy/data-license/testerarmy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/testerarmy-data-license.yml
created: '2026-07-17'
description: TesterArmy is an AI-powered QA testing platform (Y Combinator, batch P26) whose browser and mobile agents test web and mobile apps like a real user - navigating pages, filling forms, handling login, OAuth and OTP flows, and catching broken flows, rendering bugs and confusing UX. You describe tests in plain English and the agent runs them in the TesterArmy cloud (or locally), on every GitHub pull request or on a schedule, returning screenshots, recordings and actionable bug reports. It exposes a public REST API (bearer API-key auth), a first-party CLI (testerarmy / ta), inbound trigger webhooks, and mobile app upload and testing.
finops:
- has_sources: true
  method: derived
  name: Testerarmy Finops
  primary_unit: subscription
  service_category: ''
  slug: testerarmy-finops
  template: false
image: https://tester.army/logo.png
layout: provider
mcp_servers:
- description: Official hosted MCP server for TesterArmy documentation (Claude Code, Cursor, etc.). It serves docs/search; it is not a wrapper of the REST API.
  name: Testerarmy MCP Server
  slug: testerarmy-docs
modified: '2026-10-06'
name: Testerarmy
nav: Providers
network: true
overview: 'Testerarmy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Groups API, Projects API, Test Runs API, and 2 more. Tagged areas include Company, QA, Software Testing, Browser Automation, and AI Agents.


  The Testerarmy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Testerarmy''s developer surface includes authentication, CLI, sandbox, documentation, API reference, getting-started guide, pricing, and 29 more developer resources.'
plans:
- name: Testerarmy Plans Pricing
  plan_count: 4
  slug: testerarmy-plans-pricing
- name: Testerarmy Price Estimates
  plan_count: 0
  slug: testerarmy-price-estimates
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Testerarmy API Rules
  rule_count: 64
  severity_counts:
    error: 53
    hint: 0
    info: 5
    warn: 6
  slug: testerarmy-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.31
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 58.9
    developer_ergonomics: 85.3
    discoverability: 71.7
    operational_transparency: 11.9
  previous_composite: 57.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/testerarmy/testerarmy-2026-08-17T082329.png
security:
- kind: authentication
  name: Testerarmy Authentication
  slug: testerarmy-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Testerarmy Domain Security
  slug: testerarmy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: testerarmy-cli
  slug: testerarmy-cli
  url: https://artifacts.apis.io/testerarmy/skills/testerarmy-cli.md
- name: testerarmy-create-and-run-test
  slug: testerarmy-create-and-run-test
  url: https://artifacts.apis.io/testerarmy/skills/testerarmy-create-and-run-test.md
- name: testerarmy-pull-request-run
  slug: testerarmy-pull-request-run
  url: https://artifacts.apis.io/testerarmy/skills/testerarmy-pull-request-run.md
slug: testerarmy
tags:
- Company
- QA
- Software Testing
- Browser Automation
- AI Agents
- Developer Tools
- CI/CD
- End-to-End Testing
- Mobile Testing
website: https://www.tester.army/
---
