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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 4
  name: Precog Agentic Access
  operation_count: 62
  slug: precog-agentic-access
  summary_line: 62 operations · 35 acting · 4 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Admin API from Precog — 4 operation(s) for admin.
  name: Precog Admin API
  phrasing_intents:
  - id: create-job-overrides
    intent: Create a job override
    question: How do I override job arguments for certain k8s jobs?
  - id: get-job-overrides
    intent: Get a job override
    question: What does a particular job override contain?
  - id: replace-job-overrides
    intent: Replace a job override
    question: How do I overwrite an existing job override?
  - id: delete-job-overrides
    intent: Delete a job override
    question: How do I remove a job override?
  - id: append-applies-to
    intent: Add applicability to an override
    question: How do I make an existing override apply to more jobs?
  - id: list-job-overrides-for-domain
    intent: List job overrides for a domain
    question: Which job overrides exist for a domain?
  phrasing_ops: 6
  slug: precog-admin-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Data Model API from Precog — 1 operation(s) for data model.
  name: Precog Data Model API
  phrasing_intents:
  - id: get-data-model-relationship-candidates
    intent: Find join candidates across sources
    question: Which columns in my sources could be joined together?
  phrasing_ops: 1
  slug: precog-data-model-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Datasets API from Precog — 1 operation(s) for datasets.
  name: Precog Datasets API
  phrasing_intents:
  - id: abort-loading-for-dataset
    intent: Abort loading of a dataset
    question: How do I stop a dataset from loading in all of its loads?
  phrasing_ops: 1
  slug: precog-datasets-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Destinations API from Precog — 2 operation(s) for destinations.
  name: Precog Destinations API
  phrasing_intents:
  - id: get-destinations
    intent: List configured destinations
    question: Which destinations are configured for my data?
  - id: post-destinations
    intent: Create a destination
    question: How do I send data to a new destination?
  - id: get-destinations-destination-id
    intent: Get a destination
    question: What config does a particular destination have?
  - id: put-destinations-destination-id
    intent: Redefine an existing destination
    question: How do I change the config of a destination I already have?
  phrasing_ops: 4
  slug: precog-destinations-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Issues API from Precog — 4 operation(s) for issues.
  name: Precog Issues API
  phrasing_intents:
  - id: post-issues
    intent: Report a product issue
    question: How do I report a bug or issue in a product to engineering?
  - id: post-issues-issue-id-assets
    intent: Attach an asset to an issue
    question: How do I attach a data example or screenshot to an issue?
  - id: put-issues-issue-id-respond
    intent: Respond to an issue
    question: How do I mark an issue as responded to?
  - id: put-issues-issue-id-approve
    intent: Approve an issue resolution
    question: How does a customer accept an issue resolution?
  phrasing_ops: 4
  slug: precog-issues-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Kinds API from Precog — 3 operation(s) for kinds.
  name: Precog Kinds API
  phrasing_intents:
  - id: get-kinds-kind-id
    intent: Get a connector's configuration schema
    question: What fields does a particular kind of source expect?
  - id: get-kinds-source
    intent: List available source kinds
    question: Which kinds of sources can I connect to?
  - id: get-kinds-destination
    intent: List available destination kinds
    question: Which kinds of destinations can I write data to?
  phrasing_ops: 3
  slug: precog-kinds-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Loads API from Precog — 1 operation(s) for loads.
  name: Precog Loads API
  phrasing_intents:
  - id: getLoadsByLoadIdMetrics
    intent: Get per-dataset, per-table metrics for a load
    question: How much data landed in each table of a pipeline load?
  phrasing_ops: 1
  slug: precog-loads-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Log API from Precog — 1 operation(s) for log.
  name: Precog Log API
  phrasing_intents:
  - id: post-log
    intent: Log a message
    question: How do I send a log message to Precog?
  phrasing_ops: 1
  slug: precog-log-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Pipelines API from Precog — 18 operation(s) for pipelines.
  name: Precog Pipelines API
  phrasing_intents:
  - id: get-pipelines-pipeline-id-metadata
    intent: Get a pipeline's metadata
    question: What metadata is stored for a pipeline?
  - id: get-pipeline-id-dataset-properties
    intent: Get dataset properties in a pipeline
    question: Which dataset properties are present in a pipeline?
  - id: get-pipelines
    intent: List all pipelines
    question: Which pipelines exist in my account?
  - id: post-pipelines
    intent: Create a pipeline
    question: How do I create a new pipeline to load data into a destination?
  - id: get-pipelines-status
    intent: Get the status of all pipelines
    question: Are all my pipelines running?
  - id: get-pipelines-pipeline-id
    intent: Get one pipeline's details
    question: What are the details of a specific pipeline?
  - id: delete-pipelines-pipeline-id
    intent: Delete a pipeline
    question: How do I delete a pipeline I no longer need?
  - id: getPipelinesByPipelineIdMetrics
    intent: Get a pipeline's metrics
    question: What metrics are available for a pipeline?
  phrasing_ops: 26
  slug: precog-pipelines-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Semantic Model API from Precog — 3 operation(s) for semantic model.
  name: Precog Semantic Model API
  phrasing_intents:
  - id: post-semantic-model-generation-jobs
    intent: Generate a semantic model from a pipeline
    question: How do I generate a semantic model from a pipeline and datasets?
  - id: get-semantic-model-generation-jobs
    intent: List semantic model generation jobs
    question: Which semantic model generation jobs have I started?
  - id: get-semantic-model-generation-jobs-job-id
    intent: Get a semantic model generation job
    question: What is the current state of a semantic model job?
  - id: post-semantic-model-generation-jobs-job-id-cancel
    intent: Cancel a semantic model generation job
    question: How do I stop a semantic model job that is still running?
  phrasing_ops: 4
  slug: precog-semantic-model-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Sources API from Precog — 6 operation(s) for sources.
  name: Precog Sources API
  phrasing_intents:
  - id: get-sources
    intent: List configured data sources
    question: Which data sources are configured in Precog?
  - id: post-sources
    intent: Create a data source
    question: How do I add a new data source?
  - id: refresh-source-by-id
    intent: Refresh a data source
    question: How do I force a source to reload its data?
  - id: auth-source-by-id
    intent: Authenticate a data source
    question: How do I authenticate a source that needs credentials?
  - id: get-sources-source-id
    intent: Get a data source
    question: What config does a particular source have?
  - id: put-sources-source-id
    intent: Redefine a data source
    question: How do I change the config of an existing source?
  - id: delete-sources-source-id
    intent: Delete a data source
    question: How do I delete a source and remove its datasets from all pipelines?
  - id: delete-sources-source-id-pipelines-pipeline-id
    intent: Remove a source from one pipeline
    question: How do I remove a source's datasets from a single pipeline?
  phrasing_ops: 9
  slug: precog-sources-api
- baseURL: https://api.precog.cloud
  baseurl_source: declared
  description: The Stripe API from Precog — 2 operation(s) for stripe.
  name: Precog Stripe API
  phrasing_intents:
  - id: post-stripe-check
    intent: Check a Stripe subscription status
    question: Is a user's Stripe subscription still active?
  - id: post-stripe-session
    intent: Create a Stripe customer portal session
    question: How do I send a customer back to the Stripe customer portal?
  phrasing_ops: 2
  slug: precog-stripe-api
artifact_total: 37
collections:
- collection_type: open
  name: http-api Admin API
  slug: open-precog-admin-api
- collection_type: open
  name: http-api Admin Data Model API
  slug: open-precog-data-model-api
- collection_type: open
  name: http-api Admin Datasets API
  slug: open-precog-datasets-api
- collection_type: open
  name: http-api Admin Destinations API
  slug: open-precog-destinations-api
- collection_type: open
  name: http-api Admin Issues API
  slug: open-precog-issues-api
- collection_type: open
  name: http-api Admin Kinds API
  slug: open-precog-kinds-api
- collection_type: open
  name: http-api Admin Loads API
  slug: open-precog-loads-api
- collection_type: open
  name: http-api Admin Log API
  slug: open-precog-log-api
- collection_type: open
  name: http-api Admin Pipelines API
  slug: open-precog-pipelines-api
- collection_type: open
  name: http-api Admin Semantic Model API
  slug: open-precog-semantic-model-api
- collection_type: open
  name: http-api Admin Sources API
  slug: open-precog-sources-api
- collection_type: open
  name: http-api Admin Stripe API
  slug: open-precog-stripe-api
common:
- group: commercial
  href: https://artifacts.apis.io/precog/plans/precog-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/precog-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/precog/capabilities/precog-capability-edges.yml
  title: Precog Business Capability Map
  type: CapabilityMap
  url: capabilities/precog-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/precog/security/precog-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precog-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/precog/agentic-access/precog-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/precog-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/precog/authentication/precog-authentication.yml
  title: ''
  type: Authentication
  url: authentication/precog-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://precog.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://studio.precog.cloud/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://studio.precog.cloud/docs/
- group: start
  title: ''
  type: SignUp
  url: https://studio.precog.cloud/login
- group: commercial
  title: ''
  type: Pricing
  url: https://precog.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://precog.com/blog
- group: operate
  title: ''
  type: Support
  url: https://precog.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://precog.com/end-user-license-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://precog.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/precog
- group: agent
  href: https://artifacts.apis.io/precog/mcp/precog-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/precog-mcp.yml
- group: agent
  href: https://artifacts.apis.io/precog/well-known/precog-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/precog-well-known.yml
- group: auth
  href: https://artifacts.apis.io/precog/well-known/precog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/precog-security.txt
- group: auth
  href: https://artifacts.apis.io/precog/scopes/precog-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/precog-scopes.yml
- group: auth
  href: https://artifacts.apis.io/precog/security/precog-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/precog-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://api.precog.cloud/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/precog/security/precog-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/precog-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://precog.com/express-security
- group: design
  href: https://artifacts.apis.io/precog/conformance/precog-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precog-conformance.yml
- group: design
  href: https://artifacts.apis.io/precog/errors/precog-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/precog-problem-types.yml
- group: design
  href: https://artifacts.apis.io/precog/conventions/precog-conventions.yml
  title: ''
  type: Conventions
  url: conventions/precog-conventions.yml
- group: design
  href: https://artifacts.apis.io/precog/data-model/precog-data-model.yml
  title: ''
  type: DataModel
  url: data-model/precog-data-model.yml
- group: agent
  href: https://artifacts.apis.io/precog/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/precog/llms/precog-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precog-llms.txt
- group: other
  href: https://artifacts.apis.io/precog/overlays/precog-public-http-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/precog-public-http-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/precog/overlays/precog-admin-http-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/precog-admin-http-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/precog/overlays/precog-metadata-http-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/precog-metadata-http-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/precog/terms/precog-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/precog-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/precog/privacy/precog-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/precog-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/precog/compliance/precog-compliance.yml
  title: ''
  type: Attestations
  url: compliance/precog-compliance.yml
- group: other
  href: https://artifacts.apis.io/precog/eligibility/precog-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/precog-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/precog/ai-preferences/precog-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/precog-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/precog/data-license/precog-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/precog-data-license.yml
created: '2026-07-17'
description: Precog is an enterprise AI platform that acts as a "context engine" — turning fragmented, context-stripped data from SaaS applications and databases into live semantic layers that business users can query in natural language through AI assistants like Claude and ChatGPT. Its Intelligent Ingest builds no-code ETL pipelines from any business application into a data warehouse, detecting data relationships automatically and injecting business logic, definitions and relationships during ingestion, while its AI Assistants layer adds source tracing and SQL visibility for trustworthy answers. Precog exposes a public HTTP REST API (sources, destinations, pipelines, datasets, semantic-model generation) and an OAuth-secured Model Context Protocol (MCP) server, and was surfaced through the Techstars portfolio into the API Evangelist network.
finops:
- has_sources: true
  method: derived
  name: Precog Finops
  primary_unit: ''
  service_category: ''
  slug: precog-finops
  template: true
image: https://studio.precog.cloud/precog-logo-full.svg
json_schemas:
- name: Foundation Semantic Model
  property_count: 3
  slug: precog-foundation-semantic-model.schema
layout: provider
mcp_servers:
- description: Precog operates a hosted, OAuth 2.0-secured Model Context Protocol (MCP) server that exposes the Precog "context engine" (semantic layers over ingested business data) to AI assistants such as Claude a
  name: Precog MCP Server
  slug: precog
modified: '2026-07-20'
name: Precog
nav: Providers
network: true
overview: 'Precog publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Admin API, Data Model API, Datasets API, and 9 more. Tagged areas include Company, Data Integration, ETL, Artificial Intelligence, and Semantic Layer.


  The Precog catalog on APIs.io includes 1 Spectral governance ruleset.


  Precog''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, support, and 32 more developer resources.'
plans:
- name: Precog Plans Pricing
  plan_count: 2
  slug: precog-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Precog API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 6
    warn: 10
  slug: precog-rules
scopes:
- name: Precog Scopes
  scope_count: 3
  slug: precog-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.15
      facet: regulatory
      mean: 15.1
      score: 42.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.46
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.9
    catalog_earned_first_party: 8.0
    catalog_gap: 55.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 37.9
    contract_quality: 58.1
    developer_ergonomics: 39.0
    discoverability: 80.0
    operational_transparency: 9.5
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 8.3
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/precog/precog-2026-08-17T081331.png
security:
- kind: authentication
  name: Precog Authentication
  slug: precog-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Precog Domain Security
  slug: precog-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Precog Vulnerability Disclosure
  slug: precog-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Precog Trust Center
  slug: precog-trust-center
  summary_line: SOC 2 Type II
skill_count: 2
skills:
- name: Generate a semantic model and add context with Precog
  slug: precog-generate-semantic-model
  url: https://artifacts.apis.io/precog/skills/precog-generate-semantic-model.md
- name: Ingest a source into a data warehouse with Precog
  slug: precog-ingest-source-to-warehouse
  url: https://artifacts.apis.io/precog/skills/precog-ingest-source-to-warehouse.md
slug: precog
tags:
- Company
- Data Integration
- ETL
- Artificial Intelligence
- Semantic Layer
- MCP
- Data Pipeline
- Analytics
- Enterprise
website: https://precog.com/
---
