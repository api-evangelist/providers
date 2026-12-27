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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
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
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 0
  name: Eden AI Agentic Access
  operation_count: 212
  slug: eden-ai-agentic-access
  summary_line: 212 operations · 131 acting
api_count: 13
apis:
- description: Eden AI API is a versatile tool that leverages artificial intelligence to enhance and streamline various business processes. By providing access to advanced machine learning and natural language proce
  name: Eden AI API
  slug: eden-ai
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Anonymization Async API from Eden AI — 2 operation(s) for anonymization async.
  name: Eden AI Anonymization Async API
  phrasing_intents:
  - id: ocr_anonymization_async_retrieve
    intent: List OCR anonymization jobs
    question: Which OCR anonymization jobs have I launched?
  - id: ocr_anonymization_async_create
    intent: Anonymize text in documents
    question: How do I redact personal data from scanned documents?
  - id: ocr_anonymization_async_destroy
    intent: Delete OCR anonymization jobs
    question: How do I delete OCR anonymization jobs?
  - id: ocr_anonymization_async_retrieve_2
    intent: Get OCR anonymization job results
    question: Did my document anonymization job finish?
  phrasing_ops: 4
  slug: eden-ai-anonymization-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Anthropic Messages API from Eden AI — 2 operation(s) for anthropic messages.
  name: Eden AI Anthropic Messages API
  phrasing_intents:
  - id: create_anthropic_message_v3_v1_messages_post
    intent: Send a prompt to an Anthropic model
    question: How do I send a prompt to Claude through Eden AI?
  - id: count_anthropic_tokens_v3_v1_messages_count_tokens_post
    intent: Count input tokens for an Anthropic-format request
    question: How many tokens will my prompt use before I actually run the model?
  phrasing_ops: 2
  slug: eden-ai-anthropic-messages-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Audio API from Eden AI — 6 operation(s) for audio.
  name: Eden AI Audio API
  phrasing_intents:
  - id: audio_transcriptions_v3_audio_transcriptions_post
    intent: Transcribe speech to text
    question: How do I turn an audio file into text with Eden AI?
  - id: list_transcription_models_v3_audio_transcriptions_models_get
    intent: List speech-to-text models
    question: Which speech-to-text models are available in my region?
  - id: audio_speech_v3_audio_speech_post
    intent: Convert text to speech
    question: How do I turn text into spoken audio?
  - id: list_speech_models_v3_audio_speech_models_get
    intent: List text-to-speech models
    question: Which text-to-speech models can I use for generating voice audio in my region?
  - id: list_speech_voices_v3_audio_voices_get
    intent: List text-to-speech voices
    question: Which voices can I use for text-to-speech?
  - id: audioSpeechToTextAsyncCreate
    intent: Submit an asynchronous speech-to-text job
    question: How do I transcribe a long audio file without waiting for the result?
  - id: audioSpeechToTextAsyncGet
    intent: Get an asynchronous speech-to-text job result
    question: How do I fetch the transcription from an async job?
  phrasing_ops: 7
  slug: eden-ai-audio-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The auth-keys API from Eden AI — 2 operation(s) for auth-keys.
  name: Eden AI Auth Keys API
  phrasing_intents:
  - id: manage_auth_keys_retrieve
    intent: List the org's management keys
    question: Which issuer and worker keys does my organization hold?
  - id: manage_auth_keys_create
    intent: Mint a new worker key
    question: How do I mint a short-lived worker key for my own org?
  - id: manage_auth_keys_destroy
    intent: Revoke a worker key
    question: How do I revoke a worker key I issued?
  phrasing_ops: 3
  slug: eden-ai-auth-keys-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Automatic Translation API from Eden AI — 1 operation(s) for automatic translation.
  name: Eden AI Automatic Translation API
  phrasing_intents:
  - id: translation_automatic_translation_create
    intent: Translate text with automatic translation
    question: How do I translate a sentence from English into French?
  phrasing_ops: 1
  slug: eden-ai-automatic-translation-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Automl Classification API from Eden AI — 9 operation(s) for automl classification.
  name: Eden AI Automl Classification API
  phrasing_intents:
  - id: image_automl_classification_create_project_create
    intent: Create an image classification project
    question: How do I create an image classification project that uses several AI providers?
  - id: image_automl_classification_delete_project_create
    intent: Delete an image classification project
    question: How do I delete an image classification project I no longer need?
  - id: image_automl_classification_list_projects_retrieve
    intent: List image classification projects
    question: Which image classification projects do I have?
  - id: image_automl_classification_predict_async_retrieve
    intent: List image classification prediction jobs
    question: What image classification prediction jobs have I launched?
  - id: image_automl_classification_predict_async_create
    intent: Classify an image with a classification project
    question: How do I classify an image using an image classification project?
  - id: image_automl_classification_predict_async_retrieve_2
    intent: Get results of an image classification job
    question: Did my image classification job finish and what did it return?
  - id: image_automl_classification_train_async_retrieve
    intent: List image classification training jobs
    question: What image classification training jobs have I started?
  - id: image_automl_classification_train_async_create
    intent: Train an image classification project
    question: How do I train an image classification project?
  phrasing_ops: 12
  slug: eden-ai-automl-classification-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Background Removal API from Eden AI — 1 operation(s) for background removal.
  name: Eden AI Background Removal API
  phrasing_intents:
  - id: image_background_removal_create
    intent: Remove the background from an image
    question: How do I remove the background from a photo so I can use it on a transparent background?
  phrasing_ops: 1
  slug: eden-ai-background-removal-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Bank Check Parsing API from Eden AI — 1 operation(s) for bank check parsing.
  name: Eden AI Bank Check Parsing API
  phrasing_intents:
  - id: ocr_bank_check_parsing_create
    intent: Parse a bank check image
    question: How do I extract the amount and payee from a scanned check image?
  phrasing_ops: 1
  slug: eden-ai-bank-check-parsing-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Chat API from Eden AI — 5 operation(s) for chat.
  name: Eden AI Chat API
  phrasing_intents:
  - id: llm_chat_create
    intent: Chat with a multimodal model over LLM
    question: How do I send a multimodal chat with images and text to a model?
  - id: multimodal_multimodal_chat_create
    intent: Chat with multimodal models across providers
    question: Can I send a multimodal chat to several multimodal providers at once?
  - id: text_chat_create
    intent: Chat with text models across providers
    question: Can I send a text chat to several text models at once?
  - id: text_chat_stream_create
    intent: Stream text chat responses
    question: Can I stream a text chat response chunk by chunk?
  phrasing_ops: 4
  slug: eden-ai-chat-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Code Generation API from Eden AI — 1 operation(s) for code generation.
  name: Eden AI Code Generation API
  phrasing_intents:
  - id: text_code_generation_create
    intent: Generate code from a prompt
    question: How do I get code generated from a prompt?
  phrasing_ops: 1
  slug: eden-ai-code-generation-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The collections API from Eden AI — 4 operation(s) for collections.
  name: Eden AI Collections API
  phrasing_intents:
  - id: create_collection_v3_universal_ai_collections_post
    intent: Create a Universal AI collection
    question: How do I create a collection that runs on a specific provider?
  - id: list_collections_v3_universal_ai_collections_get
    intent: List Universal AI collections
    question: Which Universal AI collections do I have?
  - id: get_collection_v3_universal_ai_collections__collection_id__get
    intent: Get a Universal AI collection
    question: What model does a given collection use?
  - id: delete_collection_v3_universal_ai_collections__collection_id__delete
    intent: Delete a Universal AI collection
    question: How do I delete a Universal AI collection?
  - id: add_item_v3_universal_ai_collections__collection_id__items_post
    intent: Add an item to a Universal AI collection
    question: How do I add an image to a Universal AI collection?
  - id: list_items_v3_universal_ai_collections__collection_id__items_get
    intent: List items in a Universal AI collection
    question: Which items are in a Universal AI collection?
  - id: delete_item_v3_universal_ai_collections__collection_id__items__item_id__delete
    intent: Delete an item from a Universal AI collection
    question: How do I remove one item from a Universal AI collection?
  phrasing_ops: 7
  slug: eden-ai-collections-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Cost Monitoring API from Eden AI — 2 operation(s) for cost monitoring.
  name: Eden AI Cost Monitoring API
  phrasing_intents:
  - id: cost_management_root_retrieve
    intent: Monitor API consumption over time
    question: How much have I spent on API calls across my organization this month?
  - id: cost_management_<DisplayNameOfYourSubfeature>
    intent: Check my remaining credits
    question: How many credits do I have left on my account?
  phrasing_ops: 2
  slug: eden-ai-cost-monitoring-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Custom Document Parsing Async API from Eden AI — 2 operation(s) for custom document parsing async.
  name: Eden AI Custom Document Parsing Async API
  phrasing_intents:
  - id: ocr_custom_document_parsing_async_retrieve
    intent: List custom document parsing jobs
    question: Which custom document parsing jobs have I launched?
  - id: ocr_custom_document_parsing_async_create
    intent: Parse a document with custom queries
    question: How do I extract specific fields from a scanned contract or invoice?
  - id: ocr_custom_document_parsing_async_destroy
    intent: Delete custom document parsing jobs
    question: How do I cancel all my custom document parsing jobs at once?
  - id: ocr_custom_document_parsing_async_retrieve_2
    intent: Get custom document parsing job results
    question: Where do I get the extracted data from a custom document parsing job?
  phrasing_ops: 4
  slug: eden-ai-custom-document-parsing-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Data Extraction API from Eden AI — 1 operation(s) for data extraction.
  name: Eden AI Data Extraction API
  phrasing_intents:
  - id: ocr_data_extraction_create
    intent: Extract data from a document
    question: How do I pull structured data out of a scanned receipt or invoice?
  phrasing_ops: 1
  slug: eden-ai-data-extraction-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Deepfake Detection API from Eden AI — 1 operation(s) for deepfake detection.
  name: Eden AI Deepfake Detection API
  phrasing_intents:
  - id: image_deepfake_detection_create
    intent: Detect whether an image is a deepfake
    question: Is this photo a deepfake?
  phrasing_ops: 1
  slug: eden-ai-deepfake-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Deepfake Detection Async API from Eden AI — 2 operation(s) for deepfake detection async.
  name: Eden AI Deepfake Detection Async API
  phrasing_intents:
  - id: video_deepfake_detection_async_retrieve
    intent: List deepfake detection jobs
    question: Which deepfake detection jobs have I launched?
  - id: video_deepfake_detection_async_create
    intent: Launch a deepfake detection job
    question: How do I detect deepfakes in a video?
  - id: video_deepfake_detection_async_destroy
    intent: Delete deepfake detection jobs
    question: Can I cancel a deepfake detection job?
  - id: video_deepfake_detection_async_retrieve_2
    intent: Get deepfake detection results
    question: What did deepfake detection find in my video?
  phrasing_ops: 4
  slug: eden-ai-deepfake-detection-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Document Translation API from Eden AI — 1 operation(s) for document translation.
  name: Eden AI Document Translation API
  phrasing_intents:
  - id: translation_document_translation_create
    intent: Translate a document
    question: How do I translate a PDF from English into French?
  phrasing_ops: 1
  slug: eden-ai-document-translation-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Embeddings API from Eden AI — 4 operation(s) for embeddings.
  name: Eden AI Embeddings API
  phrasing_intents:
  - id: create_embeddings_v3_embeddings_post
    intent: Create embeddings for text
    question: How do I turn a batch of text into embedding vectors?
  - id: list_embeddings_models_v3_embeddings_models_get
    intent: List available embedding models
    question: Which embedding models can I call?
  - id: text_embeddings_create
    intent: Embed texts across providers
    question: Can I send the same texts to several embedding providers at once?
  phrasing_ops: 3
  slug: eden-ai-embeddings-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Emotion Detection API from Eden AI — 1 operation(s) for emotion detection.
  name: Eden AI Emotion Detection API
  phrasing_intents:
  - id: text_emotion_detection_create
    intent: Detect emotions in text
    question: How do I detect emotions in a piece of text?
  phrasing_ops: 1
  slug: eden-ai-emotion-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Entity Sentiment API from Eden AI — 1 operation(s) for entity sentiment.
  name: Eden AI Entity Sentiment API
  phrasing_intents:
  - id: text_entity_sentiment_create
    intent: Detect sentiment toward named entities in text
    question: How do I find out whether named entities in a text are mentioned with positive or negative sentiment?
  phrasing_ops: 1
  slug: eden-ai-entity-sentiment-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Explicit Content API from Eden AI — 1 operation(s) for explicit content.
  name: Eden AI Explicit Content API
  phrasing_intents:
  - id: image_explicit_content_create
    intent: Detect explicit content in an image
    question: How do I check an image for explicit content?
  phrasing_ops: 1
  slug: eden-ai-explicit-content-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Explicit Content Detection Async API from Eden AI — 2 operation(s) for explicit content detection async.
  name: Eden AI Explicit Content Detection Async API
  phrasing_intents:
  - id: video_explicit_content_detection_async_retrieve
    intent: List explicit content detection jobs
    question: Which explicit content detection jobs have I launched?
  - id: video_explicit_content_detection_async_create
    intent: Detect explicit content in a video
    question: How do I detect explicit content in a video file?
  - id: video_explicit_content_detection_async_destroy
    intent: Delete explicit content detection jobs
    question: How do I delete an explicit content detection job?
  - id: video_explicit_content_detection_async_retrieve_2
    intent: Get explicit content detection results
    question: What did the explicit content detection find in my video?
  phrasing_ops: 4
  slug: eden-ai-explicit-content-detection-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Face Compare API from Eden AI — 1 operation(s) for face compare.
  name: Eden AI Face Compare API
  phrasing_intents:
  - id: image_face_compare_create
    intent: Compare two faces for similarity
    question: How similar are two faces in my images?
  phrasing_ops: 1
  slug: eden-ai-face-compare-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Face Detection API from Eden AI — 1 operation(s) for face detection.
  name: Eden AI Face Detection API
  phrasing_intents:
  - id: image_face_detection_create
    intent: Detect faces in an image
    question: How do I detect faces in a photo with Eden AI?
  phrasing_ops: 1
  slug: eden-ai-face-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Face Detection Async API from Eden AI — 2 operation(s) for face detection async.
  name: Eden AI Face Detection Async API
  phrasing_intents:
  - id: video_face_detection_async_retrieve
    intent: List face detection jobs
    question: Which face detection jobs have I launched?
  - id: video_face_detection_async_create
    intent: Detect faces in a video
    question: How do I detect faces in a video with face detection?
  - id: video_face_detection_async_destroy
    intent: Delete face detection jobs
    question: Can I delete face detection jobs I no longer need?
  - id: video_face_detection_async_retrieve_2
    intent: Get face detection job results
    question: Where do I get the results of a face detection job?
  phrasing_ops: 4
  slug: eden-ai-face-detection-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Face Recognition API from Eden AI — 4 operation(s) for face recognition.
  name: Eden AI Face Recognition API
  phrasing_intents:
  - id: image_face_recognition_add_face_create
    intent: Add a face to the face recognition collection
    question: How do I add a new face to my face recognition collection?
  - id: image_face_recognition_delete_face_create
    intent: Delete a face from the face recognition collection
    question: How do I remove a face from my face recognition collection?
  - id: image_face_recognition_list_faces_retrieve
    intent: List faces in the face recognition project
    question: Which faces are saved in my face recognition project?
  - id: image_face_recognition_recognize_create
    intent: Recognize a face in an image
    question: How do I identify a person's face in a photo?
  phrasing_ops: 4
  slug: eden-ai-face-recognition-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The files management API from Eden AI — 2 operation(s) for files management.
  name: Eden AI files management API
  phrasing_intents:
  - id: upload_file_v3_upload_post
    intent: Upload a file for storage
    question: How do I upload a file so I can use it with universal-ai?
  - id: list_files_v3_upload_get
    intent: List my uploaded files
    question: Which files have I uploaded to Eden AI?
  - id: delete_all_files_v3_upload_delete
    intent: Delete all my uploaded files
    question: Can I delete every file I uploaded at once?
  - id: delete_files_by_ids_v3_upload_delete_post
    intent: Delete specific uploaded files
    question: How do I delete a few files by their IDs?
  phrasing_ops: 4
  slug: eden-ai-files-management-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Financial Parser API from Eden AI — 1 operation(s) for financial parser.
  name: Eden AI Financial Parser API
  phrasing_intents:
  - id: ocr_financial_parser_create
    intent: Parse an invoice or receipt from a file
    question: How do I extract line items from an invoice or receipt with OCR?
  phrasing_ops: 1
  slug: eden-ai-financial-parser-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Generation API from Eden AI — 1 operation(s) for generation.
  name: Eden AI Generation API
  phrasing_intents:
  - id: image_generation_create
    intent: Generate an image from a text prompt
    question: How do I generate an image from a text description?
  phrasing_ops: 1
  slug: eden-ai-generation-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Generation Async API from Eden AI — 2 operation(s) for generation async.
  name: Eden AI Generation Async API
  phrasing_intents:
  - id: video_generation_async_retrieve
    intent: List video generation jobs
    question: Which video generation jobs have I launched?
  - id: video_generation_async_create
    intent: Generate a video from a text prompt
    question: How do I generate a video from a text prompt?
  - id: video_generation_async_destroy
    intent: Delete a video generation job
    question: How do I cancel a video generation job?
  - id: video_generation_async_retrieve_2
    intent: Get results of a video generation job
    question: Has my video generation job finished?
  phrasing_ops: 4
  slug: eden-ai-generation-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The groups API from Eden AI — 2 operation(s) for groups.
  name: Eden AI Groups API
  phrasing_intents:
  - id: manage_groups_list
    intent: List IdP-synced directory groups
    question: Which groups are synced from our identity provider?
  - id: manage_groups_retrieve
    intent: Get one IdP-synced group and its members
    question: Who are the members of a particular directory group?
  phrasing_ops: 2
  slug: eden-ai-groups-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Identity Parser API from Eden AI — 1 operation(s) for identity parser.
  name: Eden AI Identity Parser API
  phrasing_intents:
  - id: ocr_identity_parser_create
    intent: Parse identity documents with OCR
    question: How do I extract text from a passport or ID photo with OCR?
  phrasing_ops: 1
  slug: eden-ai-identity-parser-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Image API from Eden AI — 1 operation(s) for image.
  name: Eden AI Image API
  phrasing_intents:
  - id: imageObjectDetection
    intent: Detect objects in an image
    question: How do I find the objects in a photo with object detection?
  phrasing_ops: 1
  slug: eden-ai-image-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  conformant_ops: 1
  description: The Images API from Eden AI — 3 operation(s) for images.
  name: Eden AI Images API
  phrasing_intents:
  - id: image_generations_v3_images_generations_post
    intent: Generate an image from a text prompt
    question: How do I generate an image from a prompt through Eden AI?
  - id: image_edits_v3_images_edits_post
    intent: Edit an existing image with a prompt
    question: How do I edit a photo by drawing on it and describing what to change?
  - id: list_image_models_v3_images_models_get
    intent: List available image models
    question: Which image generation and editing models are available to me?
  phrasing_ops: 3
  slug: eden-ai-images-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  conformant_ops: 1
  description: The info API from Eden AI — 3 operation(s) for info.
  name: Eden AI Info API
  phrasing_intents:
  - id: list_features_v3_info_get
    intent: List all AI features and subfeatures
    question: Which AI features does Eden AI support, and what models are available for each?
  - id: list_subfeatures_v3_info__feature__get
    intent: List subfeatures of one feature
    question: What subfeatures does a particular feature like text or image have?
  - id: list_tts_voices_v3_info_audio_tts_voices_get
    intent: List text-to-speech voices
    question: Which voices can I use for text-to-speech?
  - id: get_feature_info_v3_info__feature___subfeature__get
    intent: Get detailed info for one feature subfeature
    question: What input and output schemas does a specific feature subfeature have?
  phrasing_ops: 4
  slug: eden-ai-info-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The keys API from Eden AI — 4 operation(s) for keys.
  name: Eden AI Keys API
  phrasing_intents:
  - id: manage_keys_list
    intent: List inference keys
    question: Which inference keys exist in my organization?
  - id: manage_keys_create
    intent: Create an inference key
    question: How do I mint a new API key for inference?
  - id: manage_keys_retrieve
    intent: Get an inference key
    question: What are the details of one inference key?
  - id: manage_keys_partial_update
    intent: Rename or reconfigure an inference key
    question: Can I rename an existing inference key?
  - id: manage_keys_destroy
    intent: Revoke an inference key
    question: How do I permanently revoke an inference key?
  - id: manage_keys_rotate_create
    intent: Rotate an inference key's secret
    question: How do I rotate a key's secret without revoking it?
  - id: manage_keys_usage_retrieve
    intent: Get usage for an inference key
    question: How much has a given inference key been used?
  phrasing_ops: 7
  slug: eden-ai-keys-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Keyword Extraction API from Eden AI — 1 operation(s) for keyword extraction.
  name: Eden AI Keyword Extraction API
  phrasing_intents:
  - id: text_keyword_extraction_create
    intent: Extract keywords from text
    question: How do I pull the most important keywords out of a block of text?
  phrasing_ops: 1
  slug: eden-ai-keyword-extraction-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Label Detection Async API from Eden AI — 2 operation(s) for label detection async.
  name: Eden AI Label Detection Async API
  phrasing_intents:
  - id: video_label_detection_async_retrieve
    intent: List video label detection jobs
    question: Which video label detection jobs have I launched?
  - id: video_label_detection_async_create
    intent: Detect labels in a video
    question: How do I detect labels in a video with Google or Amazon?
  - id: video_label_detection_async_destroy
    intent: Delete video label detection jobs
    question: How do I cancel a video label detection job?
  - id: video_label_detection_async_retrieve_2
    intent: Get results of a video label detection job
    question: Did my video label detection job finish, and what labels were found?
  phrasing_ops: 4
  slug: eden-ai-label-detection-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Landmark Detection API from Eden AI — 1 operation(s) for landmark detection.
  name: Eden AI Landmark Detection API
  phrasing_intents:
  - id: image_landmark_detection_create
    intent: Detect landmarks in a photo
    question: How do I find famous landmarks in a picture?
  phrasing_ops: 1
  slug: eden-ai-landmark-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Language Detection API from Eden AI — 1 operation(s) for language detection.
  name: Eden AI Language Detection API
  phrasing_intents:
  - id: translation_language_detection_create
    intent: Detect the language of text
    question: How do I find out which language a piece of text is written in?
  phrasing_ops: 1
  slug: eden-ai-language-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Logo Detection API from Eden AI — 1 operation(s) for logo detection.
  name: Eden AI Logo Detection API
  phrasing_intents:
  - id: image_logo_detection_create
    intent: Detect logos in an image
    question: How do I find logos in a photo with Eden AI?
  phrasing_ops: 1
  slug: eden-ai-logo-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Logo Detection Async API from Eden AI — 2 operation(s) for logo detection async.
  name: Eden AI Logo Detection Async API
  phrasing_intents:
  - id: video_logo_detection_async_retrieve
    intent: List video logo detection jobs
    question: Which video logo detection jobs have I launched?
  - id: video_logo_detection_async_create
    intent: Detect logos in a video
    question: How do I detect logos in a video with Eden AI?
  - id: video_logo_detection_async_destroy
    intent: Delete video logo detection jobs
    question: How do I delete my video logo detection jobs?
  - id: video_logo_detection_async_retrieve_2
    intent: Get results of a video logo detection job
    question: Where do I get the logo detection results for a video?
  phrasing_ops: 4
  slug: eden-ai-logo-detection-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The members API from Eden AI — 2 operation(s) for members.
  name: Eden AI Members API
  phrasing_intents:
  - id: manage_members_list
    intent: List members of my organization
    question: Who are the members of my organization?
  - id: manage_members_role_partial_update
    intent: Change a member's role
    question: How do I promote a teammate to admin?
  phrasing_ops: 2
  slug: eden-ai-members-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  conformant_ops: 1
  description: The Models API from Eden AI — 1 operation(s) for models.
  name: Eden AI Models API
  phrasing_intents:
  - id: list_models_v3_models_get
    intent: List available LLM models with metadata
    question: Which large language models are available to call?
  phrasing_ops: 1
  slug: eden-ai-models-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Moderation API from Eden AI — 1 operation(s) for moderation.
  name: Eden AI Moderation API
  phrasing_intents:
  - id: text_moderation_create
    intent: Moderate text for harmful content
    question: How do I check a piece of text for hate speech or adult content?
  phrasing_ops: 1
  slug: eden-ai-moderation-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  conformant_ops: 1
  description: The Moderations API from Eden AI — 2 operation(s) for moderations.
  name: Eden AI Moderations API
  phrasing_intents:
  - id: create_moderation_v3_moderations_post
    intent: Moderate text or multimodal content
    question: How do I check a user's text for hate speech or adult content?
  - id: list_moderation_models_v3_moderations_models_get
    intent: List moderation models
    question: Which moderation models are available?
  phrasing_ops: 2
  slug: eden-ai-moderations-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Named Entity Recognition API from Eden AI — 1 operation(s) for named entity recognition.
  name: Eden AI Named Entity Recognition API
  phrasing_intents:
  - id: text_named_entity_recognition_create
    intent: Find named entities in text
    question: How do I pull out people, places and organizations from a block of text?
  phrasing_ops: 1
  slug: eden-ai-named-entity-recognition-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Object Detection API from Eden AI — 1 operation(s) for object detection.
  name: Eden AI Object Detection API
  phrasing_intents:
  - id: image_object_detection_create
    intent: Detect objects in an image
    question: How do I find people, animals and other objects in a photo?
  phrasing_ops: 1
  slug: eden-ai-object-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Object Tracking Async API from Eden AI — 2 operation(s) for object tracking async.
  name: Eden AI Object Tracking Async API
  phrasing_intents:
  - id: video_object_tracking_async_retrieve
    intent: List object tracking jobs
    question: Which object tracking jobs have I launched?
  - id: video_object_tracking_async_create
    intent: Track objects in a video
    question: How do I track a person or car across a video?
  - id: video_object_tracking_async_destroy
    intent: Delete object tracking jobs
    question: How do I cancel an object tracking job?
  - id: video_object_tracking_async_retrieve_2
    intent: Get object tracking job results
    question: Where do I get the results of an object tracking job?
  phrasing_ops: 4
  slug: eden-ai-object-tracking-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Ocr API from Eden AI — 2 operation(s) for ocr.
  name: Eden AI Ocr API
  phrasing_intents:
  - id: ocr
    intent: Extract text from an image or PDF
    question: How do I extract text from a scanned document with OCR?
  - id: ocr_ocr_create
    intent: OCR a file with settings and fallbacks
    question: Can I set OCR settings per provider and fall back to others?
  phrasing_ops: 2
  slug: eden-ai-ocr-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Ocr Async API from Eden AI — 2 operation(s) for ocr async.
  name: Eden AI Ocr Async API
  phrasing_intents:
  - id: ocr_ocr_async_retrieve
    intent: List OCR async jobs
    question: Which OCR jobs have I launched and what are their statuses?
  - id: ocr_ocr_async_create
    intent: Launch an asynchronous OCR job
    question: How do I send a document for OCR without waiting for the result?
  - id: ocr_ocr_async_destroy
    intent: Delete OCR async jobs
    question: How do I clear my OCR jobs?
  - id: ocr_ocr_async_retrieve_2
    intent: Get OCR async job results
    question: What did each OCR provider return for a job?
  phrasing_ops: 4
  slug: eden-ai-ocr-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Ocr Tables Async API from Eden AI — 2 operation(s) for ocr tables async.
  name: Eden AI Ocr Tables Async API
  phrasing_intents:
  - id: ocr_ocr_tables_async_retrieve
    intent: List OCR table extraction jobs
    question: Which OCR table jobs have I launched?
  - id: ocr_ocr_tables_async_create
    intent: Launch OCR table extraction
    question: How do I extract tables from a scanned document?
  - id: ocr_ocr_tables_async_destroy
    intent: Delete OCR table jobs
    question: How do I cancel OCR table extraction jobs?
  - id: ocr_ocr_tables_async_retrieve_2
    intent: Get OCR table job results
    question: Where do I get the extracted table results?
  phrasing_ops: 4
  slug: eden-ai-ocr-tables-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Person Tracking Async API from Eden AI — 2 operation(s) for person tracking async.
  name: Eden AI Person Tracking Async API
  phrasing_intents:
  - id: video_person_tracking_async_retrieve
    intent: List person tracking jobs
    question: Which person tracking jobs have I launched?
  - id: video_person_tracking_async_create
    intent: Track people in a video
    question: How do I detect and track people across frames in a video?
  - id: video_person_tracking_async_destroy
    intent: Delete person tracking jobs
    question: How do I cancel a person tracking job?
  - id: video_person_tracking_async_retrieve_2
    intent: Get person tracking job results
    question: Where do I get the tracking results for a job?
  phrasing_ops: 4
  slug: eden-ai-person-tracking-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Plagia Detection API from Eden AI — 1 operation(s) for plagia detection.
  name: Eden AI Plagia Detection API
  phrasing_intents:
  - id: text_plagia_detection_create
    intent: Detect plagiarism in text
    question: How do I check a document for plagiarism against web sources?
  phrasing_ops: 1
  slug: eden-ai-plagia-detection-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Prompt Optimization API from Eden AI — 1 operation(s) for prompt optimization.
  name: Eden AI Prompt Optimization API
  phrasing_intents:
  - id: text_prompt_optimization_create
    intent: Optimize a prompt for a target model
    question: How do I get a better prompt for a specific model?
  phrasing_ops: 1
  slug: eden-ai-prompt-optimization-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Question Answer Async API from Eden AI — 2 operation(s) for question answer async.
  name: Eden AI Question Answer Async API
  phrasing_intents:
  - id: video_question_answer_async_retrieve
    intent: List video QnA jobs
    question: Which video question answering jobs have I launched?
  - id: video_question_answer_async_create
    intent: Ask a question about a video
    question: How do I get an AI to answer a question about a video?
  - id: video_question_answer_async_destroy
    intent: Delete video QnA jobs
    question: How do I cancel a video question answering job?
  - id: video_question_answer_async_retrieve_2
    intent: Get video QnA job results
    question: Did my video question answering job finish, and what was the answer?
  phrasing_ops: 4
  slug: eden-ai-question-answer-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Responses API from Eden AI — 2 operation(s) for responses.
  name: Eden AI Responses API
  phrasing_intents:
  - id: create_response_v3_responses_post
    intent: Send a prompt to a model and get a response
    question: How do I send a prompt to a model and get its answer back?
  - id: retrieve_response_v3_responses__response_id__get
    intent: Get a stored model response
    question: How do I fetch a model response I stored earlier?
  - id: delete_response_v3_responses__response_id__delete
    intent: Delete a stored model response
    question: How do I delete a stored model response?
  phrasing_ops: 3
  slug: eden-ai-responses-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Resume Parser API from Eden AI — 1 operation(s) for resume parser.
  name: Eden AI Resume Parser API
  phrasing_intents:
  - id: ocr_resume_parser_create
    intent: Parse a resume with OCR
    question: How do I extract the text and skills from a resume with OCR?
  phrasing_ops: 1
  slug: eden-ai-resume-parser-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Search API from Eden AI — 5 operation(s) for search.
  name: Eden AI Search API
  phrasing_intents:
  - id: search_v3_search_post
    intent: Search the web with a Perplexity-shaped request
    question: How do I search the web through Eden AI with a query and a provider?
  - id: list_search_models_v3_search_models_get
    intent: List the web search providers available
    question: Which web search providers can I use for my search queries?
  - id: search_with_provider_v3_search__provider__post
    intent: Search the web with a provider named in the path
    question: Can I send a search query to a specific provider by putting its name in the URL path?
  - id: image_search_delete_image_create
    intent: Delete an image search result
    question: How do I delete an image search result I uploaded earlier?
  - id: image_search_get_image_retrieve
    intent: Get one image search result
    question: How do I fetch a single image search result by its name?
  - id: image_search_get_images_retrieve
    intent: List all image search results
    question: How do I list every image search result I've uploaded?
  - id: image_search_launch_similarity_create
    intent: Launch a similarity search on an image
    question: How do I find images similar to one I upload?
  - id: image_search_upload_image_create
    intent: Upload an image for search
    question: How do I upload an image so I can search it later?
  phrasing_ops: 8
  slug: eden-ai-search-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Sentiment Analysis API from Eden AI — 1 operation(s) for sentiment analysis.
  name: Eden AI Sentiment Analysis API
  phrasing_intents:
  - id: text_sentiment_analysis_create
    intent: Analyze the sentiment of text
    question: How do I find out whether a piece of text is positive, negative or neutral?
  phrasing_ops: 1
  slug: eden-ai-sentiment-analysis-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Shot Change Detection Async API from Eden AI — 2 operation(s) for shot change detection async.
  name: Eden AI Shot Change Detection Async API
  phrasing_intents:
  - id: video_shot_change_detection_async_retrieve
    intent: List shot change detection jobs
    question: Which shot change detection jobs have I launched?
  - id: video_shot_change_detection_async_create
    intent: Detect shot changes in a video
    question: How do I detect where shots change in a video?
  - id: video_shot_change_detection_async_destroy
    intent: Delete shot change detection jobs
    question: How do I delete a shot change detection job?
  - id: video_shot_change_detection_async_retrieve_2
    intent: Get shot change detection results
    question: Where do I get the shot change detection results for a job?
  phrasing_ops: 4
  slug: eden-ai-shot-change-detection-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Speech To Text Async API from Eden AI — 2 operation(s) for speech to text async.
  name: Eden AI Speech To Text Async API
  phrasing_intents:
  - id: audio_speech_to_text_async_retrieve
    intent: List speech-to-text jobs
    question: Which speech-to-text jobs have I launched?
  - id: audio_speech_to_text_async_create
    intent: Transcribe audio to text asynchronously
    question: How do I transcribe an audio file to text without waiting?
  - id: audio_speech_to_text_async_destroy
    intent: Delete speech-to-text jobs
    question: How do I cancel or delete a speech-to-text job?
  - id: audio_speech_to_text_async_retrieve_2
    intent: Get speech-to-text job results
    question: Did my async transcription job finish?
  phrasing_ops: 4
  slug: eden-ai-speech-to-text-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Spell Check API from Eden AI — 1 operation(s) for spell check.
  name: Eden AI Spell Check API
  phrasing_intents:
  - id: text_spell_check_create
    intent: Spell check text
    question: How do I check spelling in a document with Eden AI?
  phrasing_ops: 1
  slug: eden-ai-spell-check-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Summarize API from Eden AI — 1 operation(s) for summarize.
  name: Eden AI Summarize API
  phrasing_intents:
  - id: text_summarize_create
    intent: Summarize a long text
    question: Can I get a shorter version of a long document?
  phrasing_ops: 1
  slug: eden-ai-summarize-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Text API from Eden AI — 4 operation(s) for text.
  name: Eden AI Text API
  phrasing_intents:
  - id: textSentimentAnalysis
    intent: Analyze sentiment across AI providers
    question: How do I get sentiment scores for text from several AI providers at once?
  - id: textKeywordExtraction
    intent: Extract keywords from text across providers
    question: How do I pull keywords out of text with my choice of AI providers?
  - id: textNamedEntityRecognition
    intent: Find named entities in text across providers
    question: How do I identify people, places and organizations in text with my own providers?
  - id: textEmotionDetection
    intent: Detect emotions in text across providers
    question: How do I detect emotions like anger or joy in text with my chosen providers?
  phrasing_ops: 4
  slug: eden-ai-text-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Text Detection Async API from Eden AI — 2 operation(s) for text detection async.
  name: Eden AI Text Detection Async API
  phrasing_intents:
  - id: video_text_detection_async_retrieve
    intent: List text detection jobs
    question: Which text detection jobs have I launched?
  - id: video_text_detection_async_create
    intent: Detect text in a video
    question: How do I detect text in a video with Amazon, Google or Twelvelabs?
  - id: video_text_detection_async_destroy
    intent: Delete text detection jobs
    question: How do I delete a text detection job?
  - id: video_text_detection_async_retrieve_2
    intent: Get text detection job results
    question: Where do I get the text detection results for a job?
  phrasing_ops: 4
  slug: eden-ai-text-detection-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Text To Speech API from Eden AI — 1 operation(s) for text to speech.
  name: Eden AI Text To Speech API
  phrasing_intents:
  - id: audio_text_to_speech_create
    intent: Convert text to speech
    question: How do I turn a paragraph into spoken audio?
  phrasing_ops: 1
  slug: eden-ai-text-to-speech-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Text To Speech Async API from Eden AI — 2 operation(s) for text to speech async.
  name: Eden AI Text To Speech Async API
  phrasing_intents:
  - id: audio_text_to_speech_async_retrieve
    intent: List text-to-speech jobs
    question: Which text-to-speech jobs have I launched?
  - id: audio_text_to_speech_async_create
    intent: Launch a text-to-speech job
    question: How do I turn text into speech across several providers?
  - id: audio_text_to_speech_async_destroy
    intent: Delete text-to-speech jobs
    question: How do I cancel a text-to-speech job I no longer need?
  - id: audio_text_to_speech_async_retrieve_2
    intent: Get text-to-speech job results
    question: Did my text-to-speech job finish and what did it return?
  phrasing_ops: 4
  slug: eden-ai-text-to-speech-async-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Topic Extraction API from Eden AI — 1 operation(s) for topic extraction.
  name: Eden AI Topic Extraction API
  phrasing_intents:
  - id: text_topic_extraction_create
    intent: Extract topics from text
    question: How do I pull out the main topics from a block of text?
  phrasing_ops: 1
  slug: eden-ai-topic-extraction-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Translation API from Eden AI — 1 operation(s) for translation.
  name: Eden AI Translation API
  phrasing_intents:
  - id: automaticTranslation
    intent: Translate text automatically
    question: How do I translate a sentence from English to French with automatic translation?
  phrasing_ops: 1
  slug: eden-ai-translation-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The universal-ai API from Eden AI — 3 operation(s) for universal-ai.
  name: Eden AI Universal AI API
  phrasing_intents:
  - id: universal_ai_v3_universal_ai_post
    intent: Run synchronous non-LLM AI features
    question: Can I send text to Eden AI for AI detection or moderation in one call?
  - id: create_async_job_v3_universal_ai_async_post
    intent: Submit a long-running AI job
    question: How do I send a long-running audio transcription job without waiting for it?
  - id: list_async_jobs_v3_universal_ai_async_get
    intent: List long-running AI jobs
    question: What long-running AI jobs have I submitted?
  - id: get_async_job_v3_universal_ai_async__job_id__get
    intent: Get a long-running AI job
    question: Did my async AI job finish?
  - id: delete_async_job_v3_universal_ai_async__job_id__delete
    intent: Delete a long-running AI job
    question: Can I delete an async job that is still processing?
  phrasing_ops: 5
  slug: eden-ai-universal-ai-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The usage API from Eden AI — 1 operation(s) for usage.
  name: Eden AI Usage API
  phrasing_intents:
  - id: manage_usage_retrieve
    intent: Get organization usage history
    question: How much has my organization used across all modules?
  phrasing_ops: 1
  slug: eden-ai-usage-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The User Management API from Eden AI — 5 operation(s) for user management.
  name: Eden AI User Management API
  phrasing_intents:
  - id: user_root_list
    intent: List my custom API tokens
    question: Which custom API tokens have I created?
  - id: user_root_create
    intent: Create a custom API token
    question: How do I create a custom API token with a daily reset balance?
  - id: user_root_retrieve
    intent: Get a custom API token
    question: What balance and expiry does a specific token have?
  - id: user_root_partial_update
    intent: Update a custom API token
    question: Can I change the expiry time of an existing token?
  - id: user_root_destroy
    intent: Delete a custom API token
    question: How do I delete a custom API token I no longer use?
  - id: user_rotate_create
    intent: Rotate a custom token's secret
    question: How do I rotate a token's secret so the old one stops working?
  - id: user_legacy_regenerate_create
    intent: Regenerate a legacy JWT key
    question: How do I turn my old JWT primary key into a real custom token?
  - id: user_me_retrieve
    intent: Inspect the API key I'm calling with
    question: What label, budget and remaining balance does my own API key have?
  phrasing_ops: 8
  slug: eden-ai-user-management-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The whoami API from Eden AI — 1 operation(s) for whoami.
  name: Eden AI Whoami API
  phrasing_intents:
  - id: manage_whoami_retrieve
    intent: Check the organization behind my key
    question: Which organization does my current management key belong to?
  phrasing_ops: 1
  slug: eden-ai-whoami-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  conformant_ops: 1
  description: The Decisions API from Eden AI — 2 operation(s) for decisions.
  name: Eden AI Decisions API
  phrasing_intents:
  - id: create_decisions_v3_alpha_decisions_post
    intent: Score or classify text with a model
    question: How do I get a yes/no probability for a piece of text?
  - id: list_decisions_models_v3_alpha_decisions_models_get
    intent: List available decision models
    question: Which models can I use for scoring text?
  phrasing_ops: 2
  slug: eden-ai-decisions-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Videos API from Eden AI — 4 operation(s) for videos.
  name: Eden AI Videos API
  phrasing_intents:
  - id: create_video_v3_videos_post
    intent: Generate a video from a prompt
    question: How do I generate a video from a text prompt?
  - id: list_videos_v3_videos_get
    intent: List video generation jobs
    question: What video generation jobs have I run recently?
  - id: list_video_models_v3_videos_models_get
    intent: List available video models
    question: Which video models are available in my region?
  - id: retrieve_video_v3_videos__video_id__get
    intent: Check a video generation job
    question: Has my video generation job finished yet?
  - id: delete_video_v3_videos__video_id__delete
    intent: Delete a finished video job
    question: Can I delete a video job that is still in progress?
  - id: download_video_content_v3_videos__video_id__content_get
    intent: Download a generated video
    question: Where do I download the finished video file?
  phrasing_ops: 6
  slug: eden-ai-videos-api
- baseURL: https://api.edenai.run/v2
  baseurl_source: declared
  description: The Ai Detection API from Eden AI — 2 operation(s) for ai detection.
  name: Eden AI Ai Detection API
  phrasing_intents:
  - id: image_ai_detection_create
    intent: Detect AI-generated images
    question: Can I check whether an image was generated by AI?
  - id: text_ai_detection_create
    intent: Detect AI-generated text
    question: Can I tell whether a piece of text was written by AI?
  phrasing_ops: 2
  slug: eden-ai-ai-detection-api
- baseURL: https://api.edenai.run/v2
  baseurl_source: declared
  description: The Anonymization API from Eden AI — 2 operation(s) for anonymization.
  name: Eden AI Anonymization API
  phrasing_intents:
  - id: image_anonymization_create
    intent: Anonymize faces and PII in an image
    question: How do I blur faces and other PII in a photo?
  - id: text_anonymization_create
    intent: Anonymize PII in text with providers
    question: How do I redact personal identifying information from a customer message?
  phrasing_ops: 2
  slug: eden-ai-anonymization-api
- baseURL: https://api.edenai.run
  baseurl_source: declared
  description: The Chat Completions API from Eden AI — 1 operation(s) for chat completions.
  name: Eden AI Chat Completions API
  phrasing_intents:
  - id: chat_completions_v3_chat_completions_post
    intent: Send a chat completion request
    question: How do I send a chat message to an LLM model through the Eden AI API?
  phrasing_ops: 1
  slug: eden-ai-chat-completions-api
- baseURL: https://api.edenai.run/v2
  baseurl_source: declared
  description: The Question Answer API from Eden AI — 2 operation(s) for question answer.
  name: Eden AI Question Answer API
  phrasing_intents:
  - id: image_question_answer_create
    intent: Ask a question about an image
    question: How do I ask a model to describe what is in an image?
  - id: video_question_answer_create
    intent: Answer a question about a video file
    question: How do I get an answer to a question about a video I've uploaded?
  phrasing_ops: 2
  slug: eden-ai-question-answer-api
artifact_total: 102
asyncapis:
- description: ''
  name: Eden Ai Webhooks
  slug: eden-ai-webhooks
collections:
- collection_type: open
  name: Eden AI Audio API
  slug: open-eden-ai-audio-api
- collection_type: open
  name: Eden AI Audio Image API
  slug: open-eden-ai-image-api
- collection_type: open
  name: Eden AI Audio OCR API
  slug: open-eden-ai-ocr-api
- collection_type: open
  name: Eden AI Audio Text API
  slug: open-eden-ai-text-api
- collection_type: open
  name: Eden AI Audio Translation API
  slug: open-eden-ai-translation-api
- collection_type: open
  name: Eden AI API
  slug: open-eden-ai
common:
- group: other
  href: https://artifacts.apis.io/eden-ai/capabilities/eden-ai-capability-edges.yml
  title: Eden AI Business Capability Map
  type: CapabilityMap
  url: capabilities/eden-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/eden-ai/overlays/eden-ai-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eden-ai-v3-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.edenai.co/
- group: agent
  href: https://artifacts.apis.io/eden-ai/agentic-access/eden-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eden-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eden-ai/security/eden-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eden-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eden-ai/security/eden-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eden-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eden-ai/authentication/eden-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eden-ai-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edenai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/edenai
- group: commercial
  title: Pricing | Eden AI
  type: Pricing
  url: https://www.edenai.co/pricing
- group: docs
  title: Eden AI Documentation
  type: Documentation
  url: https://www.edenai.co/docs
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://www.edenai.co/docs/v3/overview/rate-limits
- group: company
  title: Blog | Eden AI
  type: Blog
  url: https://www.edenai.co/blog
- group: build
  title: Intergrations | Eden AI
  type: Integrations
  url: https://www.edenai.co/integrations
- group: commercial
  title: Terms & Conditions | Eden AI
  type: TermsOfService
  url: https://www.edenai.co/terms-conditions
- group: commercial
  title: Privacy Policy | Eden AI
  type: PrivacyPolicy
  url: https://www.edenai.co/privacy-policy
- group: start
  title: Eden AI Developer Docs
  type: DeveloperPortal
  url: https://www.edenai.co/docs
- group: docs
  title: Eden AI API Reference
  type: APIReference
  url: https://www.edenai.co/docs/api-reference/chat/chat-completions
- group: start
  title: First LLM Call
  type: GettingStarted
  url: https://www.edenai.co/docs/v3/quickstart/first-llm-call
- group: operate
  title: Eden AI Help Center
  type: Support
  url: https://help.edenai.co/en/
- group: start
  title: Create an Eden AI account
  type: SignUp
  url: https://app.edenai.run/register
- group: operate
  title: Eden AI Status
  type: StatusPage
  url: https://app-edenai.instatus.com/
- group: auth
  title: Eden AI Trust Center
  type: TrustCenter
  url: https://trust.edenai.co/
- group: agent
  href: https://artifacts.apis.io/eden-ai/mcp/eden-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eden-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eden-ai/llms/eden-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eden-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/eden-ai/packages/eden-ai-packages.yml
  title: ''
  type: Packages
  url: packages/eden-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/eden-ai/packages/eden-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/eden-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/eden-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/eden-ai/conventions/eden-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eden-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/eden-ai/errors/eden-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eden-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eden-ai/lifecycle/eden-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eden-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/eden-ai/scopes/eden-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eden-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/eden-ai/conformance/eden-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eden-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/eden-ai/security/eden-ai-trust-center.yml
  title: ''
  type: Compliance
  url: security/eden-ai-trust-center.yml
- group: design
  href: https://artifacts.apis.io/eden-ai/asyncapi/eden-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eden-ai-webhooks.yml
- group: start
  href: https://artifacts.apis.io/eden-ai/sandbox/eden-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/eden-ai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/eden-ai/data-model/eden-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eden-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/eden-ai/rate-limits/eden-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/eden-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/eden-ai/plans/eden-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eden-ai-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/eden-ai/finops/eden-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/eden-ai-finops.yml
- group: commercial
  href: https://artifacts.apis.io/eden-ai/terms/eden-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eden-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eden-ai/privacy/eden-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eden-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eden-ai/eligibility/eden-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eden-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eden-ai/ai-preferences/eden-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eden-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eden-ai/data-license/eden-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eden-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edenai/edenai-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/edenai/agent-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.edenai.co/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://edenai.co/.well-known/agent-skills/index.json
created: '2025-02-09'
description: 'Eden AI is a French AI gateway that puts one API, one key and one invoice in front of 500+ AI models from 50+ providers. Its v3 surface is deliberately OpenAI-wire-compatible — chat completions, responses, embeddings, moderations, images and audio — with an Anthropic Messages pass-through alongside it, so existing SDK code moves over by swapping a base URL. A single model-routed Universal AI endpoint covers the expert models that are not LLMs: OCR and document parsing, image and video analysis, speech, translation, text analysis and web research, synchronously or as async jobs with signed webhooks. Routing, provider fallback, response caching, per-key budgets, guardrails and per-request cost reporting are built into the gateway, and an EU endpoint restricts processing to providers cleared for European data residency.'
finops:
- has_sources: true
  method: derived
  name: Eden AI Finops
  primary_unit: platform fee applied at checkout when purchasing credits
  service_category: ''
  slug: eden-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/eden-ai.png
layout: provider
mcp_servers:
- description: 'Eden AI publishes a hosted, remote Model Context Protocol server that exposes its expert-model catalog (OCR, web, image, text, translation, audio, video) as MCP tools, plus three utility tools. Every '
  name: Eden AI MCP Server
  slug: eden-ai-mcp-server
modified: '2026-09-06'
name: Eden AI
nav: Providers
network: true
overview: 'Eden AI publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 81 APIs, including Anonymization Async API, Anthropic Messages API, Audio API, and 78 more. Tagged areas include Artificial Intelligence, AI Gateway, LLM, Machine Learning, and OCR.


  The Eden AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Eden AI''s developer surface includes authentication, pricing, documentation, engineering blog, API reference, getting-started guide, support, and 42 more developer resources.'
plans:
- name: Eden AI Plans Pricing
  plan_count: 2
  slug: eden-ai-plans-pricing
- name: Eden AI Price Estimates
  plan_count: 0
  slug: eden-ai-price-estimates
random_paper: 19
rate_limits:
- limit_count: 2
  name: Eden AI Rate Limits
  slug: eden-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Eden AI API Rules
  rule_count: 58
  severity_counts:
    error: 34
    hint: 0
    info: 9
    warn: 15
  slug: eden-ai-rules
scopes:
- name: Eden AI Scopes
  scope_count: 4
  slug: eden-ai-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.41
  coverage:
    artifact_dirs: 42
    catalog_earned: 63.5
    catalog_earned_first_party: 16.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 61.3
    developer_ergonomics: 72.1
    discoverability: 80.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 15.0
      total: 80
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eden-ai/eden-ai-2026-06-20T180450.png
security:
- kind: authentication
  name: Eden AI Authentication
  slug: eden-ai-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Eden AI Domain Security
  slug: eden-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Eden AI Vulnerability Disclosure
  slug: eden-ai-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Eden AI Trust Center
  slug: eden-ai-trust-center
  summary_line: GDPR, ISO/IEC 27001:2022, SOC 2 Type 2
skill_count: 2
skills:
- name: eden-ai-batch-ocr-tables
  slug: eden-ai-batch-ocr-tables
  url: https://artifacts.apis.io/eden-ai/skills/eden-ai-batch-ocr-tables.md
- name: edenai
  slug: eden-ai-edenai
  url: https://artifacts.apis.io/eden-ai/skills/eden-ai-edenai.md
slug: eden-ai
tags:
- Artificial Intelligence
- AI Gateway
- LLM
- Machine Learning
- OCR
- Translation
- Speech
- Computer Vision
- MCP
- Emotion Detection
website: https://www.edenai.co/
---
