---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 86
  human_in_the_loop: 0
  name: Dixa Agentic Access
  operation_count: 157
  slug: dixa-agentic-access
  summary_line: 157 operations · 86 acting
api_count: 1
apis:
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Agents API from Dixa — 7 operation(s) for agents.
  name: Dixa Agents API
  phrasing_intents:
  - id: getAgentsPresence
    intent: List agent presence across the org
    question: Which agents are online across my whole organization right now?
  - id: getAgents
    intent: List agents and admins
    question: Who are all the agents and admins in my organization?
  - id: putAgents
    intent: Bulk update agents and admins
    question: Can I update many agents' details in one request?
  - id: postAgents
    intent: Create a single agent
    question: How do I add a new agent to the organization?
  - id: patchAgents
    intent: Bulk patch agents and admins
    question: Can I change several agents' details in one bulk patch?
  - id: getAgentsAgentidTeams
    intent: List teams an agent belongs to
    question: Which teams is a particular agent a member of?
  - id: getAgentsAgentidPresence
    intent: Get one agent's presence status
    question: Is a specific agent online right now?
  - id: postAgentsBulk
    intent: Create agents in bulk
    question: Can I add many agents to the organization at once?
  phrasing_ops: 13
  slug: dixa-agents-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Analytics API from Dixa — 5 operation(s) for analytics.
  name: Dixa Analytics API
  phrasing_intents:
  - id: getAnalyticsMetrics
    intent: List available analytics metrics
    question: Which metric IDs can I request aggregated analytics data for?
  - id: postAnalyticsMetrics
    intent: Get aggregated metric data
    question: Can I pull aggregated metric data for a period?
  - id: getAnalyticsMetricsMetricid
    intent: Describe a metric's properties
    question: What properties can I use to query a specific metric?
  - id: getAnalyticsFilterFilterattribute
    intent: List filter values for an attribute
    question: What values can I use for a given filter attribute?
  - id: getAnalyticsRecords
    intent: List available analytics records
    question: Which record IDs can I request unaggregated analytics data for?
  - id: postAnalyticsRecords
    intent: Get unaggregated data for record records
    question: How do I get raw, unaggregated data for a record?
  - id: getAnalyticsRecordsRecordid
    intent: Describe a record's properties
    question: What properties can I use to query a specific record?
  phrasing_ops: 7
  slug: dixa-analytics-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Anonymization API from Dixa — 5 operation(s) for anonymization.
  name: Dixa Anonymization API
  phrasing_intents:
  - id: patchEndusersUseridAnonymize
    intent: Anonymize an end user
    question: How do I anonymize a customer's personal data?
  - id: patchConversationsConversationidAnonymize
    intent: Anonymize a conversation
    question: How do I anonymize a conversation?
  - id: patchConversationsConversationidMessagesMessageidAnonymize
    intent: Anonymize a single message
    question: Can I anonymize just one message in a conversation?
  - id: getAnonymizationRequestRequestid
    intent: Check an anonymization request
    question: Has my anonymization request finished?
  - id: postAnonymization
    intent: Anonymize a user or conversation (deprecated)
    question: Is the old anonymize endpoint still supported?
  phrasing_ops: 5
  slug: dixa-anonymization-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Business Hours API from Dixa — 4 operation(s) for business hours.
  name: Dixa Business Hours API
  phrasing_intents:
  - id: getBusiness-hoursSchedules
    intent: List business hours schedules
    question: Which business hours schedules exist in my organization?
  - id: getBusiness-hoursSchedulesScheduleidDefinition
    intent: Get a business hours schedule definition
    question: What does a business hours schedule include?
  - id: getBusiness-hoursSchedulesScheduleidUpcoming
    intent: Get the upcoming business hours schedule
    question: When will a business hours schedule open next?
  - id: getBusiness-hoursSchedulesScheduleidStatus
    intent: Check if a business is open
    question: Is my business open right now?
  phrasing_ops: 4
  slug: dixa-business-hours-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Chatbots API from Dixa — 13 operation(s) for chatbots.
  name: Dixa Chatbots API
  phrasing_intents:
  - id: postEndusers
    intent: Create an end user
    question: How do I create a contact for a chatbot end user?
  - id: getEndusersUserid
    intent: Get an end user
    question: What contact details are stored for an end user?
  - id: getEndusersUseridConversations
    intent: List an end user's conversations
    question: Which conversations has a chatbot end user had?
  - id: putConversationsConversationidClose
    intent: Close a conversation
    question: How do I mark a chatbot conversation as closed?
  - id: putConversationsConversationidFollowup
    intent: Set a follow-up on a conversation
    question: How do I schedule a follow-up on a chatbot conversation?
  - id: putConversationsConversationidTransferQueue
    intent: Transfer a conversation to a queue
    question: How do I move a chatbot conversation to another queue?
  - id: postConversationsConversationidRatingsRatingidSubmit
    intent: Submit a conversation rating
    question: How do I submit a customer rating for a chatbot conversation?
  - id: postConversationsConversationidRatingsOffer
    intent: Offer a rating for a conversation
    question: How do I ask a customer to rate a chatbot conversation?
  phrasing_ops: 13
  slug: dixa-chatbots-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Contact Endpoints API from Dixa — 2 operation(s) for contact endpoints.
  name: Dixa Contact Endpoints API
  phrasing_intents:
  - id: getContact-endpointsContactendpointid
    intent: Look up a contact endpoint
    question: How do I see the details of one contact endpoint by its ID?
  - id: getContact-endpoints
    intent: List contact endpoints
    question: Which contact endpoints are available in my organization?
  phrasing_ops: 2
  slug: dixa-contact-endpoints-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Conversations API from Dixa — 27 operation(s) for conversations.
  name: Dixa Conversations API
  phrasing_intents:
  - id: patchConversationsConversationidAnonymize
    intent: Anonymize a conversation
    question: How do I anonymize a conversation so no agent can see its contents?
  - id: patchConversationsConversationidMessagesMessageidAnonymize
    intent: Anonymize a single message
    question: Can I redact just one message in a conversation?
  - id: putConversationsConversationidClose
    intent: Close a conversation
    question: How do I mark a conversation as closed?
  - id: putConversationsConversationidFollowup
    intent: Set a follow-up on a conversation
    question: How do I schedule a follow-up on a conversation?
  - id: putConversationsConversationidReopen
    intent: Reopen a conversation
    question: How do I reopen a conversation that was closed?
  - id: putConversationsConversationidTransferQueue
    intent: Transfer a conversation to a queue
    question: How do I move a conversation to another queue?
  - id: postConversationsConversationidNotesBulk
    intent: Add several internal notes at once
    question: Can I add a batch of internal notes to a conversation?
  - id: getConversationsConversationidNotes
    intent: List a conversation's internal notes
    question: What internal notes have been added to a conversation?
  phrasing_ops: 31
  slug: dixa-conversations-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Custom Attributes API from Dixa — 4 operation(s) for custom attributes.
  name: Dixa Custom Attributes API
  phrasing_intents:
  - id: patchEndusersUseridCustom-attributes
    intent: Update a contact's custom attributes
    question: How do I set a custom attribute on a contact?
  - id: patchConversationsConversationidCustom-attributes
    intent: Update a conversation's custom attributes
    question: How do I add a custom attribute to a conversation?
  - id: getCustom-attributesCustomattributeid
    intent: Get a custom attribute definition
    question: What type and options does a custom attribute have?
  - id: getCustom-attributes
    intent: List custom attribute definitions
    question: Which custom attributes exist in my organization?
  phrasing_ops: 4
  slug: dixa-custom-attributes-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The End Users API from Dixa — 6 operation(s) for end users.
  name: Dixa End Users API
  phrasing_intents:
  - id: getEndusers
    intent: List end users
    question: How do I find all the end users in my organization?
  - id: putEndusers
    intent: Bulk update end users
    question: Can I update many end users in one request?
  - id: postEndusers
    intent: Create an end user
    question: How do I add a new end user to the organization?
  - id: patchEndusers
    intent: Update a batch of end users
    question: Can I update several end users at once with a single request?
  - id: postEndusersBulk
    intent: Create end users in bulk
    question: Can I create many end users in a single request?
  - id: getEndusersUserid
    intent: Get an end user
    question: How do I look up one end user by id?
  - id: putEndusersUserid
    intent: Update an end user
    question: How do I change an end user's display name?
  - id: patchEndusersUserid
    intent: Patch an end user
    question: Can I change just one field on an end user?
  phrasing_ops: 11
  slug: dixa-end-users-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Internal Notes API from Dixa — 2 operation(s) for internal notes.
  name: Dixa Internal Notes API
  phrasing_intents:
  - id: postConversationsConversationidNotesBulk
    intent: Add several internal notes to a conversation
    question: How do I add multiple internal notes to a conversation at once?
  - id: getConversationsConversationidNotes
    intent: List internal notes on a conversation
    question: What internal notes have been added to a conversation?
  - id: postConversationsConversationidNotes
    intent: Add one internal note to a conversation
    question: How do I add a single internal note to a conversation?
  phrasing_ops: 3
  slug: dixa-internal-notes-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Knowledge API from Dixa — 16 operation(s) for knowledge.
  name: Dixa Knowledge API
  phrasing_intents:
  - id: getKnowledgeCollectionsCollectionid
    intent: Get a knowledge collection
    question: How do I fetch one knowledge collection by its ID?
  - id: getKnowledgeCollectionsCollectionidCatalog
    intent: Get a knowledge collection's catalog
    question: Can I see every category and article in a knowledge collection?
  - id: getKnowledgeCategoriesCategoryid
    intent: Get a knowledge category
    question: How do I read one knowledge category by ID?
  - id: getKnowledgeCategoriesCategoryidTranslations
    intent: Get a knowledge category's translations
    question: Can I see how a knowledge category is translated into other languages?
  - id: getKnowledgeArticlesArticleid
    intent: Get a knowledge article
    question: How do I fetch one knowledge article by its ID?
  - id: deleteKnowledgeArticlesArticleid
    intent: Delete a knowledge article
    question: How do I remove a knowledge article?
  - id: patchKnowledgeArticlesArticleid
    intent: Update a knowledge article
    question: Can I change the tags or owner of a knowledge article?
  - id: getKnowledgeArticlesArticleidTranslations
    intent: Get a knowledge article's translations
    question: Can I see how a knowledge article is translated into other languages?
  phrasing_ops: 19
  slug: dixa-knowledge-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Messages API from Dixa — 2 operation(s) for messages.
  name: Dixa Messages API
  phrasing_intents:
  - id: patchConversationsConversationidMessagesMessageidAnonymize
    intent: Anonymize a message in a conversation
    question: How do I redact a single message in a conversation?
  - id: getConversationsConversationidMessages
    intent: List messages in a conversation
    question: What messages have been exchanged in a conversation?
  - id: postConversationsConversationidMessages
    intent: Send a message to a conversation
    question: How do I reply to a customer in a conversation?
  phrasing_ops: 3
  slug: dixa-messages-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Organization API from Dixa — 1 operation(s) for organization.
  name: Dixa Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Get my organization's details
    question: Which organization does my API token belong to?
  phrasing_ops: 1
  slug: dixa-organization-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Queues API from Dixa — 5 operation(s) for queues.
  name: Dixa Queues API
  phrasing_intents:
  - id: getQueues
    intent: List agent queues
    question: Which agent queues exist in my organization?
  - id: postQueues
    intent: Create an agent queue
    question: How do I create a new queue for routing agents?
  - id: getQueuesQueueidMembers
    intent: List members of a queue
    question: Who are the agents and admins in a particular queue?
  - id: deleteQueuesQueueidMembers
    intent: Remove agents from a queue
    question: How do I take several agents out of a queue at once?
  - id: patchQueuesQueueidMembers
    intent: Assign agents to a queue
    question: How do I add agents to a queue?
  - id: getQueuesQueueidAvailability
    intent: Check a queue's channel availability
    question: Which channels are supported by a given queue?
  - id: getQueuesQueueid
    intent: Get a queue
    question: What are the details of one queue?
  - id: getQueuesConversation-positionCsid
    intent: Find a conversation's position in its queue
    question: How far down the queue is a conversation?
  phrasing_ops: 8
  slug: dixa-queues-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Ratings API from Dixa — 4 operation(s) for ratings.
  name: Dixa Ratings API
  phrasing_intents:
  - id: postConversationsConversationidRatingsRatingidSubmit
    intent: Submit a rating result for a conversation
    question: How do I record a customer's rating result on a conversation?
  - id: postConversationsConversationidRatingsOffer
    intent: Offer a rating for a conversation
    question: How do I ask a customer to rate a conversation?
  - id: getConversationsConversationidRating
    intent: Get a conversation's rating (deprecated)
    question: Is the old single-rating endpoint still available for a conversation?
  - id: getConversationsConversationidRatings
    intent: List a conversation's rating statuses
    question: Which questions on a survey have been answered for a conversation?
  phrasing_ops: 4
  slug: dixa-ratings-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Search API from Dixa — 1 operation(s) for search.
  name: Dixa Search API
  phrasing_intents:
  - id: getSearchConversations
    intent: Search conversations (legacy GET)
    question: How do I search conversations by text with the older GET endpoint?
  - id: postSearchConversations
    intent: Search conversations with filters
    question: How do I search conversations by text and filters in one request?
  phrasing_ops: 2
  slug: dixa-search-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Tags API from Dixa — 7 operation(s) for tags.
  name: Dixa Tags API
  phrasing_intents:
  - id: putConversationsConversationidTagsTagid
    intent: Tag a conversation
    question: How do I tag a conversation with an active tag?
  - id: deleteConversationsConversationidTagsTagid
    intent: Remove a tag from a conversation
    question: How do I remove a tag from a conversation?
  - id: postConversationsConversationidTagsBulk
    intent: Bulk tag a conversation asynchronously
    question: How do I tag a conversation with several tags at once?
  - id: getConversationsConversationidTags
    intent: List tags on a conversation
    question: Which tags are on a particular conversation?
  - id: getTags
    intent: List organization tags
    question: What tags exist in my organization?
  - id: postTags
    intent: Create a tag
    question: How do I create a new tag?
  - id: getTagsTagid
    intent: Get a tag
    question: What color and status does a specific tag have?
  - id: deleteTagsTagid
    intent: Delete a tag and its associations
    question: How do I delete a tag and everything that depends on it?
  phrasing_ops: 10
  slug: dixa-tags-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Teams API from Dixa — 4 operation(s) for teams.
  name: Dixa Teams API
  phrasing_intents:
  - id: getTeams
    intent: List teams in the organization
    question: Which teams exist in my Dixa organization?
  - id: postTeams
    intent: Create a team
    question: How do I create a new team for agents?
  - id: getTeamsTeamidAgents
    intent: List members of a team
    question: Who are the agents and admins in a team?
  - id: deleteTeamsTeamidAgents
    intent: Remove agents from a team
    question: How do I take agents off a team?
  - id: patchTeamsTeamidAgents
    intent: Add agents to a team
    question: How do I add agents to a team?
  - id: getTeamsTeamidPresence
    intent: List agent presence in a team
    question: Is each agent in a team online or away?
  - id: getTeamsTeamid
    intent: Get a team
    question: What are the details of one team?
  - id: deleteTeamsTeamid
    intent: Delete a team
    question: How do I delete a team?
  phrasing_ops: 8
  slug: dixa-teams-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Templates API from Dixa — 2 operation(s) for templates.
  name: Dixa Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List message templates
    question: Which message templates does my organization have?
  - id: deleteTemplatesTemplateid
    intent: Delete a message template
    question: Can I delete a message template that's still in use by a flow?
  phrasing_ops: 2
  slug: dixa-templates-api
- baseURL: https://dev.dixa.io/v1
  baseurl_source: declared
  description: The Webhooks API from Dixa — 4 operation(s) for webhooks.
  name: Dixa Webhooks API
  phrasing_intents:
  - id: getWebhooksWebhooksubscriptionid
    intent: Get a webhook subscription
    question: How do I look up one webhook subscription by ID?
  - id: deleteWebhooksWebhooksubscriptionid
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription?
  - id: patchWebhooksWebhooksubscriptionid
    intent: Update a webhook subscription
    question: How do I change the URL a webhook subscription posts to?
  - id: getWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions exist in my organization?
  - id: postWebhooks
    intent: Create a webhook subscription
    question: How do I start receiving webhook events for a URL?
  - id: getWebhooksWebhooksubscriptionidDelivery-status
    intent: Check a webhook subscription's delivery status
    question: Did my webhook subscription deliver its latest events?
  - id: getWebhooksWebhooksubscriptionidDelivery-statusLogsEvent
    intent: Get a webhook subscription's event delivery logs
    question: Where can I see the delivery logs for one event type on a webhook subscription?
  phrasing_ops: 7
  slug: dixa-webhooks-api
artifact_total: 64
collections:
- collection_type: open
  name: Dixa Agents API
  slug: open-dixa-agents-api
- collection_type: open
  name: Dixa Agents Analytics API
  slug: open-dixa-analytics-api
- collection_type: open
  name: Dixa Agents Anonymization API
  slug: open-dixa-anonymization-api
- collection_type: open
  name: Dixa Agents Business Hours API
  slug: open-dixa-business-hours-api
- collection_type: open
  name: Dixa Agents Chatbots API
  slug: open-dixa-chatbots-api
- collection_type: open
  name: Dixa Agents Contact Endpoints API
  slug: open-dixa-contact-endpoints-api
- collection_type: open
  name: Dixa Agents Conversations API
  slug: open-dixa-conversations-api
- collection_type: open
  name: Dixa Agents Custom Attributes API
  slug: open-dixa-custom-attributes-api
- collection_type: open
  name: Dixa Agents End Users API
  slug: open-dixa-end-users-api
- collection_type: open
  name: Dixa Agents Internal Notes API
  slug: open-dixa-internal-notes-api
- collection_type: open
  name: Dixa Agents Knowledge API
  slug: open-dixa-knowledge-api
- collection_type: open
  name: Dixa Agents Messages API
  slug: open-dixa-messages-api
- collection_type: open
  name: Dixa Agents Organization API
  slug: open-dixa-organization-api
- collection_type: open
  name: Dixa Agents Queues API
  slug: open-dixa-queues-api
- collection_type: open
  name: Dixa Agents Ratings API
  slug: open-dixa-ratings-api
- collection_type: open
  name: Dixa Agents Search API
  slug: open-dixa-search-api
- collection_type: open
  name: Dixa Agents Tags API
  slug: open-dixa-tags-api
- collection_type: open
  name: Dixa Agents Teams API
  slug: open-dixa-teams-api
- collection_type: open
  name: Dixa Agents Templates API
  slug: open-dixa-templates-api
- collection_type: open
  name: Dixa Agents Webhooks API
  slug: open-dixa-webhooks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dixa/overview
- group: other
  href: https://artifacts.apis.io/dixa/capabilities/dixa-capability-edges.yml
  title: Dixa Business Capability Map
  type: CapabilityMap
  url: capabilities/dixa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dixa/agentic-access/dixa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dixa-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dixa/security/dixa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dixa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dixa/authentication/dixa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dixa-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.dixa.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dixa.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/dixa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dixa
- group: company
  title: ''
  type: Blog
  url: https://www.dixa.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dixa.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dixa.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/dixaapp
- group: operate
  title: ''
  type: ChangeLog
  url: https://releases.dixa.help/en
- group: commercial
  href: https://artifacts.apis.io/dixa/plans/dixa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dixa-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dixa/rate-limits/dixa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dixa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dixa/finops/dixa-finops.yml
  title: ''
  type: FinOps
  url: finops/dixa-finops.yml
created: '2026-06-13'
description: Dixa is a conversational customer service platform with a REST API for managing conversations, queues, agents, routing, knowledge base articles, and customer satisfaction data. The API enables developers to build automated workflows, integrate external data into routing logic, export conversations and activity logs, manage users and teams, and access omnichannel messaging across phone, email, chat, and social channels.
examples:
- key_count: 7
  name: Getagents
  slug: getAgents
- key_count: 7
  name: Getagentsagentid
  slug: getAgentsAgentid
- key_count: 7
  name: Getconversationsconversationid
  slug: getConversationsConversationid
- key_count: 7
  name: Getqueues
  slug: getQueues
- key_count: 7
  name: Gettags
  slug: getTags
- key_count: 7
  name: Getteams
  slug: getTeams
finops:
- has_sources: true
  method: derived
  name: Dixa Finops
  primary_unit: agent
  service_category: ''
  slug: dixa-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dixa.png
json_schemas:
- name: Agent
  property_count: 12
  slug: agent
- name: Article
  property_count: 14
  slug: article
- name: Conversation
  property_count: 0
  slug: conversation
- name: EndUser
  property_count: 13
  slug: enduser
- name: Message
  property_count: 5
  slug: message
- name: Queue
  property_count: 2
  slug: queue
- name: Tag
  property_count: 4
  slug: tag
- name: Team
  property_count: 1
  slug: team
- name: WebhookSubscription
  property_count: 12
  slug: webhooksubscription
jsonld:
- class_count: 18
  name: Dixa Context
  property_count: 0
  slug: dixa-context
layout: provider
modified: '2026-06-13'
name: Dixa
nav: Providers
network: true
overview: 'Dixa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Agents API, Analytics API, Anonymization API, and 17 more. Tagged areas include Customer Service, Conversational AI, Omnichannel, Customer Experience, and Help Desk.


  The Dixa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dixa''s developer surface includes authentication, documentation, engineering blog, pricing, changelog, and 12 more developer resources.'
plans:
- name: Dixa Plans Pricing
  plan_count: 4
  slug: dixa-plans-pricing
- name: Dixa Price Estimates
  plan_count: 0
  slug: dixa-price-estimates
random_paper: 22
rate_limits:
- limit_count: 3
  name: Dixa Rate Limits
  slug: dixa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Dixa — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: dixa-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.82
      facet: regulatory
      mean: 17.9
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.29
  coverage:
    artifact_dirs: 24
    catalog_earned: 75.3
    catalog_earned_first_party: 24.0
    catalog_gap: 39.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.5
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 64.7
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 12.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dixa/dixa-2026-06-20T180054.png
security:
- kind: authentication
  name: Dixa Authentication
  slug: dixa-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dixa Domain Security
  slug: dixa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dixa
tags:
- Customer Service
- Conversational AI
- Omnichannel
- Customer Experience
- Help Desk
- Chat
- Knowledge Base
website: https://www.dixa.com
---
