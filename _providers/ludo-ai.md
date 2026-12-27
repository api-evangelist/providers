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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 2
  name: Ludo.ai Agentic Access
  operation_count: 222
  slug: ludo-ai-agentic-access
  summary_line: 222 operations · 137 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: 'The Ludo.ai MCP Server exposes the asset-generation surface via the Model Context Protocol so AI coding agents (Claude Code, Cursor, Windsurf, etc.) can generate images, sprites, 3D models, audio and '
  name: Ludo.ai MCP Server
  slug: mcp-server
- description: The Ludo.ai Unity Plugin integrates the Ludo.ai REST API into the Unity Editor so developers generate images, 3D models, animations and audio without leaving their project. The plugin calls https://ap
  name: Ludo.ai Unity Plugin
  slug: unity-plugin
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Generate sound effects, background music, speech presets, and voice audio for games using the Hydra audio model.
  name: Ludo.ai Audio API
  phrasing_intents:
  - id: createSoundEffect
    intent: Generate a short sound effect from a description
    question: How do I make a laser gun sound effect?
  - id: createAmbiance
    intent: Generate a looping background ambiance
    question: How do I make a windy forest at dusk background loop?
  - id: createMusic
    intent: Generate a piece of music from a description
    question: How do I create an orchestral battle theme?
  - id: createAudioTransform
    intent: Remix an existing audio sample with a prompt
    question: How do I turn a track into a synthwave version?
  - id: createVoice
    intent: Create a new character voice from a description
    question: How do I design a deep-voiced warrior character voice?
  - id: createSpeech
    intent: Clone a voice from an audio sample and speak text
    question: How do I clone a voice from a sample and have it say a line?
  - id: createSpeechPreset
    intent: Speak text with a named built-in voice preset
    question: How do I speak text with a named preset voice like Rachel?
  - id: getAudioResults
    intent: List previously generated audio clips
    question: Where can I see the sound effects I generated earlier?
  phrasing_ops: 8
  slug: ludo-ai-audio-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Generate, edit and transform game-ready images — sprites, tilesets, textures, pixel art, normal maps, upscales, background removal, and style/pose variations.
  name: Ludo.ai Images API
  phrasing_intents:
  - id: createImage
    intent: Generate game art from a text prompt
    question: How do I generate a sprite or background image from a text prompt alone?
  - id: generateWithStyle
    intent: Match a reference image's style
    question: Can I make new images that copy the style of a reference image?
  - id: editImage
    intent: Edit an existing image with text instructions
    question: Can I change the sky in an existing image with a text prompt?
  - id: removeBackground
    intent: Isolate the subject on a transparent background
    question: How do I cut a character out of a background and put it on transparent?
  - id: upscaleImage
    intent: Upscale an image to a higher resolution
    question: Can I make a low-res sprite look sharper without changing it?
  - id: createNormalMap
    intent: Create a normal map for 2.5D lighting
    question: How do I get a normal map for a 2.5D lighting effect?
  - id: convertToPixelArt
    intent: Convert an image to pixel art
    question: Can I turn a hand-drawn image into pixel art?
  - id: createTile
    intent: Generate a seamless base tile for a map
    question: How do I make a ground tile for a top-down map from a description?
  phrasing_ops: 11
  slug: ludo-ai-images-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Animate sprites, transfer motion, rotate, pose, and edit spritesheets — including directional stills, previews, accessories and spritesheet audio.
  name: Ludo.ai Spritesheets API
  phrasing_intents:
  - id: animateSprite
    intent: Animate a sprite from a motion prompt
    question: How do I turn a still sprite into a walking animation with a motion prompt?
  - id: animateSpriteKeyframes
    intent: Animate a sprite through keyframes
    question: Can I animate a sprite by supplying its first, middle and last frames?
  - id: generatePose
    intent: Re-pose an existing sprite
    question: How do I change an existing sprite's pose while keeping the character?
  - id: rotateSprite
    intent: Rotate an existing sprite to a new camera angle
    question: How do I render an existing sprite from a different camera viewpoint?
  - id: transferMotion
    intent: Transfer motion from a video or preset onto a sprite
    question: How do I make a sprite mimic the motion of a reference video?
  - id: listAnimationPresets
    intent: List animation presets and directions
    question: What animation presets and directions are available for motion transfer?
  - id: editSpritesheet
    intent: Edit a generated spritesheet
    question: Can I fix a bad loop on a spritesheet I already generated?
  - id: rotateSpritesheet
    intent: Render a spritesheet from a new view
    question: How do I render an existing animation from a different camera angle?
  phrasing_ops: 17
  slug: ludo-ai-spritesheets-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Generate short videos with motion from images and references, edit frames, and upscale output using the Griffin video models.
  name: Ludo.ai Videos API
  phrasing_intents:
  - id: createVideo
    intent: Animate a still image into a short video
    question: How do I turn a single image into a short animated video clip?
  - id: createVideoFromReferences
    intent: Generate a video from reference images and a prompt
    question: Can I compose a new scene by borrowing characters and style from several reference images?
  - id: editVideo
    intent: Edit an existing generated video
    question: Can I change an existing video I generated through the API with a text prompt?
  - id: upscaleVideo
    intent: Upscale a generated video to twice its resolution
    question: Can I double the resolution of a video I already generated?
  - id: getVideoResults
    intent: List videos generated through the API
    question: Which videos have I generated through the API recently?
  phrasing_ops: 5
  slug: ludo-ai-videos-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Generate, rig, animate and export 3D models from images, prompts and animation presets.
  name: Ludo.ai 3D Models API
  phrasing_intents:
  - id: create3DModel
    intent: Convert a 2D image into a textured 3D model
    question: How do I turn a front-facing image into a 3D model?
  - id: create3DModelImage
    intent: Make a character image ready for 3D model creation
    question: How do I get a 3D render of a character from a prompt and my own image?
  - id: rigModel
    intent: Rig an existing 3D model with a skeleton and skin weights
    question: How do I make an existing 3D model animatable with a skeleton?
  - id: export3DModel
    intent: Export a 3D model to another file format
    question: How do I export a rigged 3D model to FBX with its animations?
  - id: animate3DModel
    intent: Generate skeletal animations for a rigged 3D model
    question: How do I make a rigged 3D model walk or swing its axe with text?
  - id: animate3DModelPreset
    intent: Apply an animation preset to a rigged 3D model
    question: How do I apply a curated animation preset to a rigged character?
  - id: createAnimation
    intent: Generate reusable text-driven animations
    question: How do I create a reusable animation like a sword slash from a prompt?
  - id: listMyAnimations
    intent: List my account's generated animations
    question: What animations have I generated in my account?
  phrasing_ops: 9
  slug: ludo-ai-3d-models-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: List, poll and cancel asynchronous generation jobs — the async workflow backing every generator.
  name: Ludo.ai Jobs API
  phrasing_intents:
  - id: listApiJobs
    intent: List my generation jobs
    question: Which generation jobs have I started through the API?
  - id: getApiJob
    intent: Check a generation job
    question: Has my generation job finished?
  - id: cancelApiJob
    intent: Cancel a queued generation job
    question: Can I cancel a generation job that is still queued?
  phrasing_ops: 3
  slug: ludo-ai-jobs-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: List recent cross-asset API generations tied to an account.
  name: Ludo.ai Generations API
  phrasing_intents:
  - id: listGenerations
    intent: List my generation history
    question: Which assets have I generated through the API or web studio?
  phrasing_ops: 1
  slug: ludo-ai-generations-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Upload input files (images, sprites, videos) that generation operations reference by URL.
  name: Ludo.ai Files API
  phrasing_intents:
  - id: createUpload
    intent: Start an upload of a local file
    question: How do I upload a local image so I can pass it to a generation endpoint by URL?
  phrasing_ops: 1
  slug: ludo-ai-files-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Read and search Ludo.ai's own feature guides programmatically — GET /docs and GET /docs/search.
  name: Ludo.ai Documentation API
  phrasing_intents:
  - id: getDocs
    intent: Read Ludo's full documentation
    question: Which sprite animation modes exist and when should I use each?
  - id: searchDocs
    intent: Search the documentation for a question
    question: How do I keep a sprite animation's colors consistent?
  phrasing_ops: 2
  slug: ludo-ai-documentation-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Read the authenticated account, submit feedback, manage the CLI key, and purchase credit top-ups.
  name: Ludo.ai Account API
  phrasing_intents:
  - id: getAccount
    intent: Check my credit balance and plan
    question: How many credits do I have left before I run out?
  - id: getTopupQuote
    intent: Quote the price of a credit top-up
    question: How much would it cost to buy more credits on my plan?
  - id: createTopupLink
    intent: Buy extra credits with a payment page
    question: How do I let a user buy more credits through a payment page?
  - id: getTopupLink
    intent: Check a top-up payment page
    question: Has the user paid for the credits they bought on a payment page?
  - id: payTopup
    intent: Buy credits with a payment token
    question: Can I buy credits using a one-time payment token the user approved?
  - id: revokeCurrentCliKey
    intent: Revoke my current CLI key
    question: How do I revoke the API key my browser login created?
  - id: submitApiFeedback
    intent: Report an API bug or limitation
    question: How do I report a bug in the Ludo API itself?
  phrasing_ops: 7
  slug: ludo-ai-account-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Validate an API key — GET /auth/validate-api-key returns 200 for a valid key and 403 for an invalid one.
  name: Ludo.ai Authentication API
  phrasing_intents:
  - id: validateApiKeyEndpoint
    intent: Check that an API key is valid
    question: Is my API key still valid?
  phrasing_ops: 1
  slug: ludo-ai-authentication-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Public pricing endpoint — GET /pricing returns the current plans and per-action credit costs served to the Ludo.ai pricing page.
  name: Ludo.ai Pricing API
  phrasing_intents:
  - id: getPricing
    intent: Get Ludo.ai pricing and plans
    question: How much does the Pro and Studio plan cost, and what do they include?
  phrasing_ops: 1
  slug: ludo-ai-pricing-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Create animated spritesheets from static sprites, transfer motion from videos or presets, and list available animation presets.
  name: Ludo.ai Animation API
  phrasing_intents:
  - id: animateSprite
    intent: Animate a static sprite into a spritesheet
    question: How do I turn a still character image into a walking or idle animation?
  - id: transferMotion
    intent: Apply motion from a video to a sprite
    question: Can I make a character walk by transferring motion from a video clip?
  - id: listAnimationPresets
    intent: List animation presets for motion transfer
    question: What animation presets are available for transferring motion onto sprites?
  phrasing_ops: 3
  slug: ludo-ai-animation-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The API Keys API from Ludo.ai, for api keys.
  name: Ludo.ai API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: ludo-ai-api-keys-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The CLI API from Ludo.ai, for cli.
  name: Ludo.ai CLI API
  phrasing_intents:
  - id: startCliAuth
    intent: Start a browser login for the ludo CLI
    question: How do I log in to the ludo CLI on a new computer?
  - id: recordCliEvents
    intent: Send CLI usage telemetry
    question: Can I send anonymous CLI usage events to ludo?
  - id: pollCliAuth
    intent: Poll for the CLI key after browser approval
    question: How do I get the CLI key once I approve the login on my browser?
  - id: getCliAuthRequest
    intent: View a pending CLI login request
    question: What is the status of a CLI login request I started?
  - id: approveCliAuthRequest
    intent: Approve a CLI login request
    question: How do I approve a CLI login request from my browser?
  - id: denyCliAuthRequest
    intent: Deny a CLI login request
    question: How do I reject a CLI login request?
  phrasing_ops: 6
  slug: ludo-ai-cli-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The Games API from Ludo.ai, for games.
  name: Ludo.ai Games API
  phrasing_intents:
  - id: getGameInformation
    intent: Get one game's information
    question: How do I look up a single game's details by its ID?
  - id: getGamesInformation
    intent: Look up several games at once
    question: Can I fetch information for multiple games in one request?
  - id: searchGamesByTitle
    intent: Search games by title
    question: How do I find a game when I only remember part of its title?
  - id: getGenres
    intent: List game genres
    question: What genres are available for games?
  - id: getGenerationStyles
    intent: List generative styles
    question: What generative styles can I use for a game?
  - id: getPlatforms
    intent: List game platforms
    question: Which platforms can games be released on?
  - id: getSpritePoses
    intent: List supported sprite poses
    question: Which sprite poses can a character stand in?
  - id: getAnimationPresets
    intent: List animation presets
    question: What animation presets can I apply to a character?
  phrasing_ops: 11
  slug: ludo-ai-games-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The Gamestorming API from Ludo.ai, for gamestorming.
  name: Ludo.ai Gamestorming API
  phrasing_intents:
  - id: suggestProjectAssets
    intent: Suggest assets for a game project
    question: What assets could go into a game project I'm building?
  - id: suggestProjectVideos
    intent: Suggest videos for a game project
    question: Can I get video suggestions for a game project?
  - id: suggestProjectAudio
    intent: Suggest audio for a game project
    question: What sound effects or music could go into a game project?
  - id: suggestSectionsToAdd
    intent: Suggest sections to add to a project
    question: Which sections would improve a game project?
  - id: suggestProjectGeneratedImages
    intent: Suggest generated images for a project
    question: Can I generate images for a game project?
  - id: suggestProjectText
    intent: Suggest text for a game project
    question: Can I get text suggestions for a game project?
  - id: suggestProjectFollowUp
    intent: Suggest follow-up text for a project
    question: Can I get follow-up text suggestions for a game project?
  - id: suggestProjectTitles
    intent: Suggest titles for a game project
    question: What titles could a game project have?
  phrasing_ops: 42
  slug: ludo-ai-gamestorming-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The Guide API from Ludo.ai, for guide.
  name: Ludo.ai Guide API
  phrasing_intents:
  - id: getProjectGuideContent
    intent: Get a project's guide content
    question: What is the current guide content for a project?
  - id: getGuideContent
    intent: Generate guide content for a game concept
    question: How do I generate a guide for a game concept at a given skill level?
  phrasing_ops: 2
  slug: ludo-ai-guide-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The Misc API from Ludo.ai, for misc.
  name: Ludo.ai Misc API
  phrasing_intents:
  - id: getGenerationHistory
    intent: List a user's generation history
    question: How do I see all my generated images and games?
  - id: getGenerationHistoryTags
    intent: List tags used in generation history
    question: Which tags have I used on my generated assets?
  - id: updateGenerationHistory
    intent: Record a generated asset in history
    question: How do I log a new generated image or game into my history?
  - id: removeGenerationHistory
    intent: Delete generation history
    question: How do I clear my generation history?
  - id: keepGenerationHistory
    intent: Keep an API-generated asset permanently
    question: How do I keep an API-generated asset so it doesn't expire?
  - id: chatGdd
    intent: Chat with a game design document
    question: How do I ask the AI assistant questions about my game design document?
  - id: listGddConversations
    intent: List stored GDD chat conversations
    question: Which conversations have I saved about my game design document?
  - id: saveGddConversation
    intent: Save a Generative Data Design chat conversation
    question: How do I save the chat history for a Generative Data Design session?
  phrasing_ops: 43
  slug: ludo-ai-misc-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The Payments API from Ludo.ai, for payments.
  name: Ludo.ai Payments API
  phrasing_intents:
  - id: goToCheckout
    intent: Start a one-time payment checkout
    question: How do I pay for a one-time service through Stripe Checkout?
  - id: checkoutSession
    intent: Create a checkout session for a subscription
    question: How do I create a Stripe Checkout session for a subscription?
  - id: goToBillingPortal
    intent: Open the Stripe Billing portal
    question: How do I send a user to the Stripe Billing portal?
  - id: getPaymentPlans
    intent: List available payment plans
    question: What payment plans are available?
  - id: subscribe
    intent: Subscribe to a payment plan
    question: How do I subscribe a user to a plan?
  - id: confirmSetupIntent
    intent: Confirm a card setup intent
    question: How do I confirm a card setup intent?
  - id: confirmPaymentIntent
    intent: Confirm a payment intent
    question: How do I confirm a payment intent?
  - id: renewCredits
    intent: Renew credits for active subscribers
    question: How do I top up a user's credits right away?
  phrasing_ops: 27
  slug: ludo-ai-payments-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The Projects API from Ludo.ai, for projects.
  name: Ludo.ai Projects API
  phrasing_intents:
  - id: getPlayables
    intent: List my playables
    question: Which playables have I created?
  - id: getPlayableTemplates
    intent: List playable templates
    question: What playable templates are available?
  - id: remixPlayable
    intent: Remix a playable
    question: Can I remix a playable I already made?
  - id: getSharedPlayable
    intent: Get a playable's share link
    question: How do I get a share link for a playable?
  - id: sharePlayable
    intent: Share a playable
    question: How do I share a playable with someone?
  - id: getPlayablesShowcase
    intent: Browse the shared playable showcase
    question: What playables have other creators shared?
  - id: promptPlayable
    intent: Generate or iterate on a playable prototype
    question: How do I generate a playable from a prompt?
  - id: savePlayable
    intent: Save a playable
    question: How do I save a playable I'm working on?
  phrasing_ops: 15
  slug: ludo-ai-projects-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Retrieve previously generated assets using request IDs or browse recent API-generated content.
  name: Ludo.ai Results API
  phrasing_intents:
  - id: getImageResults
    intent: List generated images
    question: Where do I get the images my generation request produced?
  - id: getSpriteResults
    intent: List generated spritesheets
    question: Which spritesheets did my generation request produce?
  - id: getVideoResults
    intent: List generated videos
    question: Where are the videos my generation request made?
  - id: getAudioResults
    intent: List generated audio files
    question: Which audio files came back from my generation request?
  - id: get3DModelResults
    intent: List generated 3D models
    question: What 3D models did my generation request return?
  phrasing_ops: 5
  slug: ludo-ai-results-api
- baseURL: https://mcp.ludo.ai/mcp
  baseurl_source: declared
  description: The Team API from Ludo.ai, for team.
  name: Ludo.ai Team API
  phrasing_intents:
  - id: addTeam
    intent: Create a new team
    question: How do I create a new team?
  - id: getTeams
    intent: List the teams I belong to
    question: Which teams am I a member of?
  - id: updateTeam
    intent: Rename a team
    question: Can I rename a team I own?
  - id: joinTeam
    intent: Join a team
    question: How do I join a team?
  - id: inviteToTeam
    intent: Invite someone to a team
    question: How do I invite a teammate to a team?
  - id: removeInvite
    intent: Withdraw a team invitation
    question: How do I withdraw an invitation I sent to a team?
  - id: getTeamUsers
    intent: List the members of a team
    question: Who are the members of a team?
  - id: removeTeamUser
    intent: Remove a user from a team
    question: How do I remove someone from a team?
  phrasing_ops: 13
  slug: ludo-ai-team-api
- baseURL: https://api.ludo.ai/api
  baseurl_source: declared
  description: Generate short videos from images with motion prompts, suitable for cinematics, trailers, and dynamic backgrounds.
  name: Ludo.ai Video API
  phrasing_intents:
  - id: createVideo
    intent: Generate a short video from an image
    question: How do I turn a still image into a short animated video?
  phrasing_ops: 1
  slug: ludo-ai-video-api
artifact_total: 74
collections:
- collection_type: open
  name: Ludo.ai REST 3D Models API
  slug: open-ludo-ai-3d-models-api
- collection_type: open
  name: Ludo.ai REST 3D Models Animation API
  slug: open-ludo-ai-animation-api
- collection_type: open
  name: Ludo.ai REST 3D Models Audio API
  slug: open-ludo-ai-audio-api
- collection_type: open
  name: Ludo.ai REST 3D Models Images API
  slug: open-ludo-ai-images-api
- collection_type: open
  name: Ludo.ai REST API
  slug: open-ludo-ai-rest-api
- collection_type: open
  name: Ludo.ai REST 3D Models Results API
  slug: open-ludo-ai-results-api
- collection_type: open
  name: Ludo.ai REST 3D Models Video API
  slug: open-ludo-ai-video-api
common:
- group: design
  href: https://artifacts.apis.io/ludo-ai/conventions/ludo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ludo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/conventions/ludo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ludo-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ludo-ai/lifecycle/ludo-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ludo-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/lifecycle/ludo-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ludo-ai-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ludo-ai/integrations/ludo-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ludo-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ludo-ai/capabilities/ludo-ai-capability-edges.yml
  title: Ludo.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/ludo-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ludo-ai/security/ludo-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ludo-ai-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/ludo-ai/mcp/ludo-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ludo-ai-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/ludo-ai/security/ludo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ludo-ai-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ludo-ai/finops/ludo-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/ludo-ai-finops.yml
- group: operate
  href: https://artifacts.apis.io/ludo-ai/rate-limits/ludo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ludo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ludo-ai/plans/ludo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ludo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/rules/ludo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ludo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/rules/ludo-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ludo-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/vocabulary/ludo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ludo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ludo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/data-model/ludo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ludo-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/ludo-ai/cli/ludo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/ludo-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/ludo-ai/changelog/ludo-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ludo-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/errors/ludo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ludo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ludo-ai/conformance/ludo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ludo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ludo-ai/llms/ludo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ludo-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/ludo-ai/well-known/ludo-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ludo-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/ludo-ai/well-known/ludo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ludo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ludo-ai/hosts/ludo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ludo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ludo-ai/vendors/ludo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ludo-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/ludo-ai/packages/ludo-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/ludo-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/ludo-ai/packages/ludo-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ludo-ai-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ludo.ai/privacy-policies
- group: commercial
  title: ''
  type: Pricing
  url: https://ludo.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://ludo.ai/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://api.ludo.ai/api-documentation
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.ludo.ai/api-documentation/openapi.json
- group: agent
  href: https://artifacts.apis.io/ludo-ai/agentic-access/ludo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ludo-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ludo-ai/security/ludo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ludo-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ludo-ai/authentication/ludo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ludo-ai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ludoai
- group: design
  href: https://artifacts.apis.io/ludo-ai/json-ld/ludo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ludo-ai-context.jsonld
- group: docs
  href: https://artifacts.apis.io/ludo-ai/json-schema/ludo-ai-game-asset-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ludo-ai-game-asset-schema.json
- group: company
  title: ''
  type: Website
  url: https://ludo.ai/
- group: start
  title: ''
  type: Portal
  url: https://ludo.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://ludo.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://ludo.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ludo-AI
- group: start
  title: ''
  type: Login
  url: https://app.ludo.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://ludo.ai/developers/api
- group: operate
  title: ''
  type: Support
  url: https://ludo.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ludo.ai/terms-of-service
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://ludo.ai/developers/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ludo-ai/ludo-cli
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ludo.ai/.well-known/agent-skills/index.json
created: '2026-03-24'
description: Ludo.ai is a game design platform that uses artificial intelligence to help developers generate production-ready game assets including images, sprite sheets, 3D models, audio, animations, and short videos. Ludo exposes its asset generation suite through a REST API, an MCP server for AI coding agents such as Claude Code and Cursor, a CLI, and a Unity plugin, letting developers trigger asset creation from their editor, a terminal, or a hosted application.
finops:
- has_sources: true
  method: derived
  name: Ludo.ai Finops
  primary_unit: ''
  service_category: ''
  slug: ludo-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ludo-ai.png
json_schemas:
- name: AnimateSpriteKeyframesPayload
  property_count: 21
  slug: ludo-ai-animate-sprite-keyframes-payload
- name: AnimateSpritePayload
  property_count: 20
  slug: ludo-ai-animate-sprite-payload
- name: AudioResponse
  property_count: 2
  slug: ludo-ai-audio-response
- name: AudioResultsResponse
  property_count: 1
  slug: ludo-ai-audio-results-response
- name: CreateImageRequest
  property_count: 7
  slug: ludo-ai-create-image-request
- name: CreateMusicRequest
  property_count: 3
  slug: ludo-ai-create-music-request
- name: CreateSoundEffectRequest
  property_count: 3
  slug: ludo-ai-create-sound-effect-request
- name: CreateSpeechPresetRequest
  property_count: 5
  slug: ludo-ai-create-speech-preset-request
- name: CreateSpeechRequest
  property_count: 3
  slug: ludo-ai-create-speech-request
- name: CreateVideoRequest
  property_count: 6
  slug: ludo-ai-create-video-request
- name: CreateVoiceRequest
  property_count: 4
  slug: ludo-ai-create-voice-request
- name: EditImageRequest
  property_count: 5
  slug: ludo-ai-edit-image-request
- name: EditSpritesheetPayloadPublic
  property_count: 15
  slug: ludo-ai-edit-spritesheet-payload-public
- name: Ludo.ai Game Asset
  property_count: 10
  slug: ludo-ai-game-asset
- name: GenerateImagePayload
  property_count: 9
  slug: ludo-ai-generate-image-payload
- name: GeneratePoseRequest
  property_count: 5
  slug: ludo-ai-generate-pose-request
- name: GenerateVideoPayloadPublic
  property_count: 8
  slug: ludo-ai-generate-video-payload-public
- name: GenerateWithStyleRequest
  property_count: 5
  slug: ludo-ai-generate-with-style-request
- name: ImageResponse
  property_count: 2
  slug: ludo-ai-image-response
- name: ImageResultsResponse
  property_count: 1
  slug: ludo-ai-image-results-response
- name: Model3DResultsResponse
  property_count: 1
  slug: ludo-ai-model3-dresults-response
- name: PoseResponse
  property_count: 2
  slug: ludo-ai-pose-response
- name: SpriteResultsResponse
  property_count: 1
  slug: ludo-ai-sprite-results-response
- name: TransferMotionPayload
  property_count: 21
  slug: ludo-ai-transfer-motion-payload
- name: VideoResponse
  property_count: 2
  slug: ludo-ai-video-response
- name: VideoResultsResponse
  property_count: 1
  slug: ludo-ai-video-results-response
jsonld:
- class_count: 0
  name: Ludo Ai Context
  property_count: 7
  slug: ludo-ai-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-11-25'
name: Ludo.ai
nav: Providers
network: true
overview: 'Ludo.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Audio API, Images API, Spritesheets API, and 23 more. Tagged areas include Artificial Intelligence, Asset Generation, Game Design, Game Development, and Game Asset Generation.


  The Ludo.ai catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ludo.ai''s developer surface includes CLI, changelog, pricing, API reference, authentication, developer portal, documentation, and 44 more developer resources.'
plans:
- name: Ludo.ai Plans Pricing
  plan_count: 4
  slug: ludo-ai-plans-pricing
- name: Ludo.ai Price Estimates
  plan_count: 0
  slug: ludo-ai-price-estimates
random_paper: 3
rate_limits:
- limit_count: 5
  name: Ludo.ai Rate Limits
  slug: ludo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Ludo.ai — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: ludo-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Ludo.ai API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: ludo-ai-rules
score:
  band: strong
  composite: 65.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.69
  coverage:
    artifact_dirs: 41
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 64.3
  previous_composite: 65.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 12.5
      derived: 0
      marker_coverage: 50.0
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/ludo-ai/ludo-ai-2026-06-20T184746.png
security:
- kind: authentication
  name: Ludo.ai Authentication
  slug: ludo-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ludo.ai Domain Security
  slug: ludo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ludo.ai Vulnerability Disclosure
  slug: ludo-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: ludo-ai-animate-sprite
  slug: ludo-ai-animate-sprite
  url: https://artifacts.apis.io/ludo-ai/skills/ludo-ai-animate-sprite.md
- name: ludo-ai-create-and-fetch-video
  slug: ludo-ai-create-and-fetch-video
  url: https://artifacts.apis.io/ludo-ai/skills/ludo-ai-create-and-fetch-video.md
- name: ludo-ai-generate-and-edit-image
  slug: ludo-ai-generate-and-edit-image
  url: https://artifacts.apis.io/ludo-ai/skills/ludo-ai-generate-and-edit-image.md
slug: ludo-ai
tags:
- Artificial Intelligence
- Asset Generation
- Game Design
- Game Development
- Game Asset Generation
- AI Art
- Sprite Sheets
- MCP
- CLI
website: https://ludo.ai/
---
