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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: Make Agentic Access
  operation_count: 20
  slug: make-agentic-access
  summary_line: 20 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Make REST API allows using HTTP requests to access Make data and control the Make platform without opening its graphical interface. It provides endpoints for managing scenarios, connections, organ
  name: Make API
  slug: make-api
- description: The Make Custom Apps platform enables developers to create their own applications for the Make automation platform using the Apps Editor or the VS Code extension. It provides documentation for buildin
  name: Make Custom Apps
  slug: custom-apps
- description: The Make MCP Server allows AI systems such as large language models to run scenarios and manage the contents of a Make account using the Model Context Protocol (MCP) standard. It is available as a clo
  name: Make MCP Server
  slug: mcp-server
- description: Make White Label provides OEM customers with the ability to manage and administrate their own white-labeled instance of Make, including rebranding appearance, managing user access roles, creating orga
  name: Make White Label
  slug: white-label
- baseURL: https://us1.make.com/api/v2
  baseurl_source: declared
  description: The AI Agents API from Make — 1 operation(s) for ai agents.
  name: Make AI Agents API
  phrasing_intents:
  - id: listAiAgentScenarios
    intent: List AI agent scenarios
    question: Which AI agent scenarios are available?
  phrasing_ops: 1
  slug: make-ai-agents-api
- baseURL: https://us1.make.com/api/v2
  baseurl_source: declared
  description: The Scenario Execution API from Make — 5 operation(s) for scenario execution.
  name: Make Scenario Execution API
  phrasing_intents:
  - id: startScenario
    intent: Activate a scenario
    question: How do I turn on a scenario so it starts running?
  - id: stopScenario
    intent: Deactivate a scenario
    question: How do I pause a scenario that is running?
  - id: runScenario
    intent: Execute a scenario once
    question: How do I run a scenario once instead of keeping it active?
  - id: replayScenario
    intent: Replay a scenario execution
    question: How do I replay a scenario execution that already ran?
  - id: getScenarioModuleData
    intent: Inspect module data in a scenario
    question: How do I see the output of one module in a scenario?
  phrasing_ops: 5
  slug: make-scenario-execution-api
- baseURL: https://us1.make.com/api/v2
  baseurl_source: declared
  description: The Scenario Variables API from Make — 1 operation(s) for scenario variables.
  name: Make Scenario Variables API
  phrasing_intents:
  - id: listScenarioBuildVariables
    intent: List a scenario's buildtime variables
    question: Which variables are set for a scenario's build?
  - id: addScenarioBuildVariables
    intent: Add buildtime variables to a scenario
    question: Can I add new build-time variables to a scenario?
  - id: updateScenarioBuildVariables
    intent: Replace a scenario's buildtime variables
    question: How do I overwrite all build-time variables of a scenario?
  - id: deleteScenarioBuildVariable
    intent: Delete a buildtime variable from a scenario
    question: How do I remove one build-time variable from a scenario?
  phrasing_ops: 4
  slug: make-scenario-variables-api
- baseURL: https://us1.make.com/api/v2
  baseurl_source: declared
  description: The Scenarios API from Make — 6 operation(s) for scenarios.
  name: Make Scenarios API
  phrasing_intents:
  - id: listScenarios
    intent: List all scenarios
    question: Which automation scenarios do I have in Make?
  - id: createScenario
    intent: Create a new scenario
    question: How do I create a new automation scenario?
  - id: getScenario
    intent: Get a scenario's details
    question: What are the settings of a specific scenario?
  - id: updateScenario
    intent: Update a scenario
    question: Can I edit an existing scenario's settings?
  - id: deleteScenario
    intent: Delete a scenario
    question: How do I delete an automation scenario?
  - id: getScenarioTriggers
    intent: Get a scenario's trigger details
    question: Which trigger does a scenario use?
  - id: cloneScenario
    intent: Clone a scenario
    question: How do I duplicate an existing scenario?
  - id: getScenarioInterface
    intent: Get a scenario's inputs and outputs
    question: What inputs and outputs does a scenario expect?
  phrasing_ops: 10
  slug: make-scenarios-api
artifact_total: 37
collections:
- collection_type: open
  name: Make AI Agents API
  slug: open-make-ai-agents-api
- collection_type: open
  name: Make AI Agents Scenario Execution API
  slug: open-make-scenario-execution-api
- collection_type: open
  name: Make AI Agents Scenario Variables API
  slug: open-make-scenario-variables-api
- collection_type: open
  name: Make AI Agents Scenarios API
  slug: open-make-scenarios-api
- collection_type: open
  name: Make API
  slug: open-make
common:
- group: commercial
  href: https://artifacts.apis.io/make/plans/make-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/make-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/make/rate-limits/make-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/make-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/make/finops/make-finops.yml
  title: ''
  type: FinOps
  url: finops/make-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.make.com/
- group: agent
  href: https://artifacts.apis.io/make/agentic-access/make-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/make-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/make/security/make-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/make-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/make/authentication/make-authentication.yml
  title: ''
  type: Authentication
  url: authentication/make-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itsmakehq
- group: start
  title: ''
  type: Portal
  url: https://developers.make.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.make.com/api-documentation/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.make.com/en/blog
- group: start
  title: ''
  type: Login
  url: https://www.make.com/en/login
- group: start
  title: ''
  type: Signup
  url: https://www.make.com/en/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.make.com/en/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.make.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.make.com/
- group: auth
  title: ''
  type: Security
  url: https://www.make.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.make.com/en/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.make.com/en/terms-and-conditions
- group: operate
  title: ''
  type: Community
  url: https://community.make.com/
- group: learn
  title: ''
  type: Academy
  url: https://academy.make.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/integromat
- group: build
  title: ''
  type: TypeScriptSDK
  url: https://github.com/integromat/make-typescript-sdk
- group: build
  title: ''
  type: VSCodeExtension
  url: https://github.com/integromat/vscode-apps-sdk
- group: auth
  title: ''
  type: GDPR
  url: https://www.make.com/en/privacy-and-gdpr
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.make.com/llms.txt
- group: other
  href: https://artifacts.apis.io/make/privacy/make-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/make-privacy-policy.yml
created: '2026-03-03'
description: Make (formerly Integromat) is a visual scenario-based automation builder with advanced data transformation and routing logic.
features:
- 'Free: 1,000 ops/month, 15-min minimum scheduling'
- 'Core $12/mo: 10K ops, unlimited scenarios, minute scheduling'
- 'Pro $21/mo: priority execution, custom variables, log search'
- 'Teams $38/mo: team roles, shared templates'
- 'Enterprise: custom functions, advanced security, 24/7 support'
- 3,000+ pre-built apps
- Visual scenario builder with routers and filters
- Make API on Core+ at 60 req/min/org
- 'Webhook scenarios: 100 req/sec'
- Make AI Tools (formerly Make Apps Cloud)
- Make Bridge for embedded iPaaS
- Custom apps via Make App Builder
- Conditional logic (routers, filters, iterators)
- Aggregators for batched processing
- Error handlers per module
- OAuth + API tokens
finops:
- has_sources: true
  method: derived
  name: Make Finops
  primary_unit: ''
  service_category: ''
  slug: make-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/make.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.make.com over HTTP.
  name: Make MCP Server
  slug: make
modified: '2026-05-04'
name: Make
nav: Providers
network: true
overview: 'Make publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including AI Agents API, Scenario Execution API, Scenario Variables API, and 5 more. Tagged areas include Automation, Integration, iPaaS, No-Code, and Scenarios.


  The Make catalog on APIs.io includes 1 Spectral governance ruleset.


  Make''s developer surface includes authentication, developer portal, getting-started guide, engineering blog, signup flow, pricing, academy / training, and 20 more developer resources.'
plans:
- name: Make Plans Pricing
  plan_count: 0
  slug: make-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Make Rate Limits
  slug: make-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Make API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: make-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 33.5
    catalog_earned_first_party: 0.0
    catalog_gap: 81.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 55.8
    discoverability: 58.3
    operational_transparency: 33.3
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/make/make-2026-06-20T184908.png
security:
- kind: authentication
  name: Make Authentication
  slug: make-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Make Domain Security
  slug: make-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: make
tags:
- Automation
- Integration
- iPaaS
- No-Code
- Scenarios
- Workflows
- Workflow Automation
website: https://www.make.com/
---
