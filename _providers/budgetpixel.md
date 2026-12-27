---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: full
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party hosted remote Model Context Protocol server (streamable HTTP, protocol 2025-06-18) giving agents 12 tools to generate images, video, music and sound effects on the signed-in account, upsca
  name: BudgetPixel MCP Server
  slug: budgetpixel-mcp-server
- description: Read-only MCP server hosted on the BudgetPixel documentation site (Mintlify) giving agents two tools -- full-text documentation search and a sandboxed read-only filesystem query over the docs pages an
  name: BudgetPixel Docs Search MCP Server
  slug: budgetpixel-docs-search-mcp-server
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Account and credit balance
  name: BudgetPixel Account API
  phrasing_intents:
  - id: getCredits
    intent: Check my credit balance
    question: How many credits do I have left on my BudgetPixel account?
  phrasing_ops: 1
  slug: budgetpixel-account-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Alibaba API from BudgetPixel — 12 operation(s) for alibaba.
  name: BudgetPixel Alibaba API
  phrasing_intents:
  - id: createImage_qwen_image
    intent: Generate an image with Qwen-Image
    question: Can I generate a complex text-rendering image with Qwen-Image?
  - id: createImage_qwen_image_2_0
    intent: Generate an image with Qwen Image 2.0
    question: Can Qwen Image 2.0 edit an image from reference images?
  - id: createImage_qwen_image_2_0_pro
    intent: Generate an image with Qwen Image 2.0 Pro
    question: How do I generate an image with Qwen Image 2.0 Pro and keep the text on it readable?
  - id: createImage_qwen_image_3_0
    intent: Generate an image with Qwen Image 3.0
    question: Can Qwen Image 3.0 fuse up to three reference images?
  - id: createImage_qwen_image_3_0_pro
    intent: Generate an image with Qwen Image 3.0 Pro
    question: Can I get photorealistic infographics from Qwen Image 3.0 Pro?
  - id: createImage_wan_2_7
    intent: Generate an image with Wan 2.7
    question: Can Wan 2.7 generate an image from up to nine reference images?
  - id: createImage_wan_2_7_pro
    intent: Generate an image with Wan 2.7 Pro
    question: How do I generate a 4K image with Wan 2.7 Pro and enable thinking mode for prompts?
  - id: createImage_z_image_turbo
    intent: Generate an image with Z-Image-Turbo
    question: Is there an ultra-fast 6B-parameter image model with only nine inference steps?
  phrasing_ops: 12
  slug: budgetpixel-alibaba-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Music and sound-effect job status
  name: BudgetPixel Audios API
  phrasing_intents:
  - id: getAudio
    intent: Check a music or sound effect job
    question: Has my generated track finished?
  phrasing_ops: 1
  slug: budgetpixel-audios-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: FLUX image models
  name: BudgetPixel Black Forest Labs API
  phrasing_intents:
  - id: createImage_flux_1_1_pro
    intent: Generate an image with FLUX 1.1 Pro
    question: How do I generate a high-quality image with FLUX 1.1 Pro?
  - id: createImage_flux_2_dev
    intent: Edit an image with FLUX 2 Dev
    question: Can I edit an image with FLUX 2 Dev using up to four reference images?
  - id: createImage_flux_2_klein
    intent: Generate a sub-second image with FLUX 2 Klein
    question: How do I get a sub-second image with FLUX 2 Klein?
  - id: createImage_flux_2_pro
    intent: Generate a premium-quality image with FLUX 2 Pro
    question: How do I generate a premium-quality image with FLUX 2 Pro?
  - id: createImage_flux_3_image
    intent: Generate a 4K image with FLUX 3
    question: How do I generate a 4K image with FLUX 3?
  - id: createImage_flux_3_image_klein
    intent: Generate images with FLUX 3 Klein
    question: Can I generate a 4K image of a cyberpunk city with FLUX 3 Klein?
  - id: createVideo_flux_3_video
    intent: Generate a video with FLUX 3 Video
    question: How do I generate a video with FLUX 3 Video?
  phrasing_ops: 7
  slug: budgetpixel-black-forest-labs-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: SeeDream image models
  name: BudgetPixel Bytedance API
  phrasing_intents:
  - id: createImage_seedream_4_5
    intent: Generate an image with SeeDream 4.5
    question: Can I generate an image with SeeDream 4.5 from a text prompt and reference images?
  - id: createImage_seedream_5_0_flash
    intent: Generate an image with SeeDream 5.0 Flash
    question: How fast is SeeDream 5.0 Flash at generating images?
  - id: createImage_seedream_5_0_lite
    intent: Generate images with SeeDream 5.0 Lite
    question: Can SeeDream 5.0 Lite generate a sequence of related images from one prompt?
  - id: createImage_seedream_5_0_pro
    intent: Edit an image with SeeDream 5.0 Pro
    question: Can SeeDream 5.0 Pro edit an image with full layer control?
  phrasing_ops: 4
  slug: budgetpixel-bytedance-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: SeeDance video models
  name: BudgetPixel ByteDance (SeeDance) API
  phrasing_intents:
  - id: createVideo_seedance_2_0
    intent: Generate a video with SeeDance 2.0
    question: How do I generate a video from text with SeeDance 2.0?
  - id: createVideo_seedance_2_0_fast
    intent: Generate a video with SeeDance 2.0 Fast
    question: Can I generate a cheaper, lower-latency SeeDance 2.0 Fast video from a text prompt?
  - id: createVideo_seedance_2_0_mini
    intent: Generate a video with SeeDance 2.0 Mini
    question: Can I get a SeeDance 2.0 Mini video from an image?
  - id: createVideo_seedance_2_5
    intent: Generate a multimodal video with SeeDance 2.5
    question: Can I mix up to 15 reference images and 5 reference videos into one SeeDance 2.5 video?
  - id: createVideo_seedance_1_5_pro
    intent: Generate a video with SeeDance 1.5 Pro
    question: Can SeeDance 1.5 Pro generate a video from an image and an end frame?
  phrasing_ops: 5
  slug: budgetpixel-bytedance-seedance-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Content classification — music genre detection
  name: BudgetPixel Classification API
  phrasing_intents:
  - id: classifyMusicGenre
    intent: Classify a song's music genre
    question: How do I classify a song's genre with BudgetPixel?
  phrasing_ops: 1
  slug: budgetpixel-classification-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Format conversion for images, video, and audio
  name: BudgetPixel Conversions API
  phrasing_intents:
  - id: convertAudio
    intent: Convert an audio file to another format
    question: How do I turn an MP3 into WAV or OGG with BudgetPixel?
  - id: convertImage
    intent: Convert an image to another format
    question: How do I turn a webp image into jpg or png?
  - id: convertVideo
    intent: Convert a video or animated GIF to another format
    question: Can I turn a webm video into mp4 or mov?
  phrasing_ops: 3
  slug: budgetpixel-conversions-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Google API from BudgetPixel — 3 operation(s) for google.
  name: BudgetPixel Google API
  phrasing_intents:
  - id: createImage_nano_banana_2
    intent: Generate an image with Nano Banana 2
    question: How do I generate an image with the Nano Banana 2 model?
  - id: createImage_nano_banana_2_lite
    intent: Generate image with Nano Banana 2 Lite
    question: How quickly can I generate an image with Nano Banana 2 Lite?
  - id: createImage_nano_banana_2_1
    intent: Generate image with Nano Banana 2.1
    question: Can I ground a Nano Banana 2.1 image in Google Search results?
  - id: createImage_nano_banana_pro
    intent: Generate an image with Nano Banana Pro
    question: How do I generate a professional-quality image with advanced reasoning and precise editing?
  phrasing_ops: 4
  slug: budgetpixel-google-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Image job status
  name: BudgetPixel Images API
  phrasing_intents:
  - id: getImage
    intent: Check an image generation job
    question: Has my image generation finished?
  phrasing_ops: 1
  slug: budgetpixel-images-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Kuaishou Kling video models
  name: BudgetPixel Kling API
  phrasing_intents:
  - id: createImage_kling_v3
    intent: Generate an image with Kling v3
    question: Can I generate a single image with Kling v3 using a prompt?
  - id: createImage_kling_v3_omni
    intent: Edit or compose images with Kling v3 Omni
    question: Can I edit an image or compose several reference images with Kling v3 Omni?
  - id: createVideo_kling_3_0_turbo
    intent: Generate a video with Kling 3.0 Turbo
    question: Can I generate a fast video with Kling 3.0 Turbo that includes audio?
  - id: createVideo_kling_v2_6_pro
    intent: Generate a video with Kling v2.6 Pro
    question: Can I generate a video with Kling v2.6 Pro that interpolates between a start and end frame?
  - id: createVideo_kling_v3_omni_video
    intent: Generate a video with Kling V3 Omni
    question: Can I generate a video from several reference images with Kling V3 Omni?
  - id: createVideo_kling_v3_0_4k
    intent: Generate a video at native 4K with Kling 3.0
    question: Can I generate a 4K video with Kling 3.0 at native resolution?
  - id: createVideo_kling_v3_0_pro
    intent: Generate a 1080p video with Kling 3.0 Pro
    question: Can I generate a 1080p video with Kling 3.0 Pro?
  - id: createVideo_kling_v3_0_standard
    intent: Generate a video with Kling 3.0 Standard
    question: How do I generate a short video from a text prompt with Kling 3.0?
  phrasing_ops: 8
  slug: budgetpixel-kling-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Lip Sync API from BudgetPixel — 3 operation(s) for lip sync.
  name: BudgetPixel Lip Sync API
  phrasing_intents:
  - id: getLipSyncJob
    intent: Check a lip sync job's status
    question: Has my lip-sync video finished generating?
  - id: createLipSync_omni_human_1_5
    intent: Lip sync an image with OmniHuman 1.5
    question: Can I make a photo of a person move its lips to match a speech clip with OmniHuman 1.5?
  - id: createLipSync_omni_human_2_0
    intent: Lip sync an image with OmniHuman 2.0
    question: Can OmniHuman 2.0 add camera movement to a lip-synced avatar?
  - id: createLipSync_p_video_avatar
    intent: Lip sync a talking avatar from an image
    question: Can I make a single talking avatar from one image and a speech clip?
  phrasing_ops: 4
  slug: budgetpixel-lip-sync-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Discover available models and pricing
  name: BudgetPixel Models API
  phrasing_intents:
  - id: estimateCost
    intent: Estimate the credit cost of a generation request
    question: How many credits will a generation request cost before I run it?
  - id: listModels
    intent: List available generation models and pricing
    question: Which image and video models can I generate with?
  phrasing_ops: 2
  slug: budgetpixel-models-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Content moderation — NSFW rating and CSAM detection
  name: BudgetPixel Moderation API
  phrasing_intents:
  - id: moderateCSAM
    intent: Check content for child sexual abuse material
    question: Is this image or video child sexual abuse material?
  - id: moderateNSFW
    intent: Rate content NSFW level
    question: How do I rate a video on the 4-level NSFW scale?
  phrasing_ops: 2
  slug: budgetpixel-moderation-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Motion Control API from BudgetPixel — 3 operation(s) for motion control.
  name: BudgetPixel Motion Control API
  phrasing_intents:
  - id: getMotionControlJob
    intent: Check a motion control job
    question: Has my animated video finished generating?
  - id: createMotion_dreamactor_m2_0
    intent: Animate an image with DreamActor M2.0
    question: Can I make a person in a photo move and speak like a video?
  - id: createMotion_kling_3_motion_control_std
    intent: Animate an image with Kling 3.0 Motion Control
    question: Can I transfer a reference video's motion onto a character image?
  phrasing_ops: 3
  slug: budgetpixel-motion-control-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Music generation models
  name: BudgetPixel Music API
  phrasing_intents:
  - id: createAudio_lyria_3
    intent: Generate high-fidelity music from a prompt with Lyria 3
    question: Can I generate a high-fidelity track with Lyria 3 from just a text prompt?
  - id: createAudio_mureka_v9
    intent: Generate a song with vocals or instrumental from lyrics
    question: Can I have Mureka V9 sing my exact lyrics with a preferred vocal gender?
  - id: createAudio_music_2_6
    intent: Generate a full-length song with Music 2.6
    question: Can Music 2.6 write lyrics from a style prompt and generate a full song?
  - id: createAudio_music_3_0
    intent: Generate a full-length song with Music 3.0
    question: Can Music 3.0 write lyrics from a prompt and generate a full song?
  - id: createAudio_sonilo_music
    intent: Generate a licensed soundtrack of a set length
    question: Can I get a Sonilo Music track of exactly 30 seconds for a video?
  - id: createAudio_sonilo_video_music
    intent: Score a video with a soundtrack
    question: Can Sonilo Video Music score my video clip with a soundtrack that matches its pacing?
  phrasing_ops: 6
  slug: budgetpixel-music-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The OpenAI API from BudgetPixel — 1 operation(s) for openai.
  name: BudgetPixel Open AI API
  phrasing_intents:
  - id: createImage_gpt_image_2
    intent: Generate an image with GPT-Image-2
    question: Can I generate an image with the next-gen GPT-Image-2 model?
  - id: createImage_gpt_image_2_5_flare
    intent: Generate an image with GPT Image 2.5 Flare
    question: Is there a fast GPT Image model for everyday generation?
  - id: createImage_gpt_image_2_5_sunburst
    intent: Generate an image with GPT Image 2.5 Sunburst
    question: Can I get the most capable GPT Image model for premium work?
  phrasing_ops: 3
  slug: budgetpixel-openai-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Pruna AI API from BudgetPixel — 3 operation(s) for pruna ai.
  name: BudgetPixel Pruna AI API
  phrasing_intents:
  - id: createImage_p_image
    intent: Generate a 1-megapixel image with P-Image
    question: Can I generate a 1-megapixel image from a text prompt with P-Image?
  - id: createImage_p_image_edit
    intent: Edit or compose images with P-Image Edit
    question: Can I edit several reference images together with P-Image Edit?
  - id: createVideo_p_video
    intent: Generate a video with P-Video
    question: Can I generate a video from a text prompt with P-Video?
  - id: createVideo_p_video_2_pro
    intent: Generate a video with P-Video 2 Pro
    question: Can I generate a video with P-Video 2 Pro at a specific length and resolution?
  phrasing_ops: 4
  slug: budgetpixel-pruna-ai-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Publish posts to your BudgetPixel feed
  name: BudgetPixel Social API
  phrasing_intents:
  - id: createPost
    intent: Publish a post to my feed
    question: How do I post an image or video to my public BudgetPixel feed?
  - id: listThemes
    intent: List live clan themes I can post to
    question: Which clan themes am I allowed to enter with a post?
  phrasing_ops: 2
  slug: budgetpixel-social-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Text-to-sound-effect models (priced per second)
  name: BudgetPixel Sound Effects API
  phrasing_intents:
  - id: createAudio_sonilo_sfx
    intent: Generate a Foley or ambient sound effect from text
    question: How do I create a Foley sound effect from a description?
  - id: createAudio_sonilo_video_sfx
    intent: Sync sound effects to a video
    question: Can I add Foley and ambience sounds that match the action in a video?
  phrasing_ops: 2
  slug: budgetpixel-sound-effects-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Upload input media for image/video generation
  name: BudgetPixel Uploads API
  phrasing_intents:
  - id: uploadMedia
    intent: Upload a file to use as input for generation
    question: How do I upload an image or video to use as input for a generation?
  phrasing_ops: 1
  slug: budgetpixel-uploads-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Upscaling API from BudgetPixel — 5 operation(s) for upscaling.
  name: BudgetPixel Upscaling API
  phrasing_intents:
  - id: getUpscaleJob
    intent: Check an image upscaling job
    question: Has my image upscaling job finished?
  - id: createUpscale_clarity_upscaler
    intent: Upscale an image with Clarity Upscaler
    question: Can I get a more detailed version of a photo with creative upscaling?
  - id: createUpscale_p_image_upscale
    intent: Upscale an image with P-Image Upscale
    question: Can I get a fast, high-resolution image upscaling result?
  - id: getVideoUpscaleJob
    intent: Check a video upscale job
    question: Has my upscalled video finished?
  - id: createVideoUpscale_flux_3_video_upscale
    intent: Upscale a video with FLUX 3 Video Upscale
    question: Can I upscale a video with FLUX 3 to 3x its frame size?
  - id: createVideoUpscale_topazlabs_video_upscale
    intent: Upscale a video with Topaz Labs Video Upscale
    question: Can I upscale a video to 4K at 60 fps with Topaz Labs?
  phrasing_ops: 6
  slug: budgetpixel-upscaling-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Video job status
  name: BudgetPixel Videos API
  phrasing_intents:
  - id: getVideo
    intent: Check a video generation job
    question: Has my video finished generating?
  phrasing_ops: 1
  slug: budgetpixel-videos-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The xAI API from BudgetPixel — 2 operation(s) for xai.
  name: BudgetPixel X AI API
  phrasing_intents:
  - id: createImage_grok_imagine_image
    intent: Generate an image with Grok Imagine
    question: How do I generate an image with Grok Imagine from a text prompt?
  - id: createImage_grok_imagine_image_2
    intent: Generate an image with Grok Imagine 2.0
    question: Can I edit an existing image into an ad or UI mockup with Grok Imagine 2.0?
  phrasing_ops: 2
  slug: budgetpixel-xai-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Image-to-3D models — a picture in, a textured 3D model (GLB, plus FBX/USDZ/STL on Meshy) out
  name: BudgetPixel 3D Models API
  phrasing_intents:
  - id: get3DModel
    intent: Check a 3D model job
    question: Has my 3D model finished generating?
  - id: create3DModel_meshy_7_1
    intent: Generate a 3D model with Meshy 7.1
    question: How do I turn a photo into a rigged 3D character with Meshy 7.1?
  - id: create3DModel_tripo_h3_1
    intent: Generate a 3D model with Tripo H3.1
    question: How do I get a photorealistic 3D model with PBR materials from Tripo H3.1?
  phrasing_ops: 3
  slug: budgetpixel-3d-models-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Turn a video into a depth map video to guide other video models with its structure and motion
  name: BudgetPixel Depth Maps API
  phrasing_intents:
  - id: getDepthMapJob
    intent: Check a depth map video job
    question: Has my depth map video finished generating?
  - id: createDepthMap_video_depth_anything
    intent: Make a depth map video from a video
    question: How do I turn a video into a depth map video for a video model?
  phrasing_ops: 2
  slug: budgetpixel-depth-maps-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Meta API from BudgetPixel — 1 operation(s) for meta.
  name: BudgetPixel Meta API
  phrasing_intents:
  - id: createImage_muse_image_1_0
    intent: Generate an image with Muse Image 1.0
    question: Can Muse Image 1.0 search the web and run code to generate charts and text layouts?
  phrasing_ops: 1
  slug: budgetpixel-meta-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Search the free stock image library — available on every plan, including Free
  name: BudgetPixel Stock Images API
  phrasing_intents:
  - id: searchStockImages
    intent: Search the free stock image library
    question: Can I browse the free stock images on budgetpixel.com through the API?
  phrasing_ops: 1
  slug: budgetpixel-stock-images-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Search the free background music library — available on every plan, including Free
  name: BudgetPixel Stock Music API
  phrasing_intents:
  - id: searchStockMusic
    intent: Search the free stock music library
    question: Can I find lofi music for a study video?
  phrasing_ops: 1
  slug: budgetpixel-stock-music-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: Search the free sound effect library — available on every plan, including Free
  name: BudgetPixel Stock Sound Effects API
  phrasing_intents:
  - id: searchStockSoundEffects
    intent: Search the free sound effect library
    question: Can I find a free whoosh or impact sound for a game UI?
  phrasing_ops: 1
  slug: budgetpixel-stock-sound-effects-api
- baseURL: https://api.budgetpixel.com/v1
  baseurl_source: declared
  description: The Mini Max API from BudgetPixel — 2 operation(s) for mini max.
  name: BudgetPixel Mini Max API
  phrasing_intents:
  - id: createVideo_minimax_h3
    intent: Generate a 2K video with MiniMax H3
    question: Can I generate a 2K video from a text prompt with MiniMax H3?
  - id: createVideo_minimax_h3_max
    intent: Generate a video with MiniMax H3 Max
    question: Can I generate a video with MiniMax H3 Max that extends an existing clip?
  phrasing_ops: 2
  slug: budgetpixel-mini-max-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/budgetpixel/capabilities/budgetpixel-capability-edges.yml
  title: BudgetPixel Business Capability Map
  type: CapabilityMap
  url: capabilities/budgetpixel-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.budgetpixel.com/
- group: commercial
  title: MIT
  type: License
  url: https://github.com/budgetpixel-ai/budgetpixel-mcp/blob/main/LICENSE
- group: start
  title: ''
  type: DeveloperPortal
  url: https://budgetpixel.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.budgetpixel.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.budgetpixel.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.budgetpixel.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://budgetpixel.com/pricing
- group: commercial
  href: https://artifacts.apis.io/budgetpixel/plans/budgetpixel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/budgetpixel-plans-pricing.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://budgetpixel.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://budgetpixel.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://budgetpixel.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://budgetpixel.com/faq
- group: operate
  title: ''
  type: Community
  url: https://discord.gg/tDbT2RDmkw
- group: company
  title: ''
  type: Blog
  url: https://budgetpixel.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/budgetpixel-ai
- group: agent
  href: https://artifacts.apis.io/budgetpixel/mcp/budgetpixel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/budgetpixel-mcp.yml
- group: build
  href: https://artifacts.apis.io/budgetpixel/mcp/budgetpixel-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/budgetpixel-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/budgetpixel/a2a/budgetpixel-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/budgetpixel-a2a.yml
- group: agent
  href: https://artifacts.apis.io/budgetpixel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/budgetpixel/llms/budgetpixel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/budgetpixel-llms.txt
- group: agent
  href: https://artifacts.apis.io/budgetpixel/well-known/budgetpixel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/budgetpixel-well-known.yml
- group: auth
  href: https://artifacts.apis.io/budgetpixel/authentication/budgetpixel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/budgetpixel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/budgetpixel/scopes/budgetpixel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/budgetpixel-scopes.yml
- group: design
  href: https://artifacts.apis.io/budgetpixel/conventions/budgetpixel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/budgetpixel-conventions.yml
- group: design
  href: https://artifacts.apis.io/budgetpixel/errors/budgetpixel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/budgetpixel-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/budgetpixel/rate-limits/budgetpixel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/budgetpixel-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/budgetpixel/lifecycle/budgetpixel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/budgetpixel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/budgetpixel/conformance/budgetpixel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/budgetpixel-conformance.yml
- group: design
  href: https://artifacts.apis.io/budgetpixel/data-model/budgetpixel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/budgetpixel-data-model.yml
- group: build
  href: https://artifacts.apis.io/budgetpixel/packages/budgetpixel-packages.yml
  title: ''
  type: Packages
  url: packages/budgetpixel-packages.yml
- group: other
  href: https://artifacts.apis.io/budgetpixel/overlays/budgetpixel-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/budgetpixel-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/budgetpixel/security/budgetpixel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/budgetpixel-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/budgetpixel/terms/budgetpixel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/budgetpixel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/budgetpixel/privacy/budgetpixel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/budgetpixel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/budgetpixel/eligibility/budgetpixel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/budgetpixel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/budgetpixel/ai-preferences/budgetpixel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/budgetpixel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/budgetpixel/data-license/budgetpixel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/budgetpixel-data-license.yml
created: '2026-08-28'
description: 'BudgetPixel is an AI creative platform offering credit-based access to 70+ generative media models for image, video, music and sound-effect generation, plus upscaling, lip sync, motion control, format conversion and content moderation. Alongside a free design-studio canvas, LoRA training and a public community feed, it ships a unified developer surface: a 74-operation OpenAPI 3.1 REST API at api.budgetpixel.com/v1 (private beta, bearer bpx_live_* keys, Premium/Pro/Ultra plans) with an asynchronous create-then-poll job model and a POST /v1/cost endpoint that quotes the exact credit charge before you commit; a first-party remote MCP server at mcp.budgetpixel.com/mcp exposing 12 tools over streamable HTTP with OAuth 2.1 + PKCE and Google SSO; an A2A agent card and a published Agent Skill; and llms.txt indexes. One credit balance, one set of conventions, and identical published prices across every surface.'
finops:
- has_sources: true
  method: derived
  name: BudgetPixel Finops
  primary_unit: ''
  service_category: ''
  slug: budgetpixel-finops
  template: true
image: https://budgetpixel.com/logo.png
layout: provider
mcp_servers:
- description: 'PRODUCT MCP, live: 12 tools (generate_image, generate_video, generate_music, generate_sound_effect, upscale_image, upscale_video, check_generation_status, get_credit_balance...). Streamable HTTP with '
  name: BudgetPixel MCP Server
  slug: mcp
- description: Mintlify DOCUMENTATION-SEARCH MCP (search_budget_pixel_api, query_docs_filesystem_budget_pixel_api, submit_feedback) -- not the generation API. Distinct from the product MCP at mcp.budgetpixel.com/mcp
  name: BudgetPixel MCP Server
  slug: mcp-2
modified: '2026-08-28'
name: BudgetPixel
nav: Providers
network: true
overview: 'BudgetPixel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Account API, Alibaba API, Audios API, and 30 more. Tagged areas include Generative AI, AI Image Generation, AI Video Generation, AI Music Generation, and Audio Generation.


  The BudgetPixel catalog on APIs.io includes 1 Spectral governance ruleset.


  BudgetPixel''s developer surface includes documentation, API reference, getting-started guide, pricing, support, engineering blog, authentication, and 31 more developer resources.'
plans:
- name: BudgetPixel Plans Pricing
  plan_count: 6
  slug: budgetpixel-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: BudgetPixel Rate Limits
  slug: budgetpixel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: BudgetPixel API Rules
  rule_count: 64
  severity_counts:
    error: 52
    hint: 0
    info: 4
    warn: 8
  slug: budgetpixel-rules
scopes:
- name: BudgetPixel Scopes
  scope_count: 2
  slug: budgetpixel-scopes
  summary_line: 2 scopes · authorization_code
score:
  band: strong
  composite: 60.2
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
    base: 59.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.18
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 72.4
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.8
      total: 31
    mcp: first-party
    skills: first-party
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
screenshot: https://apis.io/screenshots/budgetpixel/budgetpixel-2026-09-02T144959.png
security:
- kind: authentication
  name: BudgetPixel Authentication
  slug: budgetpixel-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: BudgetPixel Domain Security
  slug: budgetpixel-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: budgetpixel-generate-image
  slug: budgetpixel-generate-image
  url: https://artifacts.apis.io/budgetpixel/skills/budgetpixel-generate-image.md
- name: budgetpixel-generate-video
  slug: budgetpixel-generate-video
  url: https://artifacts.apis.io/budgetpixel/skills/budgetpixel-generate-video.md
- name: Budgetpixel
  slug: budgetpixel-provider-published-skill
  url: https://artifacts.apis.io/budgetpixel/skills/budgetpixel-provider-published-skill.md
slug: budgetpixel
tags:
- Generative AI
- AI Image Generation
- AI Video Generation
- AI Music Generation
- Audio Generation
- Content Moderation
- Creative Tools
- Design
- Agent-Native
- MCP
- MCP Server
- Artificial Intelligence
- Image Models
- Video Models
- Music/Audio Generation
- Generative Media
- llms.txt
- Media Processing
- Image Generation
- Video Generation
- Upscaling
- Credit
- Model Aggregator
- A2A
website: https://www.budgetpixel.com/
---
