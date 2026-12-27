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
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 3
  name: Screenpipe Agentic Access
  operation_count: 71
  slug: screenpipe-agentic-access
  summary_line: 71 operations · 42 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Activity summaries and analytics
  name: Screenpipe Activity API
  phrasing_intents:
  - id: routes_activity_summary_get_activity_summary
    intent: Summarize my computer activity for a time range
    question: How much time did I spend on each app this week?
  phrasing_ops: 1
  slug: screenpipe-activity-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Manage audio recording devices
  name: Screenpipe Audio API
  phrasing_intents:
  - id: routes_audio_api_list_audio_devices
    intent: List audio input and output devices
    question: Which microphones and speakers are available on my computer?
  - id: routes_audio_start_audio
    intent: Start recording all audio
    question: How do I start recording everything I say and hear on my computer?
  - id: routes_audio_stop_audio
    intent: Stop recording all audio
    question: How do I stop the system-wide audio recording?
  - id: routes_audio_start_audio_device
    intent: Start recording one audio device
    question: Can I record just my microphone instead of everything?
  - id: routes_audio_stop_audio_device
    intent: Stop recording one audio device
    question: How do I stop recording from a single device?
  phrasing_ops: 5
  slug: screenpipe-audio-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Archive old data to cloud storage
  name: Screenpipe Cloud Archive API
  phrasing_intents:
  - id: archive_archive_init
    intent: Initialize the cloud archive
    question: How do I turn on the cloud archive for my recordings?
  - id: archive_archive_configure
    intent: Change archive retention or disable it
    question: How do I shorten the archive retention period?
  - id: archive_archive_status
    intent: Check the archive state
    question: Is the cloud archive currently enabled?
  - id: archive_archive_run
    intent: Trigger an immediate archive run
    question: How do I force the archive to run right now?
  phrasing_ops: 4
  slug: screenpipe-cloud-archive-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Sync data across devices via cloud
  name: Screenpipe Cloud Sync API
  phrasing_intents:
  - id: sync_api_sync_init
    intent: Initialize cloud sync
    question: How do I connect my local Screenpipe sync to the cloud?
  - id: sync_api_sync_status
    intent: Check sync status
    question: Is my local sync running?
  - id: sync_api_sync_trigger
    intent: Trigger an immediate sync
    question: How do I force a sync right now?
  - id: sync_api_sync_lock
    intent: Lock sync and clear state
    question: How do I stop sync and clear its state?
  - id: sync_api_sync_download
    intent: Download synced data from other devices
    question: How do I import recordings from other synced devices?
  - id: sync_api_sync_pipes_push
    intent: Push local pipe configs to the cloud
    question: How do I push my local pipe configs to the cloud?
  - id: sync_api_sync_pipes_pull
    intent: Pull pipe configs from the cloud
    question: How do I pull pipe configs from the cloud?
  phrasing_ops: 7
  slug: screenpipe-cloud-sync-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Manual data deletion and storage info
  name: Screenpipe Data Management API
  phrasing_intents:
  - id: routes_data_delete_time_range_handler
    intent: Delete captured data in a time range
    question: How do I permanently wipe all screen captures from a specific time window?
  - id: routes_data_delete_device_data_handler
    intent: Delete data synced from a remote device
    question: How do I remove everything Screenpipe synced from a particular remote machine?
  - id: routes_data_device_storage_handler
    intent: Get storage usage per synced device
    question: How much data has been synced from each of my devices?
  phrasing_ops: 3
  slug: screenpipe-data-management-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Auto-delete old data locally
  name: Screenpipe Data Retention API
  phrasing_intents:
  - id: retention_retention_configure
    intent: Configure local data retention
    question: How long does Screenpipe keep my recordings before deleting them?
  - id: retention_retention_status
    intent: Check the retention status
    question: Is local retention currently enabled?
  - id: retention_retention_run
    intent: Run the retention cleanup now
    question: Can I trigger a retention cleanup immediately instead of waiting?
  phrasing_ops: 3
  slug: screenpipe-data-retention-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Direct database access
  name: Screenpipe Database API
  phrasing_intents:
  - id: routes_content_execute_raw_sql
    intent: Run a raw SQL query on the database
    question: How do I run a raw SQL query against the screenpipe database?
  - id: routes_content_add_to_database
    intent: Add screen or audio content to the database
    question: How do I manually insert screen or audio content into the database?
  phrasing_ops: 2
  slug: screenpipe-database-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Query captured UI accessibility tree data
  name: Screenpipe Elements API
  phrasing_intents:
  - id: routes_elements_search_elements
    intent: Search UI elements across frames
    question: Can I search the elements on my screen across all frames?
  phrasing_ops: 1
  slug: screenpipe-elements-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Experimental/unstable endpoints
  name: Screenpipe Experimental API
  phrasing_intents:
  - id: routes_content_merge_frames_handler
    intent: Merge video frames into a video
    question: How do I stitch several video frames into one video file?
  - id: routes_content_validate_media_handler
    intent: Validate a media file
    question: Is a media file valid before I process it?
  phrasing_ops: 2
  slug: screenpipe-experimental-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Access captured screenshots and their extracted text
  name: Screenpipe Frames API
  phrasing_intents:
  - id: routes_frames_get_frame_data
    intent: Get a captured frame
    question: How do I fetch a single captured screenshot frame by its ID?
  - id: routes_frames_get_frame_text_data
    intent: Get text and bounding boxes for a frame
    question: How do I get the text positions with bounding boxes for a frame?
  - id: routes_frames_run_frame_ocr
    intent: Run OCR on a frame
    question: How do I run OCR on a frame that has no bounding boxes?
  - id: getFramesByFrameIdOcr
    intent: Get OCR text positions (legacy)
    question: How do I get text positions with bounding boxes for a frame using the older OCR endpoint?
  - id: postFramesByFrameIdOcr
    intent: Run OCR on a frame (legacy)
    question: How do I run OCR on a frame with the older OCR endpoint?
  - id: routes_frames_get_frame_context
    intent: Get a frame's accessibility context
    question: How do I get the accessibility text, tree nodes and extracted URLs for a frame?
  - id: routes_frames_get_frame_metadata
    intent: Get a frame's timestamp
    question: How do I get the timestamp of a captured frame for deep linking?
  - id: routes_frames_get_next_valid_frame
    intent: Find the next valid frame
    question: How do I jump to the next frame that actually has a video file?
  phrasing_ops: 9
  slug: screenpipe-frames-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Detected and manual meeting transcriptions
  name: Screenpipe Meetings API
  phrasing_intents:
  - id: routes_meetings_list_meetings_handler
    intent: List detected and manual meetings
    question: Which meetings has Screenpipe detected or I started manually?
  - id: routes_meetings_meeting_status_handler
    intent: Check meeting detection status
    question: Is meeting detection on right now?
  - id: routes_meetings_merge_meetings_handler
    intent: Merge meetings
    question: Can I combine two meetings into one?
  - id: routes_meetings_bulk_delete_meetings_handler
    intent: Delete meetings in bulk
    question: Can I delete several meetings at once?
  - id: routes_meetings_start_meeting_handler
    intent: Start a manual meeting
    question: How do I start a meeting manually instead of waiting for detection?
  - id: routes_meetings_stop_meeting_handler
    intent: Stop a manual meeting
    question: How do I end a manual meeting I started?
  - id: routes_meetings_get_meeting_handler
    intent: Get a meeting by ID
    question: What were the attendees and transcript of a specific meeting?
  - id: routes_meetings_update_meeting_handler
    intent: Update a meeting's details
    question: Can I correct the start and end time of a meeting?
  phrasing_ops: 9
  slug: screenpipe-meetings-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: AI-extracted knowledge from screen activity
  name: Screenpipe Memories API
  phrasing_intents:
  - id: routes_memories_list_memories_handler
    intent: List AI memories extracted from screen activity
    question: What knowledge has Screenpipe extracted from my screen activity?
  - id: routes_memories_create_memory_handler
    intent: Save a new AI memory
    question: How do I save a new knowledge memory extracted from my screen activity?
  - id: routes_memories_get_memory_handler
    intent: Get an AI memory by ID
    question: What content is stored in one specific memory?
  - id: routes_memories_update_memory_handler
    intent: Update an AI memory
    question: How do I edit the content or importance of an existing memory?
  - id: routes_memories_delete_memory_handler
    intent: Delete an AI memory
    question: How do I delete a memory I no longer need?
  phrasing_ops: 5
  slug: screenpipe-memories-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Search through captured screen and audio content
  name: Screenpipe Search API
  phrasing_intents:
  - id: routes_search_search
    intent: Search screen and audio content
    question: How do I find text from my screen recordings?
  - id: routes_search_keyword_search_handler
    intent: Fast keyword search across content
    question: Is there a fast keyword search across all content types?
  phrasing_ops: 2
  slug: screenpipe-search-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Speaker identification and management
  name: Screenpipe Speakers API
  phrasing_intents:
  - id: routes_speakers_get_unnamed_speakers_handler
    intent: List speakers without names
    question: Which speakers in my recordings have not been named yet?
  - id: routes_speakers_update_speaker_handler
    intent: Name or rename a speaker
    question: How do I give a name to a speaker identity?
  - id: routes_speakers_search_speakers_handler
    intent: Search speaker identities
    question: How do I find a speaker by name?
  - id: routes_speakers_delete_speaker_handler
    intent: Delete a speaker identity
    question: How do I delete a speaker identity?
  - id: routes_speakers_mark_as_hallucination_handler
    intent: Flag a speaker as a hallucination
    question: How do I mark a detected speaker as a false positive?
  - id: routes_speakers_merge_speakers_handler
    intent: Merge two speaker identities
    question: How do I merge two speakers into one?
  - id: routes_speakers_get_similar_speakers_handler
    intent: Find speakers similar to one
    question: Which speakers sound most like a given speaker?
  - id: routes_speakers_reassign_speaker_handler
    intent: Move audio segments to another speaker
    question: How do I reassign audio segments from one speaker to another?
  phrasing_ops: 9
  slug: screenpipe-speakers-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Health checks and system status
  name: Screenpipe System API
  phrasing_intents:
  - id: routes_health_health_check
    intent: Check Screenpipe system health
    question: Is Screenpipe running and healthy?
  phrasing_ops: 1
  slug: screenpipe-system-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Tag content items for organization
  name: Screenpipe Tags API
  phrasing_intents:
  - id: routes_content_get_tags_batch
    intent: Get tags for several frames at once
    question: Can I fetch tags for many vision frames in one request?
  - id: routes_content_add_tags
    intent: Add tags to a frame or audio chunk
    question: How do I tag a specific screen recording frame?
  - id: routes_content_remove_tags
    intent: Remove tags from a frame or audio chunk
    question: Can I untag a screen recording frame?
  phrasing_ops: 3
  slug: screenpipe-tags-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Encrypt/decrypt all data at rest
  name: Screenpipe Vault API
  phrasing_intents:
  - id: routes_vault_vault_status
    intent: Check the vault lock status
    question: Is my vault locked right now?
  - id: routes_vault_vault_lock
    intent: Lock the vault
    question: How do I lock the vault to protect my recordings?
  - id: routes_vault_vault_unlock
    intent: Unlock the vault
    question: How do I unlock the vault with my password?
  - id: routes_vault_vault_setup
    intent: Set up the vault with a password
    question: How do I set up a password for my vault?
  phrasing_ops: 4
  slug: screenpipe-vault-api
- baseURL: http://localhost:3030
  baseurl_source: declared
  description: Manage screen capture monitors
  name: Screenpipe Vision API
  phrasing_intents:
  - id: routes_health_api_list_monitors
    intent: List vision monitors
    question: Which displays are available for screen capture?
  phrasing_ops: 1
  slug: screenpipe-vision-api
artifact_total: 106
collections:
- collection_type: open
  name: Screenpipe Activity API
  slug: open-screenpipe-activity-api
- collection_type: open
  name: Screenpipe Activity Audio API
  slug: open-screenpipe-audio-api
- collection_type: open
  name: Screenpipe Activity Cloud Archive API
  slug: open-screenpipe-cloud-archive-api
- collection_type: open
  name: Screenpipe Activity Cloud Sync API
  slug: open-screenpipe-cloud-sync-api
- collection_type: open
  name: Screenpipe Activity Data Management API
  slug: open-screenpipe-data-management-api
- collection_type: open
  name: Screenpipe Activity Data Retention API
  slug: open-screenpipe-data-retention-api
- collection_type: open
  name: Screenpipe Activity Database API
  slug: open-screenpipe-database-api
- collection_type: open
  name: Screenpipe Activity Elements API
  slug: open-screenpipe-elements-api
- collection_type: open
  name: Screenpipe Activity Experimental API
  slug: open-screenpipe-experimental-api
- collection_type: open
  name: Screenpipe Activity Frames API
  slug: open-screenpipe-frames-api
- collection_type: open
  name: Screenpipe Activity Meetings API
  slug: open-screenpipe-meetings-api
- collection_type: open
  name: Screenpipe Activity Memories API
  slug: open-screenpipe-memories-api
- collection_type: open
  name: Screenpipe Activity Search API
  slug: open-screenpipe-search-api
- collection_type: open
  name: Screenpipe Activity Speakers API
  slug: open-screenpipe-speakers-api
- collection_type: open
  name: Screenpipe Activity System API
  slug: open-screenpipe-system-api
- collection_type: open
  name: Screenpipe Activity Tags API
  slug: open-screenpipe-tags-api
- collection_type: open
  name: Screenpipe Activity Vault API
  slug: open-screenpipe-vault-api
- collection_type: open
  name: Screenpipe Activity Vision API
  slug: open-screenpipe-vision-api
common:
- group: commercial
  href: https://artifacts.apis.io/screenpipe/plans/screenpipe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenpipe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/screenpipe/rules/screenpipe-rules.yml
  title: ''
  type: Spectral
  url: rules/screenpipe-rules.yml
- group: design
  href: https://artifacts.apis.io/screenpipe/json-ld/screenpipe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/screenpipe-context.jsonld
- group: design
  href: https://artifacts.apis.io/screenpipe/vocabulary/screenpipe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/screenpipe-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/screenpipe/a2a/screenpipe-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/screenpipe-a2a.yml
- group: other
  href: https://artifacts.apis.io/screenpipe/hosts/screenpipe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenpipe-hosts.yml
- group: other
  href: https://artifacts.apis.io/screenpipe/vendors/screenpipe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/screenpipe-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenpipe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenpipe.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://screenpipe.com/press
- group: company
  title: ''
  type: Blog
  url: https://screenpipe.com/blog
- group: other
  href: https://artifacts.apis.io/screenpipe/overlays/screenpipe-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/screenpipe-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/screenpipe/security/screenpipe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/screenpipe-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://screenpipe.com/security
- group: auth
  href: https://artifacts.apis.io/screenpipe/security/screenpipe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenpipe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/screenpipe/security/screenpipe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/screenpipe-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://screenpipe.com/security
- group: agent
  href: https://artifacts.apis.io/screenpipe/agentic-access/screenpipe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/screenpipe-agentic-access.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.screenpipe.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.screenpipe.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.screenpipe.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.screenpipe.com/getting-started
- group: start
  title: ''
  type: Quickstart
  url: https://docs.screenpipe.com/quickstart
- group: company
  title: ''
  type: Website
  url: https://screenpi.pe
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/screenpipe
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.screenpipe.com/changelog
- group: operate
  href: https://artifacts.apis.io/screenpipe/changelog/screenpipe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/screenpipe-changelog.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://screenpipe.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://docs.screenpipe.com/troubleshooting
- group: operate
  title: ''
  type: FAQ
  url: https://docs.screenpipe.com/faq
- group: agent
  href: https://artifacts.apis.io/screenpipe/mcp/screenpipe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/screenpipe-mcp.yml
- group: build
  href: https://artifacts.apis.io/screenpipe/packages/screenpipe-packages.yml
  title: ''
  type: Packages
  url: packages/screenpipe-packages.yml
- group: build
  href: https://artifacts.apis.io/screenpipe/packages/screenpipe-packages.yml
  title: ''
  type: SDKs
  url: packages/screenpipe-packages.yml
- group: build
  href: https://artifacts.apis.io/screenpipe/cli/screenpipe-cli.yml
  title: ''
  type: CLI
  url: cli/screenpipe-cli.yml
- group: auth
  href: https://artifacts.apis.io/screenpipe/authentication/screenpipe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/screenpipe-authentication.yml
- group: design
  href: https://artifacts.apis.io/screenpipe/conventions/screenpipe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/screenpipe-conventions.yml
- group: design
  href: https://artifacts.apis.io/screenpipe/errors/screenpipe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/screenpipe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/screenpipe/lifecycle/screenpipe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/screenpipe-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/screenpipe/lifecycle/screenpipe-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/screenpipe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/screenpipe/conformance/screenpipe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/screenpipe-conformance.yml
- group: design
  href: https://artifacts.apis.io/screenpipe/data-model/screenpipe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/screenpipe-data-model.yml
- group: agent
  href: https://artifacts.apis.io/screenpipe/llms/screenpipe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenpipe-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenpipe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/screenpipe/terms/screenpipe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/screenpipe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/screenpipe/privacy/screenpipe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/screenpipe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/screenpipe/compliance/screenpipe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/screenpipe-compliance.yml
- group: other
  href: https://artifacts.apis.io/screenpipe/eligibility/screenpipe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/screenpipe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/screenpipe/ai-preferences/screenpipe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/screenpipe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/screenpipe/data-license/screenpipe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/screenpipe-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/screenpipe/screenpipe
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/screenpipe/river-ai-screenpipe-training
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/screenpipe/gemini-cli-extension
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.screenpi.pe/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.screenpi.pe/.well-known/skills/index.json
created: '2026-07-17'
description: Screenpipe is a local-first, source-available desktop application (by Mediar AI, Y Combinator S26) that continuously captures everything you see, say, and hear on your computer, reads on-screen text through OS accessibility APIs with an OCR fallback, transcribes system and microphone audio with local Whisper by default (or, when the user selects one in settings, with a cloud engine such as Deepgram or screenpipe-cloud, or an OpenAI-compatible transcription endpoint; audio leaves the device only when a remote engine is selected), and stores it all in a local SQLite database as a private, searchable memory. It exposes a full local REST API at http://localhost:3030 (71 operations across search, frames, audio, meetings, memories, speakers, tags, vault, cloud sync, cloud archive, and data retention) and ships as an MCP server so agents like Claude, Cursor, Codex, and Cline can query screen history and meeting transcripts. Automations are built as "pipes" — scheduled AI agents written
  in plain markdown. It is positioned as a local-first alternative to Rewind.ai, Microsoft Recall, and cloud meeting bots.
finops:
- has_sources: true
  method: derived
  name: Screenpipe Finops
  primary_unit: seat
  service_category: ''
  slug: screenpipe-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/screenpipe.png
json_schemas:
- name: ActivitySummaryResponse
  property_count: 5
  slug: screenpipe-activity-summary-response
- name: AddContentRequest
  property_count: 2
  slug: screenpipe-add-content-request
- name: AddContentResponse
  property_count: 2
  slug: screenpipe-add-content-response
- name: AddTagsRequest
  property_count: 1
  slug: screenpipe-add-tags-request
- name: AddTagsResponse
  property_count: 1
  slug: screenpipe-add-tags-response
- name: ArchiveConfigureRequest
  property_count: 2
  slug: screenpipe-archive-configure-request
- name: ArchiveInitRequest
  property_count: 2
  slug: screenpipe-archive-init-request
- name: ArchiveInitResponse
  property_count: 2
  slug: screenpipe-archive-init-response
- name: ArchiveStatusResponse
  property_count: 12
  slug: screenpipe-archive-status-response
- name: AudioDeviceControlRequest
  property_count: 1
  slug: screenpipe-audio-device-control-request
- name: AudioDeviceControlResponse
  property_count: 2
  slug: screenpipe-audio-device-control-response
- name: BulkDeleteMeetingsRequest
  property_count: 1
  slug: screenpipe-bulk-delete-meetings-request
- name: CreateMemoryRequest
  property_count: 6
  slug: screenpipe-create-memory-request
- name: DeleteDeviceDataRequest
  property_count: 1
  slug: screenpipe-delete-device-data-request
- name: DeleteTimeRangeRequest
  property_count: 2
  slug: screenpipe-delete-time-range-request
- name: DeleteTimeRangeResponse
  property_count: 9
  slug: screenpipe-delete-time-range-response
- name: DeviceStorageEntry
  property_count: 3
  slug: screenpipe-device-storage-entry
- name: ElementsListResponse
  property_count: 2
  slug: screenpipe-elements-list-response
- name: FrameContextResponse
  property_count: 5
  slug: screenpipe-frame-context-response
- name: FrameMetadataResponse
  property_count: 2
  slug: screenpipe-frame-metadata-response
- name: FrameTextResponse
  property_count: 2
  slug: screenpipe-frame-text-response
- name: GetTagsBatchRequest
  property_count: 1
  slug: screenpipe-get-tags-batch-request
- name: GetTagsBatchResponse
  property_count: 1
  slug: screenpipe-get-tags-batch-response
- name: HealthCheckResponse
  property_count: 20
  slug: screenpipe-health-check-response
- name: ListDeviceResponse
  property_count: 2
  slug: screenpipe-list-device-response
- name: MeetingRecord
  property_count: 9
  slug: screenpipe-meeting-record
- name: MemoryListResponse
  property_count: 2
  slug: screenpipe-memory-list-response
- name: MemoryResponse
  property_count: 9
  slug: screenpipe-memory-response
- name: MergeMeetingsRequest
  property_count: 1
  slug: screenpipe-merge-meetings-request
- name: MergeSpeakersRequest
  property_count: 2
  slug: screenpipe-merge-speakers-request
- name: MergeVideosRequest
  property_count: 1
  slug: screenpipe-merge-videos-request
- name: MergeVideosResponse
  property_count: 1
  slug: screenpipe-merge-videos-response
- name: MonitorInfo
  property_count: 6
  slug: screenpipe-monitor-info
- name: NextValidFrameResponse
  property_count: 3
  slug: screenpipe-next-valid-frame-response
- name: PipeSyncResponse
  property_count: 3
  slug: screenpipe-pipe-sync-response
- name: RawSqlQuery
  property_count: 1
  slug: screenpipe-raw-sql-query
- name: ReassignSpeakerRequest
  property_count: 3
  slug: screenpipe-reassign-speaker-request
- name: ReassignSpeakerResponse
  property_count: 5
  slug: screenpipe-reassign-speaker-response
- name: RemoveTagsRequest
  property_count: 1
  slug: screenpipe-remove-tags-request
- name: RemoveTagsResponse
  property_count: 1
  slug: screenpipe-remove-tags-response
- name: RetentionConfigureRequest
  property_count: 2
  slug: screenpipe-retention-configure-request
- name: RetentionStatusResponse
  property_count: 5
  slug: screenpipe-retention-status-response
- name: SearchResponse
  property_count: 3
  slug: screenpipe-search-response
- name: SetupRequest
  property_count: 1
  slug: screenpipe-setup-request
- name: Speaker
  property_count: 3
  slug: screenpipe-speaker
- name: StartMeetingRequest
  property_count: 3
  slug: screenpipe-start-meeting-request
- name: SyncDownloadRequest
  property_count: 1
  slug: screenpipe-sync-download-request
- name: SyncDownloadResponse
  property_count: 3
  slug: screenpipe-sync-download-response
- name: SyncInitRequest
  property_count: 4
  slug: screenpipe-sync-init-request
- name: SyncInitResponse
  property_count: 3
  slug: screenpipe-sync-init-response
- name: SyncStatusResponse
  property_count: 6
  slug: screenpipe-sync-status-response
- name: UndoSpeakerReassignRequest
  property_count: 1
  slug: screenpipe-undo-speaker-reassign-request
- name: UnlockRequest
  property_count: 1
  slug: screenpipe-unlock-request
- name: UpdateMeetingRequest
  property_count: 6
  slug: screenpipe-update-meeting-request
- name: UpdateMemoryRequest
  property_count: 4
  slug: screenpipe-update-memory-request
- name: UpdateSpeakerRequest
  property_count: 3
  slug: screenpipe-update-speaker-request
jsonld:
- class_count: 85
  name: Screenpipe Context
  property_count: 197
  slug: screenpipe-context
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 2 tools listed.
  name: Screenpipe MCP Server
  slug: screenpipe
modified: '2026-07-21'
name: Screenpipe
nav: Providers
network: true
overview: 'Screenpipe publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Activity API, Audio API, Cloud Archive API, and 15 more. Tagged areas include Company, Screen Recording, Screen Memory, Audio Transcription, and Meeting Intelligence.


  The Screenpipe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Screenpipe''s developer surface includes engineering blog, documentation, API reference, getting-started guide, quickstart, changelog, pricing, and 47 more developer resources.'
plans:
- name: Screenpipe Plans Pricing
  plan_count: 3
  slug: screenpipe-plans-pricing
- name: Screenpipe Price Estimates
  plan_count: 0
  slug: screenpipe-price-estimates
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Screenpipe API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: screenpipe-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.4
  coverage:
    artifact_dirs: 45
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 58.8
    developer_ergonomics: 73.8
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 18
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/screenpipe/screenpipe-2026-08-17T081738.png
security:
- kind: authentication
  name: Screenpipe Authentication
  slug: screenpipe-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Screenpipe Domain Security
  slug: screenpipe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Screenpipe Vulnerability Disclosure
  slug: screenpipe-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Screenpipe Trust Center
  slug: screenpipe-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 3
skills:
- name: summarize-activity-and-save-a-memory
  slug: screenpipe-activity-and-memory
  url: https://artifacts.apis.io/screenpipe/skills/screenpipe-activity-and-memory.md
- name: retrieve-and-clean-up-meeting-transcripts
  slug: screenpipe-meeting-transcripts
  url: https://artifacts.apis.io/screenpipe/skills/screenpipe-meeting-transcripts.md
- name: Search screen and audio history
  slug: screenpipe-search-screen-history
  url: https://artifacts.apis.io/screenpipe/skills/screenpipe-search-screen-history.md
slug: screenpipe
tags:
- Company
- Screen Recording
- Screen Memory
- Audio Transcription
- Meeting Intelligence
- Local-First
- Privacy
- AI Agents
- MCP
- Developer Tools
- Productivity
website: https://screenpi.pe
---
