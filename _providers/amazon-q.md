---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: paginated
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
  score: 40.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 103
  human_in_the_loop: 3
  name: Amazon Q Agentic Access
  operation_count: 177
  slug: amazon-q-agentic-access
  summary_line: 177 operations · 103 acting · 3 human-in-the-loop
api_count: 34
apis:
- description: API for Amazon Q Apps, a feature within Amazon Q Business that allows web experience users to create lightweight, purpose-built AI apps to fulfill specific tasks using their enterprise data. It suppor
  name: Amazon Q Business QApps API
  slug: amazon-q-business-qapps-api
- description: API for Amazon Q in Connect, a generative AI-powered customer service assistant integrated with Amazon Connect. It automatically detects customer intent during calls and chats using conversational ana
  name: Amazon Q Connect API
  slug: amazon-q-connect-api
- description: API for Amazon Q Developer in chat applications, which enables integration of Amazon Q Developer capabilities into messaging platforms. It provides descriptions, request parameters, and response forma
  name: Amazon Q Developer in Chat Applications API
  slug: amazon-q-developer-in-chat-applications-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Applications API from Amazon Q — 2 operation(s) for applications.
  name: Amazon Q Applications API
  phrasing_intents:
  - id: CreateApplication
    intent: Create a Q Business application
    question: How do I create a new Amazon Q Business application?
  - id: ListApplications
    intent: List Q Business applications
    question: Which Amazon Q Business applications exist in my account?
  - id: GetApplication
    intent: Get a Q Business application
    question: What are the details of one Q Business application?
  - id: UpdateApplication
    intent: Update a Q Business application
    question: How do I rename an existing Q Business application?
  - id: DeleteApplication
    intent: Delete a Q Business application
    question: How do I delete a Q Business application?
  phrasing_ops: 5
  slug: amazon-q-applications-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Conversations API from Amazon Q — 1 operation(s) for conversations.
  name: Amazon Q Conversations API
  phrasing_intents:
  - id: Chat
    intent: Start or continue a streaming Q Business chat
    question: How do I send a message to Q Business and get streaming responses?
  - id: ListConversations
    intent: List Q Business conversations
    question: Which Q Business conversations have I had?
  - id: ChatSync
    intent: Start or continue a non-streaming Q Business chat
    question: Can I get a single non-streaming Q Business response instead of streaming?
  - id: DeleteConversation
    intent: Delete a Q Business conversation
    question: How do I delete a Q Business chat?
  - id: ListMessages
    intent: List messages in a Q Business conversation
    question: What messages were exchanged in a Q Business chat?
  phrasing_ops: 5
  slug: amazon-q-conversations-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Data Sources API from Amazon Q — 1 operation(s) for data sources.
  name: Amazon Q Data Sources API
  phrasing_intents:
  - id: CreateDataSource
    intent: Create a data source connector
    question: How do I connect my SharePoint or S3 bucket to Q Business?
  - id: ListDataSources
    intent: List data source connectors for an index
    question: Which data source connectors are attached to my Q Business index?
  - id: GetDataSource
    intent: Get a data source connector
    question: What configuration does a specific data source connector have?
  - id: UpdateDataSource
    intent: Update a data source connector
    question: How do I change the sync schedule of an existing data source?
  - id: DeleteDataSource
    intent: Delete a data source connector
    question: How do I remove a data source connector from Q Business?
  phrasing_ops: 5
  slug: amazon-q-data-sources-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Indices API from Amazon Q — 1 operation(s) for indices.
  name: Amazon Q Indices API
  phrasing_intents:
  - id: CreateIndex
    intent: Create a Q Business index
    question: How do I create a Q Business index for my application?
  - id: ListIndices
    intent: List Q Business indices
    question: Which Q Business indices have I created?
  - id: GetIndex
    intent: Get a Q Business index
    question: What capacity and status does one of my Q Business indices have?
  - id: UpdateIndex
    intent: Update a Q Business index
    question: Can I change the capacity or document attributes of an existing index?
  - id: DeleteIndex
    intent: Delete a Q Business index
    question: How do I delete a Q Business index?
  phrasing_ops: 5
  slug: amazon-q-indices-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Aiagents API from Amazon Q — 2 operation(s) for q aiagents.
  name: Amazon Q Q Aiagents API
  phrasing_intents:
  - id: CreateAIAgent
    intent: Create an AI Agent in an assistant
    question: How do I create a new AI Agent for my Q in Connect assistant?
  - id: ListAIAgents
    intent: List AI Agents in an assistant
    question: Which AI Agents are configured in my Amazon Q in Connect assistant?
  - id: GetAIAgent
    intent: Get an AI Agent in an assistant
    question: What configuration does a specific AI Agent in my assistant have?
  - id: UpdateAIAgent
    intent: Update an AI Agent in an assistant
    question: How do I change the visibility of an existing AI Agent?
  - id: DeleteAIAgent
    intent: Delete an AI Agent from an assistant
    question: How do I remove an AI Agent from my assistant?
  phrasing_ops: 5
  slug: amazon-q-aiagents-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Aiguardrails API from Amazon Q — 2 operation(s) for q aiguardrails.
  name: Amazon Q Q Aiguardrails API
  phrasing_intents:
  - id: CreateAIGuardrail
    intent: Create an AI guardrail
    question: How do I block prompts that mention certain topics or words in my Q in Connect assistant?
  - id: ListAIGuardrails
    intent: List AI guardrails on an assistant
    question: Which AI guardrails are configured on my Q in Connect assistant?
  - id: GetAIGuardrail
    intent: Get an AI guardrail
    question: What topic and word policies does one guardrail have?
  - id: UpdateAIGuardrail
    intent: Update an AI guardrail
    question: Can I change the message a guardrail returns when it blocks a prompt?
  - id: DeleteAIGuardrail
    intent: Delete an AI guardrail
    question: How do I remove a guardrail from my Q in Connect assistant?
  phrasing_ops: 5
  slug: amazon-q-aiguardrails-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Aiprompts API from Amazon Q — 2 operation(s) for q aiprompts.
  name: Amazon Q Q Aiprompts API
  phrasing_intents:
  - id: CreateAIPrompt
    intent: Create an AI prompt on an assistant
    question: How do I add a new AI prompt to my Amazon Q in Connect assistant?
  - id: ListAIPrompts
    intent: List AI prompts on an assistant
    question: Which AI prompts are available on my Amazon Q in Connect assistant?
  - id: GetAIPrompt
    intent: Get an AI prompt on an assistant
    question: What template and model does a specific AI prompt use?
  - id: UpdateAIPrompt
    intent: Update an AI prompt on an assistant
    question: Can I change the model or inference settings of an existing AI prompt?
  - id: DeleteAIPrompt
    intent: Delete an AI prompt from an assistant
    question: How do I remove an AI prompt I no longer use?
  phrasing_ops: 5
  slug: amazon-q-aiprompts-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Assistants API from Amazon Q — 2 operation(s) for q assistants.
  name: Amazon Q Q Assistants API
  phrasing_intents:
  - id: CreateAssistant
    intent: Create an Amazon Q in Connect assistant
    question: How do I create a new Amazon Q in Connect assistant?
  - id: ListAssistants
    intent: List Amazon Q in Connect assistants
    question: Which Amazon Q in Connect assistants have I created?
  - id: GetAssistant
    intent: Get an Amazon Q in Connect assistant
    question: What type and description does one of my assistants have?
  - id: DeleteAssistant
    intent: Delete an Amazon Q in Connect assistant
    question: How do I delete an assistant I no longer need?
  phrasing_ops: 4
  slug: amazon-q-assistants-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Associations API from Amazon Q — 4 operation(s) for q associations.
  name: Amazon Q Q Associations API
  phrasing_intents:
  - id: CreateAssistantAssociation
    intent: Associate an assistant with a knowledge base
    question: How do I connect an assistant to a knowledge base?
  - id: ListAssistantAssociations
    intent: List an assistant's knowledge base associations
    question: Which knowledge base is an assistant associated with?
  - id: GetAssistantAssociation
    intent: Get an assistant's knowledge base association
    question: What knowledge base is a given assistant association linked to?
  - id: DeleteAssistantAssociation
    intent: Remove an assistant's knowledge base association
    question: How do I disconnect an assistant from its knowledge base?
  - id: CreateContentAssociation
    intent: Associate content with step-by-step guides
    question: How do I integrate step-by-step guides with a knowledge base item?
  - id: ListContentAssociations
    intent: List step-by-step guide associations for content
    question: Which step-by-step guides are associated with a piece of content?
  - id: GetContentAssociation
    intent: Get a content's step-by-step guide association
    question: Which step-by-step guide is linked to a piece of content?
  - id: DeleteContentAssociation
    intent: Remove a content's step-by-step guide association
    question: How do I unlink a step-by-step guide from content?
  phrasing_ops: 8
  slug: amazon-q-associations-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Attachments API from Amazon Q — 4 operation(s) for q attachments.
  name: Amazon Q Q Attachments API
  phrasing_intents:
  - id: DeleteAttachment
    intent: Delete an attachment from a Q Business conversation
    question: How do I remove a file attachment from a Q Business conversation?
  - id: ListAttachments
    intent: List attachments in a Q Business conversation
    question: Which files are attached to a Q Business conversation?
  - id: CreateMessageTemplateAttachment
    intent: Upload an attachment to a Q in Connect message template
    question: How do I attach a file to a Q in Connect message template?
  - id: DeleteMessageTemplateAttachment
    intent: Delete an attachment from a Q in Connect message template
    question: How do I remove a file from a Q in Connect message template?
  phrasing_ops: 4
  slug: amazon-q-attachments-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Chatcontrols API from Amazon Q — 1 operation(s) for q chatcontrols.
  name: Amazon Q Q Chatcontrols API
  phrasing_intents:
  - id: DeleteChatControlsConfiguration
    intent: Delete an application's chat controls
    question: How do I remove the chat controls from a Q Business application?
  - id: GetChatControlsConfiguration
    intent: Get an application's chat controls
    question: What chat controls are configured for my Q Business application?
  - id: UpdateChatControlsConfiguration
    intent: Update an application's chat controls
    question: How do I change the response scope of an existing Q Business app?
  phrasing_ops: 3
  slug: amazon-q-chatcontrols-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Chatresponseconfigurations API from Amazon Q — 2 operation(s) for q chatresponseconfigurations.
  name: Amazon Q Q Chatresponseconfigurations API
  phrasing_intents:
  - id: CreateChatResponseConfiguration
    intent: Create a chat response configuration
    question: How do I define how Q Business formats chat responses?
  - id: ListChatResponseConfigurations
    intent: List chat response configurations
    question: Which chat response configurations are available in my Q Business application?
  - id: DeleteChatResponseConfiguration
    intent: Delete a chat response configuration
    question: How do I remove a chat response configuration?
  - id: GetChatResponseConfiguration
    intent: Get a chat response configuration
    question: What settings does a particular chat response configuration use?
  - id: UpdateChatResponseConfiguration
    intent: Update a chat response configuration
    question: How do I change how Q Business formats chat responses?
  phrasing_ops: 5
  slug: amazon-q-chatresponseconfigurations-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Contents API from Amazon Q — 2 operation(s) for q contents.
  name: Amazon Q Q Contents API
  phrasing_intents:
  - id: GetDocumentContent
    intent: Get the source content of an ingested document
    question: How do I download the original source document that Q Business indexed?
  - id: CreateContent
    intent: Add content to a knowledge base
    question: How do I add a document to a knowledge base?
  - id: ListContents
    intent: List content in a knowledge base
    question: What content is in my knowledge base?
  - id: GetContent
    intent: Get content and its download URL
    question: Where do I get a pre-signed URL to download a piece of content?
  - id: UpdateContent
    intent: Update content in a knowledge base
    question: How do I change the title or link-out URI of content?
  - id: DeleteContent
    intent: Delete content from a knowledge base
    question: How do I remove content from a knowledge base?
  phrasing_ops: 6
  slug: amazon-q-contents-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Dataaccessors API from Amazon Q — 2 operation(s) for q dataaccessors.
  name: Amazon Q Q Dataaccessors API
  phrasing_intents:
  - id: CreateDataAccessor
    intent: Create a data accessor for an ISV
    question: How does an ISV get access to my Q Business app's data?
  - id: ListDataAccessors
    intent: List data accessors for an app
    question: Which ISVs have data accessors set up for my Q Business app?
  - id: GetDataAccessor
    intent: Get a data accessor
    question: What role and action filters does a specific data accessor use?
  - id: UpdateDataAccessor
    intent: Update a data accessor's actions
    question: Can I change the actions or filters a data accessor allows?
  - id: DeleteDataAccessor
    intent: Delete a data accessor
    question: What happens to an ISV's access when I delete its data accessor?
  phrasing_ops: 5
  slug: amazon-q-dataaccessors-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Documents API from Amazon Q — 3 operation(s) for q documents.
  name: Amazon Q Q Documents API
  phrasing_intents:
  - id: BatchDeleteDocument
    intent: Delete documents from a Q Business index
    question: How do I remove documents from an Amazon Q Business index?
  - id: BatchPutDocument
    intent: Add documents to a Q Business index
    question: How do I add documents to an Amazon Q Business index?
  - id: ListDocuments
    intent: List documents in a Q Business index
    question: Which documents are in my Q Business index?
  phrasing_ops: 3
  slug: amazon-q-documents-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Experiences API from Amazon Q — 2 operation(s) for q experiences.
  name: Amazon Q Q Experiences API
  phrasing_intents:
  - id: CreateWebExperience
    intent: Create a web experience
    question: How do I create a branded web chat experience for my Q Business app?
  - id: ListWebExperiences
    intent: List web experiences in a Q Business app
    question: Which web experiences are set up in my Q Business application?
  - id: GetWebExperience
    intent: Get a web experience
    question: What title and settings does one of my web experiences have?
  - id: UpdateWebExperience
    intent: Update a web experience
    question: How do I change the welcome message on an existing web experience?
  - id: DeleteWebExperience
    intent: Delete a web experience
    question: How do I remove a web experience from my Q Business app?
  phrasing_ops: 5
  slug: amazon-q-experiences-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Groups API from Amazon Q — 2 operation(s) for q groups.
  name: Amazon Q Q Groups API
  phrasing_intents:
  - id: DeleteGroup
    intent: Delete a group mapping
    question: How do I stop users from seeing documents only a group could see?
  - id: GetGroup
    intent: Look up a group mapping
    question: How do I see which users belong to a group in Q Business?
  - id: ListGroups
    intent: List groups mapped to users
    question: Which groups are mapped to users in my Q Business index?
  - id: PutGroup
    intent: Create or update a group mapping
    question: How do I map users to a group so they can see certain documents?
  phrasing_ops: 4
  slug: amazon-q-groups-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Importjobs API from Amazon Q — 2 operation(s) for q importjobs.
  name: Amazon Q Q Importjobs API
  phrasing_intents:
  - id: DeleteImportJob
    intent: Delete a knowledge base import job
    question: Can I delete an import job that failed?
  - id: GetImportJob
    intent: Get a knowledge base import job
    question: What status is a particular import job in?
  - id: ListImportJobs
    intent: List import jobs for a knowledge base
    question: Which import jobs have run against a knowledge base?
  - id: StartImportJob
    intent: Start importing resources into a knowledge base
    question: How do I import quick responses into a knowledge base?
  phrasing_ops: 4
  slug: amazon-q-importjobs-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Messagetemplates API from Amazon Q — 2 operation(s) for q messagetemplates.
  name: Amazon Q Q Messagetemplates API
  phrasing_intents:
  - id: CreateMessageTemplate
    intent: Create a message template
    question: How do I add a reusable message template to a knowledge base?
  - id: ListMessageTemplates
    intent: List message templates in a knowledge base
    question: Which message templates are available for my Amazon Q in Connect knowledge base?
  - id: GetMessageTemplate
    intent: Get an Amazon Q in Connect message template
    question: How do I read the prompt template that Amazon Q in Connect uses in a knowledge base?
  - id: UpdateMessageTemplate
    intent: Update a message template
    question: Can I change the content of an existing message template?
  - id: DeleteMessageTemplate
    intent: Delete an Amazon Q in Connect message template
    question: How do I delete a Q prompt template, or a version of it, from a knowledge base?
  phrasing_ops: 5
  slug: amazon-q-messagetemplates-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Operations API from Amazon Q — 32 operation(s) for q operations.
  name: Amazon Q Q Operations API
  phrasing_intents:
  - id: ListMessages
    intent: List messages in a web experience conversation
    question: Who sent each message in an Amazon Q Business web experience conversation?
  - id: CheckDocumentAccess
    intent: Check whether a user can access a document
    question: Does a given user have access to a specific document in my Q Business application?
  - id: CreateAnonymousWebExperienceUrl
    intent: Create a one-time link to a web experience
    question: How do I generate a guest link to a Q Business web experience that expires after one use?
  - id: GetMedia
    intent: Download an image from a chat message
    question: How do I download the image attached to a Q Business chat message?
  - id: ListDataSourceSyncJobs
    intent: List data source sync jobs for an index
    question: What sync jobs have run on a data source connector for my Q Business index?
  - id: ListPluginActions
    intent: List actions configured for a plugin
    question: What actions are configured for a specific plugin in my Q Business application?
  - id: ListPluginTypeActions
    intent: List actions for a plugin type
    question: Which actions are available for a given plugin type, built-in or custom?
  - id: ListPluginTypeMetadata
    intent: List metadata for all plugin types
    question: What plugin types are available for Q Business, and what metadata do they carry?
  phrasing_ops: 68
  slug: amazon-q-operations-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Plugins API from Amazon Q — 2 operation(s) for q plugins.
  name: Amazon Q Q Plugins API
  phrasing_intents:
  - id: CreatePlugin
    intent: Create a plugin for an application
    question: How do I add a new plugin to my Q Business application?
  - id: ListPlugins
    intent: List plugins attached to an application
    question: Which plugins are configured for my Q Business application?
  - id: GetPlugin
    intent: Get an application's plugin
    question: What type and state is a specific plugin in my application?
  - id: UpdatePlugin
    intent: Update an application's plugin
    question: Can I rename a plugin or change its state?
  - id: DeletePlugin
    intent: Delete a Q Business plugin
    question: How do I remove a plugin from my Q Business application?
  phrasing_ops: 5
  slug: amazon-q-plugins-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Policy API from Amazon Q — 2 operation(s) for q policy.
  name: Amazon Q Q Policy API
  phrasing_intents:
  - id: AssociatePermission
    intent: Grant an ISV cross-account access to a Q Business app
    question: How do I let an ISV call my Q Business application across accounts?
  - id: GetPolicy
    intent: Get a Q Business application's permission policy
    question: What IAM actions are allowed or denied for my Q Business application?
  - id: DisassociatePermission
    intent: Revoke an ISV's cross-account access to a Q Business app
    question: How do I revoke an ISV's access to my Q Business application?
  phrasing_ops: 3
  slug: amazon-q-policy-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Quickresponses API from Amazon Q — 2 operation(s) for q quickresponses.
  name: Amazon Q Q Quickresponses API
  phrasing_intents:
  - id: CreateQuickResponse
    intent: Create a quick response
    question: How do I add a quick response that agents can insert into replies?
  - id: ListQuickResponses
    intent: List quick responses in a knowledge base
    question: What quick responses are saved in my Q in Connect knowledge base?
  - id: GetQuickResponse
    intent: Get a quick response
    question: What content does a specific quick response hold?
  - id: UpdateQuickResponse
    intent: Update a quick response
    question: Can I change the shortcut key on an existing quick response?
  - id: DeleteQuickResponse
    intent: Delete a quick response
    question: How do I remove a quick response from a knowledge base?
  phrasing_ops: 5
  slug: amazon-q-quickresponses-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Retrievers API from Amazon Q — 2 operation(s) for q retrievers.
  name: Amazon Q Q Retrievers API
  phrasing_intents:
  - id: CreateRetriever
    intent: Add a retriever to a Q Business application
    question: How do I add a new retriever to my Q Business app?
  - id: ListRetrievers
    intent: List a Q Business application's retrievers
    question: Which retrievers are attached to my Q Business application?
  - id: GetRetriever
    intent: Get a Q Business retriever
    question: What configuration does a specific retriever have?
  - id: UpdateRetriever
    intent: Update a Q Business retriever
    question: Can I rename an existing retriever?
  - id: DeleteRetriever
    intent: Delete a Q Business retriever
    question: How do I remove a retriever from my Q Business app?
  phrasing_ops: 5
  slug: amazon-q-retrievers-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Search API from Amazon Q — 3 operation(s) for q search.
  name: Amazon Q Q Search API
  phrasing_intents:
  - id: SearchContent
    intent: Search a knowledge base
    question: How do I search a Q in Connect knowledge base for content?
  - id: SearchMessageTemplates
    intent: Search message templates in a knowledge base
    question: How do I find message templates in a Q in Connect knowledge base?
  - id: SearchQuickResponses
    intent: Search quick responses in a knowledge base
    question: How do I search the quick responses in a Q in Connect knowledge base?
  phrasing_ops: 3
  slug: amazon-q-search-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Sessions API from Amazon Q — 2 operation(s) for q sessions.
  name: Amazon Q Q Sessions API
  phrasing_intents:
  - id: CreateSession
    intent: Create a session for an assistant
    question: How do I start a new session for an Amazon Q in Connect assistant?
  - id: GetSession
    intent: Get a session's details
    question: What configuration does a session use?
  - id: UpdateSession
    intent: Update an existing session
    question: Can I change the AI agent configuration on a session I already created?
  phrasing_ops: 3
  slug: amazon-q-sessions-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Subscriptions API from Amazon Q — 2 operation(s) for q subscriptions.
  name: Amazon Q Q Subscriptions API
  phrasing_intents:
  - id: CancelSubscription
    intent: Unsubscribe a user or group from Q Business
    question: How do I stop a user from using Q Business features next month?
  - id: UpdateSubscription
    intent: Change a subscription tier
    question: How do I upgrade a user to a higher Q Business tier?
  - id: CreateSubscription
    intent: Subscribe a user or group to Q Business
    question: How do I give a user access to Q Business features?
  - id: ListSubscriptions
    intent: List subscriptions in a Q Business application
    question: Which users are subscribed to Q Business in my application?
  phrasing_ops: 4
  slug: amazon-q-subscriptions-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Tags API from Amazon Q — 2 operation(s) for q tags.
  name: Amazon Q Q Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Q Business app or data source
    question: Which tags are attached to my Amazon Q Business application or data source?
  - id: TagResource
    intent: Tag a Q Business app or data source
    question: How do I add a cost-center tag to my Q Business application?
  - id: UntagResource
    intent: Remove tags from a Q Business app or data source
    question: Can I remove a tag from my Q Business application?
  - id: ListTagsForResource
    intent: List tags on an Amazon Q Apps resource
    question: Which tags are on my Amazon Q Apps resource?
  - id: TagResource
    intent: Tag an Amazon Q Apps resource
    question: How do I tag an Amazon Q Apps resource with a department key?
  - id: UntagResource
    intent: Untag an Amazon Q Apps resource
    question: Can I remove tags from an Amazon Q Apps resource?
  - id: ListTagsForResource
    intent: List tags on a QBusiness resource
    question: Which tags are applied to my QBusiness index?
  - id: TagResource
    intent: Tag a QBusiness resource
    question: How do I tag a QBusiness index with project and owner?
  phrasing_ops: 9
  slug: amazon-q-tags-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Users API from Amazon Q — 2 operation(s) for q users.
  name: Amazon Q Q Users API
  phrasing_intents:
  - id: CreateUser
    intent: Create a QBusiness user mapping
    question: How do I map a user's email to a UUID in QBusiness?
  - id: DeleteUser
    intent: Delete a QBusiness user mapping
    question: How do I remove a user's email mapping from QBusiness?
  - id: GetUser
    intent: Look up a QBusiness user mapping
    question: What UUID is mapped to a user's email in QBusiness?
  - id: UpdateUser
    intent: Update a QBusiness user mapping
    question: How do I change the aliases on an existing user mapping?
  phrasing_ops: 4
  slug: amazon-q-users-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Q Versions API from Amazon Q — 7 operation(s) for q versions.
  name: Amazon Q Q Versions API
  phrasing_intents:
  - id: CreateAIAgentVersion
    intent: Create a version of an AI Agent
    question: How do I create a new version of an AI Agent?
  - id: ListAIAgentVersions
    intent: List versions of an AI Agent
    question: What versions exist for my Amazon Q in Connect AI Agent?
  - id: DeleteAIAgentVersion
    intent: Delete an AI Agent version
    question: How do I delete an old version of an AI Agent?
  - id: CreateAIGuardrailVersion
    intent: Create a version of an AI Guardrail
    question: How do I create a new version of an AI Guardrail?
  - id: ListAIGuardrailVersions
    intent: List versions of an AI Guardrail
    question: What versions exist for my Amazon Q in Connect AI Guardrail?
  - id: DeleteAIGuardrailVersion
    intent: Delete an AI Guardrail version
    question: How do I delete an old version of an AI Guardrail?
  - id: CreateAIPromptVersion
    intent: Create a version of an AI Prompt
    question: How do I create a new version of an AI Prompt?
  - id: ListAIPromptVersions
    intent: List versions of an AI prompt
    question: Which versions exist for a Q in Connect AI prompt?
  phrasing_ops: 11
  slug: amazon-q-versions-api
- baseURL: https://qbusiness.{region}.amazonaws.com
  baseurl_source: declared
  description: The Knowledge Bases API from Amazon Q — 2 operation(s) for knowledge bases.
  name: Amazon Q Knowledge Bases API
  phrasing_intents:
  - id: CreateKnowledgeBase
    intent: Create a knowledge base
    question: How do I create a knowledge base for my QBusiness app?
  - id: ListKnowledgeBases
    intent: List knowledge bases
    question: Which QBusiness knowledge bases do I have?
  - id: GetKnowledgeBase
    intent: Get a knowledge base
    question: What type and source does a particular knowledge base have?
  - id: DeleteKnowledgeBase
    intent: Delete a knowledge base
    question: How do I delete a knowledge base?
  phrasing_ops: 4
  slug: amazon-q-knowledge-bases-api
artifact_total: 269
collections:
- collection_type: postman
  name: Amazon Q Business Applications API
  slug: postman-amazon-q-applications-api
- collection_type: postman
  name: Amazon Q Business Applications Conversations API
  slug: postman-amazon-q-conversations-api
- collection_type: postman
  name: Amazon Q Business Applications Data Sources API
  slug: postman-amazon-q-data-sources-api
- collection_type: postman
  name: Amazon Q Business Applications Indices API
  slug: postman-amazon-q-indices-api
- collection_type: open
  name: Amazon Q Business Applications API
  slug: open-amazon-q-applications-api
- collection_type: open
  name: Amazon Q Business Applications Conversations API
  slug: open-amazon-q-conversations-api
- collection_type: open
  name: Amazon Q Business Applications Data Sources API
  slug: open-amazon-q-data-sources-api
- collection_type: open
  name: Amazon Q Business Applications Indices API
  slug: open-amazon-q-indices-api
- collection_type: open
  name: Amazon Q Business API
  slug: open-amazon-q
common:
- group: design
  href: https://artifacts.apis.io/amazon-q/rules/amazon-q-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-q-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/rules/amazon-q-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-q-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/rules/amazon-q-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-q-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/json-ld/amazon-q-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-q-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-q/vocabulary/amazon-q-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-q-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/data-model/amazon-q-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-q-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/conventions/amazon-q-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-q-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/conventions/amazon-q-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-q-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-q/errors/amazon-q-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-q-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/conformance/amazon-q-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-q-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-q/llms/amazon-q-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-q-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-q/mcp/amazon-q-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-q-mcp.yml
- group: auth
  href: https://artifacts.apis.io/amazon-q/well-known/amazon-q-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-q-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-q/well-known/amazon-q-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-q-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-q/well-known/amazon-q-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-q-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-q/hosts/amazon-q-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-q-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-q/integrations/amazon-q-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-q-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-q/vendors/amazon-q-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-q-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-q/packages/amazon-q-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-q-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: other
  href: https://artifacts.apis.io/amazon-q/capabilities/amazon-q-capability-edges.yml
  title: Amazon Q Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-q-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/amazon-q/rate-limits/amazon-q-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-q-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-q/finops/amazon-q-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-q-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-q/plans/amazon-q-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-q-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/q/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/aws/amazon-q-connectjs/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/aws/amazon-q-connectjs/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/aws/amazon-q-connectjs/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/aws/amazon-q-connectjs/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/aws/amazon-q-connectjs/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-q/overview
- group: agent
  href: https://artifacts.apis.io/amazon-q/agentic-access/amazon-q-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-q-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-q/security/amazon-q-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-q-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-q/security/amazon-q-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-q-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-q/security/amazon-q-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-q-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-q/authentication/amazon-q-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-q-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/q/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/q/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/amazonq/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/q/faqs/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/q/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: start
  title: ''
  type: Portal
  url: https://console.aws.amazon.com/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: operate
  title: ''
  type: Community
  url: https://repost.aws/tags/TALmcXzmfeRaKOzrBowJ9cJQ/amazon-q
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-q/json-ld/amazon-q-openapi-application-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-q-openapi-application-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-q/json-ld/amazon-q-openapi-conversation-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-q-openapi-conversation-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-q/json-ld/amazon-q-openapi-data-source-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-q-openapi-data-source-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-q/json-ld/amazon-q-openapi-index-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-q-openapi-index-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-q/json-ld/amazon-q-openapi-message-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-q-openapi-message-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-q/json-schema/amazon-q-openapi-application-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-q-openapi-application-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-q/json-schema/amazon-q-openapi-conversation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-q-openapi-conversation-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-q/json-schema/amazon-q-openapi-data-source-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-q-openapi-data-source-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-q/json-schema/amazon-q-openapi-index-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-q-openapi-index-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-q/json-schema/amazon-q-openapi-message-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-q-openapi-message-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-q/json-structure/amazon-q-openapi-application-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-q-openapi-application-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-q/json-structure/amazon-q-openapi-conversation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-q-openapi-conversation-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-q/json-structure/amazon-q-openapi-data-source-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-q-openapi-data-source-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-q/json-structure/amazon-q-openapi-index-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-q-openapi-index-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-q/json-structure/amazon-q-openapi-message-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-q-openapi-message-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-q/examples/amazon-q-openapi-application-example.json
  title: ''
  type: Examples
  url: examples/amazon-q-openapi-application-example.json
- group: build
  href: https://artifacts.apis.io/amazon-q/examples/amazon-q-openapi-conversation-example.json
  title: ''
  type: Examples
  url: examples/amazon-q-openapi-conversation-example.json
- group: build
  href: https://artifacts.apis.io/amazon-q/examples/amazon-q-openapi-data-source-example.json
  title: ''
  type: Examples
  url: examples/amazon-q-openapi-data-source-example.json
- group: build
  href: https://artifacts.apis.io/amazon-q/examples/amazon-q-openapi-index-example.json
  title: ''
  type: Examples
  url: examples/amazon-q-openapi-index-example.json
- group: build
  href: https://artifacts.apis.io/amazon-q/examples/amazon-q-openapi-message-example.json
  title: ''
  type: Examples
  url: examples/amazon-q-openapi-message-example.json
- group: design
  href: https://artifacts.apis.io/amazon-q/rules/amazon-q-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-q-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-q/vocabulary/amazon-q-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-q-vocabulary.yaml
- group: docs
  href: https://artifacts.apis.io/amazon-q/openapi/_superseded/amazon-q-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_superseded/amazon-q-openapi.yml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-q/terms/amazon-q-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-q-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-q/privacy/amazon-q-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-q-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-q/compliance/amazon-q-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-q-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-q/eligibility/amazon-q-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-q-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-q/ai-preferences/amazon-q-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-q-ai-preferences.yml
created: 2024-01-15 00:00:00+00:00
description: Amazon Q is a generative AI-powered assistant that helps with various tasks including answering questions, generating content, and taking actions based on your enterprise data and systems. It is available in multiple product variants including Amazon Q Business for enterprise knowledge, Amazon Q Developer for software development, and Amazon Q in Connect for customer service agents.
examples:
- key_count: 5
  name: Amazon Q Openapi Application Example
  slug: amazon-q-openapi-application-example
- key_count: 3
  name: Amazon Q Openapi Conversation Example
  slug: amazon-q-openapi-conversation-example
- key_count: 4
  name: Amazon Q Openapi Data Source Example
  slug: amazon-q-openapi-data-source-example
- key_count: 3
  name: Amazon Q Openapi Index Example
  slug: amazon-q-openapi-index-example
- key_count: 4
  name: Amazon Q Openapi Message Example
  slug: amazon-q-openapi-message-example
finops:
- has_sources: true
  method: derived
  name: Amazon Q Finops
  primary_unit: user
  service_category: ''
  slug: amazon-q-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-q.png
json_schemas:
- name: Application
  property_count: 5
  slug: amazon-q-application
- name: AssociatePermissionRequest
  property_count: 5
  slug: amazon-q-associate-permission-request
- name: AssociatePermissionResponse
  property_count: 1
  slug: amazon-q-associate-permission-response
- name: BatchDeleteDocumentRequest
  property_count: 4
  slug: amazon-q-batch-delete-document-request
- name: BatchDeleteDocumentResponse
  property_count: 1
  slug: amazon-q-batch-delete-document-response
- name: BatchPutDocumentRequest
  property_count: 5
  slug: amazon-q-batch-put-document-request
- name: BatchPutDocumentResponse
  property_count: 1
  slug: amazon-q-batch-put-document-response
- name: CancelSubscriptionRequest
  property_count: 2
  slug: amazon-q-cancel-subscription-request
- name: ChatInput
  property_count: 7
  slug: amazon-q-chat-input
- name: ChatSyncInput
  property_count: 13
  slug: amazon-q-chat-sync-input
- name: ChatSyncOutput
  property_count: 8
  slug: amazon-q-chat-sync-output
- name: Conversation
  property_count: 3
  slug: amazon-q-conversation
- name: CreateAIAgentRequest
  property_count: 8
  slug: amazon-q-create-aiagent-request
- name: CreateAIAgentVersionRequest
  property_count: 4
  slug: amazon-q-create-aiagent-version-request
- name: CreateAIGuardrailRequest
  property_count: 13
  slug: amazon-q-create-aiguardrail-request
- name: CreateAIGuardrailVersionRequest
  property_count: 4
  slug: amazon-q-create-aiguardrail-version-request
- name: CreateAIPromptRequest
  property_count: 12
  slug: amazon-q-create-aiprompt-request
- name: CreateAIPromptVersionRequest
  property_count: 4
  slug: amazon-q-create-aiprompt-version-request
- name: CreateApplicationRequest
  property_count: 14
  slug: amazon-q-create-application-request
- name: CreateApplicationResponse
  property_count: 2
  slug: amazon-q-create-application-response
- name: CreateAssistantAssociationRequest
  property_count: 5
  slug: amazon-q-create-assistant-association-request
- name: CreateAssistantRequest
  property_count: 6
  slug: amazon-q-create-assistant-request
- name: CreateAssistantResponse
  property_count: 1
  slug: amazon-q-create-assistant-response
- name: CreateChatResponseConfigurationRequest
  property_count: 5
  slug: amazon-q-create-chat-response-configuration-request
- name: CreateChatResponseConfigurationResponse
  property_count: 2
  slug: amazon-q-create-chat-response-configuration-response
- name: CreateContentAssociationRequest
  property_count: 6
  slug: amazon-q-create-content-association-request
- name: CreateContentRequest
  property_count: 8
  slug: amazon-q-create-content-request
- name: CreateDataAccessorRequest
  property_count: 7
  slug: amazon-q-create-data-accessor-request
- name: CreateDataAccessorResponse
  property_count: 3
  slug: amazon-q-create-data-accessor-response
- name: CreateDataSourceRequest
  property_count: 12
  slug: amazon-q-create-data-source-request
- name: CreateIndexRequest
  property_count: 7
  slug: amazon-q-create-index-request
- name: CreateKnowledgeBaseRequest
  property_count: 9
  slug: amazon-q-create-knowledge-base-request
- name: CreateKnowledgeBaseResponse
  property_count: 1
  slug: amazon-q-create-knowledge-base-response
- name: CreateMessageTemplateAttachmentRequest
  property_count: 6
  slug: amazon-q-create-message-template-attachment-request
- name: CreateMessageTemplateAttachmentResponse
  property_count: 1
  slug: amazon-q-create-message-template-attachment-response
- name: CreateMessageTemplateRequest
  property_count: 11
  slug: amazon-q-create-message-template-request
- name: CreateMessageTemplateVersionRequest
  property_count: 3
  slug: amazon-q-create-message-template-version-request
- name: CreatePluginRequest
  property_count: 8
  slug: amazon-q-create-plugin-request
- name: CreatePluginResponse
  property_count: 3
  slug: amazon-q-create-plugin-response
- name: CreateQAppOutput
  property_count: 12
  slug: amazon-q-create-qapp-output
- name: CreateQuickResponseRequest
  property_count: 12
  slug: amazon-q-create-quick-response-request
- name: CreateRetrieverRequest
  property_count: 7
  slug: amazon-q-create-retriever-request
- name: CreateSessionRequest
  property_count: 10
  slug: amazon-q-create-session-request
- name: CreateSessionResponse
  property_count: 1
  slug: amazon-q-create-session-response
- name: CreateSubscriptionRequest
  property_count: 4
  slug: amazon-q-create-subscription-request
- name: CreateSubscriptionResponse
  property_count: 4
  slug: amazon-q-create-subscription-response
- name: CreateUserRequest
  property_count: 4
  slug: amazon-q-create-user-request
- name: CreateWebExperienceRequest
  property_count: 12
  slug: amazon-q-create-web-experience-request
- name: DataQappsTagResourceRequest
  property_count: 2
  slug: amazon-q-data-qapps-tag-resource-request
- name: DataQappsUntagResourceRequest
  property_count: 2
  slug: amazon-q-data-qapps-untag-resource-request
- name: DataSource
  property_count: 4
  slug: amazon-q-datasource
- name: DeleteAIAgentRequest
  property_count: 2
  slug: amazon-q-delete-aiagent-request
- name: DeleteAIGuardrailRequest
  property_count: 2
  slug: amazon-q-delete-aiguardrail-request
- name: DeleteAIPromptRequest
  property_count: 2
  slug: amazon-q-delete-aiprompt-request
- name: DeleteAssistantRequest
  property_count: 1
  slug: amazon-q-delete-assistant-request
- name: DeleteAttachmentRequest
  property_count: 4
  slug: amazon-q-delete-attachment-request
- name: DeleteChatControlsConfigurationRequest
  property_count: 1
  slug: amazon-q-delete-chat-controls-configuration-request
- name: DeleteChatControlsConfigurationResponse
  property_count: 0
  slug: amazon-q-delete-chat-controls-configuration-response
- name: DeleteContentAssociationRequest
  property_count: 3
  slug: amazon-q-delete-content-association-request
- name: DeleteConversationRequest
  property_count: 3
  slug: amazon-q-delete-conversation-request
- name: DeleteDataSourceRequest
  property_count: 3
  slug: amazon-q-delete-data-source-request
- name: DeleteGroupRequest
  property_count: 4
  slug: amazon-q-delete-group-request
- name: DeleteImportJobRequest
  property_count: 2
  slug: amazon-q-delete-import-job-request
- name: DeleteKnowledgeBaseRequest
  property_count: 1
  slug: amazon-q-delete-knowledge-base-request
- name: DeleteMessageTemplateAttachmentRequest
  property_count: 3
  slug: amazon-q-delete-message-template-attachment-request
- name: DeleteMessageTemplateRequest
  property_count: 2
  slug: amazon-q-delete-message-template-request
- name: DeleteQuickResponseRequest
  property_count: 2
  slug: amazon-q-delete-quick-response-request
- name: DeleteRetrieverRequest
  property_count: 2
  slug: amazon-q-delete-retriever-request
- name: DeleteUserRequest
  property_count: 2
  slug: amazon-q-delete-user-request
- name: DeleteWebExperienceRequest
  property_count: 2
  slug: amazon-q-delete-web-experience-request
- name: DisassociatePermissionRequest
  property_count: 2
  slug: amazon-q-disassociate-permission-request
- name: DisassociatePermissionResponse
  property_count: 0
  slug: amazon-q-disassociate-permission-response
- name: GetAIAgentRequest
  property_count: 2
  slug: amazon-q-get-aiagent-request
- name: GetAIGuardrailRequest
  property_count: 2
  slug: amazon-q-get-aiguardrail-request
- name: GetAIPromptRequest
  property_count: 2
  slug: amazon-q-get-aiprompt-request
- name: GetApplicationResponse
  property_count: 19
  slug: amazon-q-get-application-response
- name: GetAssistantRequest
  property_count: 1
  slug: amazon-q-get-assistant-request
- name: GetChatControlsConfigurationRequest
  property_count: 3
  slug: amazon-q-get-chat-controls-configuration-request
- name: GetChatControlsConfigurationResponse
  property_count: 7
  slug: amazon-q-get-chat-controls-configuration-response
- name: GetChatResponseConfigurationResponse
  property_count: 6
  slug: amazon-q-get-chat-response-configuration-response
- name: GetContentAssociationRequest
  property_count: 3
  slug: amazon-q-get-content-association-request
- name: GetContentRequest
  property_count: 2
  slug: amazon-q-get-content-request
- name: GetDataAccessorRequest
  property_count: 2
  slug: amazon-q-get-data-accessor-request
- name: GetDataAccessorResponse
  property_count: 10
  slug: amazon-q-get-data-accessor-response
- name: GetDataSourceResponse
  property_count: 17
  slug: amazon-q-get-data-source-response
- name: GetDocumentContentRequest
  property_count: 5
  slug: amazon-q-get-document-content-request
- name: GetDocumentContentResponse
  property_count: 2
  slug: amazon-q-get-document-content-response
- name: GetGroupRequest
  property_count: 4
  slug: amazon-q-get-group-request
- name: GetGroupResponse
  property_count: 2
  slug: amazon-q-get-group-response
- name: GetImportJobRequest
  property_count: 2
  slug: amazon-q-get-import-job-request
- name: GetImportJobResponse
  property_count: 1
  slug: amazon-q-get-import-job-response
- name: GetIndexRequest
  property_count: 2
  slug: amazon-q-get-index-request
- name: GetIndexResponse
  property_count: 13
  slug: amazon-q-get-index-response
- name: GetKnowledgeBaseRequest
  property_count: 1
  slug: amazon-q-get-knowledge-base-request
- name: GetLibraryItemOutput
  property_count: 13
  slug: amazon-q-get-library-item-output
- name: GetMessageTemplateRequest
  property_count: 2
  slug: amazon-q-get-message-template-request
- name: GetPluginResponse
  property_count: 12
  slug: amazon-q-get-plugin-response
- name: GetPolicyRequest
  property_count: 1
  slug: amazon-q-get-policy-request
- name: GetPolicyResponse
  property_count: 1
  slug: amazon-q-get-policy-response
- name: GetQAppOutput
  property_count: 13
  slug: amazon-q-get-qapp-output
- name: GetQuickResponseRequest
  property_count: 2
  slug: amazon-q-get-quick-response-request
- name: GetRetrieverResponse
  property_count: 10
  slug: amazon-q-get-retriever-response
- name: GetSessionRequest
  property_count: 2
  slug: amazon-q-get-session-request
- name: GetSessionResponse
  property_count: 1
  slug: amazon-q-get-session-response
- name: GetUserRequest
  property_count: 2
  slug: amazon-q-get-user-request
- name: GetUserResponse
  property_count: 1
  slug: amazon-q-get-user-response
- name: GetWebExperienceResponse
  property_count: 18
  slug: amazon-q-get-web-experience-response
- name: Index
  property_count: 3
  slug: amazon-q-index
- name: ListAIAgentVersionsRequest
  property_count: 5
  slug: amazon-q-list-aiagent-versions-request
- name: ListAIAgentsRequest
  property_count: 4
  slug: amazon-q-list-aiagents-request
- name: ListAIAgentsResponse
  property_count: 2
  slug: amazon-q-list-aiagents-response
- name: ListAIGuardrailsRequest
  property_count: 3
  slug: amazon-q-list-aiguardrails-request
- name: ListAIGuardrailsResponse
  property_count: 2
  slug: amazon-q-list-aiguardrails-response
- name: ListAIPromptVersionsRequest
  property_count: 5
  slug: amazon-q-list-aiprompt-versions-request
- name: ListAIPromptsRequest
  property_count: 4
  slug: amazon-q-list-aiprompts-request
- name: ListAIPromptsResponse
  property_count: 2
  slug: amazon-q-list-aiprompts-response
- name: ListApplicationsRequest
  property_count: 2
  slug: amazon-q-list-applications-request
- name: ListApplicationsResponse
  property_count: 2
  slug: amazon-q-list-applications-response
- name: ListAssistantAssociationsRequest
  property_count: 3
  slug: amazon-q-list-assistant-associations-request
- name: ListAssistantsRequest
  property_count: 2
  slug: amazon-q-list-assistants-request
- name: ListAssistantsResponse
  property_count: 2
  slug: amazon-q-list-assistants-response
- name: ListAttachmentsRequest
  property_count: 5
  slug: amazon-q-list-attachments-request
- name: ListAttachmentsResponse
  property_count: 2
  slug: amazon-q-list-attachments-response
- name: ListChatResponseConfigurationsRequest
  property_count: 3
  slug: amazon-q-list-chat-response-configurations-request
- name: ListChatResponseConfigurationsResponse
  property_count: 2
  slug: amazon-q-list-chat-response-configurations-response
- name: ListContentAssociationsRequest
  property_count: 4
  slug: amazon-q-list-content-associations-request
- name: ListContentsRequest
  property_count: 3
  slug: amazon-q-list-contents-request
- name: ListConversationsRequest
  property_count: 4
  slug: amazon-q-list-conversations-request
- name: ListDataAccessorsRequest
  property_count: 3
  slug: amazon-q-list-data-accessors-request
- name: ListDataSourcesRequest
  property_count: 4
  slug: amazon-q-list-data-sources-request
- name: ListDataSourcesResponse
  property_count: 2
  slug: amazon-q-list-data-sources-response
- name: ListDocumentsRequest
  property_count: 5
  slug: amazon-q-list-documents-request
- name: ListDocumentsResponse
  property_count: 2
  slug: amazon-q-list-documents-response
- name: ListGroupsRequest
  property_count: 6
  slug: amazon-q-list-groups-request
- name: ListGroupsResponse
  property_count: 2
  slug: amazon-q-list-groups-response
- name: ListImportJobsRequest
  property_count: 3
  slug: amazon-q-list-import-jobs-request
- name: ListImportJobsResponse
  property_count: 2
  slug: amazon-q-list-import-jobs-response
- name: ListIndicesRequest
  property_count: 3
  slug: amazon-q-list-indices-request
- name: ListIndicesResponse
  property_count: 2
  slug: amazon-q-list-indices-response
- name: ListKnowledgeBasesRequest
  property_count: 2
  slug: amazon-q-list-knowledge-bases-request
- name: ListKnowledgeBasesResponse
  property_count: 2
  slug: amazon-q-list-knowledge-bases-response
- name: ListMessageTemplatesRequest
  property_count: 3
  slug: amazon-q-list-message-templates-request
- name: ListMessageTemplatesResponse
  property_count: 2
  slug: amazon-q-list-message-templates-response
- name: ListMessagesRequest
  property_count: 5
  slug: amazon-q-list-messages-request
- name: ListPluginsRequest
  property_count: 3
  slug: amazon-q-list-plugins-request
- name: ListPluginsResponse
  property_count: 2
  slug: amazon-q-list-plugins-response
- name: ListQuickResponsesRequest
  property_count: 3
  slug: amazon-q-list-quick-responses-request
- name: ListQuickResponsesResponse
  property_count: 2
  slug: amazon-q-list-quick-responses-response
- name: ListRetrieversRequest
  property_count: 3
  slug: amazon-q-list-retrievers-request
- name: ListRetrieversResponse
  property_count: 2
  slug: amazon-q-list-retrievers-response
- name: ListSubscriptionsRequest
  property_count: 3
  slug: amazon-q-list-subscriptions-request
- name: ListSubscriptionsResponse
  property_count: 2
  slug: amazon-q-list-subscriptions-response
- name: ListWebExperiencesRequest
  property_count: 3
  slug: amazon-q-list-web-experiences-request
- name: ListWebExperiencesResponse
  property_count: 2
  slug: amazon-q-list-web-experiences-response
- name: Message
  property_count: 4
  slug: amazon-q-message
- name: Application
  property_count: 5
  slug: amazon-q-openapi-application
- name: Conversation
  property_count: 3
  slug: amazon-q-openapi-conversation
- name: DataSource
  property_count: 4
  slug: amazon-q-openapi-data-source
- name: Index
  property_count: 3
  slug: amazon-q-openapi-index
- name: Message
  property_count: 4
  slug: amazon-q-openapi-message
- name: PutGroupRequest
  property_count: 7
  slug: amazon-q-put-group-request
- name: SearchContentRequest
  property_count: 4
  slug: amazon-q-search-content-request
- name: SearchContentResponse
  property_count: 2
  slug: amazon-q-search-content-response
- name: SearchMessageTemplatesRequest
  property_count: 4
  slug: amazon-q-search-message-templates-request
- name: SearchMessageTemplatesResponse
  property_count: 2
  slug: amazon-q-search-message-templates-response
- name: SearchQuickResponsesRequest
  property_count: 5
  slug: amazon-q-search-quick-responses-request
- name: SearchQuickResponsesResponse
  property_count: 2
  slug: amazon-q-search-quick-responses-response
- name: SendMessageRequest
  property_count: 11
  slug: amazon-q-send-message-request
- name: StartImportJobRequest
  property_count: 6
  slug: amazon-q-start-import-job-request
- name: TagResourceRequest
  property_count: 2
  slug: amazon-q-tag-resource-request
- name: UntagResourceRequest
  property_count: 2
  slug: amazon-q-untag-resource-request
- name: UpdateAIAgentRequest
  property_count: 6
  slug: amazon-q-update-aiagent-request
- name: UpdateAIGuardrailRequest
  property_count: 12
  slug: amazon-q-update-aiguardrail-request
- name: UpdateAIPromptRequest
  property_count: 8
  slug: amazon-q-update-aiprompt-request
- name: UpdateApplicationRequest
  property_count: 9
  slug: amazon-q-update-application-request
- name: UpdateChatControlsConfigurationRequest
  property_count: 9
  slug: amazon-q-update-chat-controls-configuration-request
- name: UpdateChatControlsConfigurationResponse
  property_count: 0
  slug: amazon-q-update-chat-controls-configuration-response
- name: UpdateChatResponseConfigurationRequest
  property_count: 5
  slug: amazon-q-update-chat-response-configuration-request
- name: UpdateContentRequest
  property_count: 8
  slug: amazon-q-update-content-request
- name: UpdateDataAccessorRequest
  property_count: 5
  slug: amazon-q-update-data-accessor-request
- name: UpdateDataSourceRequest
  property_count: 11
  slug: amazon-q-update-data-source-request
- name: UpdateIndexRequest
  property_count: 6
  slug: amazon-q-update-index-request
- name: UpdateLibraryItemOutput
  property_count: 13
  slug: amazon-q-update-library-item-output
- name: UpdateMessageTemplateRequest
  property_count: 6
  slug: amazon-q-update-message-template-request
- name: UpdatePluginRequest
  property_count: 7
  slug: amazon-q-update-plugin-request
- name: UpdateQAppOutput
  property_count: 12
  slug: amazon-q-update-qapp-output
- name: UpdateQuickResponseRequest
  property_count: 14
  slug: amazon-q-update-quick-response-request
- name: UpdateRetrieverRequest
  property_count: 5
  slug: amazon-q-update-retriever-request
- name: UpdateSessionRequest
  property_count: 7
  slug: amazon-q-update-session-request
- name: UpdateSessionResponse
  property_count: 1
  slug: amazon-q-update-session-response
- name: UpdateSubscriptionRequest
  property_count: 3
  slug: amazon-q-update-subscription-request
- name: UpdateUserRequest
  property_count: 4
  slug: amazon-q-update-user-request
- name: UpdateUserResponse
  property_count: 3
  slug: amazon-q-update-user-response
- name: UpdateWebExperienceRequest
  property_count: 12
  slug: amazon-q-update-web-experience-request
- name: WisdomTagResourceRequest
  property_count: 2
  slug: amazon-q-wisdom-tag-resource-request
- name: WisdomUntagResourceRequest
  property_count: 2
  slug: amazon-q-wisdom-untag-resource-request
json_structures:
- name: Amazon Q Openapi Application Structure
  property_count: 5
  slug: amazon-q-openapi-application-structure
- name: Amazon Q Openapi Conversation Structure
  property_count: 3
  slug: amazon-q-openapi-conversation-structure
- name: Amazon Q Openapi Data Source Structure
  property_count: 4
  slug: amazon-q-openapi-data-source-structure
- name: Amazon Q Openapi Index Structure
  property_count: 3
  slug: amazon-q-openapi-index-structure
- name: Amazon Q Openapi Message Structure
  property_count: 4
  slug: amazon-q-openapi-message-structure
- name: Amazon Q Structure
  property_count: 0
  slug: amazon-q-structure
jsonld:
- class_count: 120
  name: Amazon Q Context
  property_count: 171
  slug: amazon-q-context
- class_count: 1
  name: Amazon Q Openapi Application Context
  property_count: 5
  slug: amazon-q-openapi-application-context
- class_count: 1
  name: Amazon Q Openapi Conversation Context
  property_count: 3
  slug: amazon-q-openapi-conversation-context
- class_count: 1
  name: Amazon Q Openapi Data Source Context
  property_count: 4
  slug: amazon-q-openapi-data-source-context
- class_count: 1
  name: Amazon Q Openapi Index Context
  property_count: 3
  slug: amazon-q-openapi-index-context
- class_count: 1
  name: Amazon Q Openapi Message Context
  property_count: 4
  slug: amazon-q-openapi-message-context
layout: provider
mcp_servers:
- description: ''
  name: Amazon Q MCP servers
  slug: amazon-q-mcp-servers
modified: '2026-09-16'
name: Amazon Q
nav: Providers
network: true
overview: 'Amazon Q is listed with 34 APIs on the [APIs.io](https://apis.io/) network, including Applications API, Conversations API, Data Sources API, and 31 more. Tagged areas include Artificial Intelligence, Assistant, Amazon Web Services, Enterprise, and Generative AI.


  The Amazon Q catalog on APIs.io includes 6 JSON-LD contexts and 3 Spectral governance rulesets.


  Amazon Q''s developer surface includes signup flow, sandbox, authentication, developer portal, getting-started guide, documentation, FAQ, and 76 more developer resources.'
plans:
- name: Amazon Q Plans Pricing
  plan_count: 6
  slug: amazon-q-plans-pricing
- name: Amazon Q Price Estimates
  plan_count: 0
  slug: amazon-q-price-estimates
random_paper: 4
rate_limits:
- limit_count: 5
  name: Amazon Q Rate Limits
  slug: amazon-q-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Q — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-q-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Amazon Q API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: amazon-q-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Amazon Q API Rules
  rule_count: 25
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 15
  slug: amazon-q-spectral-rules
score:
  band: exemplar
  composite: 77.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: base
      contribution: -1.07
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 75.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.27
  coverage:
    artifact_dirs: 44
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 85.4
    developer_ergonomics: 77.9
    discoverability: 88.3
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 65.0
  previous_composite: 77.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-q/amazon-q-2026-06-20T171808.png
security:
- kind: authentication
  name: Amazon Q Authentication
  slug: amazon-q-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Q Domain Security
  slug: amazon-q-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Q Vulnerability Disclosure
  slug: amazon-q-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Q Trust Center
  slug: amazon-q-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-q
tags:
- Artificial Intelligence
- Assistant
- Amazon Web Services
- Enterprise
- Generative AI
website: https://aws.amazon.com/q/
---
