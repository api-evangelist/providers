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
    agent_skills: documented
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 1
  name: FriendliAI Agentic Access
  operation_count: 84
  slug: friendliai-agentic-access
  summary_line: 84 operations · 66 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Audio API from FriendliAI — 2 operation(s) for container.audio.
  name: FriendliAI Container.Audio API
  phrasing_intents:
  - id: containerAudioTranscriptions
    intent: Transcribe an audio file to text
    question: How do I turn a recorded voice file into text?
  - id: containerAudioTranscriptionsStream
    intent: Stream an audio transcription
    question: Can I get transcription output as a stream of chunks?
  phrasing_ops: 2
  slug: friendliai-container-audio-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Chat API from FriendliAI — 2 operation(s) for container.chat.
  name: FriendliAI Container.Chat API
  phrasing_intents:
  - id: containerChatComplete
    intent: Send a chat message and get a full response
    question: How do I send a chat message and get the model's full answer back?
  - id: containerChatStream
    intent: Stream chat responses token by token
    question: Can I stream a chat response so I see tokens as they come out?
  phrasing_ops: 2
  slug: friendliai-container-chat-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Classification API from FriendliAI — 1 operation(s) for container.classification.
  name: FriendliAI Container.Classification API
  phrasing_intents:
  - id: containerTextClassification
    intent: Classify text into categories
    question: How do I classify a piece of text into categories with probabilities?
  phrasing_ops: 1
  slug: friendliai-container-classification-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Completions API from FriendliAI — 2 operation(s) for container.completions.
  name: FriendliAI Container.Completions API
  phrasing_intents:
  - id: containerCompletionsComplete
    intent: Generate a text completion
    question: How do I get a model to finish a prompt I give it in a container deployment?
  - id: containerCompletionsStream
    intent: Stream a prompt completion
    question: Can I stream a model's completion token by token?
  phrasing_ops: 2
  slug: friendliai-container-completions-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Image API from FriendliAI — 2 operation(s) for container.image.
  name: FriendliAI Container.Image API
  phrasing_intents:
  - id: containerImagesGenerate
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text description?
  - id: containerImagesEdit
    intent: Edit an image with a text prompt
    question: How do I change part of an existing image with a text prompt?
  phrasing_ops: 2
  slug: friendliai-container-image-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Messages API from FriendliAI — 2 operation(s) for container.messages.
  name: FriendliAI Container.Messages API
  phrasing_intents:
  - id: containerMessages
    intent: Generate a model response from a conversation
    question: How do I get a model to answer a chat conversation?
  - id: containerMessagesStream
    intent: Stream a model response from a conversation
    question: Can I stream a model's chat response as it generates?
  phrasing_ops: 2
  slug: friendliai-container-messages-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Responses API from FriendliAI — 2 operation(s) for container.responses.
  name: FriendliAI Container.Responses API
  phrasing_intents:
  - id: containerResponses
    intent: Generate a model response from text or image input
    question: How do I get a model to answer a question from text or an image?
  - id: containerResponsesStream
    intent: Stream a model response from text or image input
    question: Can I stream a model's answer as it generates it?
  phrasing_ops: 2
  slug: friendliai-container-responses-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Container.Token API from FriendliAI — 2 operation(s) for container.token.
  name: FriendliAI Container.Token API
  phrasing_intents:
  - id: containerTokenization
    intent: Convert text into token IDs
    question: How do I turn a prompt into token IDs for a model?
  - id: containerDetokenization
    intent: Convert token IDs back to text
    question: How do I turn a list of token IDs back into text?
  phrasing_ops: 2
  slug: friendliai-container-token-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Cost API from FriendliAI — 1 operation(s) for cost.
  name: FriendliAI Cost API
  phrasing_intents:
  - id: getCost
    intent: Get team cost details over time
    question: How much has my team spent on Friendli over the last month?
  phrasing_ops: 1
  slug: friendliai-cost-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dataset API from FriendliAI — 8 operation(s) for dataset.
  name: FriendliAI Dataset API
  phrasing_intents:
  - id: create_dataset
    intent: Create a dataset
    question: How do I create a new dataset for my project?
  - id: list_datasets
    intent: List datasets in a project
    question: Which datasets exist in my project?
  - id: get_dataset
    intent: Get a dataset's information
    question: What are the details of a specific dataset?
  - id: delete_dataset
    intent: Delete a dataset
    question: How do I delete a dataset I no longer need?
  - id: create_version
    intent: Create a dataset version from the split
    question: How do I version the current state of my dataset split?
  - id: list_versions
    intent: List versions of a dataset
    question: What versions exist for a dataset?
  - id: get_version
    intent: Get a dataset version
    question: What does a specific dataset version contain?
  - id: delete_version
    intent: Delete a dataset version
    question: How do I delete an old dataset version?
  phrasing_ops: 16
  slug: friendliai-dataset-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Audio API from FriendliAI — 2 operation(s) for dedicated.audio.
  name: FriendliAI Dedicated.Audio API
  phrasing_intents:
  - id: dedicatedAudioTranscriptions
    intent: Transcribe an audio file to text
    question: How do I turn a recording into text with Friendli?
  - id: dedicatedAudioTranscriptionsStream
    intent: Stream an audio transcription
    question: Can I get transcription results as the audio is processed?
  phrasing_ops: 2
  slug: friendliai-dedicated-audio-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Chat API from FriendliAI — 2 operation(s) for dedicated.chat.
  name: FriendliAI Dedicated.Chat API
  phrasing_intents:
  - id: dedicatedChatComplete
    intent: Send a chat completion request to a dedicated endpoint
    question: How do I send a chat completion to a dedicated endpoint instead of the shared one?
  - id: dedicatedChatStream
    intent: Stream a chat completion from a dedicated endpoint
    question: Can I stream a chat completion from a dedicated endpoint?
  phrasing_ops: 2
  slug: friendliai-dedicated-chat-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.ChatRender API from FriendliAI — 1 operation(s) for dedicated.chatrender.
  name: FriendliAI Dedicated.ChatRender API
  phrasing_intents:
  - id: dedicatedChatRender
    intent: Render chat messages into prompt text
    question: How do I turn a chat history into the prompt text a model receives?
  phrasing_ops: 1
  slug: friendliai-dedicated-chatrender-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Classification API from FriendliAI — 1 operation(s) for dedicated.classification.
  name: FriendliAI Dedicated.Classification API
  phrasing_intents:
  - id: dedicatedTextClassification
    intent: Classify text into categories
    question: How do I classify a piece of text into categories with probabilities?
  phrasing_ops: 1
  slug: friendliai-dedicated-classification-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Completions API from FriendliAI — 2 operation(s) for dedicated.completions.
  name: FriendliAI Dedicated.Completions API
  phrasing_intents:
  - id: dedicatedCompletionsComplete
    intent: Generate a text completion from a prompt
    question: How do I get a text completion from a prompt on a dedicated endpoint?
  - id: dedicatedCompletionsStream
    intent: Stream a text completion from a prompt
    question: Can I stream a completion back as it's generated?
  phrasing_ops: 2
  slug: friendliai-dedicated-completions-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Embeddings API from FriendliAI — 1 operation(s) for dedicated.embeddings.
  name: FriendliAI Dedicated.Embeddings API
  phrasing_intents:
  - id: dedicatedEmbeddings
    intent: Generate embedding vectors for text
    question: How do I turn a prompt into a vector embedding?
  phrasing_ops: 1
  slug: friendliai-dedicated-embeddings-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Endpoint API from FriendliAI — 9 operation(s) for dedicated.endpoint.
  name: FriendliAI Dedicated.Endpoint API
  phrasing_intents:
  - id: dedicatedEndpointWandbArtifactCreate
    intent: Create an endpoint from a W&B artifact
    question: How do I spin up a dedicated endpoint from a Weights & Biases artifact?
  - id: dedicatedCreateEndpoint
    intent: Create a dedicated endpoint from a model repo
    question: How do I create a dedicated endpoint for a model hosted on Hugging Face?
  - id: dedicatedListEndpoints
    intent: List dedicated endpoints
    question: Which dedicated endpoints do I have running?
  - id: dedicatedGetEndpoint
    intent: Get a dedicated endpoint's spec
    question: What instance type and model does a dedicated endpoint use?
  - id: dedicatedUpdateEndpoint
    intent: Update a dedicated endpoint's spec
    question: How do I change the model a dedicated endpoint runs?
  - id: dedicatedDeleteEndpoint
    intent: Delete a dedicated endpoint
    question: How do I delete a dedicated endpoint I no longer need?
  - id: dedicatedGetEndpointVersionHistory
    intent: Get an endpoint's version history
    question: Which model versions has a dedicated endpoint served?
  - id: dedicatedGetEndpointStatus
    intent: Get an endpoint's status
    question: Is my dedicated endpoint running or sleeping?
  phrasing_ops: 12
  slug: friendliai-dedicated-endpoint-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Image API from FriendliAI — 2 operation(s) for dedicated.image.
  name: FriendliAI Dedicated.Image API
  phrasing_intents:
  - id: dedicatedImagesGenerate
    intent: Generate an image from a text prompt
    question: How do I generate a picture from a text description?
  - id: dedicatedImagesEdit
    intent: Edit an image with a text prompt
    question: How do I edit an existing image by describing what I want changed?
  phrasing_ops: 2
  slug: friendliai-dedicated-image-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Messages API from FriendliAI — 2 operation(s) for dedicated.messages.
  name: FriendliAI Dedicated.Messages API
  phrasing_intents:
  - id: dedicatedMessages
    intent: Generate a model response from a conversation
    question: How do I get a model to answer a chat conversation through the dedicated endpoint?
  - id: dedicatedMessagesStream
    intent: Stream a model response from a conversation
    question: Can I stream a model's chat response so my app shows it word by word?
  phrasing_ops: 2
  slug: friendliai-dedicated-messages-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Responses API from FriendliAI — 2 operation(s) for dedicated.responses.
  name: FriendliAI Dedicated.Responses API
  phrasing_intents:
  - id: dedicatedResponses
    intent: Generate a model response from text or image input
    question: How do I get a model to answer a question from text or an image?
  - id: dedicatedResponsesStream
    intent: Stream a model response from text or image input
    question: Can I stream a model's answer token by token?
  phrasing_ops: 2
  slug: friendliai-dedicated-responses-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Dedicated.Token API from FriendliAI — 2 operation(s) for dedicated.token.
  name: FriendliAI Dedicated.Token API
  phrasing_intents:
  - id: dedicatedTokenization
    intent: Convert text to token IDs
    question: How do I turn a prompt into token IDs for a model?
  - id: dedicatedDetokenization
    intent: Convert token IDs back to text
    question: How do I turn a list of token IDs back into text?
  phrasing_ops: 2
  slug: friendliai-dedicated-token-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The File API from FriendliAI — 3 operation(s) for file.
  name: FriendliAI File API
  phrasing_intents:
  - id: init_upload
    intent: Start a file upload
    question: How do I start uploading a file to Friendli?
  - id: complete_upload
    intent: Mark a file upload as complete
    question: How do I finish an upload once the file is uploaded?
  - id: get_info
    intent: Get a file's upload info
    question: Has my file finished uploading yet?
  - id: get_download_url
    intent: Get a download URL for a file
    question: Where do I download a file from after it's uploaded?
  phrasing_ops: 4
  slug: friendliai-file-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.Audio API from FriendliAI — 2 operation(s) for serverless.audio.
  name: FriendliAI Serverless.Audio API
  phrasing_intents:
  - id: serverlessAudioTranscriptions
    intent: Transcribe an audio file to text
    question: How do I turn a voice recording into text?
  - id: serverlessAudioTranscriptionsStream
    intent: Stream a transcription of audio
    question: Can I stream a transcription as the audio plays?
  phrasing_ops: 2
  slug: friendliai-serverless-audio-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.Chat API from FriendliAI — 2 operation(s) for serverless.chat.
  name: FriendliAI Serverless.Chat API
  phrasing_intents:
  - id: serverlessChatComplete
    intent: Generate a chat completion
    question: How do I get a model to reply to a conversation?
  - id: serverlessChatStream
    intent: Stream a chat completion
    question: How do I stream chat tokens as they are generated?
  phrasing_ops: 2
  slug: friendliai-serverless-chat-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.ChatRender API from FriendliAI — 1 operation(s) for serverless.chatrender.
  name: FriendliAI Serverless.ChatRender API
  phrasing_intents:
  - id: serverlessChatRender
    intent: Render chat messages into a model prompt
    question: How do I turn a chat history into the prompt a model will see?
  phrasing_ops: 1
  slug: friendliai-serverless-chatrender-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.Completions API from FriendliAI — 2 operation(s) for serverless.completions.
  name: FriendliAI Serverless.Completions API
  phrasing_intents:
  - id: serverlessCompletionsComplete
    intent: Generate a text completion from a prompt
    question: How do I get a model to finish a prompt I give it?
  - id: serverlessCompletionsStream
    intent: Stream a text completion
    question: Can I stream the model's completion token by token?
  phrasing_ops: 2
  slug: friendliai-serverless-completions-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.Knowledge API from FriendliAI — 1 operation(s) for serverless.knowledge.
  name: FriendliAI Serverless.Knowledge API
  phrasing_intents:
  - id: serverlessKnowledgeRetrieve
    intent: Retrieve knowledge base documents by similarity
    question: How do I find documents in a knowledge base that are similar to a query?
  phrasing_ops: 1
  slug: friendliai-serverless-knowledge-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.Messages API from FriendliAI — 2 operation(s) for serverless.messages.
  name: FriendliAI Serverless.Messages API
  phrasing_intents:
  - id: serverlessMessages
    intent: Generate a model response from a conversation
    question: How do I get a model to answer a chat conversation through the serverless Messages API?
  - id: serverlessMessagesStream
    intent: Stream a model response from a conversation
    question: Can I stream a model's answer as it generates tokens?
  phrasing_ops: 2
  slug: friendliai-serverless-messages-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The Serverless.Model API from FriendliAI — 2 operation(s) for serverless.model.
  name: FriendliAI Serverless.Model API
  phrasing_intents:
  - id: serverlessModelList
    intent: List serverless models
    question: Which serverless models can I call?
  - id: serverlessOpenrouterModelList
    intent: List models for OpenRouter
    question: Which models does OpenRouter support through serverless?
  phrasing_ops: 2
  slug: friendliai-serverless-model-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.Responses API from FriendliAI — 2 operation(s) for serverless.responses.
  name: FriendliAI Serverless.Responses API
  phrasing_intents:
  - id: serverlessResponses
    intent: Generate a model response from text or image input
    question: How do I get a model to answer a question or describe an image?
  - id: serverlessResponsesStream
    intent: Stream a model response to text or image input
    question: Can I stream a model's answer token by token?
  phrasing_ops: 2
  slug: friendliai-serverless-responses-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.Token API from FriendliAI — 2 operation(s) for serverless.token.
  name: FriendliAI Serverless.Token API
  phrasing_intents:
  - id: serverlessTokenization
    intent: Convert text to token IDs
    question: How do I turn a prompt into token IDs for a model?
  - id: serverlessDetokenization
    intent: Convert token IDs back to text
    question: How do I turn a list of token IDs back into text?
  phrasing_ops: 2
  slug: friendliai-serverless-token-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Serverless.ToolAssistedChat API from FriendliAI — 2 operation(s) for serverless.toolassistedchat.
  name: FriendliAI Serverless.ToolAssistedChat API
  phrasing_intents:
  - id: serverlessToolAssistedChatComplete
    intent: Chat with a model that can call tools
    question: How do I send a chat message to a model that can call tools?
  - id: serverlessToolAssistedChatStream
    intent: Stream a tool-assisted chat response
    question: Can I stream a chat response from a model that calls tools?
  phrasing_ops: 2
  slug: friendliai-serverless-toolassistedchat-api
- baseURL: https://api.friendli.ai
  baseurl_source: declared
  description: The Usage API from FriendliAI — 1 operation(s) for usage.
  name: FriendliAI Usage API
  phrasing_intents:
  - id: getUsage
    intent: Get team usage over time
    question: How much has my team used Friendli over the last month?
  phrasing_ops: 1
  slug: friendliai-usage-api
arazzos:
- description: Discover a serverless model then generate a chat completion.
  name: FriendliAI chat completion
  slug: friendliai-chat-completion
- description: Create a Dedicated Endpoint, wait for it to be ready, then run a chat completion.
  name: FriendliAI deploy a Dedicated Endpoint and infer
  slug: friendliai-deploy-and-infer
artifact_total: 79
collections:
- collection_type: open
  name: Friendli Suite API Reference Container.Audio API
  slug: open-friendliai-container-audio-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Container.Chat API
  slug: open-friendliai-container-chat-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Container.Classification API
  slug: open-friendliai-container-classification-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Container.Completions API
  slug: open-friendliai-container-completions-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Container.Image API
  slug: open-friendliai-container-image-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Container.Messages API
  slug: open-friendliai-container-messages-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Container.Responses API
  slug: open-friendliai-container-responses-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Container.Token API
  slug: open-friendliai-container-token-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Cost API
  slug: open-friendliai-cost-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dataset API
  slug: open-friendliai-dataset-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Audio API
  slug: open-friendliai-dedicated-audio-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Chat API
  slug: open-friendliai-dedicated-chat-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.ChatRender API
  slug: open-friendliai-dedicated-chatrender-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Classification API
  slug: open-friendliai-dedicated-classification-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Completions API
  slug: open-friendliai-dedicated-completions-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Embeddings API
  slug: open-friendliai-dedicated-embeddings-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Endpoint API
  slug: open-friendliai-dedicated-endpoint-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Image API
  slug: open-friendliai-dedicated-image-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Messages API
  slug: open-friendliai-dedicated-messages-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Responses API
  slug: open-friendliai-dedicated-responses-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Dedicated.Token API
  slug: open-friendliai-dedicated-token-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio File API
  slug: open-friendliai-file-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Audio API
  slug: open-friendliai-serverless-audio-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Chat API
  slug: open-friendliai-serverless-chat-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.ChatRender API
  slug: open-friendliai-serverless-chatrender-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Completions API
  slug: open-friendliai-serverless-completions-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Knowledge API
  slug: open-friendliai-serverless-knowledge-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Messages API
  slug: open-friendliai-serverless-messages-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Model API
  slug: open-friendliai-serverless-model-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Responses API
  slug: open-friendliai-serverless-responses-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.Token API
  slug: open-friendliai-serverless-token-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Serverless.ToolAssistedChat API
  slug: open-friendliai-serverless-toolassistedchat-api
- collection_type: open
  name: Friendli Suite API Reference Container.Audio Usage API
  slug: open-friendliai-usage-api
common:
- group: commercial
  href: https://artifacts.apis.io/friendliai/plans/friendliai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/friendliai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/friendliai/capabilities/friendliai-capability-edges.yml
  title: FriendliAI Business Capability Map
  type: CapabilityMap
  url: capabilities/friendliai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/friendliai/overlays/friendliai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/friendliai-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/friendliai/security/friendliai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/friendliai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/friendliai/agentic-access/friendliai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/friendliai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/friendliai/authentication/friendliai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/friendliai-authentication.yml
- group: build
  href: https://artifacts.apis.io/friendliai/packages/friendliai-packages.yml
  title: ''
  type: Packages
  url: packages/friendliai-packages.yml
- group: build
  href: https://artifacts.apis.io/friendliai/packages/friendliai-packages.yml
  title: ''
  type: SDKs
  url: packages/friendliai-packages.yml
- group: build
  href: https://artifacts.apis.io/friendliai/cli/friendliai-cli.yml
  title: ''
  type: CLI
  url: cli/friendliai-cli.yml
- group: agent
  href: https://artifacts.apis.io/friendliai/mcp/friendliai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/friendliai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/friendliai/llms/friendliai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/friendliai-llms.txt
- group: design
  href: https://artifacts.apis.io/friendliai/conformance/friendliai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/friendliai-conformance.yml
- group: design
  href: https://artifacts.apis.io/friendliai/errors/friendliai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/friendliai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/friendliai/lifecycle/friendliai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/friendliai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/friendliai/conventions/friendliai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/friendliai-conventions.yml
- group: design
  href: https://artifacts.apis.io/friendliai/data-model/friendliai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/friendliai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/friendliai/rate-limits/friendliai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/friendliai-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/friendliai/changelog/friendliai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/friendliai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/friendliai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/friendliai/arazzo/friendliai-chat-completion.yml
  title: FriendliAI chat completion
  type: Arazzo
  url: arazzo/friendliai-chat-completion.yml
- group: design
  href: https://artifacts.apis.io/friendliai/arazzo/friendliai-deploy-and-infer.yml
  title: FriendliAI deploy a Dedicated Endpoint and infer
  type: Arazzo
  url: arazzo/friendliai-deploy-and-infer.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.friendli.ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.friendli.ai
- group: operate
  title: ''
  type: Deprecation
  url: https://friendli.ai/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://suite.friendli.ai
- group: docs
  title: ''
  type: Documentation
  url: https://friendli.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://friendli.ai/docs/openapi/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://friendli.ai/docs/guides/introduction/get-started
- group: other
  title: ''
  type: Playground
  url: https://friendli.ai/models
- group: company
  title: ''
  type: Blog
  url: https://friendli.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/friendliai
- group: commercial
  title: ''
  type: Pricing
  url: https://friendli.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://suite.friendli.ai
- group: start
  title: ''
  type: Login
  url: https://friendli.ai/suite/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://friendli.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://friendli.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@friendli.ai
- group: company
  title: ''
  type: Website
  url: https://friendli.ai/
- group: commercial
  href: https://artifacts.apis.io/friendliai/terms/friendliai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/friendliai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/friendliai/privacy/friendliai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/friendliai-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/friendliai/deprecation/friendliai-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/friendliai-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/friendliai/compliance/friendliai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/friendliai-compliance.yml
- group: other
  href: https://artifacts.apis.io/friendliai/eligibility/friendliai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/friendliai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/friendliai/ai-preferences/friendliai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/friendliai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/friendliai/data-license/friendliai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/friendliai-data-license.yml
created: '2026-07-17'
description: 'FriendliAI is an AI inference cloud that runs generative AI models fast, affordably, and reliably at scale. Its Friendli Suite spans three products: Model APIs (serverless, pay-per-token access to popular open-weight LLMs and multimodal models), Dedicated Endpoints (any open-source or custom model on dedicated GPUs with autoscaling, versioning, multi-LoRA and speculative decoding), and Friendli Container (self-hosted inference with gRPC, quantization and policy search). The API is OpenAI-compatible, so existing OpenAI applications migrate by changing the base URL and API key, with support for chat completions, tool calling, structured outputs, reasoning, audio transcription, embeddings and image generation. FriendliAI is a portfolio company of Sierra Ventures.'
finops:
- has_sources: true
  method: derived
  name: FriendliAI Finops
  primary_unit: 1m tokens
  service_category: ''
  slug: friendliai-finops
  template: false
image: https://friendli.ai/opengraph-image.png
layout: provider
modified: '2026-07-19'
name: FriendliAI
nav: Providers
network: true
overview: 'FriendliAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Container.Audio API, Container.Chat API, Container.Classification API, and 30 more. Tagged areas include Company, Infrastructure, Artificial Intelligence, Machine Learning, and LLM.


  The FriendliAI catalog on APIs.io includes 1 Spectral governance ruleset.


  FriendliAI''s developer surface includes authentication, CLI, changelog, documentation, API reference, getting-started guide, engineering blog, and 38 more developer resources.'
plans:
- name: FriendliAI Plans Pricing
  plan_count: 15
  slug: friendliai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: FriendliAI Rate Limits
  slug: friendliai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: FriendliAI API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 12
  slug: friendliai-rules
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.39
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 68.6
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/friendliai/friendliai-2026-07-25T215224.png
security:
- kind: authentication
  name: FriendliAI Authentication
  slug: friendliai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FriendliAI Domain Security
  slug: friendliai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: FriendliAI Trust Center
  slug: friendliai-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Generate a chat completion with Friendli Model APIs
  slug: friendliai-chat-completion
  url: https://artifacts.apis.io/friendliai/skills/friendliai-chat-completion.md
- name: Deploy a Dedicated Endpoint and run inference
  slug: friendliai-deploy-dedicated-endpoint
  url: https://artifacts.apis.io/friendliai/skills/friendliai-deploy-dedicated-endpoint.md
- name: Call tools with a Friendli model
  slug: friendliai-tool-calling
  url: https://artifacts.apis.io/friendliai/skills/friendliai-tool-calling.md
slug: friendliai
tags:
- Company
- Infrastructure
- Artificial Intelligence
- Machine Learning
- LLM
- Inference
- Generative AI
- GPU
- OpenAI-Compatible
website: https://friendli.ai/
---
