---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Salesforce Einstein Agentic Access
  operation_count: 58
  slug: salesforce-einstein-agentic-access
  summary_line: 58 operations · 28 acting
api_count: 6
apis:
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Access AI-generated insights on records
  name: Salesforce Einstein AI Record Insights API
  phrasing_intents:
  - id: getAIRecordInsights
    intent: Get AI record insights for records
    question: What factors does Einstein predict are driving a lead's conversion?
  phrasing_ops: 1
  slug: salesforce-einstein-ai-record-insights-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Monitor API usage and limits
  name: Salesforce Einstein API Usage API
  phrasing_intents:
  - id: getApiUsage
    intent: Get Einstein API usage for the account
    question: How much have I used the Einstein APIs this month?
  phrasing_ops: 1
  slug: salesforce-einstein-api-usage-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage Einstein Bot definitions
  name: Salesforce Einstein Bot Definitions API
  phrasing_intents:
  - id: listBots
    intent: List Einstein Bots
    question: Which Einstein Bots are configured in my org?
  - id: getBot
    intent: Get an Einstein Bot
    question: How do I see the details of one Einstein Bot?
  phrasing_ops: 2
  slug: salesforce-einstein-bot-definitions-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage bot versions
  name: Salesforce Einstein Bot Versions API
  phrasing_intents:
  - id: listBotVersions
    intent: List versions of an Einstein bot
    question: Which versions of my Einstein bot exist?
  - id: getBotVersion
    intent: Get one version of an Einstein bot
    question: What are the details of a specific Einstein bot version?
  phrasing_ops: 2
  slug: salesforce-einstein-bot-versions-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage analytics dashboards
  name: Salesforce Einstein Dashboards API
  phrasing_intents:
  - id: listDashboards
    intent: List Einstein Analytics dashboards
    question: Which Einstein Analytics dashboards exist in my org?
  - id: getDashboard
    intent: Get an Einstein Analytics dashboard
    question: What does a specific Einstein Analytics dashboard contain?
  phrasing_ops: 2
  slug: salesforce-einstein-dashboards-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage text datasets for training models
  name: Salesforce Einstein Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List text classification datasets
    question: Which text classification datasets exist in my Einstein account?
  - id: createDataset
    intent: Create a text classification dataset
    question: How do I create a new text classification dataset for Einstein?
  - id: getDataset
    intent: Get a text classification dataset
    question: What are the details of one text classification dataset?
  - id: deleteDataset
    intent: Delete a text classification dataset
    question: How do I delete a text classification dataset and its models?
  phrasing_ops: 4
  slug: salesforce-einstein-datasets-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage training examples within datasets
  name: Salesforce Einstein Examples API
  phrasing_intents:
  - id: listExamples
    intent: List text examples in a dataset
    question: What labeled text examples are in my Einstein dataset?
  - id: addExample
    intent: Add a labeled text example to a dataset
    question: How do I add a new labeled example to an Einstein dataset?
  phrasing_ops: 2
  slug: salesforce-einstein-examples-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Provide feedback on generated content
  name: Salesforce Einstein Feedback API
  phrasing_intents:
  - id: submitFeedback
    intent: Rate AI-generated content
    question: How do I tell Einstein GPT whether a generated response was good or bad?
  phrasing_ops: 1
  slug: salesforce-einstein-feedback-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Generate AI-powered content
  name: Salesforce Einstein Generations API
  phrasing_intents:
  - id: generateFromPrompt
    intent: Generate content from a prompt template
    question: How do I generate personalized content from a prompt template?
  - id: completePrompt
    intent: Complete a raw prompt with the language model
    question: Can I send raw text straight to the LLM without a template?
  - id: chatGeneration
    intent: Generate a chat response with message history
    question: How do I generate a chat reply that remembers the conversation history?
  phrasing_ops: 3
  slug: salesforce-einstein-generations-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage analytics lenses (datasets)
  name: Salesforce Einstein Lenses API
  phrasing_intents:
  - id: listLenses
    intent: List analytics lenses
    question: Which analytics lenses are available in my Wave instance?
  - id: getLens
    intent: Get an analytics lens
    question: What are the details of a specific analytics lens?
  phrasing_ops: 2
  slug: salesforce-einstein-lenses-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Send and receive bot messages
  name: Salesforce Einstein Messages API
  phrasing_intents:
  - id: sendMessage
    intent: Send a message to a bot session
    question: How do I send a user message to a bot session?
  - id: getMessages
    intent: Get a bot session's message history
    question: What has been said in a bot session so far?
  phrasing_ops: 2
  slug: salesforce-einstein-messages-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage Einstein Discovery prediction models
  name: Salesforce Einstein Models API
  phrasing_intents:
  - id: listModels
    intent: List Einstein Discovery prediction models
    question: Which Einstein Discovery prediction models have I built?
  - id: getModel
    intent: Get an Einstein Discovery prediction model
    question: What are the details of one Discovery prediction model?
  - id: deleteModel
    intent: Delete an Einstein Discovery prediction model
    question: How do I delete a Discovery prediction model?
  - id: getEinsteinLlmModels
    intent: List generative AI models for content generation
    question: Which generative AI models can I use for content generation?
  - id: getEinsteinLlmModelsByModelId
    intent: Get a generative AI model's details
    question: What are the details of one generative AI model?
  - id: listModelsForDataset
    intent: List models trained on a dataset
    question: Which models were trained on a particular dataset?
  - id: trainModel
    intent: Train a text classification model on a dataset
    question: How do I train a text classification model on my dataset?
  - id: retrainModel
    intent: Retrain an existing model with more data
    question: Can I retrain a model I already built with additional data?
  phrasing_ops: 11
  slug: salesforce-einstein-models-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage Einstein prediction definitions
  name: Salesforce Einstein Prediction Definitions API
  phrasing_intents:
  - id: listPredictionDefinitions
    intent: List Einstein prediction definitions
    question: Which prediction definitions exist in my org?
  - id: createPredictionDefinition
    intent: Create an Einstein prediction definition
    question: How do I build a prediction that scores accounts?
  - id: getPredictionDefinition
    intent: Get an Einstein prediction definition
    question: What type and object does a prediction definition use?
  - id: updatePredictionDefinition
    intent: Update an Einstein prediction definition
    question: Can I change the object a prediction runs on?
  - id: deletePredictionDefinition
    intent: Delete an Einstein prediction definition
    question: How do I remove a prediction definition?
  phrasing_ops: 5
  slug: salesforce-einstein-prediction-definitions-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Make predictions using Discovery models
  name: Salesforce Einstein Predictions API
  phrasing_intents:
  - id: predict
    intent: Make a prediction with an Einstein Discovery model
    question: How do I get an explanation for a forecast from an Einstein Discovery model?
  - id: analyzeSentiment
    intent: Analyze text sentiment
    question: How do I score the sentiment of a customer review?
  - id: detectIntent
    intent: Detect the intent behind text
    question: How do I classify a customer message into a custom intent?
  - id: listPredictions
    intent: List predictions for a prediction definition
    question: What predictions has a given Einstein Discovery model made?
  - id: predictImage
    intent: Classify an image with a trained model
    question: How do I classify a product photo with a trained image model?
  - id: detectObjects
    intent: Detect objects in an image
    question: How do I find the bounding boxes of objects in a picture?
  phrasing_ops: 6
  slug: salesforce-einstein-predictions-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage prompt templates for content generation
  name: Salesforce Einstein Prompt Templates API
  phrasing_intents:
  - id: listPromptTemplates
    intent: List prompt templates
    question: Which prompt templates exist in my org for Einstein Generative AI?
  - id: createPromptTemplate
    intent: Create a prompt template
    question: How do I create a reusable prompt template for Einstein Generative AI?
  - id: getPromptTemplate
    intent: Get a prompt template
    question: What does a particular prompt template contain?
  - id: updatePromptTemplate
    intent: Update a prompt template
    question: Can I change the text of an existing prompt template?
  - id: deletePromptTemplate
    intent: Delete a prompt template
    question: How do I delete a prompt template I no longer use?
  phrasing_ops: 5
  slug: salesforce-einstein-prompt-templates-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage bot conversation sessions
  name: Salesforce Einstein Sessions API
  phrasing_intents:
  - id: createSession
    intent: Start a conversation with an Einstein Bot
    question: How do I start a new chat session with an Einstein Bot?
  - id: getSession
    intent: Get the status of a bot session
    question: Is a bot session still active?
  - id: endSession
    intent: End a bot conversation session
    question: How do I end a customer's chat with an Einstein Bot?
  phrasing_ops: 3
  slug: salesforce-einstein-sessions-api
- baseURL: https://api.einstein.ai/v2/vision
  baseurl_source: declared
  description: Manage Einstein Discovery stories
  name: Salesforce Einstein Stories API
  phrasing_intents:
  - id: listStories
    intent: List Einstein Discovery stories
    question: Which Einstein Discovery stories have I created?
  - id: createStory
    intent: Create an Einstein Discovery story
    question: How do I get Einstein Discovery to analyze a dataset and write a story?
  - id: getStory
    intent: Get an Einstein Discovery story
    question: What are the details of one Einstein Discovery story?
  - id: updateStory
    intent: Update an Einstein Discovery story
    question: Can I change the dataset or outcome variable of an existing story?
  - id: deleteStory
    intent: Delete an Einstein Discovery story
    question: How do I delete an Einstein Discovery story?
  - id: getStoryStats
    intent: Get statistics from an Einstein Discovery story
    question: What insights and statistics does an Einstein Discovery story give me?
  phrasing_ops: 6
  slug: salesforce-einstein-stories-api
artifact_total: 113
collections:
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights API
  slug: open-salesforce-einstein-ai-record-insights-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights API Usage API
  slug: open-salesforce-einstein-api-usage-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Bot Definitions API
  slug: open-salesforce-einstein-bot-definitions-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Bot Versions API
  slug: open-salesforce-einstein-bot-versions-api
- collection_type: open
  name: Salesforce Einstein Bots API
  slug: open-salesforce-einstein-bots
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Dashboards API
  slug: open-salesforce-einstein-dashboards-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Datasets API
  slug: open-salesforce-einstein-datasets-api
- collection_type: open
  name: Salesforce Einstein Discovery API
  slug: open-salesforce-einstein-discovery
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Examples API
  slug: open-salesforce-einstein-examples-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Feedback API
  slug: open-salesforce-einstein-feedback-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Generations API
  slug: open-salesforce-einstein-generations-api
- collection_type: open
  name: Salesforce Einstein GPT API
  slug: open-salesforce-einstein-gpt
- collection_type: open
  name: Salesforce Einstein Language API
  slug: open-salesforce-einstein-language
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Lenses API
  slug: open-salesforce-einstein-lenses-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Messages API
  slug: open-salesforce-einstein-messages-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Models API
  slug: open-salesforce-einstein-models-api
- collection_type: open
  name: Salesforce Einstein Prediction Builder API
  slug: open-salesforce-einstein-prediction-builder
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Prediction Definitions API
  slug: open-salesforce-einstein-prediction-definitions-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Predictions API
  slug: open-salesforce-einstein-predictions-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Prompt Templates API
  slug: open-salesforce-einstein-prompt-templates-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Sessions API
  slug: open-salesforce-einstein-sessions-api
- collection_type: open
  name: Salesforce Einstein Bots AI Record Insights Stories API
  slug: open-salesforce-einstein-stories-api
- collection_type: open
  name: Salesforce Einstein Vision API
  slug: open-salesforce-einstein-vision
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/salesforce-einstein/overview
- group: commercial
  href: https://artifacts.apis.io/salesforce-einstein/plans/salesforce-einstein-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesforce-einstein-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/salesforce-einstein/rate-limits/salesforce-einstein-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salesforce-einstein-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/salesforce-einstein/finops/salesforce-einstein-finops.yml
  title: ''
  type: FinOps
  url: finops/salesforce-einstein-finops.yml
- group: other
  href: https://artifacts.apis.io/salesforce-einstein/capabilities/salesforce-einstein-capability-edges.yml
  title: Salesforce Einstein Business Capability Map
  type: CapabilityMap
  url: capabilities/salesforce-einstein-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.salesforce.com/
- group: agent
  href: https://artifacts.apis.io/salesforce-einstein/agentic-access/salesforce-einstein-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesforce-einstein-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-einstein/security/salesforce-einstein-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesforce-einstein-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-einstein/authentication/salesforce-einstein-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesforce-einstein-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesforce-einstein/scopes/salesforce-einstein-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salesforce-einstein-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.salesforce.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.salesforce.com/developer-centers/einstein
- group: auth
  title: ''
  type: Authentication
  url: https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/intro_oauth_and_connected_apps.htm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.salesforce.com/company/legal/agreements/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.salesforce.com/
- group: operate
  title: ''
  type: Support
  url: https://help.salesforce.com/
- group: company
  title: ''
  type: Blog
  url: https://developer.salesforce.com/blogs
- group: operate
  title: ''
  type: Community
  url: https://trailhead.salesforce.com/community
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/salesforce-einstein/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/salesforce
- group: design
  href: https://artifacts.apis.io/salesforce-einstein/json-ld/salesforce-einstein-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/salesforce-einstein-context.jsonld
- group: docs
  href: https://artifacts.apis.io/salesforce-einstein/json-schema/salesforce-einstein-prediction-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-einstein-prediction-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-einstein/json-schema/salesforce-einstein-dataset-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-einstein-dataset-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-einstein/json-schema/salesforce-einstein-model-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-einstein-model-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-einstein/json-schema/salesforce-einstein-bot-session-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-einstein-bot-session-schema.json
- group: docs
  href: https://artifacts.apis.io/salesforce-einstein/json-schema/salesforce-einstein-generation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/salesforce-einstein-generation-schema.json
- group: design
  href: https://artifacts.apis.io/salesforce-einstein/rules/salesforce-einstein-rules.yml
  title: ''
  type: SpectralRules
  url: rules/salesforce-einstein-rules.yml
- group: design
  href: https://artifacts.apis.io/salesforce-einstein/json-structure/salesforce-einstein-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/salesforce-einstein-structure.json
- group: design
  href: https://artifacts.apis.io/salesforce-einstein/vocabulary/salesforce-einstein-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesforce-einstein-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/salesforce-einstein/privacy/salesforce-einstein-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salesforce-einstein-privacy-policy.yml
created: '2024'
description: Collection of Salesforce Einstein AI and machine learning APIs for predictive analytics, natural language processing, computer vision, and intelligent automation.
examples:
- key_count: 6
  name: Salesforce Einstein Classify Image Example
  slug: salesforce-einstein-classify-image-example
- key_count: 6
  name: Salesforce Einstein Generate Content Example
  slug: salesforce-einstein-generate-content-example
finops:
- has_sources: true
  method: generated
  name: Salesforce Einstein Finops
  primary_unit: ''
  service_category: AI / CRM
  slug: salesforce-einstein-finops
  template: false
image: https://www.salesforce.com/content/dam/web/en_us/www/images/einstein/einstein-logo.png
json_schemas:
- name: AIRecordInsightsResponse
  property_count: 1
  slug: salesforce-einstein-airecordinsightsresponse
- name: ApiUsage
  property_count: 7
  slug: salesforce-einstein-apiusage
- name: ApiUsageList
  property_count: 2
  slug: salesforce-einstein-apiusagelist
- name: Bot
  property_count: 11
  slug: salesforce-einstein-bot
- name: Einstein Bot Session
  property_count: 8
  slug: salesforce-einstein-bot-session
- name: BotCollection
  property_count: 2
  slug: salesforce-einstein-botcollection
- name: BotMessage
  property_count: 5
  slug: salesforce-einstein-botmessage
- name: BotVersion
  property_count: 6
  slug: salesforce-einstein-botversion
- name: BotVersionCollection
  property_count: 2
  slug: salesforce-einstein-botversioncollection
- name: BoundingBox
  property_count: 4
  slug: salesforce-einstein-boundingbox
- name: ChatGenerationRequest
  property_count: 4
  slug: salesforce-einstein-chatgenerationrequest
- name: CompletionRequest
  property_count: 3
  slug: salesforce-einstein-completionrequest
- name: Dashboard
  property_count: 8
  slug: salesforce-einstein-dashboard
- name: DashboardCollection
  property_count: 2
  slug: salesforce-einstein-dashboardcollection
- name: Einstein Dataset
  property_count: 11
  slug: salesforce-einstein-dataset
- name: DatasetList
  property_count: 2
  slug: salesforce-einstein-datasetlist
- name: DetectionResponse
  property_count: 2
  slug: salesforce-einstein-detectionresponse
- name: DetectionResult
  property_count: 3
  slug: salesforce-einstein-detectionresult
- name: DiscoveryModel
  property_count: 10
  slug: salesforce-einstein-discoverymodel
- name: Error
  property_count: 3
  slug: salesforce-einstein-error
- name: Example
  property_count: 5
  slug: salesforce-einstein-example
- name: ExampleList
  property_count: 2
  slug: salesforce-einstein-examplelist
- name: FeedbackInput
  property_count: 4
  slug: salesforce-einstein-feedbackinput
- name: FeedbackResponse
  property_count: 4
  slug: salesforce-einstein-feedbackresponse
- name: Einstein Generation
  property_count: 10
  slug: salesforce-einstein-generation
- name: GenerationRequest
  property_count: 4
  slug: salesforce-einstein-generationrequest
- name: GenerationResponse
  property_count: 4
  slug: salesforce-einstein-generationresponse
- name: GenerativeModel
  property_count: 7
  slug: salesforce-einstein-generativemodel
- name: Label
  property_count: 4
  slug: salesforce-einstein-label
- name: LabelSummary
  property_count: 1
  slug: salesforce-einstein-labelsummary
- name: LearningCurve
  property_count: 2
  slug: salesforce-einstein-learningcurve
- name: Lens
  property_count: 8
  slug: salesforce-einstein-lens
- name: LensCollection
  property_count: 2
  slug: salesforce-einstein-lenscollection
- name: MessageInput
  property_count: 1
  slug: salesforce-einstein-messageinput
- name: MessageResponse
  property_count: 3
  slug: salesforce-einstein-messageresponse
- name: Einstein Model
  property_count: 15
  slug: salesforce-einstein-model
- name: ModelCollection
  property_count: 3
  slug: salesforce-einstein-modelcollection
- name: Outcome
  property_count: 3
  slug: salesforce-einstein-outcome
- name: Einstein Prediction
  property_count: 11
  slug: salesforce-einstein-prediction
- name: PredictionDefinition
  property_count: 11
  slug: salesforce-einstein-predictiondefinition
- name: PredictionDefinitionInput
  property_count: 6
  slug: salesforce-einstein-predictiondefinitioninput
- name: PredictionDefinitionList
  property_count: 2
  slug: salesforce-einstein-predictiondefinitionlist
- name: PredictionFactor
  property_count: 4
  slug: salesforce-einstein-predictionfactor
- name: PredictionInput
  property_count: 3
  slug: salesforce-einstein-predictioninput
- name: PredictionOutput
  property_count: 1
  slug: salesforce-einstein-predictionoutput
- name: PredictionResponse
  property_count: 2
  slug: salesforce-einstein-predictionresponse
- name: PredictionResult
  property_count: 3
  slug: salesforce-einstein-predictionresult
- name: PredictionResultList
  property_count: 2
  slug: salesforce-einstein-predictionresultlist
- name: Probability
  property_count: 2
  slug: salesforce-einstein-probability
- name: PromptTemplate
  property_count: 11
  slug: salesforce-einstein-prompttemplate
- name: PromptTemplateCollection
  property_count: 3
  slug: salesforce-einstein-prompttemplatecollection
- name: PromptTemplateInput
  property_count: 6
  slug: salesforce-einstein-prompttemplateinput
- name: Session
  property_count: 5
  slug: salesforce-einstein-session
- name: SessionInput
  property_count: 2
  slug: salesforce-einstein-sessioninput
- name: Story
  property_count: 13
  slug: salesforce-einstein-story
- name: StoryCollection
  property_count: 3
  slug: salesforce-einstein-storycollection
- name: StoryInput
  property_count: 5
  slug: salesforce-einstein-storyinput
- name: StoryStats
  property_count: 2
  slug: salesforce-einstein-storystats
- name: TrainResponse
  property_count: 11
  slug: salesforce-einstein-trainresponse
- name: UserReference
  property_count: 2
  slug: salesforce-einstein-userreference
json_structures:
- name: Salesforce Einstein Structure
  property_count: 0
  slug: salesforce-einstein-structure
jsonld:
- class_count: 4
  name: Salesforce Einstein Context
  property_count: 16
  slug: salesforce-einstein-context
layout: provider
modified: '2026-05-19'
name: Salesforce Einstein
nav: Providers
network: true
overview: 'Salesforce Einstein publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including AI Record Insights API, API Usage API, Bot Definitions API, and 14 more. Tagged areas include Artificial Intelligence, Computer Vision, CRM, Machine Learning, and Natural Language Processing.


  The Salesforce Einstein catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Salesforce Einstein''s developer surface includes authentication, developer portal, getting-started guide, support, engineering blog, and 26 more developer resources.'
plans:
- name: Salesforce Einstein Plans Pricing
  plan_count: 1
  slug: salesforce-einstein-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Salesforce Einstein Rate Limits
  slug: salesforce-einstein-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Salesforce Einstein — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: salesforce-einstein-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Salesforce Einstein API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 3
  slug: salesforce-einstein-rules
scopes:
- name: Salesforce Einstein Scopes
  scope_count: 3
  slug: salesforce-einstein-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 27.3
    contract_quality: 66.9
    developer_ergonomics: 57.0
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salesforce-einstein/salesforce-einstein-2026-06-20T193344.png
security:
- kind: authentication
  name: Salesforce Einstein Authentication
  slug: salesforce-einstein-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Salesforce Einstein Domain Security
  slug: salesforce-einstein-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: salesforce-einstein
tags:
- Artificial Intelligence
- Computer Vision
- CRM
- Machine Learning
- Natural Language Processing
- Predictive Analytics
- Salesforce
website: https://www.salesforce.com/
---
