---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 3
  name: Fusio Agentic Access
  operation_count: 275
  slug: fusio-agentic-access
  summary_line: 275 operations · 131 acting · 3 human-in-the-loop
api_count: 4
apis:
- description: The Fusio Worker API enables executing API action logic in multiple programming languages by forwarding requests to external worker processes. Workers are implemented in the target language (JavaScrip
  name: Fusio Worker API
  slug: fusio-worker-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The account API from Fusio — 9 operation(s) for account.
  name: Fusio Account API
  phrasing_intents:
  - id: backend.account.changePassword
    intent: Change the backend user's password
    question: How do I change the password of the backend admin user?
  - id: backend.account.get
    intent: Get the backend user's profile
    question: What role and plan does the backend admin user have?
  - id: backend.account.update
    intent: Update the backend user's profile
    question: How do I deactivate a backend user?
  - id: consumer.account.activate
    intent: Activate a consumer account
    question: How do I activate a new consumer account with the token sent by email?
  - id: consumer.account.getApp
    intent: Get an app for OAuth authorization
    question: What does a consumer need to start the OAuth2 authorization code flow for an app?
  - id: consumer.account.authorize
    intent: Authorize an OAuth app for the consumer
    question: How does a consumer approve access for an app to their account?
  - id: consumer.account.changePassword
    intent: Change the consumer's password
    question: How do I change my own password as a consumer?
  - id: consumer.account.executePasswordReset
    intent: Complete a consumer password reset
    question: How do I set a new password after clicking the reset link?
  phrasing_ops: 14
  slug: fusio-account-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The action API from Fusio — 6 operation(s) for action.
  name: Fusio Action API
  phrasing_intents:
  - id: backend.action.getAll
    intent: List backend actions
    question: Which backend actions are defined in my Fusio installation?
  - id: backend.action.create
    intent: Create a backend action
    question: How do I add a new backend action to handle custom logic?
  - id: backend.action.get
    intent: Get a backend action
    question: What class and config does a specific backend action use?
  - id: backend.action.update
    intent: Update a backend action
    question: How do I change the class or config of an existing backend action?
  - id: backend.action.delete
    intent: Delete a backend action
    question: How do I remove a backend action I no longer need?
  - id: backend.action.execute
    intent: Test a backend action
    question: How do I test a backend action's configuration before using it?
  - id: backend.action.getClasses
    intent: List available action classes
    question: Which action classes can I use when creating a backend action?
  - id: backend.action.getCommits
    intent: List commits to a backend action
    question: What changes have been made to a backend action over time?
  phrasing_ops: 9
  slug: fusio-action-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The agent API from Fusio — 7 operation(s) for agent.
  name: Fusio Agent API
  phrasing_intents:
  - id: backend.agent.getAll
    intent: List backend agents
    question: Which agents are configured in the backend?
  - id: backend.agent.create
    intent: Create a backend agent
    question: How do I create a backend agent that uses a specific connection?
  - id: backend.agent.get
    intent: Get a backend agent
    question: What connection and tools does a particular backend agent have?
  - id: backend.agent.update
    intent: Update a backend agent
    question: How do I change the introduction message of an existing backend agent?
  - id: backend.agent.delete
    intent: Delete a backend agent
    question: How do I delete a backend agent?
  - id: backend.agent.getTools
    intent: List tools available to agents
    question: Which tools can a backend agent use?
  - id: backend.agent.message.getAll
    intent: List messages of a backend agent
    question: How do I read the conversation history of a backend agent?
  - id: backend.agent.message.submit
    intent: Submit a message to a backend agent
    question: How do I send a question to a backend agent?
  phrasing_ops: 12
  slug: fusio-agent-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The app API from Fusio — 5 operation(s) for app.
  name: Fusio App API
  phrasing_intents:
  - id: backend.app.getAll
    intent: List backend apps
    question: Which OAuth apps have been registered in the admin backend?
  - id: backend.app.create
    intent: Register a backend app
    question: How do I register a new OAuth app in the admin backend?
  - id: backend.app.get
    intent: Get a backend app
    question: What scopes and status does a particular backend app have?
  - id: backend.app.update
    intent: Update a backend app
    question: Can I deactivate a backend app I registered?
  - id: backend.app.delete
    intent: Delete a backend app
    question: How do I delete an OAuth app from the admin backend?
  - id: backend.app.deleteToken
    intent: Revoke a token from a backend app
    question: Can I revoke one access token from a backend app?
  - id: consumer.app.getAll
    intent: List my apps
    question: Which apps have I registered as a consumer?
  - id: consumer.app.create
    intent: Register an app as a consumer
    question: How do I register a new app so I can get access tokens?
  phrasing_ops: 11
  slug: fusio-app-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The audit API from Fusio — 2 operation(s) for audit.
  name: Fusio Audit API
  phrasing_intents:
  - id: backend.audit.get
    intent: Get one backend audit log entry
    question: What did a particular admin user do in the backend?
  - id: backend.audit.getAll
    intent: List backend audit log entries
    question: Who changed settings in the admin backend, and when?
  phrasing_ops: 2
  slug: fusio-audit-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The authorization API from Fusio — 2 operation(s) for authorization.
  name: Fusio Authorization API
  phrasing_intents:
  - id: authorization.getWhoami
    intent: Get the current user's profile
    question: Which user is my current access token authenticated as?
  - id: authorization.revoke
    intent: Revoke the current user's access token
    question: How do I invalidate the access token of the user I'm currently authenticated as?
  phrasing_ops: 2
  slug: fusio-authorization-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The backup API from Fusio — 2 operation(s) for backup.
  name: Fusio Backup API
  phrasing_intents:
  - id: backend.backup.export
    intent: Export a Fusio system backup
    question: How do I create a backup of my Fusio system?
  - id: backend.backup.import
    intent: Import a Fusio system backup
    question: How do I restore my Fusio system from a backup?
  phrasing_ops: 2
  slug: fusio-backup-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The bundle API from Fusio — 3 operation(s) for bundle.
  name: Fusio Bundle API
  phrasing_intents:
  - id: backend.bundle.getAll
    intent: List backend bundles
    question: Which backend bundles are available to install?
  - id: backend.bundle.create
    intent: Create a backend bundle
    question: How do I add a new backend bundle to Fusio?
  - id: backend.bundle.get
    intent: Get a backend bundle
    question: What version and cost does a specific backend bundle have?
  - id: backend.bundle.update
    intent: Update a backend bundle
    question: How do I change the version of an existing backend bundle?
  - id: backend.bundle.delete
    intent: Delete a backend bundle
    question: How do I remove a backend bundle I no longer need?
  - id: backend.bundle.publish
    intent: Publish a backend bundle to the marketplace
    question: How do I make my backend bundle available to other users?
  phrasing_ops: 6
  slug: fusio-bundle-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The category API from Fusio — 2 operation(s) for category.
  name: Fusio Category API
  phrasing_intents:
  - id: backend.category.getAll
    intent: List categories
    question: What categories are available for my API?
  - id: backend.category.create
    intent: Create a category
    question: How do I add a new category to my API?
  - id: backend.category.get
    intent: Get a category
    question: What are the details of one category?
  - id: backend.category.update
    intent: Update a category
    question: How do I rename an existing category?
  - id: backend.category.delete
    intent: Delete a category
    question: How do I remove a category I no longer use?
  phrasing_ops: 5
  slug: fusio-category-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The config API from Fusio — 2 operation(s) for config.
  name: Fusio Config API
  phrasing_intents:
  - id: backend.config.get
    intent: Get a backend configuration value
    question: How do I read one backend config value by its ID?
  - id: backend.config.update
    intent: Update a backend configuration value
    question: How do I change the value of an existing backend config?
  - id: backend.config.getAll
    intent: List backend configuration values
    question: Which backend config values are set in Fusio?
  phrasing_ops: 3
  slug: fusio-config-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The connection API from Fusio — 14 operation(s) for connection.
  name: Fusio Connection API
  phrasing_intents:
  - id: backend.connection.agent.send
    intent: Send a message to a backend connection agent
    question: How do I send a chat message to an agent behind a backend connection?
  - id: backend.connection.getAll
    intent: List backend connections
    question: Which backend connections are configured in Fusio?
  - id: backend.connection.create
    intent: Create a backend connection
    question: How do I create a new database or message-queue connection?
  - id: backend.connection.database.getRows
    intent: List rows from a database table
    question: How do I read the rows of a table on a database connection?
  - id: backend.connection.database.createRow
    intent: Insert a row into a database table
    question: How do I insert a new row into a database table through a connection?
  - id: backend.connection.database.getTables
    intent: List tables on a database connection
    question: What tables exist on a database connection?
  - id: backend.connection.database.createTable
    intent: Create a table on a database connection
    question: How do I create a new table on a database connection?
  - id: backend.connection.database.getRow
    intent: Get a row from a database table
    question: How do I fetch one row from a database table through a connection?
  phrasing_ops: 26
  slug: fusio-connection-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The cronjob API from Fusio — 2 operation(s) for cronjob.
  name: Fusio Cronjob API
  phrasing_intents:
  - id: backend.cronjob.getAll
    intent: List cron jobs
    question: Which cron jobs are scheduled in Fusio?
  - id: backend.cronjob.create
    intent: Create a cron job
    question: How do I schedule a recurring task with a cron expression?
  - id: backend.cronjob.get
    intent: Get a cron job
    question: When did a particular cron job last run?
  - id: backend.cronjob.update
    intent: Update a cron job
    question: Can I change the cron schedule of an existing cron job?
  - id: backend.cronjob.delete
    intent: Delete a cron job
    question: How do I remove a cron job I no longer need?
  phrasing_ops: 5
  slug: fusio-cronjob-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The dashboard API from Fusio — 1 operation(s) for dashboard.
  name: Fusio Dashboard API
  phrasing_intents:
  - id: backend.dashboard.getAll
    intent: List backend dashboard widgets
    question: Which widgets are available on the backend dashboard?
  phrasing_ops: 1
  slug: fusio-dashboard-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The event API from Fusio — 4 operation(s) for event.
  name: Fusio Event API
  phrasing_intents:
  - id: backend.event.getAll
    intent: List backend events
    question: Which events are registered in the backend?
  - id: backend.event.create
    intent: Create a backend event
    question: How do I register a new event in the backend?
  - id: backend.event.get
    intent: Get a backend event
    question: What schema and metadata does a particular backend event have?
  - id: backend.event.update
    intent: Update a backend event
    question: Can I change the schema of an existing backend event?
  - id: backend.event.delete
    intent: Delete a backend event
    question: How do I remove an event from the backend?
  - id: consumer.event.get
    intent: Get an event assigned to me
    question: Which app is an event assigned to me?
  - id: consumer.event.getAll
    intent: List events assigned to me
    question: What events are assigned to my consumer account?
  phrasing_ops: 7
  slug: fusio-event-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The firewall API from Fusio — 2 operation(s) for firewall.
  name: Fusio Firewall API
  phrasing_intents:
  - id: backend.firewall.getAll
    intent: List backend firewall rules
    question: Which IP addresses are blocked or allowed by my backend firewall?
  - id: backend.firewall.create
    intent: Add an IP to the backend firewall
    question: How do I block an IP address from my backend?
  - id: backend.firewall.get
    intent: Get a backend firewall rule
    question: What IP and type does one firewall rule have?
  - id: backend.firewall.update
    intent: Update a backend firewall rule
    question: How do I change the IP on an existing firewall rule?
  - id: backend.firewall.delete
    intent: Remove a backend firewall rule
    question: How do I unblock an IP by deleting its firewall rule?
  phrasing_ops: 5
  slug: fusio-firewall-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  conformant_ops: 1
  description: The form API from Fusio — 4 operation(s) for form.
  name: Fusio Form API
  phrasing_intents:
  - id: backend.form.getAll
    intent: List backend forms
    question: Which forms are available to the backend?
  - id: backend.form.create
    intent: Create a backend form
    question: How do I create a new form in the backend?
  - id: backend.form.get
    intent: Get a backend form
    question: What does a specific backend form contain?
  - id: backend.form.update
    intent: Update a backend form
    question: How do I change an existing backend form?
  - id: backend.form.delete
    intent: Delete a backend form
    question: How do I delete a backend form?
  - id: consumer.form.get
    intent: Get a form for the authenticated user
    question: How do I view a form as a consumer?
  - id: consumer.form.getAll
    intent: List forms for the authenticated user
    question: Which forms are relevant to my user?
  phrasing_ops: 7
  slug: fusio-form-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The generator API from Fusio — 2 operation(s) for generator.
  name: Fusio Generator API
  phrasing_intents:
  - id: backend.generator.getForm
    intent: Get the config form for a backend generator
    question: What config fields does a backend generator provider expect?
  - id: backend.generator.getChangelog
    intent: Preview changes a backend generator would make
    question: What would change if I ran a backend generator with my config?
  - id: backend.generator.executeProvider
    intent: Run a backend generator
    question: How do I generate a backend from a config file?
  - id: backend.generator.getClasses
    intent: List available backend generators
    question: Which backend generators can I use?
  phrasing_ops: 4
  slug: fusio-generator-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The grant API from Fusio — 2 operation(s) for grant.
  name: Fusio Grant API
  phrasing_intents:
  - id: consumer.grant.delete
    intent: Revoke a consumer grant
    question: How do I revoke an app's access grant I gave a consumer?
  - id: consumer.grant.getAll
    intent: List consumer grants
    question: Which apps have been granted access by the authenticated user?
  phrasing_ops: 2
  slug: fusio-grant-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  conformant_ops: 1
  description: The identity API from Fusio — 7 operation(s) for identity.
  name: Fusio Identity API
  phrasing_intents:
  - id: backend.identity.getAll
    intent: List identity providers
    question: Which identity providers are configured in Fusio?
  - id: backend.identity.create
    intent: Create an identity provider
    question: How do I add a new identity provider like Google or GitHub?
  - id: backend.identity.get
    intent: Get an identity provider
    question: What type and config does a specific identity provider have?
  - id: backend.identity.update
    intent: Update an identity provider
    question: How do I change the icon or config of an existing identity provider?
  - id: backend.identity.delete
    intent: Delete an identity provider
    question: How do I remove an identity provider I no longer use?
  - id: backend.identity.getClasses
    intent: List available identity classes
    question: What identity provider classes can I choose from when adding an identity?
  - id: backend.identity.getForm
    intent: Get the config form for an identity class
    question: What fields does the configuration form show for a given identity class?
  - id: consumer.identity.exchange
    intent: Exchange an access token for an identity
    question: How does a user finish signing in through an identity provider?
  phrasing_ops: 10
  slug: fusio-identity-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The log API from Fusio — 6 operation(s) for log.
  name: Fusio Log API
  phrasing_intents:
  - id: backend.log.get
    intent: Get a backend log entry
    question: How do I read one backend log entry by its ID?
  - id: backend.log.getAll
    intent: List backend logs
    question: Which backend requests were made by a given user or app?
  - id: backend.log.getAllErrors
    intent: List backend error logs
    question: What errors have been logged in the backend?
  - id: backend.log.getError
    intent: Get a backend error log
    question: How do I read one backend error log entry?
  - id: consumer.log.get
    intent: Get a consumer log entry
    question: How do I read one log entry from my own consumer log?
  - id: consumer.log.getAll
    intent: List my consumer logs
    question: Which consumer logs are assigned to my user?
  phrasing_ops: 6
  slug: fusio-log-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The marketplace API from Fusio — 6 operation(s) for marketplace.
  name: Fusio Marketplace API
  phrasing_intents:
  - id: backend.marketplace.action.get
    intent: Get a marketplace action
    question: What does a specific marketplace action return?
  - id: backend.marketplace.action.upgrade
    intent: Upgrade a marketplace action
    question: How do I upgrade an action I already installed from the marketplace?
  - id: backend.marketplace.action.getAll
    intent: List marketplace actions
    question: Which actions are available in the marketplace?
  - id: backend.marketplace.action.install
    intent: Install a marketplace action
    question: How do I install an action from the marketplace?
  - id: backend.marketplace.app.get
    intent: Get a marketplace app
    question: What does a specific marketplace app contain?
  - id: backend.marketplace.app.upgrade
    intent: Upgrade a marketplace app
    question: How do I upgrade an app I already installed from the marketplace?
  - id: backend.marketplace.app.getAll
    intent: List marketplace apps
    question: Which apps are available in the marketplace?
  - id: backend.marketplace.app.install
    intent: Install a marketplace app
    question: How do I install an app from the marketplace?
  phrasing_ops: 12
  slug: fusio-marketplace-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The operation API from Fusio — 2 operation(s) for operation.
  name: Fusio Operation API
  phrasing_intents:
  - id: backend.operation.getAll
    intent: List backend operations
    question: Which backend operations are defined in my Fusio instance?
  - id: backend.operation.create
    intent: Create a backend operation
    question: How do I define a new backend operation that calls an action?
  - id: backend.operation.get
    intent: Get a backend operation
    question: What HTTP method and path does a specific backend operation use?
  - id: backend.operation.update
    intent: Update a backend operation
    question: How do I change the HTTP path of an existing backend operation?
  - id: backend.operation.delete
    intent: Delete a backend operation
    question: How do I remove a backend operation I no longer need?
  phrasing_ops: 5
  slug: fusio-operation-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The page API from Fusio — 4 operation(s) for page.
  name: Fusio Page API
  phrasing_intents:
  - id: backend.page.getAll
    intent: List backend pages
    question: How do I list all backend pages in Fusio?
  - id: backend.page.create
    intent: Create a backend page
    question: How do I add a new page to the backend?
  - id: backend.page.get
    intent: Get a backend page
    question: How do I read one backend page by ID?
  - id: backend.page.update
    intent: Update a backend page
    question: How do I edit an existing backend page?
  - id: backend.page.delete
    intent: Delete a backend page
    question: How do I delete a backend page?
  - id: consumer.page.get
    intent: Get a page for the authenticated user
    question: How do I read a page from the consumer portal?
  - id: consumer.page.getAll
    intent: List pages for the authenticated user
    question: Which pages are relevant to the user I'm logged in as?
  phrasing_ops: 7
  slug: fusio-page-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The payment API from Fusio — 2 operation(s) for payment.
  name: Fusio Payment API
  phrasing_intents:
  - id: consumer.payment.checkout
    intent: Start a checkout for a plan
    question: How do I start a checkout for a specific plan?
  - id: consumer.payment.portal
    intent: Generate a payment portal link
    question: How do I get a link to the payment portal?
  phrasing_ops: 2
  slug: fusio-payment-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The plan API from Fusio — 4 operation(s) for plan.
  name: Fusio Plan API
  phrasing_intents:
  - id: backend.plan.getAll
    intent: List billing plans (admin)
    question: Which subscription plans are available to my users?
  - id: backend.plan.create
    intent: Create a billing plan
    question: How do I add a new subscription plan?
  - id: backend.plan.get
    intent: Get a billing plan (admin)
    question: What price and period does a specific plan have?
  - id: backend.plan.update
    intent: Update a billing plan
    question: Can I change the price of an existing plan?
  - id: backend.plan.delete
    intent: Delete a billing plan
    question: How do I remove a subscription plan?
  - id: consumer.plan.get
    intent: Get a plan for the signed-in user
    question: What does the plan I'm subscribed to include?
  - id: consumer.plan.getAll
    intent: List plans for the signed-in user
    question: Which plans can I subscribe to as a user?
  phrasing_ops: 7
  slug: fusio-plan-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The rate API from Fusio — 2 operation(s) for rate.
  name: Fusio Rate API
  phrasing_intents:
  - id: backend.rate.getAll
    intent: List backend rate limitations
    question: Which rate limitations are configured on my backend?
  - id: backend.rate.create
    intent: Create a backend rate limitation
    question: How do I limit how many requests a user can make to my backend?
  - id: backend.rate.get
    intent: Get a backend rate limitation
    question: What rate limit is set on a specific backend rule?
  - id: backend.rate.update
    intent: Update a backend rate limitation
    question: Can I raise the request limit on an existing backend rate?
  - id: backend.rate.delete
    intent: Delete a backend rate limitation
    question: How do I remove a backend rate rule I no longer use?
  phrasing_ops: 5
  slug: fusio-rate-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The role API from Fusio — 2 operation(s) for role.
  name: Fusio Role API
  phrasing_intents:
  - id: backend.role.getAll
    intent: List backend roles
    question: Which roles are defined in the backend?
  - id: backend.role.create
    intent: Create a backend role
    question: How do I create a new role for the backend?
  - id: backend.role.get
    intent: Get a backend role
    question: What scopes does a particular backend role have?
  - id: backend.role.update
    intent: Update a backend role
    question: How do I change the scopes on an existing backend role?
  - id: backend.role.delete
    intent: Delete a backend role
    question: How do I remove a backend role?
  phrasing_ops: 5
  slug: fusio-role-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The schema API from Fusio — 4 operation(s) for schema.
  name: Fusio Schema API
  phrasing_intents:
  - id: backend.schema.getAll
    intent: List backend schemas
    question: Which backend schemas are defined in my Fusio installation?
  - id: backend.schema.create
    intent: Create a backend schema
    question: How do I define a new backend schema for my API?
  - id: backend.schema.get
    intent: Get a backend schema
    question: What source does a particular backend schema contain?
  - id: backend.schema.update
    intent: Update a backend schema
    question: How do I change the source of an existing backend schema?
  - id: backend.schema.delete
    intent: Delete a backend schema
    question: How do I remove a backend schema?
  - id: backend.schema.getCommits
    intent: List a backend schema's commits
    question: What changes have been made to a backend schema over time?
  - id: backend.schema.getPreview
    intent: Preview a backend schema
    question: Can I see a rendered preview of a backend schema?
  phrasing_ops: 7
  slug: fusio-schema-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The scope API from Fusio — 5 operation(s) for scope.
  name: Fusio Scope API
  phrasing_intents:
  - id: backend.scope.getAll
    intent: List backend scopes
    question: Which OAuth scopes are defined in the backend?
  - id: backend.scope.create
    intent: Create a backend scope
    question: How do I define a new OAuth scope for the backend?
  - id: backend.scope.get
    intent: Get a backend scope
    question: What operations does a particular backend scope allow?
  - id: backend.scope.update
    intent: Update a backend scope
    question: How do I change the operations allowed by an existing backend scope?
  - id: backend.scope.delete
    intent: Delete a backend scope
    question: How do I remove an OAuth scope from the backend?
  - id: backend.scope.getCategories
    intent: List backend scopes by category
    question: Which backend scopes belong to each category?
  - id: consumer.scope.getAll
    intent: List scopes assigned to me
    question: Which scopes have been assigned to my user account?
  - id: consumer.scope.getCategories
    intent: List my scopes by category
    question: Which of my assigned scopes fall into each category?
  phrasing_ops: 8
  slug: fusio-scope-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The sdk API from Fusio — 1 operation(s) for sdk.
  name: Fusio SDK API
  phrasing_intents:
  - id: backend.sdk.getAll
    intent: List backend SDKs
    question: Which SDKs are available for my backend?
  - id: backend.sdk.generate
    intent: Generate a backend SDK
    question: How do I generate a client SDK for my backend?
  phrasing_ops: 2
  slug: fusio-sdk-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The specification API from Fusio — 3 operation(s) for specification.
  name: Fusio Specification API
  phrasing_intents:
  - id: backend.specification.get
    intent: Get the TypeHub specification
    question: Where can I read the TypeHub specification?
  - id: backend.specification.publish
    intent: Publish the TypeHub specification
    question: How do I publish my TypeHub specification?
  - id: backend.specification.getChangelog
    intent: Get the TypeHub specification changelog
    question: What changed in the TypeHub specification since the last tag?
  - id: backend.specification.tag
    intent: Tag the TypeHub specification
    question: How do I create a new tag on the TypeHub specification?
  phrasing_ops: 4
  slug: fusio-specification-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The statistic API from Fusio — 17 operation(s) for statistic.
  name: Fusio Statistic API
  phrasing_intents:
  - id: backend.statistic.getActivitiesPerUser
    intent: Count a user's backend activities
    question: How many times has a given user called my backend?
  - id: backend.statistic.getCountRequests
    intent: Count backend requests
    question: How many backend requests have been made overall?
  - id: backend.statistic.getErrorsPerOperation
    intent: Count errors per backend operation
    question: Which backend operation had the most errors?
  - id: backend.statistic.getIncomingRequests
    intent: List incoming backend requests
    question: What requests are coming into my backend?
  - id: backend.statistic.getIncomingTransactions
    intent: List incoming backend transactions
    question: What transactions are coming into my backend?
  - id: backend.statistic.getIssuedTokens
    intent: Count issued backend tokens
    question: How many tokens have been issued to users?
  - id: backend.statistic.getMostUsedActivities
    intent: Find the most used backend activities
    question: Which backend activities are used most?
  - id: backend.statistic.getMostUsedApps
    intent: Find the most used backend apps
    question: Which backend apps are used most?
  phrasing_ops: 17
  slug: fusio-statistic-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The System API from Fusio — 7 operation(s) for system.
  name: Fusio System API
  phrasing_intents:
  - id: system.connection.callback
    intent: Complete OAuth2 for a connection
    question: How do I finish the OAuth2 flow for a connection?
  - id: system.meta.getAbout
    intent: Get Fusio version and links
    question: Which Fusio version is installed?
  - id: system.meta.getDebug
    intent: Echo debug data
    question: Can I echo data back for debugging?
  - id: system.meta.getHealth
    intent: Check Fusio health
    question: Is the Fusio system healthy?
  - id: system.meta.getRoutes
    intent: List system routes
    question: Which routes are available in the system?
  - id: system.meta.getSchema
    intent: Get a schema definition
    question: What does a specific schema contain?
  - id: system.payment.webhook
    intent: Handle a successful plan purchase
    question: What happens after a user buys a plan?
  phrasing_ops: 7
  slug: fusio-system-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The taxonomy API from Fusio — 2 operation(s) for taxonomy.
  name: Fusio Taxonomy API
  phrasing_intents:
  - id: backend.taxonomy.getAll
    intent: List taxonomies
    question: What taxonomies are defined in my Fusio backend?
  - id: backend.taxonomy.create
    intent: Create a taxonomy
    question: How do I define a new taxonomy for organizing my backend?
  - id: backend.taxonomy.get
    intent: Get a taxonomy
    question: What are the details of one taxonomy?
  - id: backend.taxonomy.update
    intent: Update a taxonomy
    question: How do I rename an existing taxonomy?
  - id: backend.taxonomy.move
    intent: Move items into a taxonomy
    question: How do I move existing items into a taxonomy?
  - id: backend.taxonomy.delete
    intent: Delete a taxonomy
    question: How do I delete a taxonomy?
  phrasing_ops: 6
  slug: fusio-taxonomy-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The tenant API from Fusio — 1 operation(s) for tenant.
  name: Fusio Tenant API
  phrasing_intents:
  - id: backend.tenant.setup
    intent: Set up a new tenant
    question: How do I create a new tenant for my backend?
  - id: backend.tenant.remove
    intent: Remove a tenant
    question: How do I delete a tenant I no longer need?
  phrasing_ops: 2
  slug: fusio-tenant-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The test API from Fusio — 2 operation(s) for test.
  name: Fusio Test API
  phrasing_intents:
  - id: backend.test.get
    intent: Get a backend test
    question: How do I read the result of one backend test?
  - id: backend.test.update
    intent: Update a backend test
    question: How do I change the status of a backend test?
  - id: backend.test.getAll
    intent: List backend tests
    question: Which backend tests are failing?
  - id: backend.test.refresh
    intent: Refresh all backend tests
    question: How do I re-run every backend test at once?
  - id: backend.test.run
    intent: Run all backend tests
    question: How do I kick off a full backend test run?
  phrasing_ops: 5
  slug: fusio-test-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The token API from Fusio — 4 operation(s) for token.
  name: Fusio Token API
  phrasing_intents:
  - id: backend.token.get
    intent: Get a backend token
    question: Can I look up a token by its ID in the backend?
  - id: backend.token.getAll
    intent: List backend tokens
    question: Which backend tokens were issued to a particular app?
  - id: consumer.token.getAll
    intent: List my consumer tokens
    question: What OAuth tokens have I issued as a consumer?
  - id: consumer.token.create
    intent: Create a consumer token
    question: How do I generate a new OAuth token for my own app?
  - id: consumer.token.get
    intent: Get my consumer token
    question: Can I fetch one of my own tokens by ID?
  - id: consumer.token.update
    intent: Update my consumer token
    question: Can I rename or expire one of my own tokens?
  - id: consumer.token.delete
    intent: Revoke my consumer token
    question: How do I revoke a token I issued to my own app?
  phrasing_ops: 7
  slug: fusio-token-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The transaction API from Fusio — 4 operation(s) for transaction.
  name: Fusio Transaction API
  phrasing_intents:
  - id: backend.transaction.get
    intent: Get a transaction (admin)
    question: How do I look up one transaction by its ID in the admin backend?
  - id: backend.transaction.getAll
    intent: List transactions (admin)
    question: Which transactions were processed on a given plan?
  - id: consumer.transaction.get
    intent: Get my transaction
    question: How do I check one transaction I made?
  - id: consumer.transaction.getAll
    intent: List my transactions
    question: What transactions have I made?
  phrasing_ops: 4
  slug: fusio-transaction-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The trash API from Fusio — 2 operation(s) for trash.
  name: Fusio Trash API
  phrasing_intents:
  - id: backend.trash.getAllByType
    intent: List deleted records of a trash type
    question: Which records were deleted from a particular backend type?
  - id: backend.trash.restore
    intent: Restore a deleted record
    question: How do I bring back a record I deleted from the trash?
  - id: backend.trash.getTypes
    intent: List trash types
    question: What trash types exist for backend records?
  phrasing_ops: 3
  slug: fusio-trash-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The trigger API from Fusio — 2 operation(s) for trigger.
  name: Fusio Trigger API
  phrasing_intents:
  - id: backend.trigger.getAll
    intent: List backend triggers
    question: Which backend triggers are configured in my Fusio instance?
  - id: backend.trigger.create
    intent: Create a backend trigger
    question: How do I create a backend trigger that runs an action when an event happens?
  - id: backend.trigger.get
    intent: Get a backend trigger
    question: What event and action does a specific backend trigger use?
  - id: backend.trigger.update
    intent: Update a backend trigger
    question: Can I change which action a backend trigger runs?
  - id: backend.trigger.delete
    intent: Delete a backend trigger
    question: How do I remove a backend trigger I no longer need?
  phrasing_ops: 5
  slug: fusio-trigger-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The user API from Fusio — 3 operation(s) for user.
  name: Fusio User API
  phrasing_intents:
  - id: backend.user.getAll
    intent: List backend users
    question: Which backend users are registered in Fusio?
  - id: backend.user.create
    intent: Create a backend user
    question: How do I create a new backend user?
  - id: backend.user.get
    intent: Get a backend user
    question: What role and plan does a specific backend user have?
  - id: backend.user.update
    intent: Update a backend user
    question: How do I change a backend user's email or role?
  - id: backend.user.delete
    intent: Delete a backend user
    question: How do I delete a backend user?
  - id: backend.user.resend
    intent: Resend a backend user's activation email
    question: How do I resend the activation email to a backend user?
  phrasing_ops: 6
  slug: fusio-user-api
- baseURL: https://demo.fusio-project.org
  baseurl_source: declared
  description: The webhook API from Fusio — 4 operation(s) for webhook.
  name: Fusio Webhook API
  phrasing_intents:
  - id: backend.webhook.getAll
    intent: List backend webhooks
    question: Which webhooks have been set up in the backend?
  - id: backend.webhook.create
    intent: Create a backend webhook
    question: How do I register a webhook endpoint in the backend?
  - id: backend.webhook.get
    intent: Get a backend webhook
    question: What endpoint and event does a particular backend webhook use?
  - id: backend.webhook.update
    intent: Update a backend webhook
    question: How do I change the endpoint of a backend webhook?
  - id: backend.webhook.delete
    intent: Delete a backend webhook
    question: How do I remove a webhook from the backend?
  - id: consumer.webhook.getAll
    intent: List my consumer webhooks
    question: Which webhooks have I set up as a consumer?
  - id: consumer.webhook.create
    intent: Create a consumer webhook
    question: How do I register a webhook endpoint as a consumer?
  - id: consumer.webhook.get
    intent: Get a consumer webhook
    question: What endpoint and event does my consumer webhook use?
  phrasing_ops: 10
  slug: fusio-webhook-api
artifact_total: 240
asyncapis:
- description: ''
  name: Fusio Webhooks
  slug: fusio-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/fusio/agentic-access/fusio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fusio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fusio/rules/fusio-rules.yml
  title: ''
  type: Spectral
  url: rules/fusio-rules.yml
- group: design
  href: https://artifacts.apis.io/fusio/json-ld/fusio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fusio-context.jsonld
- group: design
  href: https://artifacts.apis.io/fusio/vocabulary/fusio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fusio-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/fusio/hosts/fusio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fusio-hosts.yml
- group: build
  href: https://artifacts.apis.io/fusio/integrations/fusio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fusio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fusio/vendors/fusio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fusio-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/fusio/finops/fusio-finops.yml
  title: ''
  type: FinOps
  url: finops/fusio-finops.yml
- group: other
  href: https://artifacts.apis.io/fusio/capabilities/fusio-capability-edges.yml
  title: Fusio Business Capability Map
  type: CapabilityMap
  url: capabilities/fusio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/fusio/overlays/fusio-consumer-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fusio-consumer-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fusio/overlays/fusio-system-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fusio-system-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fusio/overlays/fusio-authorization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fusio-authorization-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.fusio-project.org/
- group: docs
  href: https://artifacts.apis.io/fusio/openapi/_original/fusio-backend.json
  title: ''
  type: OpenAPI
  url: openapi/_original/fusio-backend.json
- group: agent
  href: https://artifacts.apis.io/fusio/mcp/fusio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fusio-mcp.yml
- group: build
  href: https://artifacts.apis.io/fusio/mcp/fusio-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fusio-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fusio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fusio/well-known/fusio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fusio-well-known.yml
- group: other
  href: https://artifacts.apis.io/fusio/well-known/fusio-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/fusio-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/fusio/well-known/fusio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fusio-security.txt
- group: auth
  href: https://artifacts.apis.io/fusio/security/fusio-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fusio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fusio/security/fusio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fusio-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/fusio/errors/fusio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fusio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fusio/lifecycle/fusio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fusio-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/fusio/lifecycle/fusio-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fusio-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fusio/conformance/fusio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fusio-conformance.yml
- group: design
  href: https://artifacts.apis.io/fusio/data-model/fusio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fusio-data-model.yml
- group: design
  href: https://artifacts.apis.io/fusio/asyncapi/fusio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fusio-webhooks.yml
- group: build
  href: https://artifacts.apis.io/fusio/packages/fusio-packages.yml
  title: ''
  type: Packages
  url: packages/fusio-packages.yml
- group: build
  href: https://artifacts.apis.io/fusio/cli/fusio-cli.yml
  title: ''
  type: CLI
  url: cli/fusio-cli.yml
- group: design
  href: https://artifacts.apis.io/fusio/components/fusio-components.yml
  title: ''
  type: Components
  url: components/fusio-components.yml
- group: start
  href: https://artifacts.apis.io/fusio/sandbox/fusio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fusio-sandbox.yml
- group: other
  href: https://artifacts.apis.io/fusio/overlays/fusio-backend-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fusio-backend-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/fusio/rate-limits/fusio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fusio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fusio/plans/fusio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fusio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fusio/changelog/fusio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fusio-changelog.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fusio-project.org/developers
- group: docs
  title: ''
  type: APIReference
  url: https://demo.fusio-project.org/apps/redoc
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/apioo/fusio/milestones
- group: start
  title: ''
  type: Demo
  url: https://www.fusio-project.org/demo
- group: auth
  href: https://artifacts.apis.io/fusio/authentication/fusio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fusio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fusio/scopes/fusio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fusio-scopes.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apioo/fusio/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apioo/fusio/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apioo/fusio/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apioo/fusio/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/fusio/security/fusio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fusio-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fusio-project.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fusio-project.org/docs/bootstrap
- group: company
  title: ''
  type: Blog
  url: https://www.fusio-project.org/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/apioo/fusio/blob/master/CHANGELOG.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apioo
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apioo/fusio
- group: operate
  title: ''
  type: Support
  url: https://discord.com/invite/eMrMgwsc6e
- group: other
  title: ''
  type: Marketplace
  url: https://www.fusio-project.org/marketplace
- group: build
  title: ''
  type: SDKs
  url: https://docs.fusio-project.org/docs/backend/development/sdk
- group: commercial
  href: https://artifacts.apis.io/fusio/terms/fusio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fusio-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/fusio/data-license/fusio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fusio-data-license.yml
created: '2026-03-16'
description: 'Fusio is Apache-2.0, self-hosted API management from apioo (Christoph Kappestein, Germany). An operator installs it and builds APIs inside it: an operation binds an HTTP method and path to an action (SQL, HTTP, MongoDB, Elasticsearch, an LLM agent, or code running in a JavaScript, Python, Java or PHP worker) and a TypeSchema-defined request and response shape. Every instance then generates its own machine-readable contract live - OpenAPI 3.0.3, OpenRPC 1.3.0 and TypeAPI - and serves an RFC 9727 api-catalog, RFC 8414 and RFC 9728 OAuth metadata, OpenID Connect discovery and an RFC 9116 security.txt out of the box. It ships its own OAuth2 authorization server, an Angular developer portal, a rate-limiting and monetization layer, a webhook and trigger system, and an MCP server that turns every published operation into an agent tool. There is no vendor-hosted tier and no pricing: the software is the product.'
features:
- description: Route and manage incoming API requests with built-in rate limiting and authentication.
  name: API Gateway
- description: Self-service developer portal for API consumers to register, browse APIs, and manage access tokens.
  name: Developer Portal
- description: Execute API action logic in JavaScript, Python, Java, PHP, and other languages through worker processes.
  name: Multi-Language Workers
- description: Browse and install pre-built API actions and adapters from the Fusio marketplace.
  name: Marketplace
- description: Define and manage API request and response schemas using TypeSchema format.
  name: Schema Management
- description: Built-in OAuth2 server for securing APIs with token-based authentication.
  name: OAuth2 Authentication
- description: Configure per-app and per-user rate limits to protect API resources.
  name: Rate Limiting
- description: Define webhook subscriptions to notify consumers of events.
  name: Webhook Support
finops:
- has_sources: true
  method: derived
  name: Fusio Finops
  primary_unit: ''
  service_category: ''
  slug: fusio-finops
  template: true
image: /assets/icons/fusio.png
integrations:
- description: Connect to MySQL and PostgreSQL databases as data sources for API endpoints.
  name: MySQL and PostgreSQL
- description: Use MongoDB as a NoSQL data source for API endpoints.
  name: MongoDB
- description: Integrate with Elasticsearch for search-powered API endpoints.
  name: Elasticsearch
- description: Use RabbitMQ for asynchronous message processing in API workflows.
  name: RabbitMQ
- description: Deploy Fusio and worker containers using Docker and Docker Compose.
  name: Docker
json_schemas:
- name: Backend_AccountChangePassword
  property_count: 3
  slug: fusio-backend-account-change-password
- name: Backend_ActionCollection
  property_count: 4
  slug: fusio-backend-action-collection
- name: Backend_ActionCommitCollection
  property_count: 4
  slug: fusio-backend-action-commit-collection
- name: Backend_ActionExecuteRequest
  property_count: 5
  slug: fusio-backend-action-execute-request
- name: Backend_ActionExecuteResponse
  property_count: 3
  slug: fusio-backend-action-execute-response
- name: Backend_ActionIndex
  property_count: 1
  slug: fusio-backend-action-index
- name: Backend_Action
  property_count: 7
  slug: fusio-backend-action
- name: Backend_AgentCollection
  property_count: 4
  slug: fusio-backend-agent-collection
- name: Backend_AgentMessageCollection
  property_count: 4
  slug: fusio-backend-agent-message-collection
- name: Backend_Agent
  property_count: 14
  slug: fusio-backend-agent
- name: Backend_AppCollection
  property_count: 4
  slug: fusio-backend-app-collection
- name: Backend_App
  property_count: 12
  slug: fusio-backend-app
- name: Backend_AuditCollection
  property_count: 4
  slug: fusio-backend-audit-collection
- name: Backend_Audit
  property_count: 8
  slug: fusio-backend-audit
- name: Backend_BackupExport
  property_count: 1
  slug: fusio-backend-backup-export
- name: Backend_BackupImportResult
  property_count: 3
  slug: fusio-backend-backup-import-result
- name: Backend_BackupImport
  property_count: 1
  slug: fusio-backend-backup-import
- name: Backend_BundleCollection
  property_count: 4
  slug: fusio-backend-bundle-collection
- name: Backend_BundleCreate
  property_count: 8
  slug: fusio-backend-bundle-create
- name: Backend_Bundle
  property_count: 8
  slug: fusio-backend-bundle
- name: Backend_BundleUpdate
  property_count: 8
  slug: fusio-backend-bundle-update
- name: Backend_CategoryCollection
  property_count: 4
  slug: fusio-backend-category-collection
- name: Backend_CategoryCreate
  property_count: 2
  slug: fusio-backend-category-create
- name: Backend_Category
  property_count: 2
  slug: fusio-backend-category
- name: Backend_CategoryUpdate
  property_count: 2
  slug: fusio-backend-category-update
- name: Backend_ConfigCollection
  property_count: 4
  slug: fusio-backend-config-collection
- name: Backend_Config
  property_count: 5
  slug: fusio-backend-config
- name: Backend_ConfigUpdate
  property_count: 5
  slug: fusio-backend-config-update
- name: Backend_Connection
  property_count: 6
  slug: fusio-backend-connection
- name: Backend_CronjobCollection
  property_count: 4
  slug: fusio-backend-cronjob-collection
- name: Backend_CronjobCreate
  property_count: 8
  slug: fusio-backend-cronjob-create
- name: Backend_Cronjob
  property_count: 8
  slug: fusio-backend-cronjob
- name: Backend_CronjobUpdate
  property_count: 8
  slug: fusio-backend-cronjob-update
- name: Backend_Dashboard
  property_count: 9
  slug: fusio-backend-dashboard
- name: Backend_DatabaseRowCollection
  property_count: 4
  slug: fusio-backend-database-row-collection
- name: Backend_DatabaseTableCollection
  property_count: 4
  slug: fusio-backend-database-table-collection
- name: Backend_DatabaseTable
  property_count: 5
  slug: fusio-backend-database-table
- name: Backend_EventCollection
  property_count: 4
  slug: fusio-backend-event-collection
- name: Backend_EventCreate
  property_count: 5
  slug: fusio-backend-event-create
- name: Backend_Event
  property_count: 5
  slug: fusio-backend-event
- name: Backend_FirewallCollection
  property_count: 4
  slug: fusio-backend-firewall-collection
- name: Backend_FirewallCreate
  property_count: 6
  slug: fusio-backend-firewall-create
- name: Backend_Firewall
  property_count: 6
  slug: fusio-backend-firewall
- name: Backend_FirewallUpdate
  property_count: 6
  slug: fusio-backend-firewall-update
- name: Backend_FormCollection
  property_count: 4
  slug: fusio-backend-form-collection
- name: Backend_FormCreate
  property_count: 6
  slug: fusio-backend-form-create
- name: Backend_Form
  property_count: 6
  slug: fusio-backend-form
- name: Backend_GeneratorIndexProviders
  property_count: 1
  slug: fusio-backend-generator-index-providers
- name: Backend_GeneratorProviderChangelog
  property_count: 3
  slug: fusio-backend-generator-provider-changelog
- name: Backend_GeneratorProviderConfig
  property_count: 0
  slug: fusio-backend-generator-provider-config
- name: Backend_GeneratorProvider
  property_count: 4
  slug: fusio-backend-generator-provider
- name: Backend_HttpRequest
  property_count: 4
  slug: fusio-backend-http-request
- name: Backend_HttpResponse
  property_count: 3
  slug: fusio-backend-http-response
- name: Backend_IdentityCollection
  property_count: 4
  slug: fusio-backend-identity-collection
- name: Backend_IdentityIndex
  property_count: 1
  slug: fusio-backend-identity-index
- name: Backend_Identity
  property_count: 8
  slug: fusio-backend-identity
- name: Backend_LogCollection
  property_count: 4
  slug: fusio-backend-log-collection
- name: Backend_LogErrorCollection
  property_count: 4
  slug: fusio-backend-log-error-collection
- name: Backend_LogError
  property_count: 7
  slug: fusio-backend-log-error
- name: Backend_Log
  property_count: 9
  slug: fusio-backend-log
- name: Backend_OperationCollection
  property_count: 4
  slug: fusio-backend-operation-collection
- name: Backend_OperationCreate
  property_count: 18
  slug: fusio-backend-operation-create
- name: Backend_Operation
  property_count: 18
  slug: fusio-backend-operation
- name: Backend_OperationUpdate
  property_count: 18
  slug: fusio-backend-operation-update
- name: Backend_PageCollection
  property_count: 4
  slug: fusio-backend-page-collection
- name: Backend_PageCreate
  property_count: 6
  slug: fusio-backend-page-create
- name: Backend_Page
  property_count: 6
  slug: fusio-backend-page
- name: Backend_PlanCollection
  property_count: 4
  slug: fusio-backend-plan-collection
- name: Backend_PlanCreate
  property_count: 9
  slug: fusio-backend-plan-create
- name: Backend_Plan
  property_count: 9
  slug: fusio-backend-plan
- name: Backend_RateCollection
  property_count: 4
  slug: fusio-backend-rate-collection
- name: Backend_RateCreate
  property_count: 7
  slug: fusio-backend-rate-create
- name: Backend_Rate
  property_count: 7
  slug: fusio-backend-rate
- name: Backend_RateUpdate
  property_count: 7
  slug: fusio-backend-rate-update
- name: Backend_RoleCollection
  property_count: 4
  slug: fusio-backend-role-collection
- name: Backend_RoleCreate
  property_count: 4
  slug: fusio-backend-role-create
- name: Backend_Role
  property_count: 4
  slug: fusio-backend-role
- name: Backend_RoleUpdate
  property_count: 4
  slug: fusio-backend-role-update
- name: Backend_SchemaCollection
  property_count: 4
  slug: fusio-backend-schema-collection
- name: Backend_SchemaCommitCollection
  property_count: 4
  slug: fusio-backend-schema-commit-collection
- name: Backend_SchemaCreate
  property_count: 5
  slug: fusio-backend-schema-create
- name: Backend_SchemaPreviewResponse
  property_count: 1
  slug: fusio-backend-schema-preview-response
- name: Backend_Schema
  property_count: 5
  slug: fusio-backend-schema
- name: Backend_Scope
  property_count: 5
  slug: fusio-backend-scope
- name: Backend_SdkGenerate
  property_count: 2
  slug: fusio-backend-sdk-generate
- name: Backend_SdkMessage
  property_count: 3
  slug: fusio-backend-sdk-message
- name: Backend_SdkResponse
  property_count: 1
  slug: fusio-backend-sdk-response
- name: Backend_SpecificationChangelog
  property_count: 4
  slug: fusio-backend-specification-changelog
- name: Backend_SpecificationGet
  property_count: 1
  slug: fusio-backend-specification-get
- name: Backend_SpecificationPublish
  property_count: 3
  slug: fusio-backend-specification-publish
- name: Backend_StatisticChart
  property_count: 2
  slug: fusio-backend-statistic-chart
- name: Backend_StatisticCount
  property_count: 3
  slug: fusio-backend-statistic-count
- name: Backend_TaxonomyCollection
  property_count: 4
  slug: fusio-backend-taxonomy-collection
- name: Backend_TaxonomyCreate
  property_count: 3
  slug: fusio-backend-taxonomy-create
- name: Backend_TaxonomyMove
  property_count: 6
  slug: fusio-backend-taxonomy-move
- name: Backend_Taxonomy
  property_count: 3
  slug: fusio-backend-taxonomy
- name: Backend_TaxonomyUpdate
  property_count: 3
  slug: fusio-backend-taxonomy-update
- name: Backend_TestCollection
  property_count: 4
  slug: fusio-backend-test-collection
- name: Backend_Test
  property_count: 6
  slug: fusio-backend-test
- name: Backend_TokenCollection
  property_count: 4
  slug: fusio-backend-token-collection
- name: Backend_Token
  property_count: 7
  slug: fusio-backend-token
- name: Backend_TransactionCollection
  property_count: 4
  slug: fusio-backend-transaction-collection
- name: Backend_Transaction
  property_count: 9
  slug: fusio-backend-transaction
- name: Backend_TrashDataCollection
  property_count: 4
  slug: fusio-backend-trash-data-collection
- name: Backend_TrashRestore
  property_count: 1
  slug: fusio-backend-trash-restore
- name: Backend_TrashTypes
  property_count: 1
  slug: fusio-backend-trash-types
- name: Backend_TriggerCollection
  property_count: 4
  slug: fusio-backend-trigger-collection
- name: Backend_TriggerCreate
  property_count: 5
  slug: fusio-backend-trigger-create
- name: Backend_Trigger
  property_count: 5
  slug: fusio-backend-trigger
- name: Backend_TriggerUpdate
  property_count: 5
  slug: fusio-backend-trigger-update
- name: Backend_UserCollection
  property_count: 4
  slug: fusio-backend-user-collection
- name: Backend_UserCreate
  property_count: 12
  slug: fusio-backend-user-create
- name: Backend_User
  property_count: 11
  slug: fusio-backend-user
- name: Backend_UserUpdate
  property_count: 11
  slug: fusio-backend-user-update
- name: Backend_WebhookCollection
  property_count: 4
  slug: fusio-backend-webhook-collection
- name: Backend_Webhook
  property_count: 6
  slug: fusio-backend-webhook
- name: Common_FormContainer
  property_count: 1
  slug: fusio-common-form-container
- name: Common_Message
  property_count: 3
  slug: fusio-common-message
- name: Consumer_AgentCollection
  property_count: 4
  slug: fusio-consumer-agent-collection
- name: Consumer_AgentMessageCollection
  property_count: 4
  slug: fusio-consumer-agent-message-collection
- name: Consumer_Agent
  property_count: 3
  slug: fusio-consumer-agent
- name: Consumer_AppCollection
  property_count: 4
  slug: fusio-consumer-app-collection
- name: Consumer_AppCreate
  property_count: 3
  slug: fusio-consumer-app-create
- name: Consumer_App
  property_count: 10
  slug: fusio-consumer-app
- name: Consumer_AuthorizeMeta
  property_count: 3
  slug: fusio-consumer-authorize-meta
- name: Consumer_AuthorizeRequest
  property_count: 6
  slug: fusio-consumer-authorize-request
- name: Consumer_AuthorizeResponse
  property_count: 5
  slug: fusio-consumer-authorize-response
- name: Consumer_EventCollection
  property_count: 4
  slug: fusio-consumer-event-collection
- name: Consumer_Event
  property_count: 4
  slug: fusio-consumer-event
- name: Consumer_FormCollection
  property_count: 4
  slug: fusio-consumer-form-collection
- name: Consumer_Form
  property_count: 7
  slug: fusio-consumer-form
- name: Consumer_GrantCollection
  property_count: 4
  slug: fusio-consumer-grant-collection
- name: Consumer_IdentityCollection
  property_count: 4
  slug: fusio-consumer-identity-collection
- name: Consumer_LogCollection
  property_count: 4
  slug: fusio-consumer-log-collection
- name: Consumer_Log
  property_count: 9
  slug: fusio-consumer-log
- name: Consumer_PageCollection
  property_count: 4
  slug: fusio-consumer-page-collection
- name: Consumer_Page
  property_count: 5
  slug: fusio-consumer-page
- name: Consumer_PaymentCheckoutRequest
  property_count: 2
  slug: fusio-consumer-payment-checkout-request
- name: Consumer_PaymentCheckoutResponse
  property_count: 1
  slug: fusio-consumer-payment-checkout-response
- name: Consumer_PaymentPortalRequest
  property_count: 1
  slug: fusio-consumer-payment-portal-request
- name: Consumer_PaymentPortalResponse
  property_count: 1
  slug: fusio-consumer-payment-portal-response
- name: Consumer_PlanCollection
  property_count: 4
  slug: fusio-consumer-plan-collection
- name: Consumer_Plan
  property_count: 7
  slug: fusio-consumer-plan
- name: Consumer_TokenAccessToken
  property_count: 5
  slug: fusio-consumer-token-access-token
- name: Consumer_TokenCollection
  property_count: 4
  slug: fusio-consumer-token-collection
- name: Consumer_TokenCreate
  property_count: 3
  slug: fusio-consumer-token-create
- name: Consumer_Token
  property_count: 7
  slug: fusio-consumer-token
- name: Consumer_TransactionCollection
  property_count: 4
  slug: fusio-consumer-transaction-collection
- name: Consumer_Transaction
  property_count: 10
  slug: fusio-consumer-transaction
- name: Consumer_UserAccount
  property_count: 10
  slug: fusio-consumer-user-account
- name: Consumer_WebhookCollection
  property_count: 4
  slug: fusio-consumer-webhook-collection
- name: Consumer_WebhookCreate
  property_count: 3
  slug: fusio-consumer-webhook-create
- name: Consumer_Webhook
  property_count: 6
  slug: fusio-consumer-webhook
- name: MarketplaceActionCollection
  property_count: 4
  slug: fusio-marketplace-action-collection
- name: MarketplaceAction
  property_count: 12
  slug: fusio-marketplace-action
- name: MarketplaceAppCollection
  property_count: 4
  slug: fusio-marketplace-app-collection
- name: MarketplaceApp
  property_count: 13
  slug: fusio-marketplace-app
- name: MarketplaceBundleCollection
  property_count: 4
  slug: fusio-marketplace-bundle-collection
- name: MarketplaceBundle
  property_count: 11
  slug: fusio-marketplace-bundle
- name: Passthru
  property_count: 0
  slug: fusio-passthru
- name: System_About
  property_count: 14
  slug: fusio-system-about
- name: System_HealthCheck
  property_count: 2
  slug: fusio-system-health-check
- name: System_Route
  property_count: 1
  slug: fusio-system-route
- name: System_Schema
  property_count: 2
  slug: fusio-system-schema
jsonld:
- class_count: 120
  name: Fusio Context
  property_count: 156
  slug: fusio-context
layout: provider
mcp_servers:
- description: 'Fusio ships a first-party Model Context Protocol server inside the product itself. It is not a separate package or a hosted vendor endpoint: every Fusio instance can expose its own operations as MCP t'
  name: Fusio MCP Server
  slug: fusio-mcp-server
modified: '2026-09-16'
name: Fusio
nav: Providers
network: true
overview: 'Fusio publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Account API, Action API, Agent API, and 40 more. Tagged areas include API Management, Open Source, REST API, API Gateway, and Developer Portal.


  The Fusio catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Fusio''s developer surface includes CLI, sandbox, changelog, API reference, authentication, documentation, getting-started guide, and 51 more developer resources.'
plans:
- name: Fusio Plans Pricing
  plan_count: 0
  slug: fusio-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Fusio Rate Limits
  slug: fusio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Fusio API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: fusio-rules
scopes:
- name: Fusio Scopes
  scope_count: 58
  slug: fusio-scopes
  summary_line: 58 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 15.1
      score: 31.7
      weight: 0.15
    - against: base
      contribution: -0.71
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.16
  coverage:
    artifact_dirs: 44
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 80.8
    discoverability: 83.3
    operational_transparency: 66.7
  open_source:
    applies: true
    score: 50.0
  previous_composite: 58.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fusio/fusio-2026-06-20T181622.png
security:
- kind: authentication
  name: Fusio Authentication
  slug: fusio-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Fusio Domain Security
  slug: fusio-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fusio Vulnerability Disclosure
  slug: fusio-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: fusio-events-and-webhooks
  slug: fusio-events-and-webhooks
  url: https://artifacts.apis.io/fusio/skills/fusio-events-and-webhooks.md
- name: fusio-onboard-a-consumer
  slug: fusio-onboard-a-consumer
  url: https://artifacts.apis.io/fusio/skills/fusio-onboard-a-consumer.md
- name: fusio-publish-an-operation
  slug: fusio-publish-an-operation
  url: https://artifacts.apis.io/fusio/skills/fusio-publish-an-operation.md
- name: fusio-restore-a-deleted-record
  slug: fusio-restore-a-deleted-record
  url: https://artifacts.apis.io/fusio/skills/fusio-restore-a-deleted-record.md
slug: fusio
tags:
- API Management
- Open Source
- REST API
- API Gateway
- Developer Portal
- OpenAPI
- Self-Hosted
- MCP
use_cases:
- description: Build and publish API products with documentation, authentication, and developer onboarding.
  name: API Product Building
- description: Use Fusio as an API gateway in front of microservices for unified access control.
  name: Microservices Gateway
- description: Connect to databases and external APIs to build data integration endpoints.
  name: Data Integration
- description: Build API backends that execute logic in multiple languages without managing servers.
  name: Serverless API Backend
website: https://www.fusio-project.org/
---
