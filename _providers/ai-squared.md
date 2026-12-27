---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 34.8
  scored_at: '2026-12-26'
api_count: 30
apis:
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The Catalogs API from AI Squared — 2 operation(s) for catalogs.
  name: AI Squared Catalogs API
  phrasing_intents:
  - id: createCatalog
    intent: Create a data catalog
    question: How do I create a new catalog to organize my data?
  - id: updateCatalog
    intent: Update a data catalog
    question: How do I rename or change an existing catalog?
  phrasing_ops: 2
  slug: ai-squared-catalogs-api
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The Connector Definitions API from AI Squared — 3 operation(s) for connector definitions.
  name: AI Squared Connector Definitions API
  phrasing_intents:
  - id: postApiV1ConnectorDefinitionsCheckConnection
    intent: Test a connector definition's connection
    question: How do I test that a connector definition can actually connect?
  - id: getApiV1ConnectorDefinitionsByConnectorName
    intent: Get a connector definition by name
    question: What does a specific connector definition contain?
  - id: getApiV1ConnectorDefinitions
    intent: List connector definitions in a category
    question: Which connectors of a given category are available?
  phrasing_ops: 3
  slug: ai-squared-connector-definitions-api
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The Connectors API from AI Squared — 4 operation(s) for connectors.
  name: AI Squared Connectors API
  phrasing_intents:
  - id: postApiV1Connectors
    intent: Create a data connector
    question: How do I add a new data connector?
  - id: getApiV1Connectors
    intent: List data connectors
    question: Which data connectors exist in a given category?
  - id: deleteApiV1ConnectorsById
    intent: Delete a data connector
    question: How do I remove a data connector?
  - id: getApiV1ConnectorsById
    intent: Get a data connector
    question: What are the details of one connector?
  - id: putApiV1ConnectorsById
    intent: Update a data connector
    question: How do I change a connector's settings?
  - id: getApiV1ConnectorsByIdDiscover
    intent: Refresh a connector's catalog
    question: How do I refresh the catalog a connector discovers?
  - id: postApiV1ConnectorsByIdQuerySource
    intent: Query a connector's source data
    question: How do I run a SQL query against a connector's source?
  phrasing_ops: 7
  slug: ai-squared-connectors-api
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The Models API from AI Squared — 2 operation(s) for models.
  name: AI Squared Models API
  phrasing_intents:
  - id: postApiV1Models
    intent: Create an AI model
    question: How do I create a new AI model?
  - id: getApiV1Models
    intent: List AI models
    question: Which AI models are available to me?
  - id: deleteApiV1ModelsById
    intent: Delete an AI model
    question: How do I delete an AI model?
  - id: getApiV1ModelsById
    intent: Get an AI model
    question: What are the details of one model?
  - id: putApiV1ModelsById
    intent: Update an AI model
    question: How do I change an existing model's settings?
  phrasing_ops: 5
  slug: ai-squared-models-api
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The SyncRecords API from AI Squared — 1 operation(s) for syncrecords.
  name: AI Squared Sync Records API
  phrasing_intents:
  - id: getSyncRecords
    intent: List records of a sync run
    question: Which records were processed in a particular sync run?
  phrasing_ops: 1
  slug: ai-squared-syncrecords-api
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The SyncRun API from AI Squared — 1 operation(s) for syncrun.
  name: AI Squared Sync Run API
  phrasing_intents:
  - id: getSyncRun
    intent: Get a sync run
    question: How do I see the status of one sync run?
  phrasing_ops: 1
  slug: ai-squared-syncrun-api
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The SyncRuns API from AI Squared — 1 operation(s) for syncruns.
  name: AI Squared Sync Runs API
  phrasing_intents:
  - id: getSyncRuns
    intent: List runs of a sync
    question: What runs have been run on a particular sync?
  phrasing_ops: 1
  slug: ai-squared-syncruns-api
- baseURL: https://api.squared.ai/api/v1/
  baseurl_source: declared
  description: The Syncs API from AI Squared — 6 operation(s) for syncs.
  name: AI Squared Syncs API
  phrasing_intents:
  - id: createSync
    intent: Create a sync operation
    question: How do I set up a new sync operation?
  - id: listSyncs
    intent: List sync operations
    question: Which sync operations have been run on my account?
  - id: deleteSync
    intent: Delete a sync operation
    question: How do I delete a sync operation?
  - id: showSync
    intent: Get a sync operation
    question: What are the details of one sync operation?
  - id: updateSync
    intent: Update a sync operation
    question: Can I change the settings of an existing sync operation?
  - id: cancelSyncTrigger
    intent: Cancel a manual sync trigger
    question: How do I cancel a manual sync trigger?
  - id: manualSyncTrigger
    intent: Trigger a manual sync
    question: How do I kick off a manual sync right now?
  - id: getConfigurations
    intent: Get sync configurations
    question: What configurations are available for my syncs?
  phrasing_ops: 9
  slug: ai-squared-syncs-api
artifact_total: 20
common:
- group: company
  title: ''
  type: Website
  url: https://aisquared.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.squared.ai/home/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.squared.ai/home/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.squared.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.squared.ai/getting-started/introduction
- group: operate
  title: ''
  type: Support
  url: https://docs.squared.ai/open-source/community-support/overview
- group: company
  title: ''
  type: Blog
  url: https://aisquared.ai/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://aisquared.ai/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Multiwoven
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AISquaredInc
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Multiwoven/multiwoven
- group: commercial
  title: ''
  type: Pricing
  url: https://aisquared.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.squared.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aisquared.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisquared.ai/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://docs.squared.ai/deployment-and-security/security-and-compliance/overview
- group: auth
  title: ''
  type: Compliance
  url: https://docs.squared.ai/deployment-and-security/security-and-compliance/overview
- group: docs
  href: https://artifacts.apis.io/ai-squared/openapi/_original/ai-squared-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ai-squared-openapi.yml
- group: agent
  href: https://artifacts.apis.io/ai-squared/llms/ai-squared-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-squared-llms.txt
- group: agent
  href: https://artifacts.apis.io/ai-squared/mcp/ai-squared-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ai-squared-mcp.yml
- group: build
  href: https://artifacts.apis.io/ai-squared/mcp/ai-squared-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ai-squared-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/ai-squared/a2a/ai-squared-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ai-squared-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ai-squared/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ai-squared/packages/ai-squared-packages.yml
  title: ''
  type: Packages
  url: packages/ai-squared-packages.yml
- group: build
  href: https://artifacts.apis.io/ai-squared/packages/ai-squared-packages.yml
  title: ''
  type: SDKs
  url: packages/ai-squared-packages.yml
- group: agent
  href: https://artifacts.apis.io/ai-squared/well-known/ai-squared-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai-squared-well-known.yml
- group: design
  href: https://artifacts.apis.io/ai-squared/conventions/ai-squared-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ai-squared-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ai-squared/rate-limits/ai-squared-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ai-squared-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ai-squared/plans/ai-squared-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ai-squared-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/ai-squared/authentication/ai-squared-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ai-squared-authentication.yml
- group: design
  href: https://artifacts.apis.io/ai-squared/errors/ai-squared-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ai-squared-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ai-squared/lifecycle/ai-squared-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ai-squared-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ai-squared/changelog/ai-squared-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ai-squared-changelog.yml
- group: design
  href: https://artifacts.apis.io/ai-squared/conformance/ai-squared-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ai-squared-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ai-squared/security/ai-squared-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-squared-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ai-squared/security/ai-squared-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-squared-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ai-squared/data-model/ai-squared-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ai-squared-data-model.yml
- group: other
  href: https://artifacts.apis.io/ai-squared/overlays/ai-squared-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ai-squared-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ai-squared/components/ai-squared-components.yml
  title: ''
  type: Components
  url: components/ai-squared-components.yml
- group: commercial
  href: https://artifacts.apis.io/ai-squared/terms/ai-squared-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-squared-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-squared/privacy/ai-squared-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-squared-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-squared/compliance/ai-squared-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ai-squared-compliance.yml
- group: other
  href: https://artifacts.apis.io/ai-squared/eligibility/ai-squared-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-squared-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ai-squared/data-license/ai-squared-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ai-squared-data-license.yml
created: '2026-09-13'
description: AI Squared is an enterprise data-and-AI integration platform that connects data sources (Snowflake, BigQuery, Databricks, Redshift, PostgreSQL, S3, Salesforce and more) to AI/ML model endpoints (OpenAI, Anthropic, Google Vertex, AWS Bedrock, SageMaker, WatsonX) and then pushes the resulting insights back into the business applications where work happens. The company acquired Multiwoven, the open-source Reverse ETL / composable CDP project, in 2024 and now develops it as the open core of the platform under AGPL-3.0. Its public REST API at api.squared.ai covers connectors, connector definitions, models, catalogs, syncs, sync runs and sync records, authenticated with a JWT bearer token. AI Squared is SOC 2 Type II certified and ships SaaS, cloud, on-premise and air-gapped federal deployments.
finops:
- has_sources: true
  method: derived
  name: AI Squared Finops
  primary_unit: ''
  service_category: ''
  slug: ai-squared-finops
  template: true
image: https://i0.wp.com/aisquared.ai/wp-content/uploads/2026/06/screenshot.png
layout: provider
mcp_servers:
- description: An anonymous, read-mostly MCP server over the AI Squared documentation corpus, advertised by AI Squared at /.well-known/mcp.json on its own documentation host. It exposes documentation search, a read-
  name: AI Squared Documentation MCP Server
  slug: ai-squared-documentation-mcp-server
modified: '2026-09-16'
name: AI Squared
nav: Providers
network: true
overview: 'AI Squared publishes 30 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Catalogs API, Connector Definitions API, Connectors API, and 5 more. Tagged areas include Data Integration, Reverse ETL, Artificial Intelligence, Machine Learning, and Customer Data Platform.


  The AI Squared catalog on APIs.io includes 1 Spectral governance ruleset.


  AI Squared''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: AI Squared Plans Pricing
  plan_count: 3
  slug: ai-squared-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 2
  name: AI Squared Rate Limits
  slug: ai-squared-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: AI Squared API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 3
  slug: ai-squared-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.23
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 47.6
  previous_composite: 60.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ai-squared/ai-squared-2026-10-11T093218.png
security:
- kind: authentication
  name: AI Squared Authentication
  slug: ai-squared-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AI Squared Domain Security
  slug: ai-squared-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Squared Vulnerability Disclosure
  slug: ai-squared-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: AI Squared Trust Center
  slug: ai-squared-trust-center
  summary_line: SOC 2 Type II, HIPAA, CCPA
skill_count: 3
skills:
- name: ai-squared-build-a-sync
  slug: ai-squared-build-a-sync
  url: https://artifacts.apis.io/ai-squared/skills/ai-squared-build-a-sync.md
- name: Multiwoven
  slug: ai-squared-multiwoven-provider-published-skill
  url: https://artifacts.apis.io/ai-squared/skills/ai-squared-multiwoven-provider-published-skill.md
- name: ai-squared-operate-a-sync
  slug: ai-squared-operate-a-sync
  url: https://artifacts.apis.io/ai-squared/skills/ai-squared-operate-a-sync.md
slug: ai-squared
tags:
- Data Integration
- Reverse ETL
- Artificial Intelligence
- Machine Learning
- Customer Data Platform
- Data Activation
- Workflow Automation
- Open Source
- MCP
- Enterprise
- A2A
website: https://aisquared.ai/
---
