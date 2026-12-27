---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Onfleet Agentic Access
  operation_count: 54
  slug: onfleet-agentic-access
  summary_line: 54 operations · 33 acting · 1 human-in-the-loop
api_count: 9
apis:
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Create, list, fetch, update, clone, force-complete, and delete pickup/dropoff tasks. Tasks are the atomic unit of work in Onfleet — each has a destination, recipient, completion window, optional depen
  name: Onfleet Tasks API
  phrasing_intents:
  - id: createTask
    intent: Create a pickup or dropoff task
    question: How do I create a delivery task with a destination and recipient?
  - id: createTaskBatch
    intent: Create up to 100 tasks in one request
    question: Can I create many tasks in a single request?
  - id: listTasks
    intent: List tasks
    question: Which tasks were created between two dates?
  - id: getTask
    intent: Get a task
    question: What is the status of a specific task?
  - id: updateTask
    intent: Update a task
    question: Can I change the completion window of an existing task?
  - id: deleteTask
    intent: Delete a task
    question: Can I remove a task I no longer need?
  - id: getTaskByShortId
    intent: Get a task by its short ID
    question: Can I find a task using its short ID?
  - id: cloneTask
    intent: Clone a task
    question: Can I duplicate a task to create a similar one?
  phrasing_ops: 10
  slug: onfleet-tasks-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Manage drivers — create, list, update, delete, fetch a worker's assigned tasks, and pull a delivery manifest for compliance reporting. Workers are bound to teams, have vehicle metadata (CAR/MOTORCYCLE
  name: Onfleet Workers API
  phrasing_intents:
  - id: listWorkers
    intent: List delivery workers
    question: Which delivery workers are on duty right now?
  - id: createWorker
    intent: Add a delivery worker
    question: How do I add a new delivery driver to Onfleet?
  - id: getWorker
    intent: Get a delivery worker
    question: What phone number and team is a specific worker on?
  - id: updateWorker
    intent: Update a delivery worker
    question: How do I change a worker's phone number or team?
  - id: deleteWorker
    intent: Delete a delivery worker
    question: How do I remove a worker who left the company?
  - id: listWorkerAssignedTasks
    intent: List tasks assigned to a worker
    question: Which tasks are assigned to a specific worker?
  - id: getDeliveryManifest
    intent: Get a worker's delivery route
    question: What deliveries are on a worker's route today?
  phrasing_ops: 7
  slug: onfleet-workers-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Create and manage route plans — ordered sequences of tasks assigned to a worker for a time window — and kick off asynchronous route optimization jobs (task-based, vehicle-based, or auto-dispatch). Opt
  name: Onfleet Route Plans API
  phrasing_intents:
  - id: listRoutePlans
    intent: List route plans for a time window
    question: How do I get the route plans for a team's drivers between two dates?
  - id: createRoutePlan
    intent: Create a route plan
    question: How do I create a route plan for a worker?
  - id: getRoutePlan
    intent: Get a route plan
    question: What tasks are in a given route plan?
  - id: updateRoutePlan
    intent: Update a route plan
    question: How do I change the start time of an existing route plan?
  - id: deleteRoutePlan
    intent: Delete a route plan
    question: How do I delete a route plan?
  - id: addTasksToRoutePlan
    intent: Add tasks to a route plan
    question: How do I add tasks to an existing route plan?
  phrasing_ops: 6
  slug: onfleet-route-plans-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Orders represent a pickup-dropoff task pair shared between a courier organization and its clients on the Onfleet Connect network. Clients can quote, create, update, clone, cancel, or reject orders; co
  name: Onfleet Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a task order
    question: How do I create a new delivery order with a pickup and dropoff?
  - id: getOrder
    intent: Get a task order
    question: What pickup and dropoff tasks does an order have?
  - id: updateOrder
    intent: Update a task order
    question: Can I change the price or currency of an existing order?
  - id: cancelOrder
    intent: Cancel a task order
    question: How do I cancel an order that hasn't been assigned yet?
  - id: rejectOrder
    intent: Reject an order
    question: How do I reject an order and give a reason?
  - id: cloneOrders
    intent: Clone several task orders
    question: Can I duplicate a batch of orders at once?
  - id: quoteOrder
    intent: Get a quote for a task order
    question: How much would a delivery cost for a pickup and dropoff?
  phrasing_ops: 7
  slug: onfleet-orders-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Look up your own organization and connected delegatee organizations on Onfleet Connect, manage administrators (Super and Standard, optionally read-only), create and list teams, and trigger Team Auto-D
  name: Onfleet Organizations & Teams API
  phrasing_intents:
  - id: getOwnOrganization
    intent: Get my organization's details
    question: What are the details of my own organization?
  - id: getDelegateeOrganization
    intent: Get a delegatee organization's details
    question: How do I look up the details of a delegatee organization?
  - id: listAdmins
    intent: List administrators
    question: Who are the administrators of my organization?
  - id: createAdmin
    intent: Add an administrator
    question: How do I add a new admin user?
  - id: listTeams
    intent: List teams
    question: Which teams exist in my organization?
  - id: createTeam
    intent: Create a team
    question: How do I create a new delivery team?
  - id: teamAutoDispatch
    intent: Auto-dispatch a team's open tasks
    question: How do I trigger auto-dispatch for a team?
  phrasing_ops: 7
  slug: onfleet-organizations-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Create and look up end customers (recipients) by ID, name, or E.164 phone number. Recipients carry SMS notification preferences and metadata, and can be reused across tasks.
  name: Onfleet Recipients API
  phrasing_intents:
  - id: createRecipient
    intent: Add a recipient
    question: How do I add a new recipient for deliveries?
  - id: getRecipient
    intent: Get a recipient
    question: What phone and notes does a recipient have?
  - id: updateRecipient
    intent: Update a recipient
    question: How do I change a recipient's phone number?
  - id: getRecipientByName
    intent: Find a recipient by name
    question: Which recipient has a given name?
  - id: getRecipientByPhone
    intent: Find a recipient by phone number
    question: Which recipient has a given phone number?
  phrasing_ops: 5
  slug: onfleet-recipients-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Manage geocoded physical addresses used as task pickup/dropoff locations. Accepts a parsed address structure or a single `unparsed` field; coordinates are returned as GeoJSON [longitude, latitude].
  name: Onfleet Destinations API
  phrasing_intents:
  - id: createDestination
    intent: Create a destination
    question: How do I save a delivery address so I can reuse it across tasks?
  - id: getDestination
    intent: Get a destination
    question: What address and location does a saved destination have?
  phrasing_ops: 2
  slug: onfleet-destinations-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: Register HTTPS callbacks against 27 trigger types covering task lifecycle, worker duty/CRUD, route plan state changes, SMS recipient events, and async job completions (auto-dispatch, task batch create
  name: Onfleet Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are currently configured for my Onfleet account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get Onfleet to send delivery status updates to my server?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: getWebhookSecret
    intent: Get the webhook signing secret
    question: Where do I find the secret used to verify webhook signatures?
  phrasing_ops: 5
  slug: onfleet-webhooks-api
- baseURL: https://onfleet.com/api/v2
  baseurl_source: declared
  description: The Route Optimization API from Onfleet — 5 operation(s) for route optimization.
  name: Onfleet Route Optimization API
  phrasing_intents:
  - id: initializeOptimization
    intent: Start a scheduled route optimization job
    question: How do I start a route optimization job for a team or set of workers?
  - id: startOptimization
    intent: Start an optimization job
    question: How do I kick off an optimization job that's already been initialized?
  - id: getOptimizationStatus
    intent: Check an optimization job's status
    question: Has my route optimization job finished yet?
  - id: applyOptimization
    intent: Apply an optimization's results
    question: How do I turn an optimized route plan into actual tasks?
  - id: abortOptimization
    intent: Abort an optimization job
    question: How do I stop an optimization job that's still running?
  phrasing_ops: 5
  slug: onfleet-route-optimization-api
arazzos:
- description: Create a task and explicitly assign it to a worker's container, then verify.
  name: Onfleet Assign Task to Worker
  slug: onfleet-assign-task-to-worker-workflow
- description: Create a task with auto-assignment to a team, then confirm a worker was assigned.
  name: Onfleet Auto-Assign Task
  slug: onfleet-auto-assign-task-workflow
- description: Submit a batch of tasks asynchronously, then list tasks to verify the load.
  name: Onfleet Batch Create and List Tasks
  slug: onfleet-batch-create-and-list-tasks-workflow
- description: Create a route plan for a worker, append tasks to it, then read it back.
  name: Onfleet Build Route Plan
  slug: onfleet-build-route-plan-workflow
- description: Read a task, clone it for a redelivery, then force-complete the original.
  name: Onfleet Clone and Force-Complete Task
  slug: onfleet-clone-and-complete-task-workflow
- description: Survey unassigned tasks, trigger team auto-dispatch, then re-check what remains.
  name: Onfleet Dispatch Team Tasks
  slug: onfleet-dispatch-team-tasks-workflow
- description: Quote a pickup-and-dropoff order, create it, then read back its status.
  name: Onfleet Fulfill Courier Order
  slug: onfleet-fulfill-courier-order-workflow
- description: Create a team, add a new worker to it, then confirm the worker's membership.
  name: Onfleet Onboard Worker to Team
  slug: onfleet-onboard-worker-to-team-workflow
- description: Initialize and start a route optimization, poll its status, then apply the result.
  name: Onfleet Optimize Team Routes
  slug: onfleet-optimize-team-routes-workflow
- description: Create an administrator, create a team they manage, then confirm the team list.
  name: Onfleet Provision Administrator and Team
  slug: onfleet-provision-admin-and-team-workflow
- description: Create a recipient and destination, then create a delivery task and confirm it.
  name: Onfleet Provision Delivery Task
  slug: onfleet-provision-delivery-task-workflow
- description: Register a webhook, fetch the signing secret, then confirm it is listed.
  name: Onfleet Register Task Webhook
  slug: onfleet-register-task-webhook-workflow
- description: Look up a recipient by phone, create one if missing, then create a task for them.
  name: Onfleet Upsert Recipient and Create Task
  slug: onfleet-upsert-recipient-and-create-task-workflow
artifact_total: 99
asyncapis:
- description: Real-time event stream delivered as HTTPS POST callbacks from Onfleet to a URL you register via the Webhooks API. Each webhook is bound to a single triggerId; payloads share a common envelope with `ti
  name: Onfleet Webhooks
  slug: onfleet-webhooks-asyncapi
- description: ''
  name: Onfleet Webhooks
  slug: onfleet-webhooks
collections:
- collection_type: postman
  name: Onfleet Destinations API
  slug: postman-onfleet-destinations-api
- collection_type: postman
  name: Onfleet Orders API
  slug: postman-onfleet-orders-api
- collection_type: postman
  name: Onfleet Organizations API
  slug: postman-onfleet-organizations-api
- collection_type: postman
  name: Onfleet Recipients API
  slug: postman-onfleet-recipients-api
- collection_type: postman
  name: Onfleet Route Plans API
  slug: postman-onfleet-route-plans-api
- collection_type: postman
  name: Onfleet Tasks API
  slug: postman-onfleet-tasks-api
- collection_type: postman
  name: Onfleet Webhooks API
  slug: postman-onfleet-webhooks-api
- collection_type: postman
  name: Onfleet Workers API
  slug: postman-onfleet-workers-api
- collection_type: open
  name: Onfleet Destinations API
  slug: open-onfleet-destinations-api
- collection_type: open
  name: Onfleet Destinations Orders API
  slug: open-onfleet-orders-api
- collection_type: open
  name: Onfleet Destinations Organizations API
  slug: open-onfleet-organizations-api
- collection_type: open
  name: Onfleet Destinations Recipients API
  slug: open-onfleet-recipients-api
- collection_type: open
  name: Onfleet Destinations Route Optimization API
  slug: open-onfleet-route-optimization-api
- collection_type: open
  name: Onfleet Destinations Route Plans API
  slug: open-onfleet-route-plans-api
- collection_type: open
  name: Onfleet Destinations Tasks API
  slug: open-onfleet-tasks-api
- collection_type: open
  name: Onfleet Destinations Webhooks API
  slug: open-onfleet-webhooks-api
- collection_type: open
  name: Onfleet Destinations Workers API
  slug: open-onfleet-workers-api
common:
- group: design
  href: https://artifacts.apis.io/onfleet/rules/onfleet-rules.yml
  title: ''
  type: Spectral
  url: rules/onfleet-rules.yml
- group: design
  href: https://artifacts.apis.io/onfleet/rules/onfleet-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/onfleet-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/onfleet/rules/onfleet-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/onfleet-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/onfleet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/onfleet/asyncapi/onfleet-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onfleet-webhooks.yml
- group: design
  href: https://artifacts.apis.io/onfleet/asyncapi/onfleet-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/onfleet-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/onfleet/data-model/onfleet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onfleet-data-model.yml
- group: operate
  href: https://artifacts.apis.io/onfleet/changelog/onfleet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onfleet-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://onfleet.com/security
- group: design
  href: https://artifacts.apis.io/onfleet/conformance/onfleet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onfleet-conformance.yml
- group: other
  href: https://artifacts.apis.io/onfleet/overlays/onfleet-destinations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/onfleet-destinations-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/onfleet/llms/onfleet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onfleet-llms.txt
- group: agent
  href: https://artifacts.apis.io/onfleet/mcp/onfleet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/onfleet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onfleet/well-known/onfleet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onfleet-well-known.yml
- group: other
  href: https://artifacts.apis.io/onfleet/hosts/onfleet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onfleet-hosts.yml
- group: build
  href: https://artifacts.apis.io/onfleet/integrations/onfleet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/onfleet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onfleet/vendors/onfleet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onfleet-vendors.yml
- group: build
  href: https://artifacts.apis.io/onfleet/packages/onfleet-packages.yml
  title: ''
  type: Packages
  url: packages/onfleet-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://onfleet.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://onfleet.com/press
- group: start
  title: ''
  type: Login
  url: https://onfleet.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.onfleet.com/reference
- group: company
  title: ''
  type: Website
  url: https://www.onfleet.com/
- group: other
  href: https://artifacts.apis.io/onfleet/capabilities/onfleet-capability-edges.yml
  title: Onfleet Business Capability Map
  type: CapabilityMap
  url: capabilities/onfleet-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/onfleet/agentic-access/onfleet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onfleet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/onfleet/security/onfleet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onfleet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/onfleet/security/onfleet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onfleet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onfleet/security/onfleet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onfleet-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/onfleet/authentication/onfleet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onfleet-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/onfleet/overview
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-assign-task-to-worker-workflow.yml
  title: Onfleet Assign Task to Worker
  type: Arazzo
  url: arazzo/onfleet-assign-task-to-worker-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-auto-assign-task-workflow.yml
  title: Onfleet Auto-Assign Task
  type: Arazzo
  url: arazzo/onfleet-auto-assign-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-batch-create-and-list-tasks-workflow.yml
  title: Onfleet Batch Create and List Tasks
  type: Arazzo
  url: arazzo/onfleet-batch-create-and-list-tasks-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-build-route-plan-workflow.yml
  title: Onfleet Build Route Plan
  type: Arazzo
  url: arazzo/onfleet-build-route-plan-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-clone-and-complete-task-workflow.yml
  title: Onfleet Clone and Force-Complete Task
  type: Arazzo
  url: arazzo/onfleet-clone-and-complete-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-dispatch-team-tasks-workflow.yml
  title: Onfleet Dispatch Team Tasks
  type: Arazzo
  url: arazzo/onfleet-dispatch-team-tasks-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-fulfill-courier-order-workflow.yml
  title: Onfleet Fulfill Courier Order
  type: Arazzo
  url: arazzo/onfleet-fulfill-courier-order-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-onboard-worker-to-team-workflow.yml
  title: Onfleet Onboard Worker to Team
  type: Arazzo
  url: arazzo/onfleet-onboard-worker-to-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-optimize-team-routes-workflow.yml
  title: Onfleet Optimize Team Routes
  type: Arazzo
  url: arazzo/onfleet-optimize-team-routes-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-provision-admin-and-team-workflow.yml
  title: Onfleet Provision Administrator and Team
  type: Arazzo
  url: arazzo/onfleet-provision-admin-and-team-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-provision-delivery-task-workflow.yml
  title: Onfleet Provision Delivery Task
  type: Arazzo
  url: arazzo/onfleet-provision-delivery-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-register-task-webhook-workflow.yml
  title: Onfleet Register Task Webhook
  type: Arazzo
  url: arazzo/onfleet-register-task-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/onfleet/arazzo/onfleet-upsert-recipient-and-create-task-workflow.yml
  title: Onfleet Upsert Recipient and Create Task
  type: Arazzo
  url: arazzo/onfleet-upsert-recipient-and-create-task-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://onfleet.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.onfleet.com/
- group: docs
  title: API Reference (v2.7)
  type: Documentation
  url: https://docs.onfleet.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.onfleet.com/reference/setup-tutorial
- group: docs
  title: Data Types and Response Formats
  type: Documentation
  url: https://docs.onfleet.com/reference/data-types-and-response-formats
- group: docs
  title: Querying by Metadata
  type: Documentation
  url: https://docs.onfleet.com/reference/querying-by-metadata
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.onfleet.com/changelog/api-documentation-updates-may-2026
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.onfleet.com/changelog/order-endpoints
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.onfleet.com/changelog/custom-fields
- group: operate
  title: ''
  type: StatusPage
  url: https://status.onfleet.com
- group: company
  title: ''
  type: Blog
  url: https://onfleet.com/blog
- group: start
  title: ''
  type: Signup
  url: https://onfleet.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://onfleet.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onfleet.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onfleet.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://onfleet.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onfleet
- group: build
  title: Python (pyonfleet)
  type: SDKs
  url: https://github.com/onfleet/pyonfleet
- group: build
  title: Node.js (node-onfleet)
  type: SDKs
  url: https://github.com/onfleet/node-onfleet
- group: build
  title: PHP (php-onfleet)
  type: SDKs
  url: https://github.com/onfleet/php-onfleet
- group: build
  title: Java (java-onfleet)
  type: SDKs
  url: https://github.com/onfleet/java-onfleet
- group: build
  title: Go (gonfleet)
  type: SDKs
  url: https://github.com/onfleet/gonfleet
- group: build
  title: Ruby (ruby-onfleet, archived)
  type: SDKs
  url: https://github.com/onfleet/ruby-onfleet
- group: build
  title: Developer repository (example payloads)
  type: CodeExamples
  url: https://github.com/onfleet/developer
- group: docs
  title: Postman Collection
  type: Documentation
  url: https://app.getpostman.com/run-collection/14168007-2dc047db-9556-442a-b643-e913027a74cf
- group: commercial
  href: https://artifacts.apis.io/onfleet/plans/onfleet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onfleet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/onfleet/rate-limits/onfleet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onfleet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/onfleet/finops/onfleet-finops.yml
  title: ''
  type: FinOps
  url: finops/onfleet-finops.yml
- group: design
  href: https://artifacts.apis.io/onfleet/json-ld/onfleet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/onfleet-context.jsonld
- group: design
  href: https://artifacts.apis.io/onfleet/vocabulary/onfleet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/onfleet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/onfleet/rules/onfleet-rules.yml
  title: ''
  type: Rules
  url: rules/onfleet-rules.yml
- group: commercial
  href: https://artifacts.apis.io/onfleet/terms/onfleet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onfleet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onfleet/privacy/onfleet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/onfleet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/onfleet/compliance/onfleet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/onfleet-compliance.yml
- group: other
  href: https://artifacts.apis.io/onfleet/eligibility/onfleet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onfleet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onfleet/ai-preferences/onfleet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onfleet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onfleet/data-license/onfleet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onfleet-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Onfleet is an AI-powered last-mile delivery management platform that orchestrates fleet operations, dispatch, route optimization, and customer experience across internal and outsourced delivery fleets. The platform powers 400M+ deliveries for brands including Eaze, Total Wine & More, Pizza Hut, Kroger, and Urbanstems across industries from prepared meals and grocery to cannabis, pharmacy, and furniture. Onfleet exposes a comprehensive REST API v2.7 for tasks, workers, route plans, route optimization, orders, recipients, destinations, organizations/teams, and webhooks — backed by official SDKs in Python, Node.js, PHP, Java, and Go, plus the 150+ courier Onfleet Connect network.
examples:
- key_count: 3
  name: Onfleet Create Task Example
  slug: onfleet-create-task-example
- key_count: 3
  name: Onfleet Create Worker Example
  slug: onfleet-create-worker-example
- key_count: 3
  name: Onfleet Webhook Task Completed Example
  slug: onfleet-webhook-task-completed-example
features:
- REST API v2.7 over HTTPS with Basic Auth using the API key as the username and an empty password
- Base URL https://onfleet.com/api/v2; JSON-only request and response bodies
- 24-character URL-safe resource IDs; GeoJSON [longitude, latitude] coordinates; Unix-millisecond timestamps; E.164 phone numbers
- Tasks API with create, batch create (100 per request), clone, force-complete, dependencies, custom fields, and metadata search
- Workers API with vehicle metadata (CAR / MOTORCYCLE / BICYCLE / TRUCK), capacity, additionalCapacities, and route delivery manifest
- Route Plans API for hub-to-hub routes plus asynchronous Route Optimization (task-based, vehicle-based, auto-dispatch) — Enterprise plan endpoints
- Orders API for pickup-dropoff pair workflows on the Onfleet Connect courier network (quote, create, update, clone, cancel, reject)
- Recipients and Destinations APIs with geocoding and reusable resource lookup by name/phone
- Team Auto-Dispatch (Beta) for batched assignment of unassigned tasks to a team
- Webhooks API with 27 trigger types — full task lifecycle, worker duty/CRUD, route plan events, SMS opt-out, predictive delay, and async job completions
- HMAC-SHA256 webhook signing via /webhooks/secret with X-Onfleet-Signature header
- lastId-based pagination on List Tasks (up to 64 per page); 70-second server timeout on long-running queries
- Official SDKs for Python, Node.js, PHP, Java, and Go; archived Ruby SDK; Postman collection
- AI-powered route optimization trained on 400M+ deliveries; predictive ETA and delay alerts
- Proof of delivery with photos, signatures, timestamps, barcode scanning, and ID verification (Scale+)
- Branded customer tracking pages and two-way driver-customer chat
- Driver mobile apps (iOS and Android) rated 4.7 stars on both stores
- 150+ courier partners via Onfleet Connect
- Native integrations with Shopify, Zapier, GigSmart, Dutchie, Zendrive
finops:
- has_sources: true
  method: derived
  name: Onfleet Finops
  primary_unit: subscription
  service_category: ''
  slug: onfleet-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/onfleet.png
integrations:
- Shopify
- Zapier
- Dutchie
- GigSmart
- Zendrive
- Onfleet Connect (150+ courier partners)
json_schemas:
- name: Administrator
  property_count: 11
  slug: onfleet-administrator
- name: OnfleetDestination
  property_count: 5
  slug: onfleet-destination
- name: OptimizationRequest
  property_count: 8
  slug: onfleet-optimization-request
- name: OrderCreate
  property_count: 6
  slug: onfleet-order-create
- name: Order
  property_count: 11
  slug: onfleet-order
- name: OrderUpdate
  property_count: 4
  slug: onfleet-order-update
- name: Organization
  property_count: 9
  slug: onfleet-organization
- name: OnfleetRecipient
  property_count: 7
  slug: onfleet-recipient
- name: OnfleetRoutePlan
  property_count: 14
  slug: onfleet-route-plan
- name: OnfleetTask
  property_count: 19
  slug: onfleet-task
- name: Team
  property_count: 7
  slug: onfleet-team
- name: WebhookCreate
  property_count: 4
  slug: onfleet-webhook-create
- name: Webhook
  property_count: 7
  slug: onfleet-webhook
- name: OnfleetWorker
  property_count: 13
  slug: onfleet-worker
json_structures:
- name: Onfleet Task Structure
  property_count: 0
  slug: onfleet-task-structure
jsonld:
- class_count: 28
  name: Onfleet Context
  property_count: 18
  slug: onfleet-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.onfleet.com over HTTP.
  name: Onfleet MCP Server
  slug: onfleet
modified: '2026-05-25'
name: Onfleet
nav: Providers
network: true
overview: 'Onfleet is listed with 9 APIs on the [APIs.io](https://apis.io/) network, including Tasks API, Workers API, Route Plans API, and 6 more. Tagged areas include Last Mile Delivery, Logistics, Fleet Management, Dispatch, and Route Optimization.


  The Onfleet catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Onfleet''s developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, engineering blog, and 73 more developer resources.'
plans:
- name: Onfleet Plans Pricing
  plan_count: 4
  slug: onfleet-plans-pricing
- name: Onfleet Price Estimates
  plan_count: 0
  slug: onfleet-price-estimates
random_paper: 29
rate_limits:
- limit_count: 0
  name: Onfleet Rate Limits
  slug: onfleet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Onfleet — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 4
  slug: onfleet-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Onfleet — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: onfleet-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Onfleet API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 5
  slug: onfleet-rules
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.35
  coverage:
    artifact_dirs: 46
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 77.6
    developer_ergonomics: 75.0
    discoverability: 81.7
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 75.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/onfleet/onfleet-2026-06-20T190721.png
security:
- kind: authentication
  name: Onfleet Authentication
  slug: onfleet-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Onfleet Domain Security
  slug: onfleet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Onfleet Vulnerability Disclosure
  slug: onfleet-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Onfleet Trust Center
  slug: onfleet-trust-center
  summary_line: ISO 27001, GDPR, FIPS 140
skill_count: 1
skills:
- name: onfleet-order-create-and-retrieve
  slug: onfleet-order-create-and-retrieve
  url: https://artifacts.apis.io/onfleet/skills/onfleet-order-create-and-retrieve.md
slug: onfleet
tags:
- Last Mile Delivery
- Logistics
- Fleet Management
- Dispatch
- Route Optimization
- Couriers
- Drivers
- Tracking
- Geocoding
- Webhook
- Artificial Intelligence
- Software-as-a-Service
- Delivery
website: https://www.onfleet.com/
---
