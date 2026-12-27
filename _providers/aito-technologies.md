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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 0
  name: Aito Technologies Agentic Access
  operation_count: 83
  slug: aito-technologies-agentic-access
  summary_line: 83 operations · 63 acting
api_count: 1
apis:
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: The data API from Aito Technologies — 7 operation(s) for data.
  name: Aito Technologies Data API
  phrasing_intents:
  - id: postApiV1DataByTable
    intent: Insert one row into a table (v1)
    question: How do I insert a single row into a table with the v1 API?
  - id: postApiV1DataByTableBatch
    intent: Insert many rows into a table (v1)
    question: How do I bulk insert rows into a table with the v1 API?
  - id: postApiV1DataByTableOptimize
    intent: Optimize a table by rewriting it (v1)
    question: How do I optimize a table by rewriting it as one segment with the v1 API?
  - id: postApiV1DataByTableFile
    intent: Start a file upload for a table (v1)
    question: How do I upload a large file of data into a table with the v1 API?
  - id: postApiV1DataByTableFileByUuid
    intent: Process a file upload for a table (v1)
    question: How do I start processing a file I uploaded to a table with the v1 API?
  - id: getApiV1DataByTableFileByUuid
    intent: Check a file upload job (v1)
    question: Has the v1 file upload job for my table finished?
  - id: delete
    intent: Delete rows with a v1 delete (legacy)
    question: How do I delete rows with the legacy v1 _delete endpoint?
  - id: modify
    intent: Modify data with the v1 modify endpoint
    question: Is there a general-purpose v1 endpoint for changing data in my Aito database?
  phrasing_ops: 18
  slug: aito-technologies-data-api
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: The query API from Aito Technologies — 15 operation(s) for query.
  name: Aito Technologies Query API
  phrasing_intents:
  - id: postApiV1JobsByQuery
    intent: Create a job for a query
    question: How do I queue a search or prediction as a job?
  - id: getApiV1Jobs
    intent: List all query jobs
    question: Which search and prediction jobs have I queued?
  - id: getApiV1JobsByUuid
    intent: Get a query job's status
    question: Has a particular job finished yet?
  - id: deleteApiV1JobsByUuid
    intent: Cancel a running query job
    question: How do I stop a search or prediction job that is still running?
  - id: getApiV1JobsByUuidResult
    intent: Get a finished job's result
    question: Where do I fetch the results of an evaluate job?
  - id: search
    intent: Search a table
    question: How do I find rows in a table that match a condition?
  - id: similarity
    intent: Find similar rows
    question: How do I find rows similar to a given example?
  - id: predict
    intent: Predict a column's values
    question: How do I predict what values a column will have for a given context?
  phrasing_ops: 26
  slug: aito-technologies-query-api
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: The schema API from Aito Technologies — 5 operation(s) for schema.
  name: Aito Technologies Schema API
  phrasing_intents:
  - id: schema
    intent: Get the provisioned database schema
    question: What tables and columns are in my database right now?
  - id: putApiV1Schema
    intent: Initialize the database with a new schema
    question: How do I load a fresh database schema with all my tables?
  - id: deleteApiV1Schema
    intent: Delete all tables and their data
    question: How do I wipe every table and its stored data from the database?
  - id: getApiV1SchemaByTable
    intent: Get a table's schema
    question: What columns and types does a specific table have?
  - id: putApiV1SchemaByTable
    intent: Add or replace a table's schema
    question: How do I add a new table to the database schema?
  - id: deleteApiV1SchemaByTable
    intent: Delete a table
    question: How do I drop a table from the database?
  - id: getApiV1SchemaByTableByColumn
    intent: Get a column's schema
    question: What type is a particular column in a table?
  - id: putApiV1SchemaByTableByColumn
    intent: Add or replace a table column's schema
    question: How do I change the schema of a column in a table?
  phrasing_ops: 22
  slug: aito-technologies-schema-api
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: The envs API from Aito Technologies — 3 operation(s) for envs.
  name: Aito Technologies Envs API
  phrasing_intents:
  - id: v2-envs-list
    intent: List database environments
    question: Which database environments exist in my Aito instance?
  - id: v2-envs-create
    intent: Branch a new database environment
    question: How do I create a new database environment from an existing one?
  - id: v2-envs-delete
    intent: Delete a database environment
    question: How do I delete a database environment?
  - id: v2-envs-promote
    intent: Promote an environment into master
    question: How do I promote a database environment into master?
  phrasing_ops: 4
  slug: aito-technologies-envs-api
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: Build and capability introspection — which core build answered, and which operators are live
  name: Aito Technologies Introspection API
  phrasing_intents:
  - id: v2-version
    intent: Get the running core build version
    question: Which release build of the core is running?
  - id: v2-ops
    intent: List the live query operators
    question: Which query operators are currently live on this build?
  phrasing_ops: 2
  slug: aito-technologies-introspection-api
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: Asynchronous jobs — submit long operations and poll for status/result
  name: Aito Technologies Jobs API
  phrasing_intents:
  - id: v2-jobs-submit
    intent: Submit a long-running query as a job
    question: How do I run a query that might take longer than the 15-minute timeout?
  - id: v2-jobs-list
    intent: List running and recent jobs
    question: Which long-running jobs are running on this server right now?
  - id: v2-jobs-status
    intent: Check a job's status
    question: Has my submitted job finished yet?
  - id: v2-jobs-cancel
    intent: Cancel a running job
    question: Can I stop a long-running job that is still running?
  - id: v2-jobs-result
    intent: Get a finished job's result
    question: Where do I get the result of a finished job?
  phrasing_ops: 5
  slug: aito-technologies-jobs-api
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: The refs API from Aito Technologies — 2 operation(s) for refs.
  name: Aito Technologies Refs API
  phrasing_intents:
  - id: v2-refs-list
    intent: List branches and releases
    question: Which branches and releases exist in my database?
  - id: v2-refs-put
    intent: Create or move a ref
    question: How do I create a new branch or release?
  - id: v2-refs-delete
    intent: Delete a branch or retire a release
    question: How do I delete a branch?
  phrasing_ops: 3
  slug: aito-technologies-refs-api
- baseURL: https://shared.aito.ai
  baseurl_source: declared
  description: The releases API from Aito Technologies — 2 operation(s) for releases.
  name: Aito Technologies Releases API
  phrasing_intents:
  - id: v2-releases-list
    intent: List published database releases
    question: Which database releases are published?
  - id: v2-releases-publish
    intent: Publish the current head as a release
    question: How do I publish the current database head as a new release?
  - id: v2-releases-retire
    intent: Retire a database release
    question: How do I retire a published release?
  phrasing_ops: 3
  slug: aito-technologies-releases-api
artifact_total: 21
collections:
- collection_type: open
  name: Aito Technologies data API
  slug: open-aito-technologies-data-api
- collection_type: open
  name: Aito Technologies data query API
  slug: open-aito-technologies-query-api
- collection_type: open
  name: Aito Technologies data schema API
  slug: open-aito-technologies-schema-api
common:
- group: commercial
  href: https://artifacts.apis.io/aito-technologies/plans/aito-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aito-technologies-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aito-technologies/capabilities/aito-technologies-capability-edges.yml
  title: Aito Technologies Business Capability Map
  type: CapabilityMap
  url: capabilities/aito-technologies-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/aito-technologies/authentication/aito-technologies-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aito-technologies-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aito-technologies/security/aito-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aito-technologies-domain-security.yml
- group: design
  href: https://artifacts.apis.io/aito-technologies/conventions/aito-technologies-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aito-technologies-conventions.yml
- group: design
  href: https://artifacts.apis.io/aito-technologies/errors/aito-technologies-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aito-technologies-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aito-technologies/lifecycle/aito-technologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aito-technologies-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://aitostatus.statuspage.io
- group: agent
  href: https://artifacts.apis.io/aito-technologies/mcp/aito-technologies-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/aito-technologies-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aito-technologies/llms/aito-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aito-technologies-llms.txt
- group: build
  href: https://artifacts.apis.io/aito-technologies/packages/aito-technologies-packages.yml
  title: ''
  type: Packages
  url: packages/aito-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/aito-technologies/packages/aito-technologies-packages.yml
  title: ''
  type: SDKs
  url: packages/aito-technologies-packages.yml
- group: build
  href: https://artifacts.apis.io/aito-technologies/cli/aito-technologies-cli.yml
  title: ''
  type: CLI
  url: cli/aito-technologies-cli.yml
- group: design
  href: https://artifacts.apis.io/aito-technologies/conformance/aito-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aito-technologies-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aito.ai/trust/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://aito.ai/trust/
- group: design
  href: https://artifacts.apis.io/aito-technologies/data-model/aito-technologies-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aito-technologies-data-model.yml
- group: other
  href: https://artifacts.apis.io/aito-technologies/overlays/aito-technologies-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aito-technologies-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/aito-technologies/agentic-access/aito-technologies-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aito-technologies-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/aito-technologies/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/aito-technologies/sandbox/aito-technologies-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aito-technologies-sandbox.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://aito.releasenotes.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aito.ai/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://aito.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://aito.ai/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://aito.ai/docs/
- group: operate
  title: ''
  type: Support
  url: https://aito.ai/join-slack/
- group: company
  title: ''
  type: Blog
  url: https://aito.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AitoDotAI
- group: commercial
  title: ''
  type: Pricing
  url: https://aito.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://console.aito.ai/account/authentication/?signUp=true
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aito.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aito.ai/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://aito.ai
- group: commercial
  href: https://artifacts.apis.io/aito-technologies/terms/aito-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aito-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aito-technologies/privacy/aito-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aito-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aito-technologies/eligibility/aito-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aito-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aito-technologies/ai-preferences/aito-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aito-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aito-technologies/data-license/aito-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aito-technologies-data-license.yml
created: '2026-07-17'
description: Aito Technologies (Aito.ai, legal entity Episto Oy of Vantaa, Finland) builds a predictive database that delivers instant, calibrated machine-learning predictions from live business data with no model training. Its REST Query API exposes a SQL-like JSON interface for prediction, recommendation, similarity search, classification, pattern matching, and statistical relation over your own tables, alongside schema and data-management endpoints. Aito powers predictive accounting (GL coding, invoice routing, fraud detection), predictive ERP, and predictive e-commerce, and is delivered as an EU-hosted cloud service (Ireland, eu-west-1) or a self-hosted Docker container. Authentication is an x-api-key header with read-only and read/write key types.
finops:
- has_sources: true
  method: derived
  name: Aito Technologies Finops
  primary_unit: subscription
  service_category: ''
  slug: aito-technologies-finops
  template: false
image: https://console.aito.ai/aito-favicon-128.png
layout: provider
modified: '2026-07-17'
name: Aito Technologies
nav: Providers
network: true
overview: 'Aito Technologies publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Data API, Query API, Schema API, and 5 more. Tagged areas include Company, Predictive Database, Machine Learning, Artificial Intelligence, and Recommendations.


  The Aito Technologies catalog on APIs.io includes 1 Spectral governance ruleset.


  Aito Technologies'' developer surface includes authentication, CLI, sandbox, changelog, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: Aito Technologies Plans Pricing
  plan_count: 7
  slug: aito-technologies-plans-pricing
- name: Aito Technologies Price Estimates
  plan_count: 0
  slug: aito-technologies-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Aito Technologies API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 8
  slug: aito-technologies-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.15
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 51.9
    developer_ergonomics: 80.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/aito-technologies/aito-technologies-2026-07-25T195452.png
security:
- kind: authentication
  name: Aito Technologies Authentication
  slug: aito-technologies-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Aito Technologies Domain Security
  slug: aito-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Predict a field value with Aito
  slug: aito-technologies-predict-a-field
  url: https://artifacts.apis.io/aito-technologies/skills/aito-technologies-predict-a-field.md
- name: Recommend items that optimize a goal with Aito
  slug: aito-technologies-recommend-items
  url: https://artifacts.apis.io/aito-technologies/skills/aito-technologies-recommend-items.md
- name: Search and pattern-match rows with Aito
  slug: aito-technologies-search-and-match
  url: https://artifacts.apis.io/aito-technologies/skills/aito-technologies-search-and-match.md
slug: aito-technologies
tags:
- Company
- Predictive Database
- Machine Learning
- Artificial Intelligence
- Recommendations
- Search
- Predictive Analytics
- Automation
- Data
website: https://aito.ai
---
