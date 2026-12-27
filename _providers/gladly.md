---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Gladly Agentic Access
  operation_count: 81
  slug: gladly-agentic-access
  summary_line: 81 operations · 40 acting
api_count: 1
apis:
- description: Brand-hosted "Lookup" endpoint that Gladly calls outbound to enrich a conversation with first-party customer data. Lets brands keep system-of-record customer data in their own services while presentin
  name: Gladly Lookup API
  slug: gladly-lookup-api
- description: JavaScript chat widget loaded from the Gladly CDN. Exposes `Gladly.init`, `show`, `close`, `setUser`, `startConversation`, `navigate`, `applyCampaign`, `getAvailability`, plus a full event system (ava
  name: Gladly Chat SDK
  slug: gladly-chat-sdk
- description: Swift SDK (v1.2.5, iOS 11+) for embedding the Gladly Sidekick chat experience in iOS apps. Ships `Gladly`, `GladlySettings`, `GladlyUser`, `UIConfiguration`, `UIHeaderConfiguration`, and delegate prot
  name: Gladly Sidekick iOS SDK
  slug: gladly-sidekick-ios-sdk
- description: Kotlin SDK (Android Q / API 29+) for embedding the Gladly Sidekick chat experience in Android apps. Provides `Gladly.initialize`, `setUser`, `showChat`, `handleMessageReceived`, `getUnreadCount`, `reg
  name: Gladly Sidekick Android SDK
  slug: gladly-sidekick-android-sdk
- description: Embeddable Help Center widget that builds an FAQ/help page on a brand's website powered by Public Answers from Gladly's Answers knowledge base. Exposes a `.gladlyHC` CSS class hierarchy for fully cust
  name: Gladly Help Center
  slug: gladly-help-center
- description: Framework for building embedded "Apps" inside the Gladly Hero agent workspace. Apps surface third-party data (orders, loyalty, returns, CDP profiles) alongside the customer timeline. Authored as JavaS
  name: Gladly App Platform
  slug: gladly-app-platform
- description: Event-driven push channel that delivers Gladly platform events (conversation created/updated/closed, message created, task created/updated/closed, customer created/updated, agent state changes) to a b
  name: Gladly Webhooks
  slug: gladly-webhooks
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: An **Agent** represents the user profile of a person who helps customers in Gladly. The API allows you to lookup Agents who participated in conversations with customers.
  name: Gladly Agents API
  phrasing_intents:
  - id: getAgents
    intent: List agents
    question: Which agents are set up in our Gladly account?
  - id: getAgent
    intent: Get an agent profile
    question: What are the details of a specific agent?
  - id: getAgentCallRecording
    intent: Check an agent's call recording status
    question: Is call recording currently on for a particular agent?
  - id: updateAgentCallRecording
    intent: Turn call recording on or off for an agent
    question: How do I start recording calls for an agent?
  phrasing_ops: 4
  slug: gladly-agents-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: The **Answer Management API** allows you to create, update, and delete Answers in Gladly. To create an Answer with content, two calls would be needed. One call to create an Answer and subsequent call(
  name: Gladly Answer Management API
  phrasing_intents:
  - id: addAnswer
    intent: Add a knowledge base answer
    question: How do I add a new answer to the knowledge base?
  - id: getAnswerById
    intent: Get a knowledge base answer
    question: What does a particular knowledge base answer contain?
  - id: updateAnswer
    intent: Update a knowledge base answer
    question: Can I change the description of an existing knowledge base answer?
  - id: deleteAnswer
    intent: Delete a knowledge base answer
    question: How do I remove an answer from the knowledge base?
  - id: getAnswerContentByLanguageAndType
    intent: Get an answer's content in a language
    question: What does a knowledge base answer say in a given language?
  - id: addAnswerContentByLanguageAndType
    intent: Add or update an answer's content in a language
    question: How do I add the English version of an answer?
  - id: deleteAnswerContentByLanguageAndType
    intent: Delete an answer's content in a language
    question: How do I remove an answer's content in a specific language?
  phrasing_ops: 7
  slug: gladly-answer-management-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: An **Audience** represents a brand (or segment) specially for a multi-brand company. They are used to categorize Answers, Help Centers and Chats for the specific brands. The API allows you to lookup t
  name: Gladly Audiences API
  phrasing_intents:
  - id: getAudiences
    intent: List audiences
    question: Which audiences are defined in my Gladly account?
  phrasing_ops: 1
  slug: gladly-audiences-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: '**Business Hours** define the operating schedule for your organization. They determine when your organization is available to handle customer communications and can be used to control routing, auto-re'
  name: Gladly Business Hours API
  phrasing_intents:
  - id: getBusinessHours
    intent: List business hours configurations
    question: What business hours configurations exist in my organization?
  - id: createBusinessHours
    intent: Create a business hours configuration
    question: How do I add a new set of business hours for a team?
  - id: getBusinessHoursById
    intent: Get a business hours configuration
    question: What office hours are set for a particular configuration?
  - id: updateBusinessHours
    intent: Update a business hours configuration
    question: How do I change the office hours on an existing configuration?
  - id: deleteBusinessHours
    intent: Delete a business hours configuration
    question: Can I delete a business hours configuration?
  phrasing_ops: 5
  slug: gladly-business-hours-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: 'Communications API enables you to programmatically send messages to your customers. These messages are non-routable and non-searchable. ### Agent View ![Agent View](assets/agent-sms.png) ### Consumer '
  name: Gladly Communications API
  phrasing_intents:
  - id: sendSMS
    intent: Send an SMS to a customer
    question: How do I text a customer a one-off message from a phone number?
  - id: sendEmail
    intent: Send an email to a customer
    question: How do I email a customer without starting a conversation?
  phrasing_ops: 2
  slug: gladly-communications-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: '## Conversation A **Conversation** in Gladly contains the timeline of activity for a customer including communications to and from your organization along with other internal and external activity. Co'
  name: Gladly Conversations API
  phrasing_intents:
  - id: getConversations
    intent: List a customer's conversations
    question: What conversations has a customer had with our support?
  - id: getConversation
    intent: Get a conversation's metadata
    question: Who is assigned to a conversation and what topics does it have?
  - id: patchConversation
    intent: Assign or close a conversation
    question: How do I reassign a conversation to another agent?
  - id: createItem
    intent: Add a non-routable item to a customer's timeline
    question: How do I add a note to a customer's timeline without creating a conversation?
  - id: getItem
    intent: Get a conversation item
    question: What content is stored in a conversation item?
  - id: deleteItem
    intent: Delete a customer activity item
    question: Can I delete a customer activity item from the timeline?
  - id: getMedia
    intent: Download a recording attached to an item
    question: How do I download the audio recording of a voicemail item?
  - id: getVoiceTranscript
    intent: Get a voicemail or call transcript
    question: Can I get a transcript of a phone call or voicemail?
  phrasing_ops: 19
  slug: gladly-conversations-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A **Customer** in Gladly represents information about a customer of your organization including their profile, contact information, notes, and transactions. Customers API allows you to add, update, an
  name: Gladly Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer profile
    question: How do I create a new customer profile in Gladly?
  - id: findCustomers
    intent: Find a customer profile
    question: How do I look up a customer by phone number?
  - id: getCustomer
    intent: Get a customer profile
    question: What are the details of a specific customer?
  - id: updateCustomer
    intent: Update a customer profile
    question: How do I change a customer's email address?
  - id: deleteCustomer
    intent: Delete a customer and their conversations
    question: How do I delete a customer and all their conversations?
  phrasing_ops: 5
  slug: gladly-customers-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: An **Event** is something that has happened in Gladly. The Events API allows you to extract event details from the past 24 hours.
  name: Gladly Events API
  phrasing_intents:
  - id: getApiV1Events
    intent: Stream agent status and availability events
    question: How do I see agent status and availability changes in real time?
  phrasing_ops: 1
  slug: gladly-events-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: Export API is a simple, comprehensive, file-based data export. You can export the lifetime of your customers' conversations in Gladly to a central data repository such as your data warehouse or data l
  name: Gladly Export API
  phrasing_intents:
  - id: findSchedules
    intent: List data export schedules
    question: Which data export schedules are configured for my organization?
  - id: findJobs
    intent: List data export jobs
    question: Which data export jobs ran in the last 14 days?
  - id: getJob
    intent: Get a data export job
    question: What is the status of a specific data export job?
  - id: deleteJob
    intent: Delete a data export job
    question: Can I delete an export job that has already finished?
  - id: getFile
    intent: Download a file from an export job
    question: How do I download a file generated by a data export job?
  phrasing_ops: 5
  slug: gladly-export-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: Freeform Topics allow you to associate granular data like Order Number to a Conversation. This data can be accessed for analysis via APIs, Webhooks, and AWS EventBridge. They are powered by custom att
  name: Gladly Freeform Topics API
  phrasing_intents:
  - id: getCustomAttribute
    intent: Look up a custom attribute
    question: How do I read a custom attribute by its ID?
  phrasing_ops: 1
  slug: gladly-freeform-topics-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: An **Inbox** receives customer communications in Gladly. The communications route to the inbox according to channel and destination endpoint configuration. For example, all calls to a specific phone n
  name: Gladly Inboxes API
  phrasing_intents:
  - id: getInboxes
    intent: List inboxes
    question: Which inboxes exist in my account?
  - id: getInbox
    intent: Get an inbox
    question: What are the details of one inbox?
  phrasing_ops: 2
  slug: gladly-inboxes-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: An **Organization** contains metadata about your company that Gladly is configured with.
  name: Gladly Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get my organization's metadata
    question: What metadata is stored about my organization?
  phrasing_ops: 1
  slug: gladly-organization-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: The Payloads API from Gladly — 1 operation(s) for payloads.
  name: Gladly Payloads API
  phrasing_intents:
  - id: Events
    intent: Receive Gladly webhook events
    question: How does Gladly notify my service of events?
  phrasing_ops: 1
  slug: gladly-payloads-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A proactive conversation consists of a **campaign** and **recipients**. This APIs intended use-case would be to provide status updates to a customer and not for marketing purposes.
  name: Gladly Proactive Conversations API
  phrasing_intents:
  - id: createRecipientCollection
    intent: Create a recipient collection for a proactive campaign
    question: How do I add a batch of contacts to a proactive campaign?
  phrasing_ops: 1
  slug: gladly-proactive-conversations-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A **Public Answer** in Gladly represents a consumer-facing Answer. The Public Answers API allows you to search and retrieve Public Answers (created directly in the Gladly UI), which you can display in
  name: Gladly Public Answer API
  phrasing_intents:
  - id: searchAnswers
    intent: Search public help center answers
    question: How do I find help center answers that match a customer's search?
  - id: listAnswers
    intent: List public answers for an audience
    question: What public answers are available to a given audience?
  - id: getAnswerTitles
    intent: List Help Center answer titles
    question: What answer titles are configured in a Help Center's sections?
  - id: getAnswer
    intent: Get a public answer
    question: How do I fetch the full text of one public answer?
  phrasing_ops: 4
  slug: gladly-public-answer-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A **Report** in Gladly contains metrics that you need to run the contact center. Reports API allows you to access Gladly's reports programatically.
  name: Gladly Reports API
  phrasing_intents:
  - id: postApiV1Reports
    intent: Generate a report from a metric set
    question: How do I download a report as CSV for a date range?
  - id: postApiV1ReportsWorkSessionEvents
    intent: Report work session events
    question: How do I get the work session events report for a time range?
  phrasing_ops: 2
  slug: gladly-reports-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A task is a way to create and do internal follow-up work for a customer within Gladly. Tasks have a due date, an assignee, a description of what is needed for a customer, and can be commented on. Thes
  name: Gladly Tasks API
  phrasing_intents:
  - id: createTaskAndCustomer
    intent: Create a task and customer at the same time
    question: How do I add a task to a customer's timeline and create the customer if they don't exist?
  - id: createTask
    intent: Add a task to an existing customer's timeline
    question: How do I add a follow-up task to a customer's existing timeline?
  - id: getTasks
    intent: List a customer's tasks
    question: What tasks are open on a customer's timeline?
  - id: updateTask
    intent: Update a task
    question: How do I change the due date of an existing task?
  - id: getTask
    intent: Get a task
    question: What is the status and due date of a specific task?
  - id: createTaskComment
    intent: Comment on a task
    question: How do I add a comment to a task?
  - id: getTaskComments
    intent: List comments on a task
    question: What comments have been left on a task?
  - id: getTaskComment
    intent: Get a task comment
    question: What did a specific agent write in a task comment?
  phrasing_ops: 8
  slug: gladly-tasks-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A **Team** represents a group of Agents. They may handle particular **Inboxes** or types of work within Gladly.
  name: Gladly Teams API
  phrasing_intents:
  - id: getTeams
    intent: List support teams
    question: Which support teams exist in our Gladly account?
  - id: getTeam
    intent: Get a support team
    question: How do I look up one support team by its ID?
  phrasing_ops: 2
  slug: gladly-teams-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A **Topic** is a way of labeling a conversation in Gladly for specific business purposes. For example, an agent may apply the topic "Return" to a conversation where a customer returns merchandise. Top
  name: Gladly Topics API
  phrasing_intents:
  - id: getTopics
    intent: List conversation topics
    question: What topics are available for routing customer conversations?
  - id: addTopic
    intent: Add a conversation topic
    question: How do I add a new topic for routing customer conversations?
  - id: getTopic
    intent: Get a conversation topic
    question: What is the name and parent of a specific topic?
  - id: updateTopic
    intent: Rename or re-parent a topic
    question: How do I rename a topic?
  phrasing_ops: 4
  slug: gladly-topics-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: The User Identity API from Gladly — 1 operation(s) for user identity.
  name: Gladly User Identity API
  phrasing_intents:
  - id: createUserIdentityJWT
    intent: Create a JWT for a customer identity
    question: How do I authenticate a customer with Chat using their identity?
  phrasing_ops: 1
  slug: gladly-user-identity-api
- baseURL: https://organization.gladly.com/api/v1
  baseurl_source: declared
  description: A **Webhook** is a way to send notifications about Gladly events as a POST request to the endpoint of your choice.
  name: Gladly Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I set up a new webhook to receive events?
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my organization?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events permanently?
  - id: getWebhook
    intent: Get a webhook
    question: What events and URL does a specific webhook use?
  phrasing_ops: 5
  slug: gladly-webhooks-api
artifact_total: 171
collections:
- collection_type: postman
  name: Gladly Agents API
  slug: postman-gladly-agents-api
- collection_type: postman
  name: Gladly Agents Answer Management API
  slug: postman-gladly-answer-management-api
- collection_type: postman
  name: Gladly Agents Audiences API
  slug: postman-gladly-audiences-api
- collection_type: postman
  name: Gladly Agents Business Hours API
  slug: postman-gladly-business-hours-api
- collection_type: postman
  name: Gladly Agents Communications API
  slug: postman-gladly-communications-api
- collection_type: postman
  name: Gladly Agents Conversations API
  slug: postman-gladly-conversations-api
- collection_type: postman
  name: Gladly Agents Customers API
  slug: postman-gladly-customers-api
- collection_type: postman
  name: Gladly Agents Events API
  slug: postman-gladly-events-api
- collection_type: postman
  name: Gladly Agents Export API
  slug: postman-gladly-export-api
- collection_type: postman
  name: Gladly Agents Freeform Topics API
  slug: postman-gladly-freeform-topics-api
- collection_type: postman
  name: Gladly Agents Inboxes API
  slug: postman-gladly-inboxes-api
- collection_type: postman
  name: Gladly Agents Organization API
  slug: postman-gladly-organization-api
- collection_type: postman
  name: Gladly Agents Payloads API
  slug: postman-gladly-payloads-api
- collection_type: postman
  name: Gladly Agents Proactive Conversations API
  slug: postman-gladly-proactive-conversations-api
- collection_type: postman
  name: Gladly Agents Public Answer API
  slug: postman-gladly-public-answer-api
- collection_type: postman
  name: Gladly Agents Reports API
  slug: postman-gladly-reports-api
- collection_type: postman
  name: Gladly Agents Tasks API
  slug: postman-gladly-tasks-api
- collection_type: postman
  name: Gladly Agents Teams API
  slug: postman-gladly-teams-api
- collection_type: postman
  name: Gladly Agents Topics API
  slug: postman-gladly-topics-api
- collection_type: postman
  name: Gladly Agents User Identity API
  slug: postman-gladly-user-identity-api
- collection_type: postman
  name: Gladly Agents Webhooks API
  slug: postman-gladly-webhooks-api
- collection_type: open
  name: Gladly Agents API
  slug: open-gladly-agents-api
- collection_type: open
  name: Gladly Agents Answer Management API
  slug: open-gladly-answer-management-api
- collection_type: open
  name: Gladly Agents Audiences API
  slug: open-gladly-audiences-api
- collection_type: open
  name: Gladly Agents Business Hours API
  slug: open-gladly-business-hours-api
- collection_type: open
  name: Gladly Agents Communications API
  slug: open-gladly-communications-api
- collection_type: open
  name: Gladly Agents Conversations API
  slug: open-gladly-conversations-api
- collection_type: open
  name: Gladly Agents Customers API
  slug: open-gladly-customers-api
- collection_type: open
  name: Gladly Agents Events API
  slug: open-gladly-events-api
- collection_type: open
  name: Gladly Agents Export API
  slug: open-gladly-export-api
- collection_type: open
  name: Gladly Agents Freeform Topics API
  slug: open-gladly-freeform-topics-api
- collection_type: open
  name: Gladly Agents Inboxes API
  slug: open-gladly-inboxes-api
- collection_type: open
  name: Gladly Agents Organization API
  slug: open-gladly-organization-api
- collection_type: open
  name: Gladly Agents Payloads API
  slug: open-gladly-payloads-api
- collection_type: open
  name: Gladly Agents Proactive Conversations API
  slug: open-gladly-proactive-conversations-api
- collection_type: open
  name: Gladly Agents Public Answer API
  slug: open-gladly-public-answer-api
- collection_type: open
  name: Gladly Agents Reports API
  slug: open-gladly-reports-api
- collection_type: open
  name: Gladly API
  slug: open-gladly-rest-api
- collection_type: open
  name: Gladly Agents Tasks API
  slug: open-gladly-tasks-api
- collection_type: open
  name: Gladly Agents Teams API
  slug: open-gladly-teams-api
- collection_type: open
  name: Gladly Agents Topics API
  slug: open-gladly-topics-api
- collection_type: open
  name: Gladly Agents User Identity API
  slug: open-gladly-user-identity-api
- collection_type: open
  name: Gladly Agents Webhooks API
  slug: open-gladly-webhooks-api
common:
- group: company
  title: ''
  type: Website
  url: https://gladly.com
- group: other
  href: https://artifacts.apis.io/gladly/capabilities/gladly-capability-edges.yml
  title: Gladly Business Capability Map
  type: CapabilityMap
  url: capabilities/gladly-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/gladly/overview
- group: agent
  href: https://artifacts.apis.io/gladly/agentic-access/gladly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gladly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gladly/security/gladly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gladly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gladly/authentication/gladly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gladly-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.gladly.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gladly.com/
- group: docs
  title: REST API Reference
  type: APIReference
  url: https://developer.gladly.com/rest/
- group: operate
  title: ''
  type: Support
  url: https://help.gladly.com/
- group: start
  title: Developer Tutorials
  type: GettingStarted
  url: https://help.gladly.com/developer-tutorials/docs
- group: operate
  title: Default API Rate Limits
  type: RateLimits
  url: https://help.gladly.com/developer-tutorials/docs/default-api-rate-limits
- group: operate
  href: https://artifacts.apis.io/gladly/rate-limits/gladly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gladly-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gladly.ai/pricing/
- group: commercial
  href: https://artifacts.apis.io/gladly/plans/gladly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gladly-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/gladly/finops/gladly-finops.yml
  title: ''
  type: FinOps
  url: finops/gladly-finops.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gladly.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gladly.ai/terms-of-service/
- group: company
  title: ''
  type: Blog
  url: https://www.gladly.ai/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gladly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gladly/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/gladly
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@gladlysoftware
- group: design
  href: https://artifacts.apis.io/gladly/rules/gladly-rules.yml
  title: ''
  type: SpectralRules
  url: rules/gladly-rules.yml
- group: design
  href: https://artifacts.apis.io/gladly/vocabulary/gladly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gladly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gladly/json-ld/gladly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gladly-context.jsonld
- group: other
  title: Customers
  type: Customers
  url: ''
- group: commercial
  href: https://artifacts.apis.io/gladly/terms/gladly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gladly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gladly/privacy/gladly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gladly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gladly/eligibility/gladly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gladly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/gladly/data-license/gladly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gladly-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/gladly/claude-plugin
created: '2026-05-24'
description: Gladly is a San Francisco–based people-centered customer service AI platform. The Gladly Hero agent workspace unifies voice, chat, SMS, email, and social into a single, channel-agnostic conversation per Customer, while Gladly Sidekick AI handles routine resolutions, drafts replies, and hands off to humans with full context. Brands integrate via the REST API, the Chat SDK (Web/iOS/Android), the Help Center widget, the embedded App Platform, webhooks, and a brand-hosted Lookup API. Customers include JetBlue, Allbirds, Crate & Barrel, Warby Parker, Ulta, Nordstrom, TUMI, UGG, Tory Burch, and Breeze Airways.
examples:
- key_count: 2
  name: Gladly Conversation List Example
  slug: gladly-conversation-list-example
- key_count: 2
  name: Gladly Customer Create Example
  slug: gladly-customer-create-example
- key_count: 2
  name: Gladly Task Create Example
  slug: gladly-task-create-example
- key_count: 2
  name: Gladly Webhook Create Example
  slug: gladly-webhook-create-example
features:
- description: One channel-agnostic conversation per customer across voice, chat, SMS, email, and social — with full history visible to agents and Sidekick AI.
  name: Unified Customer Conversation
- description: AI agent that resolves routine cases end-to-end, drafts agent replies, and hands off with full context. Configured in plain English via Guides.
  name: Gladly Sidekick AI
- description: People-centric agent workspace (formerly Gladly Team) with customer timeline, topics, tasks, and inbox routing.
  name: Gladly Hero
- description: Versioned answers with audiences, topics, language scoping, and Help Center publication.
  name: Answers Knowledge Base
- description: Brand-hosted endpoint Gladly calls to enrich conversations with first-party customer data — no need to mirror profiles into Gladly.
  name: Lookup API Pattern
- description: Embedded apps inside Hero that surface third-party data (orders, loyalty, returns, CDP) next to the timeline.
  name: App Platform
- description: Push delivery of conversation, message, task, customer, and agent-state events to brand endpoints.
  name: Webhooks and Events
- description: Scheduled export jobs for agents, conversations, customers, and metrics in JSONL.
  name: Bulk Export Jobs
- description: Native voice channel with call recording, Voice AI deflection, and toll-free / local number support.
  name: Multichannel Voice
- description: Embeddable, brand-styled self-service surface backed by Public Answers.
  name: Help Center Widget
finops:
- has_sources: true
  method: derived
  name: Gladly Finops
  primary_unit: ''
  service_category: ''
  slug: gladly-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gladly.png
integrations:
- description: Native bidirectional integration — order history, customer LTV, refunds, cancellations, and discount codes from inside the conversation.
  name: Shopify
- description: E-commerce platform integration for order and customer context.
  name: BigCommerce
- description: E-commerce platform integration.
  name: Magento (Adobe Commerce)
- description: Send conversation-created and closed events from Gladly to Klaviyo for segmentation and lifecycle email flows.
  name: Klaviyo
- description: Subscription management integration for pause/skip/cancel inside conversations.
  name: Recharge
- description: Subscription billing integration.
  name: Recurly
- description: Subscription and reorder integration.
  name: Ordergroove
- description: Subscription management integration.
  name: Skio
- description: Shipment tracking and post-purchase notifications.
  name: AfterShip
- description: Returns management for e-commerce brands.
  name: Loop
- description: Returns and reverse-logistics integration.
  name: ReturnLogic
- description: Post-purchase experience and tracking.
  name: Narvar
- description: Shipping protection and order recovery.
  name: Corso
- description: Warehouse and order fulfillment.
  name: Shiphero
- description: Package protection and shipping confidence.
  name: Shipped Suite
- description: Stream Gladly events into Segment for the data warehouse and downstream tools.
  name: Segment (Source)
- description: ELT extraction of Gladly data into the data warehouse.
  name: Fivetran
- description: Reverse-ETL sync of warehouse audiences into Gladly customer profiles.
  name: HighTouch
- description: Loyalty program data surfaced in conversations.
  name: Smile.io
- description: Loyalty program data and tier-aware routing.
  name: LoyaltyLion
- description: Loyalty program integration.
  name: Zinrelo
- description: SMS marketing audience and campaign integration.
  name: Attentive
- description: Social media management integration.
  name: Emplifi
- description: Customer data and personalization platform integration.
  name: Optimizely / Zaius
- description: Reviews and Q&A integration.
  name: TurnTo
- description: In-conversation co-browse and screen-share.
  name: ScreenMeet
- description: Live-shopping and video customer support.
  name: Flip
- description: Native social messaging channel.
  name: Facebook Messenger
- description: Stream Gladly events to AWS EventBridge for serverless downstream automation.
  name: AWS EventBridge
- description: Voice-of-customer and AI assistance integration.
  name: Linc
- description: AI chatbot integration partner.
  name: Ada Support
- description: AI customer experience platform integration.
  name: Netomi
- description: Autonomous CX agent integration.
  name: Siena
- description: AI customer service automation integration.
  name: KODIF.ai
- description: On-demand agent staffing integration.
  name: AgentsOnly
- description: Clienteling and outreach for retail.
  name: Endear
- description: On-demand customer service capacity.
  name: Simplr
- description: Managed customer service operations partner.
  name: HiOperator
- description: Workforce management for forecasting and scheduling.
  name: Assembled
- description: Quality assurance and agent scoring.
  name: MaestroQA
- description: Quality, coaching, and workforce optimization.
  name: Playvox
- description: Workforce management and quality.
  name: Calabrio
- description: Customer experience and feedback.
  name: Medallia
- description: Agent feedback and coaching loop.
  name: Medallia Agent Connect
- description: CSAT survey integration.
  name: Simplesat
- description: NPS and customer satisfaction surveys.
  name: Delighted
- description: Enterprise experience management surveys.
  name: Qualtrics
- description: Voice-of-customer escalation video capture.
  name: Hark
- description: Tagging and analytics for conversations.
  name: SentiSum
- description: Form-to-conversation routing.
  name: Formspree
- description: Form data routing into Gladly.
  name: Formstack
- description: Form ingestion into customer conversations.
  name: Jotform
- description: Conversation analytics and CX insights.
  name: Idiomatic
- description: Open-source e-commerce platform integration.
  name: Spree Commerce
- description: Headless commerce integration.
  name: Swell
json_schemas:
- name: Gladly Answer
  property_count: 10
  slug: gladly-answer
- name: Gladly Conversation
  property_count: 10
  slug: gladly-conversation
- name: Gladly Customer
  property_count: 10
  slug: gladly-customer
- name: Gladly Task
  property_count: 12
  slug: gladly-task
- name: Gladly Webhook
  property_count: 7
  slug: gladly-webhook
json_structures:
- name: Gladly Answer Structure
  property_count: 0
  slug: gladly-answer-structure
- name: Gladly Conversation Structure
  property_count: 0
  slug: gladly-conversation-structure
- name: Gladly Customer Structure
  property_count: 0
  slug: gladly-customer-structure
- name: Gladly Task Structure
  property_count: 0
  slug: gladly-task-structure
- name: Gladly Webhook Structure
  property_count: 0
  slug: gladly-webhook-structure
jsonld:
- class_count: 0
  name: Gladly Context
  property_count: 5
  slug: gladly-context
layout: provider
modified: '2026-09-16'
name: Gladly
nav: Providers
network: true
overview: 'Gladly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Agents API, Answer Management API, Audiences API, and 25 more. Tagged areas include Customer Service, Customer Experience, Contact Center, AI Customer Service, and Conversations.


  The Gladly catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Gladly''s developer surface includes authentication, developer portal, documentation, API reference, support, getting-started guide, pricing, and 24 more developer resources.'
plans:
- name: Gladly Plans Pricing
  plan_count: 0
  slug: gladly-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Gladly Rate Limits
  slug: gladly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Gladly — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: gladly-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 45
  extends:
  - spectral:oas
  name: Gladly API Rules
  rule_count: 4
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 8
  slug: gladly-rules
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.97
  coverage:
    artifact_dirs: 31
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 27.3
    contract_quality: 70.4
    developer_ergonomics: 88.8
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/gladly/gladly-2026-06-20T181857.png
security:
- kind: authentication
  name: Gladly Authentication
  slug: gladly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gladly Domain Security
  slug: gladly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gladly
solutions:
- description: People-centered agent workspace for voice, chat, SMS, email, and social — formerly known as Gladly Team.
  name: Gladly Hero
- description: AI customer service agent that resolves routine cases end-to-end and hands off to human agents with full context.
  name: Gladly Sidekick AI
- description: Voice-channel AI assistant priced per minute, layered on the native voice channel.
  name: Gladly Voice AI
- description: Embedded self-service experience powered by Public Answers.
  name: Gladly Help Center
- description: Embedded apps and connectors inside the Hero workspace.
  name: Gladly App Platform
tags:
- Customer Service
- Customer Experience
- Contact Center
- AI Customer Service
- Conversations
- Sidekick AI
- Hero
- Voice
- Chat
- SMS
- Email
- Help Center
- Webhook
- Knowledge Base
use_cases:
- description: Tie order data from Shopify or BigCommerce to every conversation so agents can refund, replace, or cancel orders without leaving Hero.
  name: Retail and DTC Customer Service
- description: Manage high-touch, multi-leg voice + messaging cases for airlines, cruise lines, and resorts (JetBlue, Breeze).
  name: Travel and Hospitality Care
- description: Have Sidekick AI fully resolve order-status, return, password-reset, and FAQ traffic with seamless human handoff.
  name: AI Deflection of Routine Cases
- description: Pull loyalty tier and lifetime value from Smile.io, Zinrelo, or LoyaltyLion to prioritize and personalize support.
  name: Loyalty-Aware Service
- description: Coordinate billing, pause/skip, and renewal questions with Recharge, Recurly, Ordergroove, or Skio in-conversation.
  name: Subscription Lifecycle Support
- description: Sync customer segments from Segment, HighTouch, or Fivetran into Gladly to tailor every interaction.
  name: CDP-Driven Personalization
- description: Trigger outbound conversations from order events, delivery delays, or abandoned carts via Proactive Conversations and Communications APIs.
  name: Proactive Outreach
website: https://gladly.com
---
