---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 1
  name: Coactive Agentic Access
  operation_count: 118
  slug: coactive-agentic-access
  summary_line: 118 operations · 52 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The agentic-search > agenticSearch API from Coactive — 2 operation(s) for agentic-search > agenticsearch.
  name: Coactive agentic-search > agenticSearch API
  phrasing_intents:
  - id: agenticSearch_agenticSearch_chat
    intent: Chat with video search over all datasets
    question: Can I ask a question about video content across my whole organization?
  - id: agenticSearch_agenticSearch_chat_dataset
    intent: Chat with video search over one dataset
    question: Can I restrict a video search to one dataset?
  phrasing_ops: 2
  slug: coactive-agentic-search-agenticsearch-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The celebrity-detection API from Coactive — 7 operation(s) for celebrity-detection.
  name: Coactive Celebrity Detection API
  phrasing_intents:
  - id: celebrityDetection_get_person_api_v0_celebrity_detection_person__person_id__get
    intent: Get a celebrity person
    question: How do I look up a celebrity person by ID?
  - id: celebrityDetection_get_persons_in_org_api_v0_celebrity_detection_persons_get
    intent: List all celebrity persons in the organization
    question: Which celebrity persons are enrolled in my organization?
  - id: celebrityDetection_get_faces_with_person_api_v0_celebrity_detection_faces_with_person_get
    intent: Find faces matching a celebrity person
    question: Which faces in my images match a celebrity person?
  - id: celebrityDetection_get_persons_by_names_and_aliases_api_v0_celebrity_detection_persons_by_names_and_aliases_get
    intent: Find celebrity person IDs by name or alias
    question: How do I get a celebrity person's ID from a name or alias?
  - id: celebrityDetection_get_persons_in_image_api_v0_celebrity_detection_persons_in_image__image_id__get
    intent: Identify celebrities in an image
    question: Who are the celebrities in a given image?
  - id: celebrityDetection_identify_celebrities_in_external_image_api_v0_celebrity_detection_identify_get
    intent: Detect celebrities in an uploaded image
    question: How do I detect celebrities in a JPEG image I upload?
  - id: celebrityDetection_update_person_aliases_api_v0_celebrity_detection_person_aliases_put
    intent: Update a celebrity person's aliases
    question: How do I add or change aliases for a celebrity person?
  phrasing_ops: 7
  slug: coactive-celebrity-detection-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The classification API from Coactive — 1 operation(s) for classification.
  name: Coactive Classification API
  phrasing_intents:
  - id: classification_classify_image_at_url
    intent: Classify an image from a public URL
    question: How do I classify an image I can download from a public URL?
  phrasing_ops: 1
  slug: coactive-classification-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The concept API from Coactive — 5 operation(s) for concept.
  name: Coactive Concept API
  phrasing_intents:
  - id: concept_create
    intent: Create a concept
    question: How do I create a new concept for a dataset?
  - id: concept_list
    intent: List concepts
    question: Which concepts have been created in my dataset?
  - id: concept_delete
    intent: Delete a concept
    question: How do I delete a concept I no longer use?
  - id: concept_get
    intent: Get a concept
    question: What is the name and threshold of a concept?
  - id: concept_update
    intent: Update a concept's settings
    question: Can I change a concept's threshold or regularization?
  - id: concept_get_concept_prediction
    intent: Estimate a concept's prediction
    question: What is the estimated prediction for a concept at a given threshold?
  - id: concept_get_label_candidates
    intent: Get images to label for a concept
    question: Which images or keyframes should I label to improve a concept?
  - id: concept_get_labels
    intent: List labels for a concept
    question: What labels have already been applied to a concept?
  phrasing_ops: 9
  slug: coactive-concept-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The connections > connections API from Coactive — 5 operation(s) for connections > connections.
  name: Coactive connections > connections API
  phrasing_intents:
  - id: connections_connections_create_connection_api_v0_connections_post
    intent: Create a data source connection
    question: How do I connect a new data source?
  - id: connections_connections_list_connections_api_v0_connections_get
    intent: List data source connections
    question: Which data source connections do I have set up?
  - id: connections_connections_delete_connection_api_v0_connections__connection_name_or_id__delete
    intent: Delete a data source connection
    question: How do I remove a connection?
  - id: connections_connections_get_connection_api_v0_connections__connection_name_or_id__get
    intent: Get a data source connection
    question: What are the details of one connection?
  - id: connections_connections_update_connection_api_v0_connections__connection_name_or_id__patch
    intent: Rename or redescribe a connection
    question: Can I rename a connection?
  - id: connections_connections_get_connection_credentials_api_v0_connections__connection_name_or_id__credentials_get
    intent: Get temporary AWS credentials for a connection
    question: How do I get temporary AWS credentials for a connection?
  - id: connections_connections_list_with_connection_api_v0_connections__connection_name_or_id__list_post
    intent: List an S3 bucket through a connection
    question: How do I list files in an S3 bucket using a connection?
  - id: connections_connections_test_connection_api_v0_connections__connection_name_or_id__test_post
    intent: Test a data source connection
    question: How do I verify a connection works?
  phrasing_ops: 8
  slug: coactive-connections-connections-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The context-studio > adSegments API from Coactive — 1 operation(s) for context-studio > adsegments.
  name: Coactive context-studio > adSegments API
  phrasing_intents:
  - id: contextStudio_adSegments_create_ad_segments
    intent: Add ad segments to a video
    question: How do I upload ad segments for a video?
  - id: contextStudio_adSegments_deleteAdSegments
    intent: Delete ad segment metadata for a video
    question: Can I remove ad segment metadata from a video?
  - id: contextStudio_adSegments_get_ad_segments
    intent: List ad segments on a video
    question: Which ad segments are stored for a video in my dataset?
  phrasing_ops: 3
  slug: coactive-context-studio-adsegments-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The datasets > dataset API from Coactive — 2 operation(s) for datasets > dataset.
  name: Coactive datasets > dataset API
  phrasing_intents:
  - id: datasets_dataset_create_dataset_api_v1_datasets_post
    intent: Create a reference dataset
    question: How do I create a new reference dataset for my organization?
  - id: datasets_dataset_get_datasets_api_v1_datasets_get
    intent: List reference datasets
    question: Which reference datasets exist in my organization?
  - id: datasets_dataset_delete_dataset_by_id_api_v1_datasets__dataset_id__delete
    intent: Delete a reference dataset
    question: How do I delete a reference dataset I no longer need?
  - id: datasets_dataset_get_dataset_by_id_api_v1_datasets__dataset_id__get
    intent: Get a reference dataset
    question: How do I look up one reference dataset by its ID?
  - id: datasets_dataset_update_dataset_by_id_api_v1_datasets__dataset_id__patch
    intent: Update a reference dataset
    question: How do I rename an existing reference dataset?
  phrasing_ops: 5
  slug: coactive-datasets-dataset-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The datasets > datasetConfig API from Coactive — 1 operation(s) for datasets > datasetconfig.
  name: Coactive datasets > datasetConfig API
  phrasing_intents:
  - id: datasets_datasetConfig_get_dataset_config_api_v1_datasets__dataset_id__config_get
    intent: Get a dataset's configuration
    question: How do I read the configuration stored for a dataset?
  phrasing_ops: 1
  slug: coactive-datasets-datasetconfig-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The datasets > encoder API from Coactive — 1 operation(s) for datasets > encoder.
  name: Coactive datasets > encoder API
  phrasing_intents:
  - id: datasets_encoder_list_available_encoders_api_v1_encoders_get
    intent: List available encoders
    question: Which encoders can I use to encode my dataset?
  phrasing_ops: 1
  slug: coactive-datasets-encoder-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The dynamicTags API from Coactive — 1 operation(s) for dynamictags.
  name: Coactive Dynamic Tags API
  phrasing_intents:
  - id: dynamicTags_list_groups
    intent: List dynamic tag groups
    question: Which dynamic tag groups have been created?
  phrasing_ops: 1
  slug: coactive-dynamictags-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The ingestion API from Coactive — 1 operation(s) for ingestion.
  name: Coactive Ingestion API
  phrasing_intents:
  - id: ingestion_deleteAssets
    intent: Delete assets from a dataset
    question: How do I remove video or image assets from a dataset?
  phrasing_ops: 1
  slug: coactive-ingestion-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The ingestion > ingest API from Coactive — 6 operation(s) for ingestion > ingest.
  name: Coactive ingestion > ingest API
  phrasing_intents:
  - id: ingestion_ingest_create_ingest_job_for_metadata_api_v1_ingestion_metadata_post
    intent: Update metadata for ingested assets
    question: How do I update the metadata of assets already ingested into a dataset?
  - id: ingestion_ingest_create_ingest_job_from_assets_api_v1_ingestion_assets_post
    intent: Ingest assets from a batch list
    question: How do I ingest a batch of assets directly into a dataset?
  - id: ingestion_ingest_create_ingest_job_from_bucket_api_v1_ingestion_buckets_post
    intent: Ingest assets from a bucket scan
    question: How do I ingest everything in a cloud bucket into a dataset?
  - id: ingestion_ingest_create_ingest_job_from_file_api_v1_ingestion_files_post
    intent: Ingest assets from a CSV or JSON file
    question: How do I ingest assets listed in a CSV or JSON file?
  - id: ingestion_ingest_create_ingest_job_from_images_api_v1_ingestion_images_post
    intent: Ingest images directly
    question: How do I ingest a batch of images into a dataset?
  - id: ingestion_ingest_create_ingest_job_from_videos_api_v1_ingestion_videos_post
    intent: Ingest videos directly
    question: How do I ingest a batch of videos into a dataset?
  phrasing_ops: 6
  slug: coactive-ingestion-ingest-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The ingestion > status API from Coactive — 9 operation(s) for ingestion > status.
  name: Coactive ingestion > status API
  phrasing_intents:
  - id: ingestion_status_get_by_ingest_job_id_api_v1_ingestion_jobs__ingest_job_id__get
    intent: Get an ingestion job
    question: How do I check the status of one ingestion job?
  - id: ingestion_status_get_dataset_assets_status_api_v1_ingestion_datasets__dataset_id__assets_status_post
    intent: Check ingestion status of dataset assets
    question: Which assets in a dataset failed ingestion?
  - id: ingestion_status_get_dataset_assets_status_count_api_v1_ingestion_datasets__dataset_id__assets_status_count_get
    intent: Count assets in a dataset by status
    question: How many assets in a dataset are still ingesting?
  - id: ingestion_status_get_dataset_assets_status_summary_api_v1_ingestion_datasets__dataset_id__assets_status_summary_get
    intent: Summarize ingestion status of dataset assets
    question: Can I get a summary of ingestion status for all assets in a dataset?
  - id: ingestion_status_get_dataset_status_api_v1_ingestion_datasets__dataset_id__status_get
    intent: Get a dataset's ingestion status
    question: Is a dataset's ingestion complete?
  - id: ingestion_status_get_image_asset_status_api_v1_ingestion_images__asset_id__status_get
    intent: Get an image asset's ingestion status
    question: Has a particular image asset finished ingesting?
  - id: ingestion_status_get_ingest_jobs_api_v1_ingestion_jobs_get
    intent: List ingestion jobs
    question: Which ingestion jobs have run recently?
  - id: ingestion_status_get_job_status_api_v1_ingestion_jobs__ingest_job_id__status_get
    intent: Get an ingestion job's status
    question: What is the current status of an ingestion job?
  phrasing_ops: 9
  slug: coactive-ingestion-status-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The queries API from Coactive — 9 operation(s) for queries.
  name: Coactive Queries API
  phrasing_intents:
  - id: queries_cancel_query_api_v1_queries__query_id__cancel_post
    intent: Cancel a saved query
    question: How do I cancel a saved query that is still running?
  - id: queries_create_query_api_v1_queries_post
    intent: Save a new query
    question: How do I save a new query against a dataset?
  - id: queries_list_queries_api_v1_queries_get
    intent: List saved queries
    question: Which saved queries do I have?
  - id: queries_delete_query_api_v1_queries__query_id__delete
    intent: Delete a saved query
    question: How do I delete a saved query?
  - id: queries_get_query_api_v1_queries__query_id__get
    intent: Get a saved query
    question: What does a particular saved query contain?
  - id: queries_export_query_api_v1_queries__query_id__exports_post
    intent: Export a saved query's results
    question: How do I export the results of a saved query?
  - id: queries_get_query_results_url_api_v1_queries__query_id__results_get
    intent: Get a URL for a query's results
    question: How do I get a shareable link to a query's results?
  - id: queries_get_table_api_v1_datasets__dataset_id__tables__table_name__get
    intent: Get a table in a dataset
    question: What columns and rows does a table in my dataset have?
  phrasing_ops: 11
  slug: coactive-queries-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The search-metadata-filter API from Coactive — 8 operation(s) for search-metadata-filter.
  name: Coactive Search Metadata Filter API
  phrasing_intents:
  - id: searchMetadataFilter_search_audio_sound_with_metadata_filters
    intent: Search audio in videos by sound class
    question: How do I find videos that contain a specific sound, like music or an explosion, in a dataset?
  - id: searchMetadataFilter_get_metadata_filter_search_result
    intent: Get results of a metadata-filtered search
    question: How do I fetch the results of an audio or text search that used metadata filters?
  - id: searchMetadataFilter_get_metadata_filter_search_status
    intent: Check status of a metadata-filtered search
    question: Has my metadata-filtered audio or text search finished yet?
  - id: searchMetadataFilter_search_text_to_image_with_metadata_filters
    intent: Search images by text query with metadata filters
    question: How do I find images in a dataset that match a text description?
  - id: searchMetadataFilter_search_text_to_keyframe_with_metadata_filters
    intent: Search keyframes by text query with metadata filters
    question: How do I find keyframes in videos that match a text description?
  - id: searchMetadataFilter_search_text_to_shot_with_metadata_filters
    intent: Search video shots by text query with metadata filters
    question: How do I find video shots that match a text description?
  - id: searchMetadataFilter_search_text_to_transcript_with_metadata_filters
    intent: Search video transcripts by text query with metadata filters
    question: How do I find video clips whose transcript contains a phrase?
  - id: searchMetadataFilter_search_text_to_video_with_metadata_filters
    intent: Search videos by text query with metadata filters
    question: How do I find full videos that match a text description?
  phrasing_ops: 8
  slug: coactive-search-metadata-filter-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The search > search API from Coactive — 10 operation(s) for search > search.
  name: Coactive search > search API
  phrasing_intents:
  - id: search_search_audio_search
    intent: Find spoken moments in videos by text
    question: How do I find the exact moment a speaker said 'thank you for your time' in a video?
  - id: search_search_audio_sound_search
    intent: Find videos by audio sound class
    question: How do I find every clip that contains gunfire or music?
  - id: search_search_celebrity_matches_api_v1_search_celebrity_matches_post
    intent: Find videos matching celebrity reference images
    question: How do I find every video that shows a specific celebrity from my reference images?
  - id: search_search_hybrid_search
    intent: Search images with text and visual scores
    question: How do I find images that match a text query and also score well visually?
  - id: search_search_image_to_image
    intent: Find visually similar images to a reference
    question: How do I find images that look like a reference image I provide?
  - id: search_search_image_to_keyframes
    intent: Find keyframes similar to a reference image
    question: How do I find the keyframes in videos that look like a reference image?
  - id: search_search_text_to_image_search_by_person
    intent: Find keyframes of a person matching text
    question: How do I find keyframes of a specific person saying a certain phrase?
  - id: search_search_text_search_api_v1_search_text_to_image_post
    intent: Find images matching a text description
    question: How do I find images of a sunset at the beach in my dataset?
  phrasing_ops: 10
  slug: coactive-search-search-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The search-video > searchVideo API from Coactive — 1 operation(s) for search-video > searchvideo.
  name: Coactive search-video > searchVideo API
  phrasing_intents:
  - id: searchVideo_searchVideo_get_video_details
    intent: Find moments in a video matching a text query
    question: How do I find the moments in one video that match a text query?
  - id: searchVideo_searchVideo_search_videos
    intent: Search videos in a dataset by text query
    question: How do I find videos in a dataset that match a natural language query?
  phrasing_ops: 2
  slug: coactive-search-video-searchvideo-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The video-narative-metadata > videoNarrativeMetadata API from Coactive — 13 operation(s) for video-narative-metadata > videonarrativemetadata.
  name: Coactive video-narative-metadata > videoNarrativeMetadata API
  phrasing_intents:
  - id: videoNarativeMetadata_videoNarrativeMetadata_create_metadata_api_v0_video_narrative_metadata_metadata_post
    intent: Create a narrative metadata value
    question: How do I add a new genre or mood value to narrative metadata?
  - id: videoNarativeMetadata_videoNarrativeMetadata_get_metadata_api_v0_video_narrative_metadata_metadata_get
    intent: List narrative metadata values of a type
    question: What genre, mood, subject or format values are available for narrative metadata?
  - id: videoNarativeMetadata_videoNarrativeMetadata_delete_metadata_api_v0_video_narrative_metadata_metadata__metadata_id__delete
    intent: Delete a narrative metadata value
    question: Can I remove a genre or mood value from narrative metadata?
  - id: videoNarativeMetadata_videoNarrativeMetadata_update_metadata_api_v0_video_narrative_metadata_metadata__metadata_id__patch
    intent: Update a narrative metadata value
    question: Can I change the description of an existing narrative metadata value?
  - id: videoNarativeMetadata_videoNarrativeMetadata_generate_composite_slice_summary_api_v0_video_narrative_metadata_datasets__dataset_id__videos__video_id__composite_slices__composite_slice_id__summary_post
    intent: Summarize a composite shot slice
    question: Can I get a chronological summary of a composite shot slice?
  - id: videoNarativeMetadata_videoNarrativeMetadata_generate_video_description_api_v0_video_narrative_metadata_datasets__dataset_id__videos__video_id__description_post
    intent: Describe a video scene by scene
    question: What exactly happens in a video, shot by shot?
  - id: videoNarativeMetadata_videoNarrativeMetadata_generate_video_summary_api_v0_video_narrative_metadata_datasets__dataset_id__videos__video_id__summary_post
    intent: Summarize a video's story
    question: Can I get a chronological story summary of a whole video?
  - id: videoNarativeMetadata_videoNarrativeMetadata_generate_video_synopsis_api_v0_video_narrative_metadata_datasets__dataset_id__videos__video_id__synopsis_post
    intent: Write a spoiler-free video synopsis
    question: Can I get a short, engaging pitch for a video without spoilers?
  phrasing_ops: 15
  slug: coactive-video-narative-metadata-videonarrativemetadata-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The video-narative-metadata > videoSummarization API from Coactive — 1 operation(s) for video-narative-metadata > videosummarization.
  name: Coactive video-narative-metadata > videoSummarization API
  phrasing_intents:
  - id: videoNarativeMetadata_videoSummarization_caption_video_keyframes_api_v0_video_summarization_datasets__dataset_id__videos__video_id__caption_keyframes_post
    intent: Request keyframe captions for a video
    question: How do I get captions for keyframes of a video in a dataset?
  phrasing_ops: 1
  slug: coactive-video-narative-metadata-videosummarization-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The video-scores > videoScores API from Coactive — 4 operation(s) for video-scores > videoscores.
  name: Coactive video-scores > videoScores API
  phrasing_intents:
  - id: videoScores_videoScores_get_video_shot_scores
    intent: Get shot-level scores for a video
    question: How do I get shot-level scores for a video in a tag version?
  - id: videoScores_videoScores_get_video_scores_result
    intent: Get paginated video scores for an aggregation
    question: How do I page through video scores from an aggregation?
  - id: videoScores_videoScores_get_video_scores_result_count
    intent: Count video scores for an aggregation
    question: How many videos scored on a tag aggregation?
  - id: videoScores_videoScores_get_video_scores_result_preview
    intent: Preview video scores for a strategy
    question: Can I preview video scores before creating an aggregation?
  phrasing_ops: 4
  slug: coactive-video-scores-videoscores-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The System Credentials API from Coactive — 2 operation(s) for system credentials.
  name: Coactive System Credentials API
  phrasing_intents:
  - id: systemCredentials_create_credentials
    intent: Create system-level credentials
    question: How do I create system credentials for my app?
  - id: systemCredentials_list_credentials
    intent: List system-level credentials
    question: Which system-level credentials exist in my organization?
  - id: systemCredentials_delete_credentials
    intent: Delete system-level credentials
    question: How do I revoke system credentials for good?
  - id: systemCredentials_get_credentials
    intent: Get system-level credentials
    question: What roles are assigned to a given system credential?
  - id: systemCredentials_update_credentials
    intent: Update system-level credentials
    question: Can I change the roles on existing system credentials?
  phrasing_ops: 5
  slug: coactive-system-credentials-api
- baseURL: https://api.coactive.ai
  baseurl_source: declared
  description: The User Management API from Coactive — 6 operation(s) for user management.
  name: Coactive User Management API
  phrasing_intents:
  - id: userManagement_create_invitation
    intent: Invite a new user to the organization
    question: How do I invite someone to join our organization by email?
  - id: userManagement_list_invitations
    intent: List pending user invitations
    question: Who is still waiting to accept an invitation to our organization?
  - id: userManagement_delete_invitation
    intent: Cancel a pending user invitation
    question: How do I cancel an invitation before the user accepts it?
  - id: userManagement_get_invitation
    intent: Get a pending user invitation
    question: What are the details of a specific pending invitation?
  - id: userManagement_list_roles
    intent: List assignable roles
    question: What roles can I assign to a user?
  - id: userManagement_list_users
    intent: List users in the organization
    question: Who are the users in our organization?
  - id: userManagement_remove_user
    intent: Remove a user from the organization
    question: How do I permanently remove a user from our organization?
  - id: userManagement_update_user_roles
    intent: Replace a user's roles
    question: How do I change the roles assigned to a user?
  phrasing_ops: 8
  slug: coactive-user-management-api
artifact_total: 141
collections:
- collection_type: open
  name: API Reference agentic-search > agenticSearch API
  slug: open-coactive-agentic-search-agenticsearch-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch celebrity-detection API
  slug: open-coactive-celebrity-detection-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch classification API
  slug: open-coactive-classification-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch concept API
  slug: open-coactive-concept-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch connections > connections API
  slug: open-coactive-connections-connections-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch context-studio > adSegments API
  slug: open-coactive-context-studio-adsegments-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch datasets > dataset API
  slug: open-coactive-datasets-dataset-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch datasets > datasetConfig API
  slug: open-coactive-datasets-datasetconfig-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch datasets > encoder API
  slug: open-coactive-datasets-encoder-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch dynamicTags API
  slug: open-coactive-dynamictags-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch ingestion API
  slug: open-coactive-ingestion-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch ingestion > ingest API
  slug: open-coactive-ingestion-ingest-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch ingestion > status API
  slug: open-coactive-ingestion-status-api
- collection_type: open
  name: API Collection
  slug: open-coactive-openapi
- collection_type: open
  name: API Reference agentic-search > agenticSearch queries API
  slug: open-coactive-queries-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch search-metadata-filter API
  slug: open-coactive-search-metadata-filter-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch search > search API
  slug: open-coactive-search-search-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch search-video > searchVideo API
  slug: open-coactive-search-video-searchvideo-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch systemCredentials API
  slug: open-coactive-systemcredentials-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch userManagement API
  slug: open-coactive-usermanagement-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch video-narative-metadata > videoNarrativeMetadata API
  slug: open-coactive-video-narative-metadata-videonarrativemetadata-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch video-narative-metadata > videoSummarization API
  slug: open-coactive-video-narative-metadata-videosummarization-api
- collection_type: open
  name: API Reference agentic-search > agenticSearch video-scores > videoScores API
  slug: open-coactive-video-scores-videoscores-api
common:
- group: design
  href: https://artifacts.apis.io/coactive/rules/coactive-rules.yml
  title: ''
  type: Spectral
  url: rules/coactive-rules.yml
- group: design
  href: https://artifacts.apis.io/coactive/json-ld/coactive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coactive-context.jsonld
- group: design
  href: https://artifacts.apis.io/coactive/vocabulary/coactive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coactive-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/coactive/changelog/coactive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coactive-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coactive/well-known/coactive-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coactive-status-security.txt
- group: agent
  href: https://artifacts.apis.io/coactive/well-known/coactive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coactive-well-known.yml
- group: other
  href: https://artifacts.apis.io/coactive/hosts/coactive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coactive-hosts.yml
- group: build
  href: https://artifacts.apis.io/coactive/integrations/coactive-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coactive-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coactive/vendors/coactive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coactive-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.coactive.ai/blog-category/news
- group: other
  title: ''
  type: Leadership
  url: https://www.coactive.ai/blog-category/team
- group: other
  href: https://artifacts.apis.io/coactive/capabilities/coactive-capability-edges.yml
  title: Coactive Business Capability Map
  type: CapabilityMap
  url: capabilities/coactive-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/coactive/security/coactive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/coactive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/coactive/security/coactive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coactive-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coactive/agentic-access/coactive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coactive-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.coactive.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coactive.ai/docs-guides/introduction/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coactive.ai/docs-guides/getting-started/accepted-media-formats
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coactive.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coactive.ai/api-reference/api-reference
- group: company
  title: ''
  type: Blog
  url: https://www.coactive.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.coactive.ai/login
- group: start
  title: ''
  type: Login
  url: https://app.coactive.ai/login
- group: operate
  title: ''
  type: Support
  url: https://www.coactive.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coactive.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coactive.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coactive.ai/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.coactive.ai/docs-guides/introduction/release-notes
- group: auth
  title: ''
  type: Compliance
  url: https://www.coactive.ai/security
- group: design
  href: https://artifacts.apis.io/coactive/lifecycle/coactive-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coactive-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coactive/conformance/coactive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coactive-conformance.yml
- group: build
  href: https://artifacts.apis.io/coactive/packages/coactive-packages.yml
  title: ''
  type: Packages
  url: packages/coactive-packages.yml
- group: build
  href: https://artifacts.apis.io/coactive/packages/coactive-packages.yml
  title: ''
  type: SDKs
  url: packages/coactive-packages.yml
- group: agent
  href: https://artifacts.apis.io/coactive/mcp/coactive-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coactive-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coactive/llms/coactive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coactive-llms.txt
- group: agent
  href: https://artifacts.apis.io/coactive/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coactiveai
- group: auth
  href: https://artifacts.apis.io/coactive/authentication/coactive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coactive-authentication.yml
- group: other
  href: https://artifacts.apis.io/coactive/overlays/coactive-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coactive-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/coactive/conventions/coactive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coactive-conventions.yml
- group: design
  href: https://artifacts.apis.io/coactive/errors/coactive-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coactive-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coactive/data-model/coactive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coactive-data-model.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.coactive.ai/docs-guides/introduction/release-notes
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoactiveAI
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/coactive-all/coactive-rest-api
- group: build
  href: https://artifacts.apis.io/coactive/mcp/coactive-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coactive-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/coactive/plans/coactive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coactive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coactive/rate-limits/coactive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coactive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coactive/terms/coactive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coactive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coactive/privacy/coactive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coactive-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/coactive/deprecation/coactive-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/coactive-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/coactive/compliance/coactive-compliance.yml
  title: ''
  type: Attestations
  url: compliance/coactive-compliance.yml
- group: other
  href: https://artifacts.apis.io/coactive/eligibility/coactive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coactive-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coactive/data-license/coactive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coactive-data-license.yml
created: '2026-07-17'
description: Coactive is a multimodal AI platform that delivers a contextual intelligence layer for modern media, turning unstructured images and video into structured, searchable intelligence. The platform ingests visual assets at scale and provides agentic and semantic search, dynamic tagging, concept training and classification, celebrity and face detection, video narrative metadata and summarization, ad-segment context studio workflows, and analytics that plug into data warehouses and BI tools. Every capability is exposed programmatically through a versioned REST API (api.coactive.ai) with an official Python SDK, bearer-token authentication, and a hosted documentation MCP server. Coactive was founded to help enterprises search, moderate, understand, and monetize their content libraries for contextual advertising, brand safety, and content operations.
finops:
- has_sources: true
  method: derived
  name: Coactive Finops
  primary_unit: ''
  service_category: ''
  slug: coactive-finops
  template: true
image: https://www.coactive.ai/favicon.ico
json_schemas:
- name: ChatRequest
  property_count: 3
  slug: coactive-agentic-search-chat-request
- name: ChatResponse
  property_count: 4
  slug: coactive-agentic-search-chat-response
- name: GetFacesWithPersonResponse
  property_count: 1
  slug: coactive-celebrity-detection-get-faces-with-person-response
- name: GetPersonResponse
  property_count: 8
  slug: coactive-celebrity-detection-get-person-response
- name: GetPersonsByNamesAliasesResponse
  property_count: 1
  slug: coactive-celebrity-detection-get-persons-by-names-aliases-response
- name: GetPersonsResponse
  property_count: 3
  slug: coactive-celebrity-detection-get-persons-response
- name: IdentifyCelebritiesInExternalImageResponse
  property_count: 1
  slug: coactive-celebrity-detection-identify-celebrities-in-external-image-response
- name: UpdatePersonAliasesRequest
  property_count: 2
  slug: coactive-celebrity-detection-update-person-aliases-request
- name: Classification
  property_count: 1
  slug: coactive-classification
- name: ClientResponse
  property_count: 4
  slug: coactive-client-response
- name: ConceptPredictionResponse
  property_count: 3
  slug: coactive-concept-prediction-response
- name: Concept
  property_count: 10
  slug: coactive-concept
- name: Connections_create_connection_api_v0_connections_post_Request
  property_count: 0
  slug: coactive-connections-connections-create-connection-api-v0-connections-post-request
- name: GetConnectionCredentialsResponse
  property_count: 4
  slug: coactive-connections-get-connection-credentials-response
- name: GetConnectionResponse
  property_count: 8
  slug: coactive-connections-get-connection-response
- name: ListConnectionsResponse
  property_count: 2
  slug: coactive-connections-list-connections-response
- name: ListWithConnectionRequest
  property_count: 4
  slug: coactive-connections-list-with-connection-request
- name: ListWithConnectionResponse
  property_count: 5
  slug: coactive-connections-list-with-connection-response
- name: VideoAdSegmentsCreateRequest
  property_count: 1
  slug: coactive-context-studio-video-ad-segments-create-request
- name: VideoAdSegmentsCreateResponse
  property_count: 4
  slug: coactive-context-studio-video-ad-segments-create-response
- name: VideoAdSegmentsGetResponse
  property_count: 1
  slug: coactive-context-studio-video-ad-segments-get-response
- name: CreateClientRequest
  property_count: 2
  slug: coactive-create-client-request
- name: CreateConceptRequest
  property_count: 5
  slug: coactive-create-concept-request
- name: CreateUserInvitationRequest
  property_count: 3
  slug: coactive-create-user-invitation-request
- name: DatasetConfigResponse
  property_count: 11
  slug: coactive-datasets-dataset-config-response
- name: DatasetCreateRequest
  property_count: 11
  slug: coactive-datasets-dataset-create-request
- name: DatasetGetManyResponse
  property_count: 2
  slug: coactive-datasets-dataset-get-many-response
- name: DatasetResponse
  property_count: 20
  slug: coactive-datasets-dataset-response
- name: DatasetUpdateRequest
  property_count: 6
  slug: coactive-datasets-dataset-update-request
- name: EncoderDescription
  property_count: 3
  slug: coactive-datasets-encoder-description
- name: DeleteAssetsRequest
  property_count: 2
  slug: coactive-delete-assets-request
- name: DeleteAssetsResponse
  property_count: 3
  slug: coactive-delete-assets-response
- name: DynamicTagGetGroupsResponse
  property_count: 3
  slug: coactive-dynamic-tag-get-groups-response
- name: CreateIngestJobForMetadataRequest
  property_count: 4
  slug: coactive-ingestion-create-ingest-job-for-metadata-request
- name: CreateIngestJobFromAssetsRequest
  property_count: 3
  slug: coactive-ingestion-create-ingest-job-from-assets-request
- name: CreateIngestJobFromBucketRequest
  property_count: 7
  slug: coactive-ingestion-create-ingest-job-from-bucket-request
- name: CreateIngestJobFromFileRequest
  property_count: 4
  slug: coactive-ingestion-create-ingest-job-from-file-request
- name: CreateIngestJobFromImagesRequest
  property_count: 3
  slug: coactive-ingestion-create-ingest-job-from-images-request
- name: CreateIngestJobResponse
  property_count: 14
  slug: coactive-ingestion-create-ingest-job-response
- name: DatasetAssetsStatusCountResponse
  property_count: 1
  slug: coactive-ingestion-dataset-assets-status-count-response
- name: GetOneIngestJobResponse
  property_count: 18
  slug: coactive-ingestion-get-one-ingest-job-response
- name: Status_get_dataset_assets_status_api_v1_ingestion_datasets__dataset_id__assets_status_post_Response_200
  property_count: 0
  slug: coactive-ingestion-status-get-dataset-assets-status-api-v1-ingestion-datasets-dataset-id-assets-status-post-response-200
- name: Status_get_dataset_assets_status_summary_api_v1_ingestion_datasets__dataset_id__assets_status_summary_get_Response_200
  property_count: 0
  slug: coactive-ingestion-status-get-dataset-assets-status-summary-api-v1-ingestion-datasets-dataset-id-assets-status-summary-get-response-200
- name: Status_get_dataset_status_api_v1_ingestion_datasets__dataset_id__status_get_Response_200
  property_count: 0
  slug: coactive-ingestion-status-get-dataset-status-api-v1-ingestion-datasets-dataset-id-status-get-response-200
- name: Status_get_image_asset_status_api_v1_ingestion_images__asset_id__status_get_Response_200
  property_count: 0
  slug: coactive-ingestion-status-get-image-asset-status-api-v1-ingestion-images-asset-id-status-get-response-200
- name: PagedConceptLabels
  property_count: 2
  slug: coactive-paged-concept-labels
- name: PublicUrlClassificationRequest
  property_count: 3
  slug: coactive-public-url-classification-request
- name: app__api__v1__schema__CreateQueryRequest
  property_count: 7
  slug: coactive-queries-app-api-v1-schema-create-query-request
- name: app__api__v1__schema__ExportQueryResponse
  property_count: 4
  slug: coactive-queries-app-api-v1-schema-export-query-response
- name: app__api__v1__schema__GetQueryResponse
  property_count: 14
  slug: coactive-queries-app-api-v1-schema-get-query-response
- name: app__api__v1__schema__ListQueriesResponse
  property_count: 2
  slug: coactive-queries-app-api-v1-schema-list-queries-response
- name: Body_list_queries_api_v1_queries_get
  property_count: 3
  slug: coactive-queries-body-list-queries-api-v1-queries-get
- name: ExportQueryRequest
  property_count: 4
  slug: coactive-queries-export-query-request
- name: ImageSearchRequest
  property_count: 10
  slug: coactive-search-image-search-request
- name: get_metadata_filter_search_result_Response_200
  property_count: 0
  slug: coactive-search-metadata-filter-get-metadata-filter-search-result-response-200
- name: MetadataSearchRequest
  property_count: 6
  slug: coactive-search-metadata-filter-metadata-search-request
- name: MetadataSearchStatusResponse
  property_count: 4
  slug: coactive-search-metadata-filter-metadata-search-status-response
- name: MetadataSearchTriggerResponse
  property_count: 1
  slug: coactive-search-metadata-filter-metadata-search-trigger-response
- name: MetadataSoundSearchRequest
  property_count: 6
  slug: coactive-search-metadata-filter-metadata-sound-search-request
- name: MetadataTranscriptSearchRequest
  property_count: 7
  slug: coactive-search-metadata-filter-metadata-transcript-search-request
- name: TextSearchByPersonRequest
  property_count: 11
  slug: coactive-search-text-search-by-person-request
- name: VideoCompositeDrillDownResponse
  property_count: 6
  slug: coactive-search-video-video-composite-drill-down-response
- name: VideoSearchRequest
  property_count: 9
  slug: coactive-search-video-video-search-request
- name: VideoSearchResponse
  property_count: 1
  slug: coactive-search-video-video-search-response
- name: UpdateClientRequest
  property_count: 3
  slug: coactive-update-client-request
- name: UpdateConceptLabelsRequest
  property_count: 2
  slug: coactive-update-concept-labels-request
- name: UpdateConceptRequest
  property_count: 4
  slug: coactive-update-concept-request
- name: UpdateUserRolesRequest
  property_count: 2
  slug: coactive-update-user-roles-request
- name: UserInvitationListResponse
  property_count: 2
  slug: coactive-user-invitation-list-response
- name: UserInvitation
  property_count: 7
  slug: coactive-user-invitation
- name: UserResponse
  property_count: 7
  slug: coactive-user-response
- name: UsersListResponse
  property_count: 2
  slug: coactive-users-list-response
- name: CaptionVideoKeyframesResponse
  property_count: 1
  slug: coactive-video-narative-metadata-caption-video-keyframes-response
- name: CreateMetadataRequest
  property_count: 3
  slug: coactive-video-narative-metadata-create-metadata-request
- name: GenerateCompositeSliceSummaryRequest
  property_count: 1
  slug: coactive-video-narative-metadata-generate-composite-slice-summary-request
- name: PredictCompositeSliceFormatResponse
  property_count: 1
  slug: coactive-video-narative-metadata-predict-composite-slice-format-response
- name: PredictCompositeSliceMoodResponse
  property_count: 1
  slug: coactive-video-narative-metadata-predict-composite-slice-mood-response
- name: PredictCompositeSliceSubjectResponse
  property_count: 1
  slug: coactive-video-narative-metadata-predict-composite-slice-subject-response
- name: UpdateMetadataRequest
  property_count: 2
  slug: coactive-video-narative-metadata-update-metadata-request
- name: GetVideoScoresResponse
  property_count: 3
  slug: coactive-video-scores-get-video-scores-response
- name: GetVideoScoresResultCountResponse
  property_count: 5
  slug: coactive-video-scores-get-video-scores-result-count-response
- name: GetVideoShotScoresResponse
  property_count: 2
  slug: coactive-video-scores-get-video-shot-scores-response
jsonld:
- class_count: 120
  name: Coactive Context
  property_count: 175
  slug: coactive-context
layout: provider
mcp_servers:
- description: Hosted MCP server over the Coactive documentation. Provides AI-powered search across docs.coactive.ai. Published by the Fern docs platform, not the Coactive data API itself.
  name: Coactive MCP Server
  slug: fern-docs-mcp-server
modified: '2026-08-13'
name: Coactive
nav: Providers
network: true
overview: 'Coactive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including agentic-search > agenticSearch API, Celebrity Detection API, Classification API, and 19 more. Tagged areas include Company, Artificial Intelligence, Multimodal AI, Computer Vision, and Video Intelligence.


  The Coactive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coactive''s developer surface includes changelog, documentation, getting-started guide, API reference, engineering blog, signup flow, support, and 47 more developer resources.'
plans:
- name: Coactive Plans Pricing
  plan_count: 0
  slug: coactive-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Coactive Rate Limits
  slug: coactive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Coactive API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: coactive-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 17.9
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.9
  coverage:
    artifact_dirs: 44
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 79.1
    developer_ergonomics: 66.9
    discoverability: 88.3
    operational_transparency: 54.8
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coactive/coactive-2026-07-25T205821.png
security:
- kind: authentication
  name: Coactive Authentication
  slug: coactive-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coactive Domain Security
  slug: coactive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Coactive Trust Center
  slug: coactive-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: coactive-agentic-search
  slug: coactive-agentic-search
  url: https://artifacts.apis.io/coactive/skills/coactive-agentic-search.md
- name: coactive-build-a-concept
  slug: coactive-build-a-concept
  url: https://artifacts.apis.io/coactive/skills/coactive-build-a-concept.md
- name: coactive-ingest-and-search
  slug: coactive-ingest-and-search
  url: https://artifacts.apis.io/coactive/skills/coactive-ingest-and-search.md
- name: coactive-query-and-export
  slug: coactive-query-and-export
  url: https://artifacts.apis.io/coactive/skills/coactive-query-and-export.md
slug: coactive
tags:
- Company
- Artificial Intelligence
- Multimodal AI
- Computer Vision
- Video Intelligence
- Image Search
- Content Intelligence
- Semantic Search
- Contextual Advertising
- Metadata
- Machine Learning
- Media
website: https://www.coactive.ai
---
