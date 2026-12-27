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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Cross-cutting account API for the useapi.net subscription itself — retrieve account details and the configured service accounts, set the default replyUrl webhook applied to every API, and query per-bo
  name: useapi.net Account Management API v2
  slug: account-v2
- baseURL: https://api.useapi.net/v2
  baseurl_source: contract
  description: The Account API from useapi.net — 4 operation(s) for account.
  name: useapi.net Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my API account details
    question: What account details does the API return for my user?
  - id: postAccount
    intent: Create or update my account
    question: How do I set my name on the account?
  - id: getAccountMidjourney
    intent: Get my Midjourney account info
    question: What Midjourney account details does the API hold?
  - id: getAccountMidjourneyByChannel
    intent: Get Midjourney info for a channel
    question: How do I look up the Midjourney account tied to a specific Discord channel?
  - id: deleteAccountMidjourneyByChannel
    intent: Remove a Discord channel from Midjourney
    question: How do I unlink a Discord channel from Midjourney?
  - id: postAccountMidjourneyByChannel
    intent: Link Discord to a Midjourney account
    question: How do I connect my Discord channel to a Midjourney account?
  - id: postAccountMidjourneyByChannelReset
    intent: Reset a channel's pending message flag
    question: How do I clear the pendingModMessage flag for a channel?
  phrasing_ops: 7
  slug: useapi-account-api
- baseURL: https://api.useapi.net/v1/dreamina
  baseurl_source: contract
  description: Dreamina API v1 by useapi.net
  name: useapi.net Dreamina API
  phrasing_intents:
  - id: postAccounts
    intent: Configure a Dreamina account with credentials
    question: How do I configure a Dreamina account so I can generate images and videos with it?
  - id: getAccounts
    intent: List configured Dreamina accounts
    question: Which Dreamina accounts have I configured for API access?
  - id: getAccountsByAccount
    intent: Get a Dreamina account's status and balance
    question: Is my Dreamina account session still active and how many credits does it have left?
  - id: deleteAccountsByAccount
    intent: Delete a configured Dreamina account
    question: How do I remove a Dreamina account from my configuration?
  - id: postAssetsByAccount
    intent: Upload an image as a reference frame
    question: How do I upload a reference image so I can use it in video generation?
  - id: getAssetsByAccount
    intent: List generation history for an account
    question: What images and videos has a Dreamina account generated recently?
  - id: deleteAssetsByAssetid
    intent: Delete an asset from generation history
    question: How do I remove an image or video I generated from my history?
  - id: postVideos
    intent: Generate a video with Dreamina
    question: How do I generate a video from a text prompt with Dreamina?
  phrasing_ops: 16
  slug: useapi-dreamina-api
- baseURL: https://api.useapi.net/v1/flowmusic
  baseurl_source: contract
  description: FlowMusic API v1 by useapi.net
  name: useapi.net Flowmusic API
  phrasing_intents:
  - id: postAccounts
    intent: Configure a Flow Music account
    question: How do I set up a Flow Music account with a refresh token?
  - id: getAccounts
    intent: List Flow Music accounts
    question: Which Flow Music accounts are configured?
  - id: getAccountsByEmail
    intent: Get a Flow Music account
    question: What are the settings of one Flow Music account?
  - id: deleteAccountsByEmail
    intent: Remove a Flow Music account
    question: How do I delete a Flow Music account?
  - id: getAccountsUsage
    intent: Report account usage
    question: How much has a Flow Music account used?
  - id: postMusic
    intent: Generate a song
    question: How do I generate a song with Flow Music?
  - id: getMusic
    intent: List generated music clips
    question: What songs has Flow Music generated?
  - id: postMusicEdit
    intent: Edit a generated song
    question: How do I fade in or out a generated song?
  phrasing_ops: 15
  slug: useapi-flowmusic-api
- baseURL: https://api.useapi.net/v1/google-flow
  baseurl_source: declared
  description: Google Flow API v1 by useapi.net
  name: useapi.net Google Flow API
  phrasing_intents:
  - id: getAccounts
    intent: List Google Flow accounts
    question: Which Google accounts are configured for Google Flow?
  - id: postAccounts
    intent: Configure a Google account for Flow
    question: How do I connect my Google account to Google Flow?
  - id: getAccountsByEmail
    intent: Get a Google Flow account's status
    question: Is a particular Google Flow account healthy?
  - id: deleteAccountsByEmail
    intent: Remove a Google Flow account
    question: How do I disconnect a Google account from Google Flow?
  - id: postAssetsByEmail
    intent: Upload assets to a Flow account
    question: How do I upload images or videos for image and video generation?
  - id: postImages
    intent: Generate images with Imagen 4 or Nano Banana
    question: Can I generate images with Imagen 4 or Nano Banana using reference images?
  - id: postVideos
    intent: Generate videos with Veo 3.1 or Omni Flash
    question: Can I generate videos with Veo 3.1 or Omni Flash?
  - id: getJobs
    intent: Get load balancing statistics across Google Flow accounts
    question: How is the job load distributed across my Google Flow accounts?
  phrasing_ops: 25
  slug: useapi-google-flow-api
- baseURL: https://api.useapi.net/v2
  baseurl_source: contract
  description: The Jobs API from useapi.net — 12 operation(s) for jobs.
  name: useapi.net Jobs API
  phrasing_intents:
  - id: postJobsImagine
    intent: Submit an /imagine prompt
    question: How do I generate an image from a text prompt through Midjourney?
  - id: postJobsButton
    intent: Upscale, vary or enhance an image
    question: Can I upscale an image I already generated with Midjourney?
  - id: postJobsBlend
    intent: Blend several images together
    question: How do I combine two or more images into one?
  - id: postJobsDescribe
    intent: Describe an image with Midjourney
    question: Can Midjourney describe what is in an image?
  - id: postJobsInfo
    intent: Get info about the current channel
    question: What is the current channel's info in Midjourney?
  - id: postJobsRelax
    intent: Relax the current channel's settings
    question: How do I relax the current channel's settings?
  - id: postJobsFast
    intent: Run a fast generation in the current channel
    question: How do I run a fast generation in the current channel?
  - id: postJobsTurbo
    intent: Run a turbo generation in the current channel
    question: How do I run a turbo generation in the current channel?
  phrasing_ops: 12
  slug: useapi-jobs-api
- baseURL: https://api.useapi.net/v1/kling
  baseurl_source: contract
  description: Kling API v1 by useapi.net
  name: useapi.net Kling API
  phrasing_intents:
  - id: getAccounts
    intent: List Kling accounts
    question: Which Kling accounts are configured?
  - id: postAccounts
    intent: Create or update a Kling account
    question: How do I add a new Kling account?
  - id: getAccountsByEmail
    intent: Get a Kling account's balance and config
    question: What is the balance of a specific Kling account?
  - id: deleteAccountsByEmail
    intent: Delete a Kling account
    question: How do I delete a Kling account?
  - id: getScheduler
    intent: List running Kling tasks
    question: Which tasks are running right now?
  - id: getSchedulerAvailable
    intent: Check available Kling capacity
    question: How much capacity is available for new tasks?
  - id: deleteSchedulerByTaskid
    intent: Cancel a running Kling task
    question: How do I cancel a task that is already running?
  - id: getTasks
    intent: List Kling tasks
    question: What tasks have been created for my account?
  phrasing_ops: 45
  slug: useapi-kling-api
- baseURL: https://api.useapi.net/v1/mureka
  baseurl_source: contract
  description: Mureka API v1 by useapi.net
  name: useapi.net Mureka API
  phrasing_intents:
  - id: getAccounts
    intent: List Mureka API accounts
    question: Which Mureka accounts are configured on my machine?
  - id: postAccounts
    intent: Connect a Mureka account with email and password
    question: How do I link my Mureka login to the API using an email and password?
  - id: getAccountsByAccount
    intent: Get a Mureka account's configuration
    question: What settings does a specific Mureka account have?
  - id: deleteAccountsByAccount
    intent: Delete a Mureka account
    question: How do I remove a Mureka account I no longer use?
  - id: getJobs
    intent: List running Mureka jobs
    question: Which generation jobs are still running on my account?
  - id: getJobsByJobid
    intent: Get a job's status and results
    question: Has my Mureka generation job finished, and what did it produce?
  - id: getProfile
    intent: Get my Mureka account details
    question: How many Mureka credits do I have left?
  - id: getMusic
    intent: List generated songs
    question: What songs have I generated with Mureka?
  phrasing_ops: 34
  slug: useapi-mureka-api
- baseURL: https://api.useapi.net/v2/pixverse
  baseurl_source: contract
  description: PixVerse API v2 (web) by useapi.net
  name: useapi.net Pixverse API
  phrasing_intents:
  - id: getAccounts
    intent: List PixVerse accounts
    question: Which PixVerse accounts are configured on my API key?
  - id: getAccountsByEmail
    intent: Get a PixVerse account
    question: What are the settings of one PixVerse account?
  - id: postAccountsByEmail
    intent: Create or update a PixVerse account
    question: How do I create a PixVerse account for a new email?
  - id: deleteAccountsByEmail
    intent: Delete a PixVerse account
    question: How do I delete a PixVerse account?
  - id: getFeatures
    intent: Get account credits and features
    question: How many credits does my PixVerse account have left?
  - id: postFiles
    intent: Upload an image, video or audio file
    question: How do I upload a video or audio file to PixVerse?
  - id: getVideos
    intent: List my generated videos
    question: What videos have I generated so far?
  - id: getVideosByVideoid
    intent: Get one generated video
    question: How do I fetch a single video by its ID?
  phrasing_ops: 37
  slug: useapi-pixverse-api
- baseURL: https://api.useapi.net/v1/runwayml
  baseurl_source: contract
  description: Runway API v1 by useapi.net
  name: useapi.net Runwayml API
  phrasing_intents:
  - id: getAccounts
    intent: List my RunwayML accounts
    question: Which RunwayML accounts do I have access to?
  - id: getAccountsByEmail
    intent: Get a RunwayML account by email
    question: How do I look up a RunwayML account by email?
  - id: postAccountsByEmail
    intent: Add or update a RunwayML account
    question: Can I create a new RunwayML account for a user?
  - id: deleteAccountsByEmail
    intent: Delete a RunwayML account
    question: How do I delete a RunwayML account?
  - id: postFramesCreate
    intent: Generate a video frame from an image
    question: Can I turn a still image into a single video frame?
  - id: postImagesCreate
    intent: Generate an image from a prompt
    question: How do I generate an image from a text prompt?
  - id: postVideosCreate
    intent: Generate a video from a prompt or image
    question: How do I generate a video from a text prompt?
  - id: postVideosUpscale
    intent: Upscale a video to 4K
    question: Can I upscale a video to 4K resolution?
  phrasing_ops: 44
  slug: useapi-runwayml-api
- baseURL: https://api.useapi.net/v1/tempolor
  baseurl_source: contract
  description: TemPolor API v1 by useapi.net
  name: useapi.net Tempolor API
  phrasing_intents:
  - id: getAccounts
    intent: List TemPolor accounts
    question: Which TemPolor accounts exist?
  - id: postAccounts
    intent: Create or update a TemPolor account
    question: How do I create a TemPolor account?
  - id: getAccountsByUserid
    intent: Get one TemPolor account
    question: What are the details of a specific API account?
  - id: deleteAccountsByUserid
    intent: Delete a TemPolor account
    question: How do I delete a TemPolor account?
  - id: postMusicSong
    intent: Generate a vocal music track
    question: Can I generate a song with vocals from a prompt?
  - id: postMusicInstrumental
    intent: Generate instrumental music
    question: Can I generate an instrumental track from a prompt?
  - id: postMusicStemsSplitter
    intent: Split an audio file into stems
    question: How do I split a song into vocals, drums, bass and other stems?
  - id: getMusic
    intent: List generated music tracks
    question: Which music tracks have I generated?
  phrasing_ops: 21
  slug: useapi-tempolor-api
- baseURL: https://api.useapi.net/v2/account
  baseurl_source: declared
  description: InsightFaceSwap API v1 by useapi.net
  name: useapi.net Face Swap API
  phrasing_intents:
  - id: getAccount
    intent: Get my face swap account settings
    question: What face swap account settings are saved for my Discord channel?
  - id: getAccountByChannelid
    intent: Look up face swap account by Discord channel ID
    question: Which face swap account is tied to a specific Discord channel ID?
  - id: postAccountByChannelid
    intent: Link a Discord server to face swap
    question: How do I link my Discord server to face swap?
  - id: deleteAccountByChannelid
    intent: Unlink a face swap account from a channel
    question: How do I unlink a face swap account from a Discord channel?
  - id: postListid
    intent: List face swap IDs in a channel
    question: Which face swap IDs have I saved in a channel?
  - id: postSaveid
    intent: Save a face swap ID
    question: How do I save a face swap ID for later swapping?
  - id: postSwapid
    intent: Swap a face swap ID into a reply
    question: How do I swap a saved face swap ID into a reply?
  - id: postSetid
    intent: Set a face swap ID as the default
    question: How do I make a face swap ID my default one?
  phrasing_ops: 18
  slug: useapi-face-swap-api
- baseURL: https://api.useapi.net/v2/account
  baseurl_source: declared
  description: MiniMax API v1 by useapi.net
  name: useapi.net Mini Max API
  phrasing_intents:
  - id: getAccounts
    intent: List all MiniMax API account configurations
    question: Which MiniMax API account configurations are set up?
  - id: postAccounts
    intent: Create or update an account configuration
    question: How do I register a new MiniMax API account with a token?
  - id: getAccountsByAccount
    intent: Get one MiniMax API account configuration
    question: What are the settings of a specific MiniMax account?
  - id: deleteAccountsByAccount
    intent: Delete a MiniMax API account
    question: How do I remove a MiniMax account?
  - id: getFeatures
    intent: Get hailuoai.video account information
    question: What information is stored for my hailuoai.video account?
  - id: postVideosCreate
    intent: Create a video from text and image prompts
    question: How do I generate a video from a text prompt and an image?
  - id: postVideosAgentCreate
    intent: Create a video using an agent template
    question: How do I generate a video with an agent template?
  - id: postVideosCancel
    intent: Cancel a video in progress
    question: How do I stop a video that is still being generated?
  phrasing_ops: 43
  slug: useapi-mini-max-api
- baseURL: https://api.useapi.net/v1/google-vids
  baseurl_source: declared
  description: 'useapi.net''s third-party REST API over a customer''s own Google Vids account: generate avatar videos and Veo clips and manage Vids projects. useapi.net is an independent service, not affiliated with Go'
  name: useapi.net Google Vids API v1
  slug: google-vids-v1
- baseURL: https://api.useapi.net/v1/gemini-notebook
  baseurl_source: declared
  description: 'useapi.net''s third-party REST API over a customer''s own NotebookLM (Gemini Notebook) account: notebooks, sources, Audio and Video Overviews, and chat. useapi.net is an independent service, not affilia'
  name: useapi.net NotebookLM (Gemini Notebook) API v1
  slug: gemini-notebook-v1
- baseURL: https://api.useapi.net/v1/muse
  baseurl_source: declared
  description: 'useapi.net''s third-party REST API over a customer''s own Meta Muse account: Muse images, videos and agent chat. useapi.net is an independent service, not affiliated with Meta; customers connect their o'
  name: useapi.net Meta Muse API v1
  slug: muse-v1
artifact_total: 47
asyncapis:
- description: ''
  name: Useapi Jobs Webhooks
  slug: useapi-jobs-webhooks
collections:
- collection_type: open
  name: Dreamina API v1 by useapi.net
  slug: open-useapi-dreamina-v1
- collection_type: open
  name: InsightFaceSwap API v1 by useapi.net
  slug: open-useapi-faceswap-v1
- collection_type: open
  name: FlowMusic API v1 by useapi.net
  slug: open-useapi-flowmusic-v1
- collection_type: open
  name: Google Flow API v1 by useapi.net
  slug: open-useapi-google-flow-v1
- collection_type: open
  name: Kling API v1 by useapi.net
  slug: open-useapi-kling-v1
- collection_type: open
  name: Midjourney REST API by useapi.net
  slug: open-useapi-midjourney-v1
- collection_type: open
  name: Midjourney REST API v2 by useapi.net
  slug: open-useapi-midjourney-v2
- collection_type: open
  name: MiniMax API v1 by useapi.net
  slug: open-useapi-minimax-v1
- collection_type: open
  name: Mureka API v1 by useapi.net
  slug: open-useapi-mureka-v1
- collection_type: open
  name: PixVerse API v2 (web) by useapi.net
  slug: open-useapi-pixverse-v2
- collection_type: open
  name: Runway API v1 by useapi.net
  slug: open-useapi-runwayml-v1
- collection_type: open
  name: TemPolor API v1 by useapi.net
  slug: open-useapi-tempolor-v1
common:
- group: agent
  href: https://artifacts.apis.io/useapi/mcp/useapi-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/useapi-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/useapi/plans/useapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/useapi-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-google-flow-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-google-flow-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-flowmusic-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-flowmusic-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-dreamina-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-dreamina-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-kling-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-kling-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-minimax-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-minimax-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-runwayml-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-runwayml-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-pixverse-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-pixverse-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-mureka-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-mureka-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-tempolor-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-tempolor-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/useapi/overlays/useapi-faceswap-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/useapi-faceswap-v1-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://useapi.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://useapi.net/docs/start-here
- group: docs
  title: ''
  type: Documentation
  url: https://useapi.net/docs/subscription
- group: docs
  title: ''
  type: APIReference
  url: https://useapi.net/docs/api-google-flow-v1
- group: start
  title: ''
  type: GettingStarted
  url: https://useapi.net/docs/start-here/setup-useapi
- group: operate
  title: ''
  type: Support
  url: https://useapi.net/docs/support
- group: company
  title: ''
  type: Blog
  url: https://useapi.net/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/useapi
- group: commercial
  title: ''
  type: Pricing
  url: https://useapi.net/docs/subscription
- group: start
  title: ''
  type: SignUp
  url: https://buy.stripe.com/8x2aEX4Bd8Vh9PMg4qeUU03
- group: start
  title: ''
  type: Login
  url: https://billing.stripe.com/p/login/28obM4fZld0JaHu6oo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useapi.net/docs/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useapi.net/docs/legal
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/useapinet/workspace/useapi-net
- group: build
  href: https://artifacts.apis.io/useapi/postman/_index.yml
  title: ''
  type: PostmanCollection
  url: postman/_index.yml
- group: start
  href: https://artifacts.apis.io/useapi/sandbox/useapi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/useapi-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/useapi/well-known/useapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/useapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/useapi/well-known/useapi-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/useapi-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/useapi/llms/useapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useapi-llms.txt
- group: build
  href: https://artifacts.apis.io/useapi/packages/useapi-packages.yml
  title: ''
  type: Packages
  url: packages/useapi-packages.yml
- group: build
  href: https://artifacts.apis.io/useapi/packages/useapi-packages.yml
  title: ''
  type: SDKs
  url: packages/useapi-packages.yml
- group: agent
  title: useapi.net google-flow MCP server (MCP Registry net.useapi/google-flow)
  type: MCPServer
  url: https://api.useapi.net/v1/google-flow/mcp
- group: agent
  title: useapi.net google-vids MCP server (MCP Registry net.useapi/google-vids)
  type: MCPServer
  url: https://api.useapi.net/v1/google-vids/mcp
- group: agent
  title: useapi.net muse MCP server (MCP Registry net.useapi/muse)
  type: MCPServer
  url: https://api.useapi.net/v1/muse/mcp
- group: agent
  title: useapi.net gemini-notebook MCP server (MCP Registry net.useapi/gemini-notebook)
  type: MCPServer
  url: https://api.useapi.net/v1/gemini-notebook/mcp
- group: agent
  title: useapi.net kling MCP server (MCP Registry net.useapi/kling)
  type: MCPServer
  url: https://api.useapi.net/v1/kling/mcp
- group: agent
  title: useapi.net mureka MCP server (MCP Registry net.useapi/mureka)
  type: MCPServer
  url: https://api.useapi.net/v1/mureka/mcp
- group: agent
  title: useapi.net flowmusic MCP server (MCP Registry net.useapi/flowmusic)
  type: MCPServer
  url: https://api.useapi.net/v1/flowmusic/mcp
- group: agent
  href: https://artifacts.apis.io/useapi/mcp/useapi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/useapi-mcp.yml
- group: auth
  href: https://artifacts.apis.io/useapi/authentication/useapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/useapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/useapi/conventions/useapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/useapi-conventions.yml
- group: operate
  href: https://artifacts.apis.io/useapi/conventions/useapi-conventions.yml
  title: ''
  type: RateLimits
  url: conventions/useapi-conventions.yml
- group: design
  href: https://artifacts.apis.io/useapi/errors/useapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/useapi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/useapi/lifecycle/useapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/useapi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/useapi/lifecycle/useapi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/useapi-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/useapi/changelog/useapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/useapi-changelog.yml
- group: design
  href: https://artifacts.apis.io/useapi/conformance/useapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useapi-conformance.yml
- group: design
  href: https://artifacts.apis.io/useapi/data-model/useapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/useapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/useapi/asyncapi/useapi-jobs-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/useapi-jobs-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/useapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/useapi/security/useapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useapi-domain-security.yml
- group: other
  title: ''
  type: ModelMatrix
  url: https://useapi.net/model-matrix
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/w28uK3cnmF
- group: other
  title: ''
  type: Telegram
  url: https://t.me/use_api
- group: docs
  title: ''
  type: SwaggerHub
  url: https://app.swaggerhub.com/apis/useapi/Midjourney_API_v2/1.0
- group: commercial
  href: https://artifacts.apis.io/useapi/terms/useapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/useapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/useapi/privacy/useapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/useapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/useapi/eligibility/useapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/useapi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/useapi/data-license/useapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/useapi-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/useapi/google-flow-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/useapi/muse-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/useapi/google-vids-api
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/useapi/notebooklm-api
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://useapi.net/.well-known/agent-skills/index.json
created: '2026-07-27'
description: useapi.net is a third-party, unified REST API platform, in production since 2023, that fronts a set of consumer AI content-generation services — video, image, music, speech and face-swap models — behind one flat $15/month subscription and a single bearer-token API surface, so developers do not have to hold a separate developer account with each underlying provider. Thirteen services are exposed today (Google Flow, Flow Music, Google Vids, Gemini Notebook (NotebookLM), Meta Muse, Dreamina, Kling, MiniMax/Hailuo, Runway, PixVerse, Mureka, TemPolor and InsightFaceSwap), each as its own versioned REST API under api.useapi.net with its own native request/response shapes, and seven of them (Google Flow, Google Vids, Muse, Gemini Notebook, Kling, Mureka, Flow Music) also as hosted MCP servers (Streamable HTTP, Bearer token) listed in the official MCP Registry under net.useapi/*. useapi.net is an independent third-party service, not affiliated with Google, Meta or the other model vendors.
  The platform is built around bring-your-own-account access — the caller links one or more of their existing accounts on the underlying AI service and useapi.net performs automated multi-account load balancing, quarantine of rate-limited accounts, asynchronous job handling and replyUrl webhook callbacks on job completion or failure. It is positioned as substantially cheaper than the official first-party APIs of the services it wraps.
finops:
- has_sources: true
  method: derived
  name: useapi.net Finops
  primary_unit: subscription
  service_category: ''
  slug: useapi-finops
  template: false
image: https://useapi.net/assets/images/logo.png
layout: provider
mcp_servers:
- description: ''
  name: Hosted MCP server (Streamable HTTP, Bearer token; MCP Registry net.useapi/google-vids)
  slug: hosted-mcp-server-streamable-http-bearer-token-mcp-registry-net-useapi-google-vids
- description: ''
  name: Hosted MCP server (Streamable HTTP, Bearer token; MCP Registry net.useapi/gemini-notebook)
  slug: hosted-mcp-server-streamable-http-bearer-token-mcp-registry-net-useapi-gemini-notebook
- description: ''
  name: Hosted MCP server (Streamable HTTP, Bearer token; MCP Registry net.useapi/muse)
  slug: hosted-mcp-server-streamable-http-bearer-token-mcp-registry-net-useapi-muse
- description: ''
  name: useapi.net google-flow MCP server (MCP Registry net.useapi/google-flow)
  slug: useapi-net-google-flow-mcp-server-mcp-registry-net-useapi-google-flow
- description: ''
  name: useapi.net kling MCP server (MCP Registry net.useapi/kling)
  slug: useapi-net-kling-mcp-server-mcp-registry-net-useapi-kling
- description: ''
  name: useapi.net mureka MCP server (MCP Registry net.useapi/mureka)
  slug: useapi-net-mureka-mcp-server-mcp-registry-net-useapi-mureka
- description: ''
  name: useapi.net flowmusic MCP server (MCP Registry net.useapi/flowmusic)
  slug: useapi-net-flowmusic-mcp-server-mcp-registry-net-useapi-flowmusic
modified: '2026-10-19'
name: useapi.net
nav: Providers
network: true
overview: 'useapi.net publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Dreamina API, Flowmusic API, and 13 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Video Generation, and Image Generation.


  The useapi.net catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  useapi.net''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 59 more developer resources.'
plans:
- name: useapi.net Plans Pricing
  plan_count: 2
  slug: useapi-plans-pricing
- name: useapi.net Price Estimates
  plan_count: 0
  slug: useapi-price-estimates
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: useapi.net API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 11
  slug: useapi-rules
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 17.9
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.11
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 21.8
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 20
      marker_coverage: 90.9
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/useapi/useapi-2026-08-17T082646.png
security:
- kind: authentication
  name: useapi.net Authentication
  slug: useapi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: useapi.net Domain Security
  slug: useapi-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 5
skills:
- name: Swap and enhance faces with InsightFaceSwap via useapi.net
  slug: useapi-faceswap-images
  url: https://artifacts.apis.io/useapi/skills/useapi-faceswap-images.md
- name: Generate and download a song with Mureka via useapi.net
  slug: useapi-generate-music-mureka
  url: https://artifacts.apis.io/useapi/skills/useapi-generate-music-mureka.md
- name: Generate a video with Google Flow (Veo) via useapi.net
  slug: useapi-generate-video-google-flow
  url: https://artifacts.apis.io/useapi/skills/useapi-generate-video-google-flow.md
- name: Operate useapi.net — link accounts, set webhooks, watch usage
  slug: useapi-operate-accounts-and-webhooks
  url: https://artifacts.apis.io/useapi/skills/useapi-operate-accounts-and-webhooks.md
- name: Generate and upscale a Runway video via useapi.net
  slug: useapi-runway-generate-and-upscale
  url: https://artifacts.apis.io/useapi/skills/useapi-runway-generate-and-upscale.md
slug: useapi
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video Generation
- Image Generation
- Music Generation
- Text-to-Speech
- Face Swap
- API Aggregator
- Machine Learning
- Media
- Webhook
website: https://useapi.net/
---
