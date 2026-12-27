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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: Bem Agentic Access
  operation_count: 86
  slug: bem-agentic-access
  summary_line: 86 operations · 50 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Buckets are named partitions of the knowledge graph within an account+environment. Entities, mentions, and relations are scoped to a bucket so a single account+environment can host multiple isolated g
  name: Bem Buckets API
  phrasing_intents:
  - id: v3-create-bucket
    intent: Create a bucket
    question: How do I create a new bucket to organize my knowledge graph?
  - id: v3-list-buckets
    intent: List buckets
    question: Which buckets exist in my Bem account?
  - id: v3-get-bucket
    intent: Get a bucket
    question: How do I look up one bucket by its ID?
  - id: v3-update-bucket
    intent: Update a bucket
    question: Can I rename an existing bucket?
  - id: v3-delete-bucket
    intent: Delete a bucket
    question: How do I delete a bucket?
  phrasing_ops: 5
  slug: bem-buckets-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: 'The Calls API provides a unified interface for invoking both **Workflows** and **Functions**. Use this API when you want to: - Execute a complete workflow that chains multiple functions together - Cal'
  name: Bem Calls API
  phrasing_intents:
  - id: v3-list-calls
    intent: List workflow calls
    question: Which workflow calls have failed?
  - id: v3-get-call
    intent: Get a workflow call
    question: What is the status of a workflow call?
  - id: v3-get-call-trace
    intent: Get the execution trace of a call
    question: How do I reconstruct the execution DAG of a workflow call?
  phrasing_ops: 3
  slug: bem-calls-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Collections are named groups of embedded items used by Enrich functions for semantic search. Each collection is referenced by a `collectionName`, which supports dot notation for hierarchical paths (e.
  name: Bem Collections API
  phrasing_intents:
  - id: v3-delete-collection
    intent: Delete a collection
    question: How do I delete a collection I no longer use?
  - id: v3-list-collections
    intent: List collections
    question: Which collections exist in my Bem account?
  - id: v3-create-collection
    intent: Create a collection
    question: How do I create a new collection for my embedded items?
  - id: v3-delete-collection-item
    intent: Delete an item from a collection
    question: How do I remove one item from a collection?
  - id: v3-get-collection
    intent: Get a collection's items
    question: What items are in a collection?
  - id: v3-add-collection-items
    intent: Add items to a collection
    question: How do I add new items to a collection without removing the old ones?
  - id: v3-update-collection-items
    intent: Replace items in a collection
    question: How do I overwrite existing items in a collection?
  - id: v3-count-tokens
    intent: Count tokens in texts
    question: How many tokens does each of my texts take up?
  phrasing_ops: 8
  slug: bem-collections-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Connectors are integrations that trigger a Bem workflow from an external system. A connector binds an inbound source — currently Box or a Paragon-managed integration such as Google Drive — to a specif
  name: Bem Connectors API
  phrasing_intents:
  - id: v3-create-connector
    intent: Create a connector for a workflow
    question: How do I connect Box so new files trigger a workflow?
  - id: v3-list-connectors
    intent: List connectors for a workflow
    question: Which connectors trigger a given workflow?
  - id: v3-delete-connector
    intent: Delete a connector
    question: How do I stop a connector from triggering workflows?
  phrasing_ops: 3
  slug: bem-connectors-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Seed the knowledge graph with a batch of customer-authored canonical entities in one request — their types, descriptions, synonyms, and per-entity attributes. - **`POST /v3/entities/bulk`** creates or
  name: Bem Entity Bulk Seed API
  phrasing_intents:
  - id: v3-bulk-seed-entities
    intent: Seed many entities into the knowledge graph
    question: How do I seed a batch of customer-authored entities into the knowledge graph?
  - id: v3-get-seed-job
    intent: Check a bulk entity seed job
    question: Has my bulk entity seed job finished?
  phrasing_ops: 2
  slug: bem-entity-bulk-seed-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: 'Curate the knowledge graph by transitioning entities through their review lifecycle and editing their metadata. - **`PATCH /v3/entities/{id}`** updates a single entity. Every field is optional but at '
  name: Bem Entity Curation API
  phrasing_intents:
  - id: v3-bulk-validate-entities
    intent: Bulk validate entities
    question: How do I validate a batch of entities at once?
  - id: v3-update-entity
    intent: Update an entity's curation status or metadata
    question: How do I approve or reject a single entity?
  phrasing_ops: 2
  slug: bem-entity-curation-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Manage the human-readable surface forms (synonyms) attached to a canonical entity. Synonyms feed the matcher's exact-match path, so adding the right synonyms improves cross-document entity resolution.
  name: Bem Entity Synonyms API
  phrasing_intents:
  - id: v3-add-entity-synonym
    intent: Add a synonym to an entity
    question: How do I add a nickname like Acme Corp for an entity?
  - id: v3-remove-entity-synonym
    intent: Remove a synonym from an entity
    question: How do I drop a synonym I added by mistake?
  phrasing_ops: 2
  slug: bem-entity-synonyms-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: 'Reviewer assignments link users to the entity types they are responsible for reviewing, scoped to an account+environment. These are dashboard-only endpoints: an assignment needs a user identity, which'
  name: Bem Entity Type Reviewers API
  phrasing_intents:
  - id: v3-add-entity-type-reviewer
    intent: Assign a reviewer to an entity type
    question: How do I assign a user to review a specific entity type?
  - id: v3-list-entity-type-reviewers
    intent: List reviewers of an entity type
    question: Who is assigned to review a given entity type?
  - id: v3-remove-entity-type-reviewer
    intent: Remove a reviewer from an entity type
    question: How do I take a user off an entity type's reviewer list?
  - id: v3-list-user-reviewer-assignments
    intent: List a user's entity type reviewer assignments
    question: Which entity types is a given user assigned to review?
  phrasing_ops: 4
  slug: bem-entity-type-reviewers-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Entity Types are the customer-defined taxonomy for the knowledge graph, scoped to an account+environment. Each type has a unique, immutable name and can be organised into hierarchies via `parentTypeID
  name: Bem Entity Types API
  phrasing_intents:
  - id: v3-create-entity-type
    intent: Create an entity type
    question: How do I define a new entity type for my knowledge graph?
  - id: v3-list-entity-types
    intent: List entity types
    question: What entity types exist in my knowledge graph?
  - id: v3-get-entity-type
    intent: Get an entity type
    question: What attributes does a given entity type have?
  - id: v3-update-entity-type
    intent: Update an entity type
    question: Can I change the parent of an existing entity type?
  - id: v3-delete-entity-type
    intent: Delete an entity type
    question: How do I remove an entity type I no longer use?
  phrasing_ops: 5
  slug: bem-entity-types-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Retrieve terminal error events from workflow calls. Errors are events produced by function steps that failed during processing. A single workflow call may produce multiple error events if several step
  name: Bem Errors API
  phrasing_intents:
  - id: v3-list-errors
    intent: List terminal error events from failed calls
    question: Which failed function calls in my workflows produced terminal errors?
  - id: v3-get-error
    intent: Get a terminal error event by ID
    question: How do I fetch one terminal error event by its ID?
  phrasing_ops: 2
  slug: bem-errors-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Submit training corrections for `extract`, `classify`, and `join` events. Feedback is event-centric — each correction is attached to an event by its `eventID`, and the server resolves the correct unde
  name: Bem Feedback API
  phrasing_intents:
  - id: v3-submit-event-feedback
    intent: Submit a correction for an event
    question: How do I correct an extract, classify or join event's output?
  phrasing_ops: 1
  slug: bem-feedback-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: 'Monitor, evaluate, and iterate on the quality of every function in your environment. Function Accuracy bundles two complementary loops: ## Evaluations (`/v3/eval`) Trigger and retrieve per-transformat'
  name: Bem Function Accuracy API
  phrasing_intents:
  - id: v3-trigger-transformation-evaluations
    intent: Queue transformation evaluations
    question: How do I score a batch of extract, transform or analyze outputs against the function schema?
  - id: v3-get-evaluation-results
    intent: Get transformation evaluation results
    question: Where do I fetch the confidence, hallucination and relevance scores for my transformations?
  - id: v3-eval-score-create
    intent: Score a function against (input, expected) pairs
    question: How do I compute accuracy for a function by comparing its output to expected JSON?
  - id: v3-eval-score-get
    intent: Get a function scoring run's results
    question: Is my function scoring run finished yet?
  - id: v3-eval-score-cancel
    intent: Cancel a function scoring run
    question: How do I stop a function scoring run that's taking too long?
  - id: v3-function-version-compare
    intent: Compare accuracy between function versions
    question: Which version of my function has higher accuracy and F1?
  - id: v3-get-function-metrics
    intent: Get accuracy metrics for functions
    question: What accuracy, precision and recall does each of my functions have?
  - id: v3-function-regression
    intent: Run regression testing on a function
    question: How do I replay corrected historical inputs against a new function version?
  phrasing_ops: 10
  slug: bem-function-accuracy-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: 'Functions are the core building blocks of data transformation in Bem. Each function type serves a specific purpose: - **Extract**: Extract structured JSON data from unstructured documents (PDFs, email'
  name: Bem Functions API
  phrasing_intents:
  - id: v3-create-function
    intent: Create a function
    question: How do I create a new function to extract data from a payload?
  - id: v3-list-functions
    intent: List functions in the current environment
    question: Which functions exist in my Bem environment right now?
  - id: v3-copy-function
    intent: Copy a function to a new name
    question: Can I make a copy of a function to experiment with without touching the original?
  - id: v3-delete-function
    intent: Delete a function and all its versions
    question: How do I permanently delete a function I no longer use?
  - id: v3-get-function
    intent: Get a function's current version
    question: What does a function's current configuration look like?
  - id: v3-update-function
    intent: Update a function and create a new version
    question: Can I change a function's output schema and have it create a new version?
  - id: v3-list-function-versions
    intent: List all versions of a function
    question: What version history does a function have?
  - id: v3-get-function-version
    intent: Get a historical version of a function
    question: What did a function look like when a particular call was made?
  phrasing_ops: 8
  slug: bem-functions-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Read the cross-document knowledge graph — the canonical entities and the directed relations between them that the Parse pipeline populates when `linkAcrossDocuments` is enabled. - **`GET /v3/entities/
  name: Bem Knowledge Graph API
  phrasing_intents:
  - id: v3-get-entity-relations
    intent: Get the relations of one entity
    question: What relations point to or from a given entity?
  - id: v3-get-knowledge-graph
    intent: Search the knowledge graph
    question: How do I find entities linked to a company or person in the knowledge graph?
  phrasing_ops: 2
  slug: bem-knowledge-graph-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Retrieve terminal non-error output events from workflow calls. Outputs are events produced by successful terminal function steps — steps that completed without errors and did not spawn further downstr
  name: Bem Outputs API
  phrasing_intents:
  - id: v3-list-outputs
    intent: List successful terminal outputs
    question: Which outputs did my workflow calls produce without errors?
  - id: v3-get-output
    intent: Get a terminal output event
    question: How do I fetch one successful output event by its ID?
  phrasing_ops: 2
  slug: bem-outputs-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: The reviewer-facing read surface for entity curation, available on the dashboard (JWT) only. - **`GET /v3/review-queue`** returns a cursor-paginated set of entities awaiting curation, scoped to your a
  name: Bem Review Queue API
  phrasing_intents:
  - id: v3-list-review-queue
    intent: List entities awaiting curation
    question: Which entities are waiting in my curation queue?
  phrasing_ops: 1
  slug: bem-review-queue-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Infer JSON Schemas from uploaded documents using AI. Upload a file (PDF, image, spreadsheet, email, etc.) and receive a general-purpose JSON Schema that captures the document's structure. The inferred
  name: Bem Schema Inference API
  phrasing_intents:
  - id: v3-infer-schema
    intent: Infer a reusable JSON schema from a file
    question: Can I turn a PDF or spreadsheet into a JSON schema that works on many similar files?
  phrasing_ops: 1
  slug: bem-schema-inference-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Subscriptions wire up notifications for the events your functions and collections produce. Most subscriptions target a single function (by `functionName` or `functionID`) or a single collection (by `c
  name: Bem Subscriptions API
  phrasing_intents:
  - id: v3-list-subscriptions
    intent: List event subscriptions
    question: Which functions are my event subscriptions listening to?
  - id: v3-create-subscription
    intent: Subscribe to a function or collection
    question: How do I get webhook notifications when a function finishes?
  - id: v3-delete-subscription
    intent: Delete an event subscription
    question: How do I stop event notifications for a subscription?
  - id: v3-get-subscription
    intent: Get an event subscription
    question: What does a specific subscription listen to and where does it send webhooks?
  - id: v3-update-subscription
    intent: Update an event subscription
    question: Can I change the webhook URL of an existing subscription?
  phrasing_ops: 5
  slug: bem-subscriptions-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: 'Views are tabular projections over the `transformations` your functions produce — a saved query that turns raw extracted JSON into a filterable, paginatable, aggregatable table. ## Anatomy A view decl'
  name: Bem Views API
  phrasing_intents:
  - id: v3-list-views
    intent: List saved views
    question: Which saved views exist in my environment?
  - id: v3-create-view
    intent: Create a saved view
    question: How do I turn a function's transformations into a table I can filter and paginate?
  - id: v3-generate-view-aggregation-data
    intent: Run aggregations on a view
    question: What are the totals, averages and counts for a view over a time window?
  - id: v3-generate-view-table-data
    intent: Get paginated rows for a view
    question: How do I page through the rows a view produces?
  - id: v3-delete-view
    intent: Delete a view
    question: How do I permanently delete a view?
  - id: v3-get-view
    intent: Get a view by ID
    question: What columns and filters does a specific view have?
  - id: v3-update-view
    intent: Update a view
    question: How do I change the columns or filters on an existing view?
  phrasing_ops: 7
  slug: bem-views-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: 'bem POSTs a JSON event to your configured webhook URL each time a subscribed function call, workflow output, or collection-processing job fires. This section is the reference for those deliveries: the'
  name: Bem Webhooks API
  phrasing_intents:
  - id: v3-get-webhook-secret
    intent: Get the webhook signing secret
    question: Where do I get the secret Bem uses to sign webhooks?
  - id: v3-generate-webhook-secret
    intent: Generate a new webhook signing secret
    question: How do I rotate the webhook signing secret?
  - id: v3-revoke-webhook-secret
    intent: Revoke the webhook signing secret
    question: How do I stop webhooks from being signed?
  phrasing_ops: 3
  slug: bem-webhooks-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Workflows orchestrate one or more functions into a directed acyclic graph (DAG) for document processing. Use these endpoints to create, update, list, and manage workflows, and to invoke them with file
  name: Bem Workflows API
  phrasing_intents:
  - id: v3-list-workflows
    intent: List document processing workflows
    question: Which workflows exist in my environment?
  - id: v3-create-workflow
    intent: Create a document processing workflow
    question: How do I build a workflow that chains several functions together?
  - id: v3-copy-workflow
    intent: Copy a workflow to a new name
    question: Can I fork a production workflow to test a topology change?
  - id: v3-delete-workflow
    intent: Delete a workflow and all its versions
    question: Can I permanently delete a workflow?
  - id: v3-get-workflow
    intent: Get a workflow's current version
    question: What does a workflow's current graph look like?
  - id: v3-update-workflow
    intent: Update a workflow's topology or metadata
    question: How do I change the graph of an existing workflow?
  - id: v3-call-workflow
    intent: Invoke a workflow on a document
    question: How do I run a workflow on a file?
  - id: v3-list-workflow-versions
    intent: List a workflow's historical versions
    question: What did a workflow look like before its latest update?
  phrasing_ops: 9
  slug: bem-workflows-api
- baseURL: https://api.bem.ai
  baseurl_source: declared
  description: Unix-shell-style nav over parsed documents and the cross-doc memory store.
  name: Bem Filesystem API
  phrasing_intents:
  - id: v3-fs
    intent: Navigate parsed documents and cross-doc memory
    question: How do I read a parsed document by its reference ID?
  phrasing_ops: 1
  slug: bem-filesystem-api
artifact_total: 56
asyncapis:
- description: ''
  name: Bem Webhooks
  slug: bem-webhooks
collections:
- collection_type: open
  name: Bem Buckets API
  slug: open-bem-buckets-api
- collection_type: open
  name: Bem Buckets Calls API
  slug: open-bem-calls-api
- collection_type: open
  name: Bem Buckets Collections API
  slug: open-bem-collections-api
- collection_type: open
  name: Bem Buckets Connectors API
  slug: open-bem-connectors-api
- collection_type: open
  name: Bem Buckets Entity Bulk Seed API
  slug: open-bem-entity-bulk-seed-api
- collection_type: open
  name: Bem Buckets Entity Curation API
  slug: open-bem-entity-curation-api
- collection_type: open
  name: Bem Buckets Entity Synonyms API
  slug: open-bem-entity-synonyms-api
- collection_type: open
  name: Bem Buckets Entity Types API
  slug: open-bem-entity-types-api
- collection_type: open
  name: Bem Buckets Errors API
  slug: open-bem-errors-api
- collection_type: open
  name: Bem Buckets Feedback API
  slug: open-bem-feedback-api
- collection_type: open
  name: Bem Buckets File System API
  slug: open-bem-file-system-api
- collection_type: open
  name: Bem Buckets Function Accuracy API
  slug: open-bem-function-accuracy-api
- collection_type: open
  name: Bem Buckets Functions API
  slug: open-bem-functions-api
- collection_type: open
  name: Bem Buckets Knowledge Graph API
  slug: open-bem-knowledge-graph-api
- collection_type: open
  name: Bem Buckets Outputs API
  slug: open-bem-outputs-api
- collection_type: open
  name: Bem Buckets Schema Inference API
  slug: open-bem-schema-inference-api
- collection_type: open
  name: Bem Buckets Subscriptions API
  slug: open-bem-subscriptions-api
- collection_type: open
  name: Bem Buckets Views API
  slug: open-bem-views-api
- collection_type: open
  name: Bem Buckets Webhooks API
  slug: open-bem-webhooks-api
- collection_type: open
  name: Bem Buckets Workflows API
  slug: open-bem-workflows-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/bem/overview
- group: commercial
  href: https://artifacts.apis.io/bem/plans/bem-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bem-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.bem.ai/feed
- group: other
  href: https://artifacts.apis.io/bem/capabilities/bem-capability-edges.yml
  title: Bem Business Capability Map
  type: CapabilityMap
  url: capabilities/bem-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bem/overlays/bem-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bem-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://bem.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.bem.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bem.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bem.ai/api/v3/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bem.ai/guide/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.bem.ai/log
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bem.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.bem.ai/auth/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bem.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bem.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bem.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bem-team
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bem.ai
- group: auth
  title: ''
  type: Compliance
  url: https://www.bem.ai/security
- group: design
  href: https://artifacts.apis.io/bem/lifecycle/bem-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bem-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bem/lifecycle/bem-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bem-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bem/authentication/bem-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bem-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bem/security/bem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bem-domain-security.yml
- group: design
  href: https://artifacts.apis.io/bem/conformance/bem-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bem-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bem/agentic-access/bem-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bem-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/bem/packages/bem-packages.yml
  title: ''
  type: Packages
  url: packages/bem-packages.yml
- group: build
  href: https://artifacts.apis.io/bem/packages/bem-packages.yml
  title: ''
  type: SDKs
  url: packages/bem-packages.yml
- group: build
  href: https://artifacts.apis.io/bem/cli/bem-cli.yml
  title: ''
  type: CLI
  url: cli/bem-cli.yml
- group: agent
  href: https://artifacts.apis.io/bem/mcp/bem-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bem-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bem/llms/bem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bem-llms.txt
- group: design
  href: https://artifacts.apis.io/bem/errors/bem-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bem-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bem/conventions/bem-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bem-conventions.yml
- group: design
  href: https://artifacts.apis.io/bem/conventions/bem-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bem-conventions.yml
- group: design
  href: https://artifacts.apis.io/bem/data-model/bem-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bem-data-model.yml
- group: design
  href: https://artifacts.apis.io/bem/asyncapi/bem-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bem-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bem/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bem/terms/bem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bem/privacy/bem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bem/compliance/bem-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bem-compliance.yml
- group: other
  href: https://artifacts.apis.io/bem/eligibility/bem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bem-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bem/ai-preferences/bem-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bem-ai-preferences.yml
created: '2026-07-17'
description: Bem is the production layer for unstructured data. Its API turns inbound documents — PDFs, images, video, audio, and email — into structured JSON against a schema you define, using versioned, LLM-powered functions (extract, classify, parse, split, join, enrich, payload-shaping, and send) composed into reusable workflows. Bem automates document-heavy tasks such as invoice handling, claims adjudication, and data onboarding, with automatic schema inference, strict type enforcement, confidence scoring and drift detection, human-in-the-loop review, webhooks, and a knowledge graph. It offers US and EU regional endpoints, official SDKs, a CLI, a Terraform provider, and an MCP server, and is SOC 2 Type II, HIPAA, and GDPR compliant.
finops:
- has_sources: true
  method: derived
  name: Bem Finops
  primary_unit: function call
  service_category: ''
  slug: bem-finops
  template: false
image: https://avatars.githubusercontent.com/u/151673182?v=4
layout: provider
mcp_servers:
- description: 'The bem MCP server exposes the bem API to Claude, Cursor, and other MCP-compatible agents. It operates in "Code Mode": rather than one tool per endpoint, the agent writes and runs TypeScript against t'
  name: Bem MCP Server
  slug: bem
modified: '2026-10-06'
name: Bem
nav: Providers
network: true
overview: 'Bem publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Buckets API, Calls API, Collections API, and 19 more. Tagged areas include Company, Document Processing, Unstructured Data, Data Extraction, and Artificial Intelligence.


  The Bem catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bem''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, authentication, and 34 more developer resources.'
plans:
- name: Bem Plans Pricing
  plan_count: 10
  slug: bem-plans-pricing
- name: Bem Price Estimates
  plan_count: 0
  slug: bem-price-estimates
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Bem API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 12
  slug: bem-rules
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 7.07
      facet: upsert
      mean: 7.06
      score: 77.8
      weight: 0.1
    base: 61.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.79
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 59.0
    developer_ergonomics: 70.3
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 77.8
screenshot: https://apis.io/screenshots/bem/bem-2026-07-25T202722.png
security:
- kind: authentication
  name: Bem Authentication
  slug: bem-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bem Domain Security
  slug: bem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bem Vulnerability Disclosure
  slug: bem-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Bem Trust Center
  slug: bem-trust-center
  summary_line: SOC 2 Type II, HIPAA, GDPR
skill_count: 3
skills:
- name: Extract structured data from a document
  slug: bem-extract-structured-data
  url: https://artifacts.apis.io/bem/skills/bem-extract-structured-data.md
- name: Infer a schema and build an extractor
  slug: bem-infer-schema-and-build-extractor
  url: https://artifacts.apis.io/bem/skills/bem-infer-schema-and-build-extractor.md
- name: Subscribe to webhook events and verify signatures
  slug: bem-subscribe-to-webhook-events
  url: https://artifacts.apis.io/bem/skills/bem-subscribe-to-webhook-events.md
slug: bem
tags:
- Company
- Document Processing
- Unstructured Data
- Data Extraction
- Artificial Intelligence
- LLM
- ETL
- Schema Inference
- Webhook
website: https://bem.ai
---
