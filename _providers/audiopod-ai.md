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
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 279
  human_in_the_loop: 5
  name: audiopod-ai Agentic Access
  operation_count: 508
  slug: audiopod-ai-agentic-access
  summary_line: 508 operations · 279 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  conformant_ops: 1
  description: The api-wallet API from audiopod-ai — 11 operation(s) for api-wallet.
  name: audiopod-ai API Wallet API
  phrasing_intents:
  - id: get_wallet_balance
    intent: Check my API wallet balance
    question: How much money is left in my AudioPod AI API wallet?
  - id: get_api_pricing
    intent: Get the API pricing table
    question: What does each AudioPod AI service cost per minute or per 1,000 characters?
  - id: estimate_cost
    intent: Estimate the cost of an API operation
    question: How much will a stem extraction or text-to-speech call cost before I run it?
  - id: create_topup_payment_intent
    intent: Create a payment intent for a wallet top-up
    question: How do I create a payment intent so a user can top up their API wallet with a custom form?
  - id: create_topup_checkout_session
    intent: Create a hosted checkout for a wallet top-up
    question: Can I send a user to Stripe checkout to top up their API wallet?
  - id: get_usage_history
    intent: List my API usage history
    question: Which API calls have I made and how much did each cost?
  - id: get_topup_history
    intent: List my wallet top-up history
    question: When did I last top up my API wallet?
  - id: check_balance_for_operation
    intent: Check if I have enough balance for an operation
    question: Will I be charged for a stem extraction or text-to-speech call with my current balance?
  phrasing_ops: 13
  slug: audiopod-ai-api-wallet-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The Audio Agent API from audiopod-ai — 17 operation(s) for audio agent.
  name: audiopod-ai Audio Agent API
  phrasing_intents:
  - id: create_session
    intent: Start a new agent chat session
    question: How do I start a fresh conversation with the audio agent?
  - id: chat
    intent: Send a message to the audio agent
    question: How do I ask the audio agent to generate music or edit a voice?
  - id: list_sessions
    intent: List my agent chat sessions
    question: Which agent sessions have I started?
  - id: agent_capabilities
    intent: List the audio agent's tools
    question: What can the audio agent do?
  - id: list_memories
    intent: List the agent's memories
    question: What memories has the agent stored?
  - id: create_memory
    intent: Store a memory for the agent
    question: How do I teach the agent a new fact or setting?
  - id: memory_settings
    intent: Turn agent memories on or off
    question: Can I switch agent memories on or off?
  - id: edit_memory
    intent: Edit an agent memory
    question: Can I change a memory the agent already stored?
  phrasing_ops: 20
  slug: audiopod-ai-audio-agent-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The audiobook API from audiopod-ai — 105 operation(s) for audiobook.
  name: audiopod-ai Audiobook API
  slug: audiopod-ai-audiobook-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  conformant_ops: 1
  description: Authentication and user management
  name: audiopod-ai Auth API
  phrasing_intents:
  - id: list_available_scopes
    intent: List the API key scopes
    question: What scopes can I assign to a new API key?
  - id: create_api_key
    intent: Create an API key
    question: How do I create a new API key with a name and scopes?
  - id: list_api_keys
    intent: List my API keys
    question: Which API keys have I created and what are their statuses?
  - id: revoke_api_key
    intent: Revoke an API key
    question: How do I disable an API key I no longer use?
  - id: unrevoke_api_key
    intent: Re-enable a revoked API key
    question: How do I restore a revoked API key?
  - id: delete_api_key_permanently
    intent: Permanently delete an API key
    question: How do I permanently remove an API key from the database?
  - id: initiate_registration
    intent: Start user registration
    question: How do I sign up for AudioPod AI with an email and password?
  - id: verify_registration
    intent: Verify a registration code
    question: How do I complete registration after receiving a verification code?
  phrasing_ops: 40
  slug: audiopod-ai-auth-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  conformant_ops: 4
  description: Credits and billing
  name: audiopod-ai Credits API
  phrasing_intents:
  - id: get_trial_counts
    intent: Count a user's trial jobs per service
    question: How many trial jobs has a user completed per service type?
  - id: get_credits
    intent: Get a user's credit balance
    question: How many credits do I have left?
  - id: get_credits_credits
    intent: Get a user's credit information
    question: Where can I see my credit balance and usage?
  - id: get_first_purchase_offer
    intent: Get the first-purchase offer
    question: What first-purchase offer is available to me?
  - id: get_credit_usage
    intent: List a user's credit usage history
    question: What has my account used credits on?
  - id: get_credit_usage_summary
    intent: Summarize a user's credit usage
    question: How many credits has my account used this month?
  - id: get_credit_usage_logs
    intent: Paginate a user's credit usage logs
    question: Can I page through my credit usage history?
  - id: get_credit_multipliers
    intent: Get credit multipliers per service
    question: How many credits does each service cost?
  phrasing_ops: 17
  slug: audiopod-ai-credits-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: Audio noise reduction
  name: audiopod-ai Denoiser API
  phrasing_intents:
  - id: create_denoise_job
    intent: Remove background noise from a recording
    question: How do I clean up a noisy podcast recording with AudioPod?
  - id: get_denoise_job_counts
    intent: Count denoising jobs
    question: How many denoising jobs have I run?
  - id: get_denoise_job
    intent: Check a denoising job's status
    question: Has my denoising job finished?
  - id: delete_denoise_job
    intent: Delete a denoising job and its files
    question: Can I delete a denoising job and its files?
  - id: list_denoise_jobs
    intent: List denoising jobs
    question: Which denoising jobs have I run?
  - id: check_denoiser_health
    intent: Check noise reduction availability
    question: Is the noise reduction service up right now?
  - id: create_spectral_denoise_job
    intent: Denoise with a noise type filter
    question: Can I target a specific noise type, like room hum or wind, when denoising?
  - id: retry_denoise_job
    intent: Retry a failed denoising job
    question: Can I retry a denoising job that failed?
  phrasing_ops: 12
  slug: audiopod-ai-denoiser-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The downloads API from audiopod-ai — 2 operation(s) for downloads.
  name: audiopod-ai Downloads API
  phrasing_intents:
  - id: download_workflow_file
    intent: Download a file generated by a workflow
    question: How do I download a specific file a workflow generated?
  - id: list_workflow_files
    intent: List files generated by a workflow
    question: Which files did a workflow produce?
  - id: cleanup_workflow_files
    intent: Delete all files from a completed workflow
    question: How do I clean up every file a completed workflow generated?
  phrasing_ops: 3
  slug: audiopod-ai-downloads-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The File Downloads API from audiopod-ai — 2 operation(s) for file downloads.
  name: audiopod-ai File Downloads API
  phrasing_intents:
  - id: download_workflow_file
    intent: Download a file generated by a workflow
    question: How do I download a file a workflow generated?
  - id: list_workflow_files
    intent: List files a workflow generated
    question: Which files did a workflow produce?
  - id: cleanup_workflow_files
    intent: Delete all files a workflow generated
    question: How do I clean up every file a completed workflow produced?
  phrasing_ops: 3
  slug: audiopod-ai-file-downloads-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The MCP API from audiopod-ai — 2 operation(s) for mcp.
  name: audiopod-ai MCP API
  phrasing_intents:
  - id: mcp_handshake
    intent: Probe the MCP capability handshake
    question: What does the MCP server advertise before I send JSON-RPC requests?
  - id: mcp_jsonrpc
    intent: Send JSON-RPC requests over MCP
    question: How do I send JSON-RPC requests to the full MCP toolset over HTTP?
  - id: mcp_core_handshake
    intent: Handshake with the core MCP toolset
    question: Is the core MCP toolset online and responding?
  - id: mcp_core_jsonrpc
    intent: Send JSON-RPC to core audio processing tools
    question: How do I send JSON-RPC requests to the core audio processing tools?
  phrasing_ops: 4
  slug: audiopod-ai-mcp-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The Media Converter API from audiopod-ai — 11 operation(s) for media converter.
  name: audiopod-ai Media Converter API
  phrasing_intents:
  - id: create_public_conversion
    intent: Convert a media file with public access
    question: Can I convert a video to MP3 without logging in?
  - id: get_public_conversion_job
    intent: Check a public conversion job
    question: Has my public conversion finished?
  - id: create_conversion
    intent: Convert a media file with full features
    question: How do I convert a video to a high-quality MP3 with normalization?
  - id: create_conversion_with_upload
    intent: Upload and convert a file (deprecated)
    question: Is the old upload-and-convert endpoint still supported?
  - id: create_bulk_conversion
    intent: Convert many files at once
    question: Can I convert a list of video URLs in one request?
  - id: list_conversion_jobs_jobs
    intent: List my media conversion jobs
    question: Which of my conversion jobs have failed?
  - id: get_conversion_job
    intent: Get a conversion job
    question: What progress has my conversion job made?
  - id: delete_conversion_job_job_id
    intent: Delete a conversion job
    question: Can I delete a conversion job that is still processing?
  phrasing_ops: 12
  slug: audiopod-ai-media-converter-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: 'Pull audio and video in from a source URL: read its metadata, queue a download, and track the job.'
  name: audiopod-ai Media Extraction API
  phrasing_intents:
  - id: get_video_info_public
    intent: Get YouTube video info without downloading
    question: Can I get a YouTube video's title and duration without downloading it?
  - id: get_video_info_status
    intent: Poll a public video info job
    question: Is the public video info extraction finished?
  - id: create_download_job_public
    intent: Download a YouTube video as a public user
    question: Can I download a YouTube video as a free user?
  - id: get_public_download_job_redis
    intent: Poll a public download job (fast path)
    question: Can I poll a public download job from the fast-poll endpoint?
  - id: get_public_download_job
    intent: Check a public download job
    question: Has my public download job finished?
  - id: get_video_info
    intent: Get YouTube video info with an API key
    question: Can I see the full format and quality list for a YouTube video?
  - id: create_download_job
    intent: Download a YouTube video with an API key
    question: Can I download a YouTube video in WebM or MKV format?
  - id: create_bulk_download_jobs
    intent: Download multiple videos or extract audio
    question: How do I download a batch of videos in one request?
  phrasing_ops: 28
  slug: audiopod-ai-media-extraction-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The midi API from audiopod-ai — 5 operation(s) for midi.
  name: audiopod-ai Midi API
  phrasing_intents:
  - id: create_midi_conversion
    intent: Convert an audio file to MIDI
    question: How do I turn a song into MIDI notes?
  - id: create_midi_from_stems
    intent: Transcribe separated stems into MIDI
    question: Can I get MIDI from stems I already extracted?
  - id: get_midi_status
    intent: Check a MIDI conversion job
    question: Has my MIDI conversion finished?
  - id: list_midi_jobs
    intent: List MIDI conversion jobs
    question: Which MIDI jobs have I run?
  - id: delete_midi_job
    intent: Delete a MIDI conversion job
    question: Can I delete a MIDI conversion job?
  phrasing_ops: 5
  slug: audiopod-ai-midi-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: AI music generation and editing
  name: audiopod-ai Music API
  phrasing_intents:
  - id: create_text2music
    intent: Generate music from a text prompt and lyrics
    question: How do I turn a song lyric into a full track with music?
  - id: create_prompt2instrumental
    intent: Generate instrumental music from a prompt
    question: Can I generate an instrumental track just from a style description?
  - id: create_lyric2vocals
    intent: Generate vocals from lyrics
    question: How do I turn a set of lyrics into a sung vocal track?
  - id: create_text2rap
    intent: Generate rap music from a prompt and lyrics
    question: Can I generate a rap track where the rap style is described in a prompt?
  - id: create_text2samples
    intent: Generate audio samples or loops
    question: How do I create a short drum loop or synth sample?
  - id: create_cover
    intent: Transform a song into a new style
    question: How do I turn a pop song into a jazz version?
  - id: create_simple_generate
    intent: Generate music from a text prompt
    question: Can I generate a K-pop track just by describing it?
  - id: create_with_reference_audio
    intent: Generate music guided by reference audio
    question: Can I make a new track sound like a particular artist's style?
  phrasing_ops: 58
  slug: audiopod-ai-music-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The openai-compat API from audiopod-ai — 3 operation(s) for openai-compat.
  name: audiopod-ai Openai Compat API
  phrasing_intents:
  - id: create_speech
    intent: Generate speech from text
    question: How do I turn a script into spoken audio?
  - id: create_transcription
    intent: Transcribe speech to text
    question: How do I turn an audio recording into text?
  - id: create_translation
    intent: Translate speech into English text
    question: How do I translate a non-English recording into English text?
  phrasing_ops: 3
  slug: audiopod-ai-openai-compat-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The OpenAI-Compatible API from audiopod-ai — 3 operation(s) for openai-compatible.
  name: audiopod-ai Open AI Compatible API
  phrasing_intents:
  - id: create_speech
    intent: Generate speech from text
    question: How do I turn a script into spoken audio?
  - id: create_transcription
    intent: Transcribe speech to text
    question: How do I turn a recording into text?
  - id: create_translation
    intent: Translate speech into English text
    question: How do I translate a non-English spoken recording into English?
  phrasing_ops: 3
  slug: audiopod-ai-openai-compatible-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The podcast API from audiopod-ai — 22 operation(s) for podcast.
  name: audiopod-ai Podcast API
  phrasing_intents:
  - id: create_project
    intent: Create a podcast project
    question: How do I start a new podcast project?
  - id: list_projects
    intent: List podcast projects
    question: Which podcast projects do I have?
  - id: suggest_cast
    intent: Suggest voices for speakers
    question: Can I get voice suggestions for speakers who don't have one yet?
  - id: get_project
    intent: Get a podcast project
    question: What are the details of one podcast project?
  - id: update_project
    intent: Update a podcast project
    question: Can I change the title or key points of a podcast project?
  - id: delete_project
    intent: Delete a podcast project
    question: Can I delete a podcast project and its stored audio?
  - id: update_speaker
    intent: Reassign a speaker's voice or role
    question: Can I change the voice or role of a speaker in a project?
  - id: list_episode_profiles
    intent: List episode profiles
    question: What episode profiles are saved for my podcasts?
  phrasing_ops: 30
  slug: audiopod-ai-podcast-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The reader API from audiopod-ai — 5 operation(s) for reader.
  name: audiopod-ai Reader API
  phrasing_intents:
  - id: create_reader_job
    intent: Convert an article into audio
    question: How do I turn a web article into a spoken audiobook?
  - id: estimate_reader_job
    intent: Estimate the cost of an article reader job
    question: How many credits will an article reader job cost?
  - id: get_public_reader_job
    intent: Open a hosted share page for a reader job
    question: How do I share a finished article reader job with a link?
  - id: get_reader_job
    intent: Check a reader job's status
    question: Has my article reader job finished?
  - id: delete_reader_job
    intent: Delete a reader job
    question: How do I remove a reader job I no longer need?
  - id: list_reader_jobs
    intent: List my article reader jobs
    question: Which article reader jobs have I created?
  phrasing_ops: 6
  slug: audiopod-ai-reader-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The sandbox API from audiopod-ai — 2 operation(s) for sandbox.
  name: audiopod-ai Sandbox API
  slug: audiopod-ai-sandbox-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: Speaker analysis and extraction
  name: audiopod-ai Speaker API
  phrasing_intents:
  - id: get_speaker_job_counts
    intent: Count my speaker jobs
    question: How many of my speaker diarization and extraction jobs are still pending?
  - id: create_diarization_job
    intent: Diarize speakers in an audio file
    question: How do I separate the speakers in a recording of a meeting?
  - id: create_extraction_job
    intent: Extract a speaker's voice from audio
    question: How do I pull one speaker's voice out of a noisy recording?
  - id: create_voice_separation_job
    intent: Separate overlapping voices
    question: How do I split voices that are speaking at the same time?
  - id: get_speaker_job_status
    intent: Check a speaker job's status
    question: Has my speaker diarization job finished yet?
  - id: delete_speaker_job
    intent: Delete a speaker job
    question: How do I delete a speaker analysis job and its files?
  - id: list_speaker_jobs
    intent: List my speaker jobs
    question: Which of my speaker jobs have failed?
  - id: retry_speaker_job
    intent: Retry a failed speaker job
    question: How do I retry a speaker analysis job that failed?
  phrasing_ops: 16
  slug: audiopod-ai-speaker-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: Music stem separation
  name: audiopod-ai Stem Extraction API
  phrasing_intents:
  - id: create_stem_extraction_job
    intent: Extract stems from a song
    question: How do I split a song into vocals, drums and bass stems?
  - id: get_stem_extraction_status
    intent: Check a stem extraction job
    question: Has my stem extraction finished yet?
  - id: get_stem_extraction_job_counts
    intent: Count my stem extraction jobs
    question: How many stem extraction jobs have I run?
  - id: list_stem_extraction_jobs
    intent: List my stem extraction jobs
    question: What stem extraction jobs have I submitted?
  - id: get_stem_download_url
    intent: Get a download link for one stem
    question: Where do I download a single stem after extraction?
  - id: delete_stem_extraction_job
    intent: Delete a stem extraction job
    question: How do I delete a stem extraction job I no longer need?
  - id: retry_stem_extraction_job
    intent: Retry a failed stem extraction job
    question: Can I re-run a stem extraction job that failed?
  - id: create_advanced_stem_extraction_job
    intent: Extract many stems with a package
    question: Can I extract up to 17 stems with a preset package?
  phrasing_ops: 21
  slug: audiopod-ai-stem-extraction-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: Speech-to-text conversion
  name: audiopod-ai Transcription API
  phrasing_intents:
  - id: summarize_transcript
    intent: Summarize a completed transcript
    question: Can I get an AI summary and action items from a finished transcript?
  - id: get_transcription_job_counts
    intent: Count my transcription jobs
    question: How many of my transcription jobs are still pending or failed?
  - id: create_transcription_job
    intent: Transcribe audio from URLs
    question: How do I transcribe a YouTube video with speaker diarization?
  - id: create_transcription_job_upload
    intent: Transcribe uploaded audio files
    question: How do I get a transcription of an audio file I already uploaded?
  - id: get_transcription_status
    intent: Check a transcription job's status
    question: Has my transcription job finished yet?
  - id: get_transcription_result
    intent: Get a transcription result
    question: Can I fetch the raw transcription text for a job?
  - id: get_transcript_by_id
    intent: Get a transcript by job ID
    question: Can I retrieve a transcript using its job ID?
  - id: get_transcription_job
    intent: Get a transcription job's details
    question: What status and details does a transcription job have?
  phrasing_ops: 19
  slug: audiopod-ai-transcription-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: Voice cloning and synthesis
  name: audiopod-ai Voice API
  phrasing_intents:
  - id: create_voice
    intent: Create a custom voice from one audio file
    question: How do I clone a voice from a single audio recording?
  - id: list_voices
    intent: List my custom voices and public ones
    question: Which custom voices have I created?
  - id: create_multi_sample_voice
    intent: Create a custom voice from several samples
    question: Can I build a higher-fidelity voice from 1 to 5 audio samples?
  - id: get_voice_profile_limits
    intent: Check my custom voice slot usage
    question: How many custom voices have I used versus my plan limit?
  - id: get_voice_samples
    intent: List the samples of a voice profile
    question: What audio samples are in a custom voice profile?
  - id: add_voice_sample
    intent: Add another sample to an existing voice
    question: Can I add a second sample to a voice I already created?
  - id: delete_voice_sample
    intent: Delete a voice sample
    question: How do I remove one training sample from a voice?
  - id: update_voice_settings
    intent: Rename, re-describe or change a voice's visibility
    question: Can I rename a custom voice or change its description?
  phrasing_ops: 62
  slug: audiopod-ai-voice-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The voice-design API from audiopod-ai — 2 operation(s) for voice-design.
  name: audiopod-ai Voice Design API
  phrasing_intents:
  - id: design_voice
    intent: Generate candidate voices from a prompt
    question: How do I generate a custom voice from a text description?
  - id: publish_designed_voice
    intent: Publish a designed voice preview
    question: How do I turn a previewed voice into a durable custom voice?
  phrasing_ops: 2
  slug: audiopod-ai-voice-design-api
- baseURL: https://api.audiopod.ai
  baseurl_source: declared
  description: The webhooks API from audiopod-ai — 5 operation(s) for webhooks.
  name: audiopod-ai Webhooks API
  phrasing_intents:
  - id: list_endpoints
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: create_endpoint
    intent: Register a webhook endpoint
    question: How do I get job events pushed to my server?
  - id: get_endpoint
    intent: Get a webhook endpoint
    question: What events is a particular webhook subscribed to?
  - id: update_endpoint
    intent: Update a webhook endpoint
    question: Can I change the URL a webhook posts to?
  - id: delete_endpoint
    intent: Delete a webhook endpoint
    question: How do I stop events being sent to a URL I no longer use?
  - id: list_deliveries
    intent: List deliveries sent to a webhook endpoint
    question: How do I see which webhook deliveries a destination endpoint received?
  - id: send_test_event
    intent: Send a test event to a webhook
    question: How do I confirm my webhook URL is receiving signed events?
  - id: redeliver
    intent: Redeliver a failed webhook delivery
    question: How do I resend a delivery that failed?
  phrasing_ops: 8
  slug: audiopod-ai-webhooks-api
artifact_total: 102
common:
- group: other
  href: https://artifacts.apis.io/audiopod-ai/capabilities/audiopod-ai-capability-edges.yml
  title: audiopod-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/audiopod-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/audiopod-ai/agentic-access/audiopod-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/audiopod-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/audiopod-ai/plans/audiopod-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audiopod-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/audiopod-ai/rules/audiopod-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/audiopod-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/audiopod-ai/json-ld/audiopod-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/audiopod-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/audiopod-ai/vocabulary/audiopod-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/audiopod-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/audiopod-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/audiopod-ai/data-model/audiopod-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/audiopod-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/audiopod-ai/cli/audiopod-ai-cli.yml
  title: ''
  type: CLI
  url: cli/audiopod-ai-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://audiopod.ai/trust
- group: auth
  title: ''
  type: Security
  url: https://www.audiopod.ai/security-policy
- group: auth
  href: https://artifacts.apis.io/audiopod-ai/authentication/audiopod-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audiopod-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/audiopod-ai/lifecycle/audiopod-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/audiopod-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/audiopod-ai/errors/audiopod-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/audiopod-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/audiopod-ai/conformance/audiopod-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/audiopod-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/audiopod-ai/llms/audiopod-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audiopod-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/audiopod-ai/a2a/audiopod-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/audiopod-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/audiopod-ai/mcp/audiopod-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/audiopod-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/audiopod-ai/mcp/audiopod-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/audiopod-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/audiopod-ai/well-known/audiopod-ai-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audiopod-ai-www-security.txt
- group: auth
  href: https://artifacts.apis.io/audiopod-ai/well-known/audiopod-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/audiopod-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/audiopod-ai/well-known/audiopod-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/audiopod-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/audiopod-ai/hosts/audiopod-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audiopod-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/audiopod-ai/vendors/audiopod-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audiopod-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/audiopod-ai/packages/audiopod-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/audiopod-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/audiopod-ai/packages/audiopod-ai-packages.yml
  title: ''
  type: Packages
  url: packages/audiopod-ai-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://audiopod.ai/status
- group: company
  title: ''
  type: Newsroom
  url: https://audiopod.ai/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://audiopod.ai/changelog
- group: auth
  href: https://artifacts.apis.io/audiopod-ai/security/audiopod-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/audiopod-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/audiopod-ai/security/audiopod-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/audiopod-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/audiopod-ai/security/audiopod-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audiopod-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audiopod.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://audiopod.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.audiopod.ai
- group: docs
  title: ''
  type: APIReference
  url: https://api.audiopod.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.audiopod.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://audiopod.ai/support
- group: company
  title: ''
  type: Blog
  url: https://audiopod.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AudiopodAI
- group: commercial
  title: ''
  type: Pricing
  url: https://audiopod.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://audiopod.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://audiopod.ai/auth/signin?intent=login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audiopod.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audiopod.ai/privacy
- group: build
  href: https://god.gw.postman.com/run-collection/58401244-916ddbda-1a70-4c07-8ccd-fe524703a84b?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D58401244-916ddbda-1a70-4c07-8ccd-fe524703a84b%26entityType%3Dcollection%26workspaceId%3D8013472d-5897-47d1-bf5c-92683a027b35
  title: ''
  type: Postman
  url: https://god.gw.postman.com/run-collection/58401244-916ddbda-1a70-4c07-8ccd-fe524703a84b?action=collection%2Ffork&source=rip_markdown&collection-url=entityId%3D58401244-916ddbda-1a70-4c07-8ccd-fe524703a84b%26entityType%3Dcollection%26workspaceId%3D8013472d-5897-47d1-bf5c-92683a027b35&utm_source=audiopod-docs-quickstart
- group: commercial
  href: https://artifacts.apis.io/audiopod-ai/terms/audiopod-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/audiopod-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/audiopod-ai/privacy/audiopod-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/audiopod-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/audiopod-ai/compliance/audiopod-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/audiopod-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/audiopod-ai/eligibility/audiopod-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/audiopod-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/audiopod-ai/ai-preferences/audiopod-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/audiopod-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/audiopod-ai/data-license/audiopod-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/audiopod-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/audiopodai/claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/audiopodai/audiopod-plugins
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://audiopod.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.audiopod.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.audiopod.ai/.well-known/skills/index.json
created: '2026-10-29'
description: AudioPod AI is an AI audio workstation for creating, editing, and publishing podcasts and audiobooks. It offers a unified studio‑grade platform that combines text‑to‑speech, voice cloning, music generation, transcription, denoising, source separation, and more under a single login, priced like software rather than a recording studio. Built to address fragmented, overpriced, and unconsented AI audio production, AudioPod provides creators with a consent‑first, studio‑grade output, all accessible via a comprehensive REST API.
finops:
- has_sources: true
  method: derived
  name: audiopod-ai Finops
  primary_unit: ''
  service_category: ''
  slug: audiopod-ai-finops
  template: true
image: https://audiopod.ai/audiopod_og.png
json_schemas:
- name: AgentChatRequest
  property_count: 4
  slug: audiopod-ai-agent-chat-request
- name: AgentMemoryRequest
  property_count: 3
  slug: audiopod-ai-agent-memory-request
- name: AgentSessionResponse
  property_count: 2
  slug: audiopod-ai-agent-session-response
- name: AgentTurnRequest
  property_count: 3
  slug: audiopod-ai-agent-turn-request
- name: AgentUploadRegisterRequest
  property_count: 2
  slug: audiopod-ai-agent-upload-register-request
- name: AgentUploadResponse
  property_count: 4
  slug: audiopod-ai-agent-upload-response
- name: APIKeyResponse
  property_count: 10
  slug: audiopod-ai-apikey-response
- name: AudiobookChapterResponse
  property_count: 27
  slug: audiopod-ai-audiobook-chapter-response
- name: AudiobookParagraphResponse
  property_count: 28
  slug: audiopod-ai-audiobook-paragraph-response
- name: AudiobookProjectCreate
  property_count: 14
  slug: audiopod-ai-audiobook-project-create
- name: AudiobookProjectResponse
  property_count: 49
  slug: audiopod-ai-audiobook-project-response
- name: AudiobookProjectWithChaptersResponse
  property_count: 50
  slug: audiopod-ai-audiobook-project-with-chapters-response
- name: AutoTopupConfig
  property_count: 19
  slug: audiopod-ai-auto-topup-config
- name: AutoTopupUpdateRequest
  property_count: 5
  slug: audiopod-ai-auto-topup-update-request
- name: BatchNarrationRequest
  property_count: 10
  slug: audiopod-ai-batch-narration-request
- name: Body_create_conversion_api_v1_media_converter_convert_post
  property_count: 19
  slug: audiopod-ai-body-create-conversion-api-v1-media-converter-convert-post
- name: Body_create_conversion_with_upload_api_v1_media_converter_upload_post
  property_count: 18
  slug: audiopod-ai-body-create-conversion-with-upload-api-v1-media-converter-upload-post
- name: Body_create_denoise_job_api_v1_denoiser_denoise_post
  property_count: 5
  slug: audiopod-ai-body-create-denoise-job-api-v1-denoiser-denoise-post
- name: Body_create_midi_conversion_api_v1_midi_convert_post
  property_count: 4
  slug: audiopod-ai-body-create-midi-conversion-api-v1-midi-convert-post
- name: Body_create_public_conversion_api_v1_media_converter_public_convert_post
  property_count: 12
  slug: audiopod-ai-body-create-public-conversion-api-v1-media-converter-public-convert-post
- name: Body_create_spectral_denoise_job_api_v1_denoiser_spectral_denoise_post
  property_count: 1
  slug: audiopod-ai-body-create-spectral-denoise-job-api-v1-denoiser-spectral-denoise-post
- name: Body_create_transcription_api_v1_audio_transcriptions_post
  property_count: 6
  slug: audiopod-ai-body-create-transcription-api-v1-audio-transcriptions-post
- name: Body_create_translation_api_v1_audio_translations_post
  property_count: 5
  slug: audiopod-ai-body-create-translation-api-v1-audio-translations-post
- name: Body_process_public_denoise_api_v1_denoiser_public_process_post
  property_count: 1
  slug: audiopod-ai-body-process-public-denoise-api-v1-denoiser-public-process-post
- name: BulkMediaConverterRequest
  property_count: 8
  slug: audiopod-ai-bulk-media-converter-request
- name: CostEstimateRequest
  property_count: 3
  slug: audiopod-ai-cost-estimate-request
- name: CostEstimateResponse
  property_count: 14
  slug: audiopod-ai-cost-estimate-response
- name: CoverRequest
  property_count: 44
  slug: audiopod-ai-cover-request
- name: CreditInfo
  property_count: 12
  slug: audiopod-ai-credit-info
- name: CreditUsageLog
  property_count: 8
  slug: audiopod-ai-credit-usage-log
- name: DenoiseJob
  property_count: 23
  slug: audiopod-ai-denoise-job
- name: DenoiseQuoteRequest
  property_count: 2
  slug: audiopod-ai-denoise-quote-request
- name: EditRequest
  property_count: 48
  slug: audiopod-ai-edit-request
- name: ExtendRequest
  property_count: 47
  slug: audiopod-ai-extend-request
- name: GenerationProgress
  property_count: 7
  slug: audiopod-ai-generation-progress
- name: HTMLMediaDiscoveryRequest
  property_count: 5
  slug: audiopod-ai-htmlmedia-discovery-request
- name: HTMLMediaDiscoveryResponse
  property_count: 9
  slug: audiopod-ai-htmlmedia-discovery-response
- name: MediaConverterJob
  property_count: 41
  slug: audiopod-ai-media-converter-job
- name: MidiConversionJobResponse
  property_count: 18
  slug: audiopod-ai-midi-conversion-job-response
- name: MidiFromStemsRequest
  property_count: 2
  slug: audiopod-ai-midi-from-stems-request
- name: PayAsYouGoInfoLocalized
  property_count: 6
  slug: audiopod-ai-pay-as-you-go-info-localized
- name: PayAsYouGoPaymentIntentRequest
  property_count: 2
  slug: audiopod-ai-pay-as-you-go-payment-intent-request
- name: PayAsYouGoPaymentIntentResponse
  property_count: 6
  slug: audiopod-ai-pay-as-you-go-payment-intent-response
- name: PodcastProjectCreate
  property_count: 10
  slug: audiopod-ai-podcast-project-create
- name: PodcastProject
  property_count: 28
  slug: audiopod-ai-podcast-project
- name: PodcastProjectUpdate
  property_count: 7
  slug: audiopod-ai-podcast-project-update
- name: ReaderJobResponse
  property_count: 15
  slug: audiopod-ai-reader-job-response
- name: ReferenceAudioRequest
  property_count: 44
  slug: audiopod-ai-reference-audio-request
- name: RepaintRequest
  property_count: 47
  slug: audiopod-ai-repaint-request
- name: SessionValidationResponse
  property_count: 10
  slug: audiopod-ai-session-validation-response
- name: SpeakerProfileCreate
  property_count: 7
  slug: audiopod-ai-speaker-profile-create
- name: Speaker
  property_count: 10
  slug: audiopod-ai-speaker
- name: SpeechRequest
  property_count: 5
  slug: audiopod-ai-speech-request
- name: SupportedFormatsResponse
  property_count: 8
  slug: audiopod-ai-supported-formats-response
- name: Text2MusicRequest
  property_count: 46
  slug: audiopod-ai-text2-music-request
- name: TopupPaymentIntentResponse
  property_count: 4
  slug: audiopod-ai-topup-payment-intent-response
- name: UsageSummary
  property_count: 8
  slug: audiopod-ai-usage-summary
- name: UserAccountProviderCreate
  property_count: 11
  slug: audiopod-ai-user-account-provider-create
- name: UserCreate
  property_count: 12
  slug: audiopod-ai-user-create
- name: User
  property_count: 31
  slug: audiopod-ai-user
- name: UserUpdate
  property_count: 10
  slug: audiopod-ai-user-update
- name: VideoDownloadJob
  property_count: 34
  slug: audiopod-ai-video-download-job
- name: VideoDownloadRequest
  property_count: 6
  slug: audiopod-ai-video-download-request
- name: VideoDownloadStatsResponse
  property_count: 6
  slug: audiopod-ai-video-download-stats-response
- name: VideoInfoResponse
  property_count: 13
  slug: audiopod-ai-video-info-response
- name: WalletBalanceResponse
  property_count: 8
  slug: audiopod-ai-wallet-balance-response
jsonld:
- class_count: 120
  name: Audiopod Ai Context
  property_count: 404
  slug: audiopod-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.audiopod.ai.
  name: audiopod-ai MCP Server
  slug: audiopod-ai-mcp-yml
modified: '2026-10-29'
name: audiopod-ai
nav: Providers
network: true
overview: 'audiopod-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including API Wallet API, Audio Agent API, Audiobook API, and 21 more. Tagged areas include Artificial Intelligence, Audio, Podcasts, Audiobook, and Software-as-a-Service.


  The audiopod-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  audiopod-ai''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, support, and 50 more developer resources.'
plans:
- name: audiopod-ai Plans Pricing
  plan_count: 3
  slug: audiopod-ai-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: audiopod-ai Rate Limits
  slug: audiopod-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: audiopod-ai API Rules
  rule_count: 63
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 16
  slug: audiopod-ai-rules
score:
  band: exemplar
  composite: 71.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 69.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.65
  coverage:
    artifact_dirs: 49
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 83.0
    discoverability: 86.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 71.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/audiopod-ai/audiopod-ai-2026-11-03T121313.png
security:
- kind: authentication
  name: audiopod-ai Authentication
  slug: audiopod-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: audiopod-ai Domain Security
  slug: audiopod-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: audiopod-ai Vulnerability Disclosure
  slug: audiopod-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: audiopod-ai Trust Center
  slug: audiopod-ai-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: list-api-keys
  slug: audiopod-ai-list-api-keys
  url: https://artifacts.apis.io/audiopod-ai/skills/audiopod-ai-list-api-keys.md
slug: audiopod-ai
tags:
- Artificial Intelligence
- Audio
- Podcasts
- Audiobook
- Software-as-a-Service
- Company
website: https://audiopod.ai/
---
