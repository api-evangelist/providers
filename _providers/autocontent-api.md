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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 4
  name: AutoContent API Agentic Access
  operation_count: 165
  slug: autocontent-api-agentic-access
  summary_line: 165 operations · 77 acting · 4 human-in-the-loop
api_count: 3
apis:
- description: Generate AI-powered podcast episodes from URLs, PDFs, YouTube videos, plain text, or social media feeds. Produces MP3 audio with metadata using NotebookLM-style AI with support for standard voices and
  name: Podcast Generation API
  slug: podcast-generation
- description: Programmatically produce explainer videos and short-form vertical video content (9:16 format) from text, URLs, and other source content. Explainer videos consume 50 credits; video shorts consume 400 c
  name: Video Generation API
  slug: video-generation
- description: Performs multi-step AI reasoning that browses the live web, reads reputable sources, and synthesizes comprehensive research reports. Supports output as structured JSON, HTML blog posts, and study guid
  name: Deep Research API
  slug: deep-research
- description: Transform source content into visual infographics and interactive quiz formats. Consumes 10-30 credits per asset. Supports diverse input types and produces structured HTML and visual media output.
  name: Infographics and Quizzes API
  slug: infographics-quizzes
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The Content API from AutoContent API — 24 operation(s) for content.
  name: AutoContent API Content API
  phrasing_intents:
  - id: getContentUsage
    intent: Check my content credits and usage
    question: How many content credits do I have left?
  - id: getContentQueueStats
    intent: Check queued and processing content requests
    question: How many content requests are currently queued or processing?
  - id: getContentQueueRequests
    intent: List my queued or processing content requests
    question: Which content requests are currently queued or processing?
  - id: getContentPodcasts
    intent: List my podcasts
    question: Which podcasts have I created?
  - id: getContentTranscripts
    intent: List my transcripts
    question: Which transcripts have I generated?
  - id: postContentCreate
    intent: Generate new content from a topic or feed
    question: How do I generate a new podcast episode from a topic?
  - id: postContentRepurpose
    intent: Repurpose a completed request into new content
    question: How do I turn an existing completed request into a new podcast episode?
  - id: getContentStatusById
    intent: Check the status of a content request
    question: Has my content generation request finished?
  phrasing_ops: 25
  slug: autocontent-api-content-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Dedicated Account API from AutoContent API — 4 operation(s) for dedicated account.
  name: AutoContent API Dedicated Account API
  phrasing_intents:
  - id: dedicatedAccountTest
    intent: Test the dedicated account API
    question: Is my dedicated account API key working?
  - id: createNotebook
    intent: Create a notebook
    question: How do I create a new notebook for my dedicated account?
  - id: deleteNotebook
    intent: Delete a notebook
    question: How do I delete a notebook from my dedicated account?
  - id: getNotebooks
    intent: List notebooks
    question: Which notebooks exist in my dedicated account?
  phrasing_ops: 4
  slug: autocontent-api-dedicated-account-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The Podcast API from AutoContent API — 3 operation(s) for podcast.
  name: AutoContent API Podcast API
  phrasing_intents:
  - id: getPodcastRssByPodcastId
    intent: Get a podcast's iTunes-compatible RSS feed
    question: How do I get the RSS feed for my podcast so I can submit it to Spotify and Apple Podcasts?
  - id: getPodcastShows
    intent: List all podcast shows
    question: Which podcast shows do I have set up for automated distribution?
  - id: postPodcastShows
    intent: Create a podcast show with a hosted image
    question: How do I create a new podcast show and get its RSS feed URL for platform submission?
  - id: postPodcastShowsWithImage
    intent: Create a podcast show with an uploaded image
    question: Can I upload the podcast artwork directly when creating a new show?
  - id: getPodcastEpisodes
    intent: List all podcast episodes (deprecated)
    question: Is the deprecated all-episodes endpoint still available for large accounts?
  - id: getPodcastEpisodesUnallocated
    intent: List episodes not assigned to any show
    question: Which generated episodes are still unallocated to a podcast show?
  - id: getPodcastShowsByPodcastIdEpisodes
    intent: List a podcast show's episodes
    question: What episodes are in a particular podcast show?
  - id: postPodcastShowsByPodcastIdEpisodes
    intent: Add generated audio as a podcast episode
    question: How do I turn an existing audio content request into a podcast episode?
  phrasing_ops: 20
  slug: autocontent-api-podcast-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The Share API from AutoContent API — 5 operation(s) for share.
  name: AutoContent API Share API
  phrasing_intents:
  - id: getSharePodcastByRequestIdByT
    intent: Get a shared podcast
    question: How do I share a podcast with a link that expires on a given date?
  - id: getShareVideoByRequestIdByT
    intent: Get a shared video
    question: How do I share a generated video with a time-limited link?
  - id: getShareInfographicByRequestIdByT
    intent: Get a shared infographic
    question: How do I share an infographic with a date-locked link?
  - id: getShareSlideDeckByRequestIdByT
    intent: Get a shared slide deck
    question: How do I share a slide deck with a time-limited link?
  - id: getShareQuizByRequestIdByT
    intent: Get a shared quiz
    question: How do I share a quiz with a date-locked link?
  phrasing_ops: 5
  slug: autocontent-api-share-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The Video API from AutoContent API — 12 operation(s) for video.
  name: AutoContent API Video API
  phrasing_intents:
  - id: getVideoGetAvatars
    intent: List avatars available for video generation
    question: Which talking head avatars can I use to generate videos?
  - id: getVideoGetShorts
    intent: List my shorts videos
    question: What shorts videos have I created, including pending and failed ones?
  - id: postVideoCreateShorts
    intent: Create shorts from audio
    question: How do I turn an audio file into a short video?
  - id: postVideoCreateShortsFromContent
    intent: Create shorts from text
    question: Can I generate a short video from plain text content?
  - id: postVideoCreateShortsFromScript
    intent: Create short videos from a script
    question: Can I turn a script into short videos narrated by avatars?
  - id: postVideoCreateShortsFromDeepResearch
    intent: Create shorts from research results
    question: Can I turn a completed deep research into short videos?
  - id: postVideoCreateAvatar
    intent: Create a talking head avatar
    question: How do I create a new avatar from an image?
  - id: postVideoUpdateAvatarVoice
    intent: Change an avatar's voice
    question: How do I change the voice on an existing avatar?
  phrasing_ops: 12
  slug: autocontent-api-video-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The account API from AutoContent API — 1 operation(s) for account.
  name: AutoContent API Account API
  phrasing_intents:
  - id: getAccount
    intent: Get the current Platform account
    question: Which Platform account am I currently using?
  phrasing_ops: 1
  slug: autocontent-api-account-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The api-keys API from AutoContent API — 2 operation(s) for api-keys.
  name: AutoContent API API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create a scoped Platform API key
    question: How do I generate a new Platform API key with limited scopes?
  - id: listApiKeys
    intent: List my Platform API keys
    question: Which API keys have I created on the Platform?
  - id: revokeApiKey
    intent: Revoke a Platform API key
    question: How do I revoke a Platform API key I no longer need?
  phrasing_ops: 3
  slug: autocontent-api-api-keys-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The asset-types API from AutoContent API — 1 operation(s) for asset-types.
  name: AutoContent API Asset Types API
  phrasing_intents:
  - id: listAssetTypes
    intent: List first-class asset contracts
    question: Which first-class asset contracts can I use for content?
  phrasing_ops: 1
  slug: autocontent-api-asset-types-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The assets API from AutoContent API — 3 operation(s) for assets.
  name: AutoContent API Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets in a project
    question: Which assets exist in my project?
  - id: getAsset
    intent: Get an asset and its artifacts
    question: What artifacts are attached to a particular asset?
  - id: recordAssetFeedback
    intent: Rate an asset's usefulness
    question: How do I tell the platform whether an asset was useful?
  phrasing_ops: 3
  slug: autocontent-api-assets-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The avatars API from AutoContent API — 2 operation(s) for avatars.
  name: AutoContent API Avatars API
  phrasing_intents:
  - id: listAvatars
    intent: List stock and project avatars
    question: Which stock avatars are available for my project?
  - id: getAvatar
    intent: Get an avatar's readiness state
    question: Is my custom avatar ready to use?
  - id: revokeAvatar
    intent: Revoke a custom avatar
    question: How do I revoke a custom avatar I no longer use?
  phrasing_ops: 3
  slug: autocontent-api-avatars-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Billing and invoices operations
  name: AutoContent API Billing API
  phrasing_intents:
  - id: getBillingInvoices
    intent: List my Stripe invoices
    question: Where can I see the Stripe invoices for my account?
  - id: getBillingUsage
    intent: Check prepaid usage and counters
    question: How much prepaid content usage have I used?
  - id: createPrepaymentSession
    intent: Buy more prepaid content
    question: How do I buy more prepaid content?
  phrasing_ops: 3
  slug: autocontent-api-billing-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The collections API from AutoContent API — 1 operation(s) for collections.
  name: AutoContent API Collections API
  phrasing_intents:
  - id: updateCollection
    intent: Rename a Source collection
    question: How do I rename a Source collection?
  - id: deleteCollection
    intent: Delete an empty Source collection
    question: How do I remove a Source collection I no longer use?
  phrasing_ops: 2
  slug: autocontent-api-collections-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The content-loop-runs API from AutoContent API — 2 operation(s) for content-loop-runs.
  name: AutoContent API Content Loop Runs API
  phrasing_intents:
  - id: getContentLoopRun
    intent: Get a Content Loop Run
    question: How do I see the details of one content loop run?
  - id: recordContentLoopRunFeedback
    intent: Rate a Content Loop Run
    question: Can I rate a content loop run after it finishes?
  phrasing_ops: 2
  slug: autocontent-api-content-loop-runs-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The content-loops API from AutoContent API — 4 operation(s) for content-loops.
  name: AutoContent API Content Loops API
  phrasing_intents:
  - id: createContentLoop
    intent: Create and schedule a content loop
    question: How do I schedule a content loop that runs automatically?
  - id: listContentLoops
    intent: List content loops
    question: Which content loops are scheduled in my project?
  - id: getContentLoop
    intent: Get a content loop
    question: What schedule and assets does a content loop use?
  - id: updateContentLoop
    intent: Update a content loop's configuration
    question: Can I change the schedule of a content loop?
  - id: archiveContentLoop
    intent: Archive a content loop
    question: How do I stop a content loop from running?
  - id: runContentLoop
    intent: Run a content loop immediately
    question: Can I trigger a content loop run right now?
  - id: listContentLoopRuns
    intent: List a content loop's run history
    question: What has a content loop produced in past runs?
  phrasing_ops: 7
  slug: autocontent-api-content-loops-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Data table assets generated per token
  name: AutoContent API Data Tables API
  phrasing_intents:
  - id: getDataTablesGet
    intent: List my data tables
    question: Which data tables have I created?
  - id: getDataTablesByDataTableIdDownload
    intent: Download a generated data table
    question: How do I download the generated file of a data table?
  phrasing_ops: 2
  slug: autocontent-api-data-tables-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Advanced research operations
  name: AutoContent API Deep Research API
  phrasing_intents:
  - id: research
    intent: Run deep research on a query
    question: How do I get advanced research on a topic?
  - id: getResearches
    intent: List my deep research requests
    question: What deep research requests have I made?
  - id: getResearchById
    intent: Get a deep research request
    question: What are the results of one research request?
  - id: getDeepResearchRecurring
    intent: List recurring research templates
    question: Which recurring research templates do I have?
  - id: postDeepResearchRecurringById
    intent: Update a recurring research template
    question: Can I pause or resume a recurring research template?
  phrasing_ops: 5
  slug: autocontent-api-deep-research-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Briefing document assets generated per token
  name: AutoContent API Documents API
  phrasing_intents:
  - id: getDocumentsGet
    intent: List briefing documents
    question: Which briefing documents have I created?
  - id: getDocumentsByDocumentId
    intent: Get a briefing document
    question: What is the stored payload of one briefing document?
  - id: getDocumentsByDocumentIdDownload
    intent: Download a briefing document
    question: How do I download a briefing document as PDF, HTML or text?
  - id: getDocumentsByDocumentIdPreview
    intent: Preview a briefing document
    question: Can I preview a briefing document in my browser?
  phrasing_ops: 4
  slug: autocontent-api-documents-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  conformant_ops: 0
  description: Social media feed management operations
  name: AutoContent API Feeds API
  phrasing_intents:
  - id: getFeeds
    intent: List all public and private feeds
    question: Which RSS and X feeds are available to me?
  - id: postFeeds
    intent: Create a feed from a social account or RSS
    question: How do I add an RSS feed to my content feeds?
  - id: getFeedsById
    intent: Get one feed by ID
    question: What are the details of a specific feed?
  - id: postFeedsDelete
    intent: Delete a feed
    question: How do I remove a feed I no longer use?
  - id: getFeedsSubscriptions
    intent: List feed subscriptions
    question: Which feeds am I subscribed to for content generation?
  - id: postFeedsSubscriptions
    intent: Subscribe a feed to a schedule template
    question: How do I get new feed items to trigger content generation?
  - id: deleteFeedsSubscriptionsBySubscriptionId
    intent: Unsubscribe a feed
    question: How do I stop a feed from triggering content generation?
  phrasing_ops: 7
  slug: autocontent-api-feeds-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Upload and manage private files for resources
  name: AutoContent API Files API
  phrasing_intents:
  - id: postFiles
    intent: Upload a private file
    question: How do I upload a file to use as a content resource?
  - id: getFiles
    intent: List uploaded files
    question: Which files have I uploaded to the content API?
  - id: deleteFilesById
    intent: Delete an uploaded file
    question: Can I delete a file I uploaded earlier?
  phrasing_ops: 3
  slug: autocontent-api-files-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The generations API from AutoContent API — 6 operation(s) for generations.
  name: AutoContent API Generations API
  phrasing_intents:
  - id: previewGeneration
    intent: Preview a generation before reserving
    question: Can I see how much a generation will cost before I reserve it?
  - id: createGeneration
    intent: Reserve USD and create a generation
    question: How do I reserve a budget and create a generation?
  - id: listGenerations
    intent: List generations in a project
    question: Which generations have I created in a project?
  - id: getGeneration
    intent: Get a generation and its assets
    question: What assets were generated in a generation?
  - id: previewGenerationEdit
    intent: Preview a full asset edit on a generation
    question: Can I preview what a full asset edit on a generation would cost?
  - id: createGenerationEdit
    intent: Reserve USD and rerender a generation's assets
    question: How do I rerender selected assets from a frozen generation?
  - id: cancelGeneration
    intent: Cancel an undispatched generation
    question: Can I cancel generation work before it is dispatched?
  phrasing_ops: 7
  slug: autocontent-api-generations-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Infographic assets generated per token
  name: AutoContent API Infographics API
  phrasing_intents:
  - id: getInfographicsGet
    intent: List infographics I created
    question: Which infographics have I created with the API?
  - id: getInfographicsByInfographicIdDownload
    intent: Download a generated infographic
    question: How do I download the image of an infographic I requested?
  phrasing_ops: 2
  slug: autocontent-api-infographics-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The models API from AutoContent API — 1 operation(s) for models.
  name: AutoContent API Models API
  phrasing_intents:
  - id: listModels
    intent: List pinnable models for an asset type
    question: Which generative models can I pin to an asset type?
  phrasing_ops: 1
  slug: autocontent-api-models-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Project context management for content generation
  name: AutoContent API Projects API
  phrasing_intents:
  - id: getProjects
    intent: List my projects
    question: What projects have I created?
  - id: postProjects
    intent: Create a project
    question: How do I create a new project?
  - id: getProjectsById
    intent: Get a project
    question: How do I look up one project by ID?
  - id: updateProject
    intent: Edit a project's profile
    question: How do I change a project's name or description?
  - id: archiveProject
    intent: Archive a project
    question: How do I archive a project and its Loops?
  - id: postProjectsByIdUpdate
    intent: Update a project's name and description
    question: How do I rename a project and refresh its description?
  - id: postProjectsByIdDelete
    intent: Delete a project
    question: How do I soft delete a project?
  - id: replaceProjectLogo
    intent: Replace a project's logo
    question: How do I upload a new logo for a project?
  phrasing_ops: 16
  slug: autocontent-api-projects-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Public API from AutoContent API — 4 operation(s) for public.
  name: AutoContent API Public API
  phrasing_intents:
  - id: getPublicPodcasts
    intent: List public podcasts
    question: Which public podcasts are available without logging in?
  - id: getPublicPodcastsCategoryByCategoryId
    intent: List public podcasts in a category
    question: What public podcasts are in a given category?
  - id: getPublicPodcastsById
    intent: Get a public podcast by ID
    question: How do I fetch one public podcast's full details by its ID?
  - id: getPublicPodcastsSlugBySlug
    intent: Get a public podcast by its slug
    question: Can I look up a public podcast using its URL slug instead of a numeric ID?
  phrasing_ops: 4
  slug: autocontent-api-public-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Quiz assets generated per token
  name: AutoContent API Quizzes API
  phrasing_intents:
  - id: getQuizzesGet
    intent: List generated quizzes
    question: Which quizzes have I generated?
  - id: getQuizzesByQuizIdDownload
    intent: Download a generated quiz
    question: How do I download the JSON of a quiz I generated?
  phrasing_ops: 2
  slug: autocontent-api-quizzes-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: Slide deck assets generated per token
  name: AutoContent API Slide Decks API
  phrasing_intents:
  - id: getSlideDecksGet
    intent: List slide decks I created
    question: Which slide decks have I generated?
  - id: getSlideDecksBySlideDeckIdDownload
    intent: Download a generated slide deck
    question: How do I download the PDF of a slide deck I created?
  - id: getSlideDecksBySlideDeckIdPreview
    intent: Preview a generated slide deck in the browser
    question: Can I preview a slide deck in my browser before downloading it?
  - id: getSlideDecksPublicBySlideDeckIdPreview
    intent: Preview a slide deck without logging in
    question: Can I share a slide deck on a landing page without requiring login?
  - id: getSlideDecksPublicPreview
    intent: Preview a slide deck from a direct URL
    question: Can I embed a slide deck from a direct URL on a public page?
  phrasing_ops: 5
  slug: autocontent-api-slide-decks-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The sources API from AutoContent API — 2 operation(s) for sources.
  name: AutoContent API Sources API
  phrasing_intents:
  - id: getSource
    intent: Check a source's ingestion status
    question: Has my source finished ingesting yet?
  - id: removeSource
    intent: Stop a source from future generations
    question: How do I stop a source from being used in future generations?
  - id: refreshSource
    intent: Refresh a remote source
    question: How do I pull fresh data from a remote source?
  phrasing_ops: 3
  slug: autocontent-api-sources-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The voices API from AutoContent API — 2 operation(s) for voices.
  name: AutoContent API Voices API
  phrasing_intents:
  - id: listVoices
    intent: List stock and project voices
    question: Which voices can I use in my project?
  - id: getVoice
    intent: Check a voice's readiness
    question: Is my custom voice ready to use?
  - id: revokeVoice
    intent: Revoke a custom voice
    question: How do I stop a custom voice from being used?
  phrasing_ops: 3
  slug: autocontent-api-voices-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: The webhooks API from AutoContent API — 2 operation(s) for webhooks.
  name: AutoContent API Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a signed HTTPS webhook destination
    question: How do I register a webhook URL to receive events?
  - id: listWebhooks
    intent: List active webhook destinations
    question: Which webhook destinations are currently active?
  - id: deleteWebhook
    intent: Revoke a webhook destination
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 3
  slug: autocontent-api-webhooks-api
- baseURL: https://api.autocontentapi.com
  baseurl_source: declared
  description: X (Twitter) operations
  name: AutoContent API X API
  phrasing_intents:
  - id: createPost
    intent: Generate and schedule X posts from content sources
    question: How do I generate a thread of X posts from my feeds and research?
  - id: createPostQuick
    intent: Quick-create an X post from a text query
    question: Can I generate an X post from a short text query in one step?
  - id: refineTweet
    intent: Refine an existing X post
    question: How do I rewrite an X post I already generated?
  - id: getPosts
    intent: List generated X posts
    question: What X posts has my account generated?
  - id: getPostById
    intent: Get one generated X post
    question: What does a specific X post I generated contain?
  - id: getXRecurring
    intent: List recurring X templates
    question: Which recurring X templates do I have set up?
  - id: postXRecurringById
    intent: Update a recurring X template
    question: Can I pause a recurring X template without deleting it?
  phrasing_ops: 7
  slug: autocontent-api-x-api
artifact_total: 71
asyncapis:
- description: ''
  name: Autocontent Api Webhooks
  slug: autocontent-api-webhooks
collections:
- collection_type: open
  name: AutoContent Content API
  slug: open-autocontent-api-content-api
- collection_type: open
  name: AutoContent Content Dedicated Account API
  slug: open-autocontent-api-dedicated-account-api
- collection_type: open
  name: AutoContent Content Podcast API
  slug: open-autocontent-api-podcast-api
- collection_type: open
  name: AutoContent Content Share API
  slug: open-autocontent-api-share-api
- collection_type: open
  name: AutoContent Content Video API
  slug: open-autocontent-api-video-api
- collection_type: open
  name: AutoContent API
  slug: open-autocontent-api
common:
- group: commercial
  href: https://artifacts.apis.io/autocontent-api/finops/autocontent-api-finops.yml
  title: ''
  type: FinOps
  url: finops/autocontent-api-finops.yml
- group: other
  href: https://artifacts.apis.io/autocontent-api/capabilities/autocontent-api-capability-edges.yml
  title: AutoContent API Business Capability Map
  type: CapabilityMap
  url: capabilities/autocontent-api-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/autocontent-api/overlays/autocontent-api-platform-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autocontent-api-platform-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/autocontent-api/overlays/autocontent-api-legacy-content-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/autocontent-api-legacy-content-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/autocontent-api/agentic-access/autocontent-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autocontent-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/autocontent-api/security/autocontent-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autocontent-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/autocontent-api/authentication/autocontent-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autocontent-api-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://autocontentapi.com/blog
- group: company
  title: ''
  type: Website
  url: https://autocontentapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.autocontentapi.com/
- group: start
  title: ''
  type: Signup
  url: https://autocontentapi.com
- group: commercial
  title: ''
  type: Pricing
  url: https://autocontentapi.com/pricing
- group: operate
  title: ''
  type: RateLimits
  url: ''
- group: agent
  title: ''
  type: LLMsTxt
  url: https://autocontentapi.com/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://autocontentapi.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://autocontentapi.com/developers/api
- group: start
  title: ''
  type: GettingStarted
  url: https://autocontentapi.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autocontentapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autocontentapi.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/autocontent-api/packages/autocontent-api-packages.yml
  title: ''
  type: Packages
  url: packages/autocontent-api-packages.yml
- group: build
  href: https://artifacts.apis.io/autocontent-api/cli/autocontent-api-cli.yml
  title: ''
  type: CLI
  url: cli/autocontent-api-cli.yml
- group: agent
  href: https://artifacts.apis.io/autocontent-api/well-known/autocontent-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autocontent-api-well-known.yml
- group: agent
  href: https://artifacts.apis.io/autocontent-api/mcp/autocontent-api-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autocontent-api-mcp.yml
- group: build
  href: https://artifacts.apis.io/autocontent-api/mcp/autocontent-api-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/autocontent-api-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/autocontent-api/conformance/autocontent-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autocontent-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/autocontent-api/errors/autocontent-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autocontent-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autocontent-api/lifecycle/autocontent-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autocontent-api-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/autocontent-api/lifecycle/autocontent-api-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/autocontent-api-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/autocontent-api/scopes/autocontent-api-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autocontent-api-scopes.yml
- group: design
  href: https://artifacts.apis.io/autocontent-api/conventions/autocontent-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autocontent-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/autocontent-api/conventions/autocontent-api-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autocontent-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/autocontent-api/data-model/autocontent-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autocontent-api-data-model.yml
- group: design
  href: https://artifacts.apis.io/autocontent-api/asyncapi/autocontent-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autocontent-api-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/autocontent-api/plans/autocontent-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autocontent-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/autocontent-api/rate-limits/autocontent-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autocontent-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/autocontent-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/autocontent-api/terms/autocontent-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autocontent-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autocontent-api/privacy/autocontent-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autocontent-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autocontent-api/eligibility/autocontent-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autocontent-api-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/autocontent-api/data-license/autocontent-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autocontent-api-data-license.yml
created: '2025-05-02'
description: AutoContent API is an AI-powered content generation platform that enables developers and content teams to programmatically produce podcasts, explainer videos, video shorts, deep research reports, infographics, and quizzes from diverse input sources including URLs, PDFs, YouTube videos, plain text, and social data feeds. Built on NotebookLM-style AI technology, it provides REST API endpoints with a credit-based pricing model and integrations with Make.com, Zapier, and WordPress.
features:
- description: Generate audio podcast episodes from URLs, PDFs, YouTube videos, plain text, and social feeds using NotebookLM-style AI with natural-sounding voices.
  name: AI Podcast Generation
- description: Programmatically produce explainer videos and short-form vertical video content suitable for social media platforms.
  name: Video Content Production
- description: Multi-step AI reasoning that browses the live web and synthesizes comprehensive research reports from reputable sources.
  name: Deep Research Synthesis
- description: Transform text and data sources into visual infographic formats for presentations, reports, and marketing materials.
  name: Infographic Generation
- description: Automatically generate interactive quizzes from educational content, PDFs, and URLs for e-learning and assessment purposes.
  name: Quiz Creation
- description: Create custom voice replicas for personalized podcast and audio content generation that matches a specific speaker's voice profile.
  name: Voice Cloning
- description: Accept diverse input formats including URLs, PDF files, YouTube videos, plain text, X/Twitter streams, and Reddit data feeds.
  name: Multi-Source Input
- description: Flexible credit-based consumption model where different content types consume different credit amounts based on complexity and output quality.
  name: Credit-Based Pricing
finops:
- has_sources: true
  method: derived
  name: AutoContent API Finops
  primary_unit: license
  service_category: ''
  slug: autocontent-api-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/autocontent-api.png
integrations:
- description: Native Make.com (formerly Integromat) integration for no-code workflow automation connecting AutoContent API with hundreds of other services.
  name: Make.com
- description: Zapier integration enabling automated content generation workflows triggered by events in thousands of connected applications.
  name: Zapier
- description: WordPress plugin or REST API integration for automatically publishing AI-generated content directly to WordPress sites.
  name: WordPress
layout: provider
mcp_servers:
- description: 'AutoContent API runs TWO distinct hosted MCP services on mcp.autocontentapi.com. The Platform MCP at /v1 is the current one: Streamable HTTP, OAuth-only, sharing the Platform REST API''s audience and s'
  name: AutoContent API MCP Server
  slug: autocontent-api-mcp-yml
modified: '2026-09-04'
name: AutoContent API
nav: Providers
network: true
overview: 'AutoContent API publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Content API, Dedicated Account API, Podcast API, and 31 more. Tagged areas include Artificial Intelligence, Audio, Content Generation, Podcasts, and Video.


  The AutoContent API catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AutoContent API''s developer surface includes authentication, engineering blog, documentation, signup flow, pricing, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: AutoContent API Plans Pricing
  plan_count: 4
  slug: autocontent-api-plans-pricing
- name: AutoContent API Price Estimates
  plan_count: 0
  slug: autocontent-api-price-estimates
random_paper: 3
rate_limits:
- limit_count: 9
  name: AutoContent API Rate Limits
  slug: autocontent-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: AutoContent API API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 8
  slug: autocontent-api-rules
scopes:
- name: AutoContent API Scopes
  scope_count: 8
  slug: autocontent-api-scopes
  summary_line: 8 scopes
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 17.9
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.89
  coverage:
    artifact_dirs: 39
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 60.8
    developer_ergonomics: 62.2
    discoverability: 80.0
    operational_transparency: 42.9
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 86.7
      total: 30
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/autocontent-api/autocontent-api-2026-06-20T172653.png
security:
- kind: authentication
  name: AutoContent API Authentication
  slug: autocontent-api-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: AutoContent API Domain Security
  slug: autocontent-api-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: autocontent-api-consume-webhooks
  slug: autocontent-api-consume-webhooks
  url: https://artifacts.apis.io/autocontent-api/skills/autocontent-api-consume-webhooks.md
- name: autocontent-api-generate-assets
  slug: autocontent-api-generate-assets
  url: https://artifacts.apis.io/autocontent-api/skills/autocontent-api-generate-assets.md
- name: autocontent-api-recover-from-errors
  slug: autocontent-api-recover-from-errors
  url: https://artifacts.apis.io/autocontent-api/skills/autocontent-api-recover-from-errors.md
- name: autocontent-api-run-content-loop
  slug: autocontent-api-run-content-loop
  url: https://artifacts.apis.io/autocontent-api/skills/autocontent-api-run-content-loop.md
slug: autocontent-api
tags:
- Artificial Intelligence
- Audio
- Content Generation
- Podcasts
- Video
- Generative AI
- Text-to-Speech
- Automation
use_cases:
- description: Content creators and media teams automating production of podcast episodes, videos, and written content from research materials at scale.
  name: Content Creator Automation
- description: Educators and e-learning platforms generating AI-powered audio lessons, explainer videos, and interactive quizzes from course materials.
  name: Educational Content Production
- description: Marketing teams programmatically producing diverse content formats from campaign briefs, product data, and market research for multi-channel distribution.
  name: Marketing Content at Scale
- description: Media organizations and research firms automating synthesis of news coverage, competitive intelligence, and industry reports.
  name: News and Research Automation
- description: Developers embedding AI content generation capabilities into applications, CMS platforms, and automated publishing workflows via REST API.
  name: Developer Integration
website: https://autocontentapi.com
---
