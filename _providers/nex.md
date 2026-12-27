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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 36.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Nex Agentic Access
  operation_count: 61
  slug: nex-agentic-access
  summary_line: 61 operations · 34 acting
api_count: 1
apis:
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The AI Lists API from Nex — 2 operation(s) for ai lists.
  name: Nex AI Lists API
  phrasing_intents:
  - id: createAIListJob
    intent: Generate a list with the AI
    question: Can the AI search my workspace and make a list of records from a natural language query?
  - id: getAIListJob
    intent: Get an AI list job's results
    question: Has my AI list finished generating?
  phrasing_ops: 2
  slug: nex-ai-lists-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Compounding API from Nex — 2 operation(s) for compounding.
  name: Nex Compounding API
  phrasing_intents:
  - id: triggerCompoundingJob
    intent: Run a compounding intelligence job
    question: How do I run compounding intelligence pipelines right after onboarding?
  - id: getCompoundingJobStatus
    intent: Check a compounding job's status
    question: Has my compounding job finished yet?
  phrasing_ops: 2
  slug: nex-compounding-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Context API from Nex — 3 operation(s) for context.
  name: Nex Context API
  phrasing_intents:
  - id: addContext
    intent: Add unstructured context text to a workspace
    question: How do I add context about a person or company to my Nex workspace?
  - id: queryContext
    intent: Ask the AI a question about workspace context
    question: Can I ask the AI about a specific company in my workspace?
  - id: getArtifact
    intent: Check the status of a context processing artifact
    question: How do I see the results of context text I submitted earlier?
  phrasing_ops: 3
  slug: nex-context-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Graph API from Nex — 1 operation(s) for graph.
  name: Nex Graph API
  phrasing_intents:
  - id: getGraph
    intent: Get the knowledge graph
    question: What does my workspace's knowledge graph contain?
  phrasing_ops: 1
  slug: nex-graph-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Insights API from Nex — 2 operation(s) for insights.
  name: Nex Insights API
  phrasing_intents:
  - id: getInsights
    intent: Get workspace insights
    question: What insights are available for my workspace right now?
  - id: streamInsights
    intent: Stream real-time insights
    question: How do I get live insights as they arrive?
  phrasing_ops: 2
  slug: nex-insights-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Integrations API from Nex — 4 operation(s) for integrations.
  name: Nex Integrations API
  phrasing_intents:
  - id: listIntegrations
    intent: List connected integrations
    question: Which third-party integrations are connected to my workspace?
  - id: startIntegrationConnect
    intent: Start connecting an integration
    question: How do I connect a new integration to my workspace?
  - id: getConnectStatus
    intent: Poll the status of an in-progress OAuth connection
    question: Has my OAuth connection finished yet?
  - id: disconnectIntegration
    intent: Disconnect an active integration connection
    question: How do I disconnect a connected integration?
  phrasing_ops: 4
  slug: nex-integrations-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Lists API from Nex — 4 operation(s) for lists.
  name: Nex Lists API
  phrasing_intents:
  - id: upsertListMember
    intent: Add or update a record on a list
    question: How do I add a record to a list, creating it if it doesn't exist?
  - id: addListMember
    intent: Add a record to a list
    question: How do I add an existing record to a list?
  - id: getList
    intent: Get a list definition
    question: How do I look up a list's definition by its ID?
  - id: deleteList
    intent: Delete a list definition
    question: How do I permanently delete a list definition?
  - id: getListRecords
    intent: List records in a list
    question: Which records belong to a specific list?
  - id: updateListRecord
    intent: Update a record's list-specific attributes
    question: How do I change the list-specific attributes of a record already on a list?
  - id: removeRecordFromList
    intent: Remove a record from a list
    question: How do I take a record off a list without deleting the record?
  - id: listObjectLists
    intent: List lists for an object type
    question: Which lists exist for a given object type?
  phrasing_ops: 9
  slug: nex-lists-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Notes API from Nex — 2 operation(s) for notes.
  name: Nex Notes API
  phrasing_intents:
  - id: createNote
    intent: Add a note
    question: How do I add a note to a record?
  - id: listNotes
    intent: List notes
    question: Which notes have been added to a record?
  - id: getNote
    intent: Get a note
    question: What does a specific note say?
  - id: updateNote
    intent: Edit a note
    question: Can I change the title or content of an existing note?
  - id: deleteNote
    intent: Archive a note
    question: How do I archive a note?
  phrasing_ops: 5
  slug: nex-notes-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Notifications API from Nex — 4 operation(s) for notifications.
  name: Nex Notifications API
  phrasing_intents:
  - id: getNotificationFeed
    intent: Read recent context alerts
    question: What context alerts has the server generated recently?
  - id: getNotificationPreferences
    intent: Get notification preferences
    question: What polling frequency and digest settings do my notifications use?
  - id: updateNotificationPreferences
    intent: Update notification preferences
    question: How do I change how often notifications are polled?
  - id: listCustomNotificationRules
    intent: List custom AI notification rules
    question: What custom AI notification rules have I set up?
  - id: createCustomNotificationRule
    intent: Create a custom AI notification rule
    question: How do I get an AI rule that notifies me about a specific event?
  - id: getCustomNotificationRule
    intent: Get a custom notification rule
    question: What does a specific custom notification rule do?
  - id: deleteCustomNotificationRule
    intent: Delete a custom notification rule
    question: How do I remove a custom AI notification rule?
  phrasing_ops: 7
  slug: nex-notifications-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Objects API from Nex — 1 operation(s) for objects.
  name: Nex Objects API
  phrasing_intents:
  - id: listObjects
    intent: List the objects in the workspace
    question: What entity definitions exist in my workspace?
  phrasing_ops: 1
  slug: nex-objects-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Records API from Nex — 3 operation(s) for records.
  name: Nex Records API
  phrasing_intents:
  - id: upsertRecord
    intent: Create or update a record by matching attribute
    question: How do I create a person record or update an existing one by email?
  - id: createRecord
    intent: Create a record for an object type
    question: How do I add a new company record to Nex?
  - id: listRecords
    intent: List records of an object type
    question: How do I list all the people records?
  - id: getRecord
    intent: Get a record by ID
    question: How do I fetch a single record by its ID?
  - id: updateRecord
    intent: Update an existing record
    question: How do I change the email on an existing record?
  - id: deleteRecord
    intent: Delete a record permanently
    question: How do I permanently delete a record and all its data?
  phrasing_ops: 6
  slug: nex-records-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Relationships API from Nex — 4 operation(s) for relationships.
  name: Nex Relationships API
  phrasing_intents:
  - id: createRelationshipDefinition
    intent: Define a relationship between two entity types
    question: How do I define a relationship between two object types?
  - id: listRelationshipDefinitions
    intent: List relationship definitions
    question: What relationship types are defined in my workspace?
  - id: deleteRelationshipDefinition
    intent: Delete a relationship definition
    question: How do I remove a relationship type I no longer need?
  - id: createRelationshipInstance
    intent: Link two records with a relationship
    question: How do I link two records together with a relationship?
  - id: deleteRelationshipInstance
    intent: Unlink two records
    question: How do I unlink two records that are related?
  phrasing_ops: 5
  slug: nex-relationships-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Schema API from Nex — 4 operation(s) for schema.
  name: Nex Schema API
  phrasing_intents:
  - id: createObjectDefinition
    intent: Create an object definition
    question: How do I define a new entity type in my Nex workspace?
  - id: getObjectDefinition
    intent: Get an object definition
    question: What attributes does a given object definition have?
  - id: updateObjectDefinition
    intent: Update an object definition
    question: Can I rename an existing object definition?
  - id: deleteObjectDefinition
    intent: Delete an object definition
    question: How do I remove an entity type and all its data?
  - id: createAttributeDefinition
    intent: Add an attribute to an object definition
    question: How do I add a new field to an existing entity type?
  - id: updateAttributeDefinition
    intent: Update an attribute definition
    question: Can I change the label or options of an existing attribute?
  - id: deleteAttributeDefinition
    intent: Delete an attribute from an object definition
    question: How do I remove a field from an entity type?
  phrasing_ops: 7
  slug: nex-schema-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Search API from Nex — 1 operation(s) for search.
  name: Nex Search API
  phrasing_intents:
  - id: searchRecords
    intent: Search all records in the workspace
    question: How do I find people, companies and other records across my whole workspace?
  phrasing_ops: 1
  slug: nex-search-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Tasks API from Nex — 2 operation(s) for tasks.
  name: Nex Tasks API
  phrasing_intents:
  - id: createTask
    intent: Create a task
    question: How do I create a new task?
  - id: listTasks
    intent: List tasks
    question: How do I list all my tasks?
  - id: getTask
    intent: Get a task
    question: How do I view one task's details?
  - id: updateTask
    intent: Update a task
    question: How do I mark a task complete?
  - id: deleteTask
    intent: Archive a task
    question: How do I archive a task?
  phrasing_ops: 5
  slug: nex-tasks-api
- baseURL: https://app.nex.ai/api/developers
  baseurl_source: declared
  description: The Timeline API from Nex — 1 operation(s) for timeline.
  name: Nex Timeline API
  phrasing_intents:
  - id: getRecordTimeline
    intent: Get a record's activity timeline
    question: What tasks, notes and attribute changes happened on a record?
  phrasing_ops: 1
  slug: nex-timeline-api
artifact_total: 44
collections:
- collection_type: open
  name: Nex Developer AI Lists API
  slug: open-nex-ai-lists-api
- collection_type: open
  name: Nex Developer AI Lists Compounding API
  slug: open-nex-compounding-api
- collection_type: open
  name: Nex Developer AI Lists Context API
  slug: open-nex-context-api
- collection_type: open
  name: Nex Developer AI Lists Graph API
  slug: open-nex-graph-api
- collection_type: open
  name: Nex Developer AI Lists Insights API
  slug: open-nex-insights-api
- collection_type: open
  name: Nex Developer AI Lists Integrations API
  slug: open-nex-integrations-api
- collection_type: open
  name: Nex Developer AI Lists API
  slug: open-nex-lists-api
- collection_type: open
  name: Nex Developer AI Lists Notes API
  slug: open-nex-notes-api
- collection_type: open
  name: Nex Developer AI Lists Notifications API
  slug: open-nex-notifications-api
- collection_type: open
  name: Nex Developer AI Lists Objects API
  slug: open-nex-objects-api
- collection_type: open
  name: Nex Developer AI Lists Records API
  slug: open-nex-records-api
- collection_type: open
  name: Nex Developer AI Lists Relationships API
  slug: open-nex-relationships-api
- collection_type: open
  name: Nex Developer AI Lists Schema API
  slug: open-nex-schema-api
- collection_type: open
  name: Nex Developer AI Lists Search API
  slug: open-nex-search-api
- collection_type: open
  name: Nex Developer AI Lists Tasks API
  slug: open-nex-tasks-api
- collection_type: open
  name: Nex Developer AI Lists Timeline API
  slug: open-nex-timeline-api
common:
- group: commercial
  href: https://artifacts.apis.io/nex/plans/nex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nex-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/nex/capabilities/nex-capability-edges.yml
  title: Nex Business Capability Map
  type: CapabilityMap
  url: capabilities/nex-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nex/overlays/nex-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nex-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nex.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nex.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nex.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nex.ai
- group: company
  title: ''
  type: Website
  url: https://nex.ai
- group: company
  title: ''
  type: Blog
  url: https://nex.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://nex.ai/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nex-crm
- group: commercial
  title: ''
  type: Pricing
  url: https://nex.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.nex.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nex.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nex.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/nex/llms/nex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nex-llms.txt
- group: auth
  href: https://artifacts.apis.io/nex/authentication/nex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nex-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nex/scopes/nex-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nex-scopes.yml
- group: agent
  href: https://artifacts.apis.io/nex/mcp/nex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nex-mcp.yml
- group: build
  href: https://artifacts.apis.io/nex/cli/nex-cli.yml
  title: ''
  type: CLI
  url: cli/nex-cli.yml
- group: build
  href: https://artifacts.apis.io/nex/packages/nex-packages.yml
  title: ''
  type: Packages
  url: packages/nex-packages.yml
- group: design
  href: https://artifacts.apis.io/nex/errors/nex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nex/conventions/nex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nex-conventions.yml
- group: design
  href: https://artifacts.apis.io/nex/data-model/nex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nex-data-model.yml
- group: design
  href: https://artifacts.apis.io/nex/conformance/nex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nex-conformance.yml
- group: design
  href: https://artifacts.apis.io/nex/lifecycle/nex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nex-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nex/agentic-access/nex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nex/security/nex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nex-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nex/terms/nex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nex/privacy/nex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nex-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nex/eligibility/nex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nex/data-license/nex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nex-data-license.yml
created: '2026-07-17'
description: 'Nex is the workflow execution and context layer for AI-native business operations — where AI workflows become reliable business software. It builds a unified context graph from a company''s connected tools (email, calendar, Slack, and CRMs like HubSpot, Salesforce, and Attio) plus ingested unstructured context, then grounds AI agents in that shared organizational memory. The Nex Developer API is a REST API over the context graph: define object types and attributes, create records and typed relationships, group them into lists, attach tasks and notes, read record timelines, ingest context, ask grounded natural-language questions, stream AI-derived insights over SSE, run full-text search, and trigger compounding intelligence jobs. Authentication is via scoped API keys, and organizational context is also exposed to agents through a first-party Model Context Protocol (MCP) server shipped as the nex CLI.'
finops:
- has_sources: true
  method: derived
  name: Nex Finops
  primary_unit: subscription
  service_category: ''
  slug: nex-finops
  template: false
image: https://raw.githubusercontent.com/nex-crm/docs/main/logo/nex-logo-light.svg
layout: provider
mcp_servers:
- description: Nex ships its context/memory surface to AI agents as a Model Context Protocol (MCP) server delivered through the `nex` CLI ("organizational context & memory for AI agents via MCP"). It connects email,
  name: Nex MCP Server
  slug: nex
modified: '2026-07-20'
name: Nex
nav: Providers
network: true
overview: 'Nex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including AI Lists API, Compounding API, Context API, and 13 more. Tagged areas include Company, AI Agents, Knowledge Graph, Context, and Memory.


  The Nex catalog on APIs.io includes 1 Spectral governance ruleset.


  Nex''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Nex Plans Pricing
  plan_count: 2
  slug: nex-plans-pricing
- name: Nex Price Estimates
  plan_count: 0
  slug: nex-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Nex API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 8
  slug: nex-rules
scopes:
- name: Nex Scopes
  scope_count: 18
  slug: nex-scopes
  summary_line: 18 scopes
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.44
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 58.7
    developer_ergonomics: 66.9
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/nex/nex-2026-08-07T185140.png
security:
- kind: authentication
  name: Nex Authentication
  slug: nex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nex Domain Security
  slug: nex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Ingest context and ask grounded questions
  slug: nex-ingest-and-ask
  url: https://artifacts.apis.io/nex/skills/nex-ingest-and-ask.md
- name: Model an object type, create records, and connect them
  slug: nex-model-the-graph
  url: https://artifacts.apis.io/nex/skills/nex-model-the-graph.md
- name: Group records into lists and attach tasks and notes
  slug: nex-organize-with-lists-and-tasks
  url: https://artifacts.apis.io/nex/skills/nex-organize-with-lists-and-tasks.md
slug: nex
tags:
- Company
- AI Agents
- Knowledge Graph
- Context
- Memory
- MCP
- Workflow Automation
- Integration
- Developer API
website: https://nex.ai
---
