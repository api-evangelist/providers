---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
    per_operation_cost_declared: partial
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
- acting_count: 63
  human_in_the_loop: 0
  name: Picsart Agentic Access
  operation_count: 84
  slug: picsart-socialin-agentic-access
  summary_line: 84 operations · 63 acting
api_count: 4
apis:
- baseURL: https://api.picsart.com
  baseurl_source: declared
  description: Run any model in the Picsart catalog (image, video, audio and text/LLM models from Picsart and third-party providers, plus Picsart photo editing) as a workflow on the Picsart API gateway. Call a workf
  name: Picsart API Platform
  slug: picsart-api-platform
- baseURL: https://video-api.picsart.io/v1
  baseurl_source: contract
  description: The Ads API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for ads.
  name: Picsart Legacy Creative Ads API
  phrasing_intents:
  - id: video-encode-ctv
    intent: Convert a video to CTV format
    question: How do I make a video compatible with connected TV?
  phrasing_ops: 1
  slug: picsart-socialin-ads-api
- baseURL: https://video-api.picsart.io/v1
  baseurl_source: contract
  description: The Audio API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for audio.
  name: Picsart Legacy Creative Audio API
  phrasing_intents:
  - id: video-adjust-audio
    intent: Adjust a video's audio volume
    question: How do I raise the volume of a video's audio?
  - id: video-extract-audio
    intent: Extract a video's audio
    question: How do I pull the audio track out of a video?
  phrasing_ops: 2
  slug: picsart-socialin-audio-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Classification API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for classification.
  name: Picsart Legacy Creative Classification API
  phrasing_intents:
  - id: image-segmentation
    intent: Segment an image into classes like hair or clothes
    question: How do I isolate a person's hair or clothes from a background?
  - id: image-tagging
    intent: Suggest hashtags for an image
    question: What hashtags would describe the content of this image?
  - id: image-describer
    intent: Describe an image in text
    question: How would I describe this image in words?
  - id: image-cars-classifier
    intent: Classify a car image
    question: Which category does this car image belong to, like exterior or engine?
  - id: image-extract-colors
    intent: Extract the key colors from an image
    question: What are the dominant colors in this image?
  phrasing_ops: 5
  slug: picsart-socialin-classification-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Content Generation API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for content generation.
  name: Picsart Legacy Creative Content Generation API
  phrasing_intents:
  - id: image-generate-texture
    intent: Generate a background texture pattern (deprecated name)
    question: Can I still use the old texture generator endpoint to make background patterns?
  - id: image-generate-pattern
    intent: Generate a background texture pattern
    question: Can I create a seamless background pattern from a photo?
  phrasing_ops: 2
  slug: picsart-socialin-content-generation-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Conversion API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for conversion.
  name: Picsart Legacy Creative Conversion API
  phrasing_intents:
  - id: image-vectorize-raster-to-svg
    intent: Convert a raster image to SVG
    question: How do I turn a PNG into a scalable SVG?
  - id: image-design-import
    intent: Import a design file as a Replay file
    question: How do I import an AI or SVG design into Picsart?
  - id: image-design-import-getresult
    intent: Get a design import's result
    question: Has my design import finished?
  phrasing_ops: 3
  slug: picsart-socialin-conversion-api
- baseURL: https://video-api.picsart.io/v1
  baseurl_source: contract
  description: The Edit API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for edit.
  name: Picsart Legacy Creative Edit API
  phrasing_intents:
  - id: video-edit
    intent: Edit a video in one call
    question: Can I apply an effect, adjust brightness and trim a video in a single edit call?
  - id: video-trim
    intent: Trim a video clip
    question: How do I pull a specific segment out of a video by start and end time?
  - id: video-crop
    intent: Crop a video to a size
    question: How do I crop a video to a specific width and height?
  - id: video-concat
    intent: Concatenate videos and images
    question: Can I combine several clips and images into one slideshow with transitions?
  - id: video-concat-highlights
    intent: Create a highlights video
    question: Can I pick highlight segments and stitch them into one highlights video?
  - id: video-fit
    intent: Fit a video to a ratio or size
    question: How do I resize a video to a specific aspect ratio without cropping?
  phrasing_ops: 6
  slug: picsart-socialin-edit-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Editing API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for editing.
  name: Picsart Legacy Creative Editing API
  phrasing_intents:
  - id: image-edit
    intent: Resize, crop and rotate an image
    question: How do I resize an image to a specific width and height?
  - id: image-smart-crop
    intent: Crop an image around a detected segment
    question: How do I crop an image so the hat or boots stay in the frame?
  - id: image-blend
    intent: Overlay one image on top of another
    question: How do I add a watermark or logo on top of an image?
  - id: image-zoom
    intent: Zoom an image by a scale factor
    question: How do I zoom an image by a factor of 1.5 or 2?
  phrasing_ops: 4
  slug: picsart-socialin-editing-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Effects API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for effects.
  name: Picsart Legacy Creative Effects API
  phrasing_intents:
  - id: image-list-effect-names
    intent: List image effects
    question: What image effects can I apply to a photo?
  - id: image-apply-effect
    intent: Apply an image effect
    question: How do I apply a vintage effect to a photo?
  - id: image-create-effect-previews
    intent: Preview several image effects
    question: Can I see thumbnails of up to ten effects on my image?
  - id: image-apply-laser-engraving-effect
    intent: Apply a laser engraving effect to a sticker
    question: Can I make a sticker look like it was engraved with a laser?
  - id: image-list-ai-effect-names
    intent: List AI image effects
    question: Which AI effects are available for images?
  - id: image-apply-ai-effect
    intent: Apply an AI image effect
    question: How do I apply an AI effect like winterblues to a photo?
  - id: image-adjust
    intent: Adjust image brightness, contrast and more
    question: How do I brighten or darken a photo?
  - id: image-selective-blur
    intent: Blur a segment of an image
    question: How do I blur just the background of a photo?
  phrasing_ops: 12
  slug: picsart-socialin-effects-api
- baseURL: https://genai-api.picsart.io/v1
  baseurl_source: contract
  description: The Image2Image / Inpainting API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for image2image / inpainting.
  name: Picsart Legacy Creative Image2Image / Inpainting API
  phrasing_intents:
  - id: genai-image-edit
    intent: Edit an image with a text prompt
    question: How do I change details in an image with a text prompt?
  - id: genai-image-inpainting
    intent: Fill in a masked area of an image
    question: How do I fill in the part of an image I mask out?
  - id: genai-image-outpainting
    intent: Extend an image beyond its borders
    question: How do I extend an image beyond its edges?
  - id: genai-remove-object
    intent: Remove an object from an image
    question: How do I remove an object from a photo with a mask?
  - id: genai-smart-background
    intent: Replace a photo's background with a generated scene
    question: How do I change a photo's background to a generated scene?
  - id: genai-expand-image
    intent: Enlarge an image to a target size
    question: How do I make an image bigger to a specific width and height?
  - id: genai-generate-image-bleed
    intent: Generate bleed around an image for printing
    question: How do I add bleed around an image for print production?
  - id: genai-image-inpainting-getresult
    intent: Get the result of an async image edit
    question: How do I check whether an asynchronous inpainting job finished?
  phrasing_ops: 8
  slug: picsart-socialin-image2image-inpainting-api
- baseURL: https://video-api.picsart.io/v1
  baseurl_source: contract
  description: The Metadata API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for metadata.
  name: Picsart Legacy Creative Metadata API
  phrasing_intents:
  - id: video-metadata
    intent: Analyze a video and return its metadata
    question: How do I get the metadata for a video, like its duration and frame rate?
  - id: video-get-thumbnail
    intent: Extract thumbnails from a video
    question: Can I extract still frames from a video at specific timestamps?
  - id: video-set-thumbnail
    intent: Set a custom thumbnail for a video
    question: How do I replace a video's thumbnail with my own image?
  - id: video-set-thumbnail-getresult
    intent: Get a video with its new thumbnail
    question: How do I retrieve the video once its thumbnail has been updated?
  phrasing_ops: 4
  slug: picsart-socialin-metadata-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Photo enhancement API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for photo enhancement.
  name: Picsart Legacy Creative Photo enhancement API
  phrasing_intents:
  - id: image-upscale
    intent: Upscale an image by a factor
    question: How do I double the resolution of a blurry photo without making it bigger?
  - id: image-ultra-upscale
    intent: Upscale with noise suppression
    question: Can I upscale a noisy photo while reducing the grain?
  - id: image-ultra-upscale-getresult
    intent: Get an Ultra Upscale result
    question: How do I download the upscaled image from an asynchronous Ultra Upscale job?
  - id: image-ultra-enhance
    intent: Enhance an image with high-frequency detail
    question: Can I get a more detailed, high-frequency version of a low-res photo?
  - id: image-face-enhance
    intent: Enhance a photo's faces
    question: How do I make a blurry old photo of a person's face look clearer?
  phrasing_ops: 5
  slug: picsart-socialin-photo-enhancement-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Remove Background API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for remove background.
  name: Picsart Legacy Creative Remove Background API
  phrasing_intents:
  - id: image-remove-background
    intent: Remove or change a still image's background
    question: How do I cut out a person or object from a photo and put it on a new background?
  - id: video-remove-background
    intent: Remove or replace a video's background
    question: How do I remove the background from a video and replace it with a color or image?
  phrasing_ops: 2
  slug: picsart-socialin-remove-background-api
- baseURL: https://vd-api.picsart.io/v1
  baseurl_source: contract
  description: The Replay API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for replay.
  name: Picsart Legacy Creative Replay API
  phrasing_intents:
  - id: vd-export-replay
    intent: Export a replay as a PDF
    question: How do I export a replay as a print-ready PDF?
  - id: vd-export-replay-getresult
    intent: Get a replay export result
    question: Where do I download the PDF after exporting a replay?
  phrasing_ops: 2
  slug: picsart-socialin-replay-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Surfacemap API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for surfacemap.
  name: Picsart Legacy Creative Surfacemap API
  phrasing_intents:
  - id: image-surfacemap
    intent: Map a sticker onto an image
    question: How do I print a sticker onto a photo so it follows the surface curves?
  phrasing_ops: 1
  slug: picsart-socialin-surfacemap-api
- baseURL: https://genai-api.picsart.io/v1
  baseurl_source: contract
  description: The Text2Audio API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for text2audio.
  name: Picsart Legacy Creative Text2Audio API
  phrasing_intents:
  - id: genai-text2speech
    intent: Turn text into spoken audio
    question: How do I turn a script into a spoken voiceover?
  - id: genai-text2sound
    intent: Generate music or sound from a prompt
    question: Can I generate a soundtrack or sound effect from a text prompt?
  - id: genai-text2audio-getresult
    intent: Get a generated speech or sound file
    question: How do I download the audio a text-to-speech or text-to-sound call produced?
  phrasing_ops: 3
  slug: picsart-socialin-text2audio-api
- baseURL: https://genai-api.picsart.io/v1
  baseurl_source: contract
  description: The Text2Image API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for text2image.
  name: Picsart Legacy Creative Text2Image API
  phrasing_intents:
  - id: genai-text2image
    intent: Generate an image from a text prompt
    question: How do I turn a text description into a picture?
  - id: genai-text2image-getresult
    intent: Get the generated image from a text-to-image job
    question: Where do I download the image my text-to-image job made?
  - id: genai-text2sticker
    intent: Generate a sticker from a text prompt
    question: How do I make a sticker from a phrase?
  - id: genai-text2sticker-laser-engraving
    intent: Generate a laser-engraved sticker
    question: Can I make a sticker that looks like it was laser engraved?
  - id: genai-text2sticker-getresult
    intent: Get the generated sticker from a sticker job
    question: Where do I download the sticker my sticker job made?
  - id: genai-generate-logo
    intent: Generate logos from a brand name and description
    question: How do I generate a logo for my company from a description?
  - id: genai-generate-logo-getresult
    intent: Get the generated logo from a logo job
    question: Where do I download the logo my logo job made?
  phrasing_ops: 7
  slug: picsart-socialin-text2image-api
- baseURL: https://genai-api.picsart.io/v1
  baseurl_source: contract
  description: The Text2Text API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for text2text.
  name: Picsart Legacy Creative Text2Text API
  phrasing_intents:
  - id: genai-text2text-completions
    intent: Generate text from a prompt
    question: Can I get a social media caption generated from my product description?
  phrasing_ops: 1
  slug: picsart-socialin-text2text-api
- baseURL: https://genai-api.picsart.io/v1
  baseurl_source: contract
  description: The Text2Video & Image2Video API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for text2video & image2video.
  name: Picsart Legacy Creative Text2Video & Image2Video API
  phrasing_intents:
  - id: genai-text2video
    intent: Generate a video from a text prompt
    question: How do I turn a text description into a video with Picsart?
  - id: genai-image2video
    intent: Animate an image into a video
    question: How do I turn a still image into a moving video?
  - id: genai-text2video-getresult
    intent: Get a text-to-video generation result
    question: How do I download the video my text-to-video request produced?
  phrasing_ops: 3
  slug: picsart-socialin-text2video-image2video-api
- baseURL: https://video-api.picsart.io/v1
  baseurl_source: contract
  description: The Transcriptions API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for transcriptions.
  name: Picsart Legacy Creative Transcriptions API
  phrasing_intents:
  - id: video-transcribe-audio
    intent: Transcribe audio or video to text
    question: How do I turn a voice recording into a text transcript?
  - id: video-transcribe-audio-getresult
    intent: Get a transcription result
    question: Where do I download the text transcript after submitting audio?
  phrasing_ops: 2
  slug: picsart-socialin-transcriptions-api
- baseURL: https://genai-api.picsart.io/v1
  baseurl_source: contract
  description: The Utilities API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for utilities.
  name: Picsart Legacy Creative Utilities API
  phrasing_intents:
  - id: genai-credits-balance
    intent: Check my GenAI credits balance
    question: How many GenAI credits do I have left?
  - id: image-upload
    intent: Upload an image for editing
    question: How do I upload an image so I can apply several transformations to it?
  - id: image-getresult
    intent: Get an edited image's result URL
    question: Where do I get the edited image after an image editing transaction?
  - id: video-getresult
    intent: Get a video editing result URL
    question: How do I get the final edited video after a video editing transaction?
  - id: video-getaudioresult
    intent: Get a video's extracted audio
    question: Can I extract the audio from a video editing transaction?
  phrasing_ops: 5
  slug: picsart-socialin-utilities-api
- baseURL: https://vd-api.picsart.io/v1
  baseurl_source: contract
  description: The Variable Data Content API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for variable data content.
  name: Picsart Legacy Creative Variable Data Content API
  phrasing_intents:
  - id: vd-describe-variable-data-content
    intent: Describe the variable data fields in a replay
    question: Which image and text fields does a replay template have?
  - id: vd-export-variable-data-content
    intent: Render a replay for each row of data
    question: How do I generate a personalized video for each row of my customer data?
  - id: vd-export-variable-data-content-getresult
    intent: Get the results of a replay export
    question: Where are the generated files from my replay export?
  phrasing_ops: 3
  slug: picsart-socialin-variable-data-content-api
- baseURL: https://video-api.picsart.io/v1
  baseurl_source: contract
  description: The Video enhancement API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for video enhancement.
  name: Picsart Legacy Creative Video enhancement API
  phrasing_intents:
  - id: video-upscale-fps
    intent: Upscale a video's frame rate to 60 FPS
    question: How do I turn a shaky low-FPS video into a smooth 60 FPS one?
  - id: video-upscale-fps-getresult
    intent: Get an upscaled video's result
    question: Where do I download the upscaled video after the FPS upscaling is done?
  phrasing_ops: 2
  slug: picsart-socialin-video-enhancement-api
- baseURL: https://api.picsart.io/tools/1.0
  baseurl_source: declared
  description: The Watermark API from legacy Picsart Enterprise Creative APIs (pre-API Platform; docs.picsart.io now redirects to the API Platform docs) — for watermark.
  name: Picsart Legacy Creative Watermark API
  phrasing_intents:
  - id: image-add-watermark
    intent: Add a watermark to an image
    question: How do I put my logo on a photo?
  phrasing_ops: 1
  slug: picsart-socialin-watermark-api
artifact_total: 128
collections:
- collection_type: open
  name: Picsart GenAI Ads API
  slug: open-picsart-socialin-ads-api
- collection_type: open
  name: Picsart GenAI Ads Audio API
  slug: open-picsart-socialin-audio-api
- collection_type: open
  name: Picsart GenAI Ads Classification API
  slug: open-picsart-socialin-classification-api
- collection_type: open
  name: Picsart GenAI Ads Content Generation API
  slug: open-picsart-socialin-content-generation-api
- collection_type: open
  name: Picsart GenAI Ads Conversion API
  slug: open-picsart-socialin-conversion-api
- collection_type: open
  name: Picsart GenAI Ads Edit API
  slug: open-picsart-socialin-edit-api
- collection_type: open
  name: Picsart GenAI Ads Editing API
  slug: open-picsart-socialin-editing-api
- collection_type: open
  name: Picsart GenAI Ads Effects API
  slug: open-picsart-socialin-effects-api
- collection_type: open
  name: Picsart GenAI Ads Image2Image / Inpainting API
  slug: open-picsart-socialin-image2image-inpainting-api
- collection_type: open
  name: Picsart GenAI Ads Metadata API
  slug: open-picsart-socialin-metadata-api
- collection_type: open
  name: Picsart GenAI Ads Photo enhancement API
  slug: open-picsart-socialin-photo-enhancement-api
- collection_type: open
  name: Picsart GenAI Ads Remove Background API
  slug: open-picsart-socialin-remove-background-api
- collection_type: open
  name: Picsart GenAI Ads Replay API
  slug: open-picsart-socialin-replay-api
- collection_type: open
  name: Picsart GenAI Ads Surfacemap API
  slug: open-picsart-socialin-surfacemap-api
- collection_type: open
  name: Picsart GenAI Ads Text2Audio API
  slug: open-picsart-socialin-text2audio-api
- collection_type: open
  name: Picsart GenAI Ads Text2Image API
  slug: open-picsart-socialin-text2image-api
- collection_type: open
  name: Picsart GenAI Ads Text2Text API
  slug: open-picsart-socialin-text2text-api
- collection_type: open
  name: Picsart GenAI Ads Text2Video & Image2Video API
  slug: open-picsart-socialin-text2video-image2video-api
- collection_type: open
  name: Picsart GenAI Ads Transcriptions API
  slug: open-picsart-socialin-transcriptions-api
- collection_type: open
  name: Picsart GenAI Ads Utilities API
  slug: open-picsart-socialin-utilities-api
- collection_type: open
  name: Picsart GenAI Ads Variable Data Content API
  slug: open-picsart-socialin-variable-data-content-api
- collection_type: open
  name: Picsart GenAI Ads Video enhancement API
  slug: open-picsart-socialin-video-enhancement-api
- collection_type: open
  name: Picsart GenAI Ads Watermark API
  slug: open-picsart-socialin-watermark-api
common:
- group: commercial
  href: https://artifacts.apis.io/picsart-socialin/plans/picsart-socialin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picsart-socialin-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/rules/picsart-socialin-rules.yml
  title: ''
  type: Spectral
  url: rules/picsart-socialin-rules.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/json-ld/picsart-socialin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/picsart-socialin-context.jsonld
- group: design
  href: https://artifacts.apis.io/picsart-socialin/vocabulary/picsart-socialin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/picsart-socialin-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/picsart-socialin/cli/picsart-socialin-cli.yml
  title: ''
  type: CLI
  url: cli/picsart-socialin-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://picsart.com/api-platform/trust
- group: auth
  href: https://artifacts.apis.io/picsart-socialin/security/picsart-socialin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/picsart-socialin-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://picsart.com/api-platform/trust
- group: auth
  href: https://artifacts.apis.io/picsart-socialin/security/picsart-socialin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/picsart-socialin-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/errors/picsart-socialin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/picsart-socialin-problem-types.yml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/hosts/picsart-socialin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/picsart-socialin-hosts.yml
- group: build
  href: https://artifacts.apis.io/picsart-socialin/integrations/picsart-socialin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/picsart-socialin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/vendors/picsart-socialin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/picsart-socialin-vendors.yml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/capabilities/picsart-socialin-capability-edges.yml
  title: Picsart Business Capability Map
  type: CapabilityMap
  url: capabilities/picsart-socialin-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://picsart.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://picsart.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/picsart-socialin/agentic-access/picsart-socialin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/picsart-socialin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/picsart-socialin/security/picsart-socialin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picsart-socialin-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/picsart-socialin/authentication/picsart-socialin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picsart-socialin-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://picsart.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://picsart.com/api-platform
- group: docs
  title: ''
  type: Documentation
  url: https://picsart.com/api-platform/docs
- group: docs
  title: ''
  type: APIReference
  url: https://picsart.com/api-platform/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://picsart.com/api-platform/docs/quickstart
- group: start
  title: ''
  type: Login
  url: https://picsart.com/api-platform/dashboard/api-keys
- group: commercial
  title: ''
  type: Pricing
  url: https://picsart.com/api-platform/models
- group: operate
  title: ''
  type: Support
  url: https://support.picsart.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PicsArt
- group: operate
  title: ''
  type: StatusPage
  url: https://status.picsart.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picsart.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picsart.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/picsart-socialin/llms/picsart-socialin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picsart-socialin-llms.txt
- group: build
  href: https://artifacts.apis.io/picsart-socialin/packages/picsart-socialin-packages.yml
  title: ''
  type: Packages
  url: packages/picsart-socialin-packages.yml
- group: build
  href: https://artifacts.apis.io/picsart-socialin/packages/picsart-socialin-packages.yml
  title: ''
  type: SDKs
  url: packages/picsart-socialin-packages.yml
- group: agent
  href: https://artifacts.apis.io/picsart-socialin/mcp/picsart-socialin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/picsart-socialin-mcp.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/errors/picsart-socialin-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/picsart-socialin-error-codes.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/lifecycle/picsart-socialin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/picsart-socialin-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/picsart-socialin/lifecycle/picsart-socialin-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/picsart-socialin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/conventions/picsart-socialin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/picsart-socialin-conventions.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/conformance/picsart-socialin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/picsart-socialin-conformance.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/components/picsart-socialin-components.yml
  title: ''
  type: Components
  url: components/picsart-socialin-components.yml
- group: design
  href: https://artifacts.apis.io/picsart-socialin/data-model/picsart-socialin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/picsart-socialin-data-model.yml
- group: operate
  href: https://artifacts.apis.io/picsart-socialin/changelog/picsart-socialin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/picsart-socialin-changelog.yml
- group: agent
  href: https://artifacts.apis.io/picsart-socialin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/overlays/picsart-socialin-image-tools-overlay.yaml
  title: Picsart Programmable Image APIs overlay
  type: Overlay
  url: overlays/picsart-socialin-image-tools-overlay.yaml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/overlays/picsart-socialin-video-tools-overlay.yaml
  title: Picsart Programmable Video APIs overlay
  type: Overlay
  url: overlays/picsart-socialin-video-tools-overlay.yaml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/overlays/picsart-socialin-genai-tools-overlay.yaml
  title: Picsart GenAI API overlay
  type: Overlay
  url: overlays/picsart-socialin-genai-tools-overlay.yaml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/overlays/picsart-socialin-variable-data-tools-overlay.yaml
  title: Picsart Variable Data Content APIs overlay
  type: Overlay
  url: overlays/picsart-socialin-variable-data-tools-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/picsart-socialin/terms/picsart-socialin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/picsart-socialin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/privacy/picsart-socialin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/picsart-socialin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/picsart-socialin/eligibility/picsart-socialin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/picsart-socialin-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/picsart-socialin/data-license/picsart-socialin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/picsart-socialin-data-license.yml
- group: operate
  title: ''
  type: ContactSales
  url: https://picsart.com/api-platform/contact-sales
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://picsart.com/acceptable-use-policy/
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://picsart.com/dpa/
- group: commercial
  title: Picsart Platform Enterprise Terms
  type: TermsOfService
  url: https://picsart.com/platform-enterprise-terms
created: '2026-07-17'
description: 'Picsart (legal entity Picsart, Inc., formerly Socialin) is a creative platform for making and editing images, video and designs. Its current developer offering is the Picsart API Platform: one API key gives access to a catalog of third-party and Picsart image, video, audio and LLM models plus Picsart''s own photo editing such as background removal. Every model runs as a workflow on the gateway at https://api.picsart.com, called synchronously (POST /workflows/{workflow}/execute) or asynchronously (submit, then poll the result), authenticated with an API key sent as a bearer token. Picsart publishes TypeScript (@picsart/ai-sdk) and Python (picsart-ai-sdk) SDKs, the gen-ai CLI (@picsart/gen-ai, browser OAuth sign-in), a remote OAuth-protected MCP server at https://api.picsart.com/gen-ai/mcp, a gen-ai-use agent Skill, and agent-readable llms.txt documents for the platform, the model catalog and each model. The older Picsart Enterprise Creative APIs (X-Picsart-API-Key on api.picsart.io,
  video-api, genai-api and vd-api hosts) are referenced by the new docs as legacy integrations; their former docs at docs.picsart.io now redirect to the API Platform docs.'
image: https://yearly-cdn.picsart.com/cdn140/20187637208797289426.png
json_schemas:
- name: AdjustAudioParameters
  property_count: 3
  slug: picsart-socialin-adjust-audio-parameters
- name: AdjustParameters
  property_count: 12
  slug: picsart-socialin-adjust-parameters
- name: AIEffectsParameters
  property_count: 2
  slug: picsart-socialin-aieffects-parameters
- name: CarClassificationModels
  property_count: 1
  slug: picsart-socialin-car-classification-models
- name: ConcatParameters
  property_count: 4
  slug: picsart-socialin-concat-parameters
- name: ConcatSegmentsParameters
  property_count: 1
  slug: picsart-socialin-concat-segments-parameters
- name: CropParameters
  property_count: 4
  slug: picsart-socialin-crop-parameters
- name: DataFileParameters
  property_count: 3
  slug: picsart-socialin-data-file-parameters
- name: EditParameters
  property_count: 13
  slug: picsart-socialin-edit-parameters
- name: EditWithPromptParameters
  property_count: 4
  slug: picsart-socialin-edit-with-prompt-parameters
- name: EffectsParameters
  property_count: 3
  slug: picsart-socialin-effects-parameters
- name: EffectsPreviewsParameters
  property_count: 4
  slug: picsart-socialin-effects-previews-parameters
- name: ExpandParameters
  property_count: 8
  slug: picsart-socialin-expand-parameters
- name: ExportParameters
  property_count: 1
  slug: picsart-socialin-export-parameters
- name: ExportReplayParameters
  property_count: 1
  slug: picsart-socialin-export-replay-parameters
- name: ExportVariableDataContentParameters
  property_count: 2
  slug: picsart-socialin-export-variable-data-content-parameters
- name: ExtendedExportParameters
  property_count: 1
  slug: picsart-socialin-extended-export-parameters
- name: ExtractAudioParameters
  property_count: 1
  slug: picsart-socialin-extract-audio-parameters
- name: FaceEnhanceParameters
  property_count: 1
  slug: picsart-socialin-face-enhance-parameters
- name: FileParameters
  property_count: 2
  slug: picsart-socialin-file-parameters
- name: FitParameters
  property_count: 7
  slug: picsart-socialin-fit-parameters
- name: ImageParameters
  property_count: 3
  slug: picsart-socialin-image-parameters
- name: Image2ImageModels
  property_count: 1
  slug: picsart-socialin-image2-image-models
- name: Image2VideoModels
  property_count: 1
  slug: picsart-socialin-image2-video-models
- name: InpaintingParameters
  property_count: 5
  slug: picsart-socialin-inpainting-parameters
- name: LaserEngravingParameters
  property_count: 3
  slug: picsart-socialin-laser-engraving-parameters
- name: LogoModels
  property_count: 1
  slug: picsart-socialin-logo-models
- name: LogoParameters
  property_count: 8
  slug: picsart-socialin-logo-parameters
- name: MasksParameters
  property_count: 6
  slug: picsart-socialin-masks-parameters
- name: MasksPreviewParameters
  property_count: 7
  slug: picsart-socialin-masks-preview-parameters
- name: MultiMattingSegmentationParameters
  property_count: 1
  slug: picsart-socialin-multi-matting-segmentation-parameters
- name: OverlayParameters
  property_count: 6
  slug: picsart-socialin-overlay-parameters
- name: PostLlmProxyClaudeV1MessagesRequest
  property_count: 3
  slug: picsart-socialin-post-llm-proxy-claude-v1-messages-request
- name: PostLlmProxyOpenaiV1ChatCompletionsRequest
  property_count: 2
  slug: picsart-socialin-post-llm-proxy-openai-v1-chat-completions-request
- name: PostLlmProxyOpenaiV1ResponsesRequest
  property_count: 2
  slug: picsart-socialin-post-llm-proxy-openai-v1-responses-request
- name: PostWorkflowsV1ModelsExecuteRequest
  property_count: 3
  slug: picsart-socialin-post-workflows-v1-models-execute-request
- name: PostWorkflowsV1ModelsSubmitRequest
  property_count: 1
  slug: picsart-socialin-post-workflows-v1-models-submit-request
- name: PostWorkflowsWorkflowExecuteResponse
  property_count: 5
  slug: picsart-socialin-post-workflows-workflow-execute-response
- name: RemoveBackgroundParameters_2
  property_count: 2
  slug: picsart-socialin-remove-background-parameters-2
- name: RemoveBackgroundParameters
  property_count: 20
  slug: picsart-socialin-remove-background-parameters
- name: RemoveObjectParameters
  property_count: 2
  slug: picsart-socialin-remove-object-parameters
- name: SmartCropParameters
  property_count: 6
  slug: picsart-socialin-smart-crop-parameters
- name: SurfacemapParameters
  property_count: 7
  slug: picsart-socialin-surfacemap-parameters
- name: TemplateParameters
  property_count: 3
  slug: picsart-socialin-template-parameters
- name: Text2ImageModels
  property_count: 1
  slug: picsart-socialin-text2-image-models
- name: Text2ImageParameters
  property_count: 5
  slug: picsart-socialin-text2-image-parameters
- name: Text2SoundModels
  property_count: 1
  slug: picsart-socialin-text2-sound-models
- name: Text2SoundParameters
  property_count: 3
  slug: picsart-socialin-text2-sound-parameters
- name: Text2SpeechModels
  property_count: 2
  slug: picsart-socialin-text2-speech-models
- name: Text2SpeechParameters
  property_count: 2
  slug: picsart-socialin-text2-speech-parameters
- name: Text2StickerModels
  property_count: 1
  slug: picsart-socialin-text2-sticker-models
- name: Text2TextCompletionsParameters
  property_count: 3
  slug: picsart-socialin-text2-text-completions-parameters
- name: Text2TextModels
  property_count: 1
  slug: picsart-socialin-text2-text-models
- name: Text2VideoModels
  property_count: 1
  slug: picsart-socialin-text2-video-models
- name: TextureParameters
  property_count: 8
  slug: picsart-socialin-texture-parameters
- name: TranscribeFileParameters
  property_count: 1
  slug: picsart-socialin-transcribe-file-parameters
- name: TranscribeParameters
  property_count: 3
  slug: picsart-socialin-transcribe-parameters
- name: UploadParameters
  property_count: 2
  slug: picsart-socialin-upload-parameters
- name: UpscaleEnhanceParameters
  property_count: 2
  slug: picsart-socialin-upscale-enhance-parameters
- name: UpscaleParameters
  property_count: 2
  slug: picsart-socialin-upscale-parameters
- name: UpscaleUltraParameters
  property_count: 5
  slug: picsart-socialin-upscale-ultra-parameters
- name: VectorizerParameters
  property_count: 1
  slug: picsart-socialin-vectorizer-parameters
- name: VideoGetThumbnailParameters
  property_count: 2
  slug: picsart-socialin-video-get-thumbnail-parameters
- name: VideoParameters
  property_count: 1
  slug: picsart-socialin-video-parameters
- name: WatermarkParameters
  property_count: 9
  slug: picsart-socialin-watermark-parameters
- name: ZoomParameters
  property_count: 3
  slug: picsart-socialin-zoom-parameters
jsonld:
- class_count: 80
  name: Picsart Socialin Context
  property_count: 140
  slug: picsart-socialin-context
layout: provider
mcp_servers:
- description: 'Picsart''s MCP server brings the API Platform model catalog (image, video, audio) into MCP hosts such as Claude, ChatGPT, Claude Code, Cursor and Windsurf; the agent picks a model, quotes the cost and '
  name: Picsart MCP
  slug: picsart
modified: '2026-12-16'
name: Picsart
nav: Providers
network: true
overview: 'Picsart publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including API Platform, Legacy Creative Ads API, Legacy Creative Audio API, and 21 more. Tagged areas include Company, Image Editing, Video Editing, Generative AI, and Photos.


  The Picsart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Picsart''s developer surface includes CLI, engineering blog, authentication, documentation, API reference, getting-started guide, pricing, and 49 more developer resources.'
plans:
- name: Picsart Plans Pricing
  plan_count: 2
  slug: picsart-socialin-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Picsart Rate Limits
  slug: picsart-socialin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Picsart API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: picsart-socialin-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.6
      facet: regulatory
      mean: 17.9
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.13
  coverage:
    artifact_dirs: 43
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 4.2
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/picsart-socialin/picsart-socialin-2026-08-17T081221.png
security:
- kind: authentication
  name: Picsart Authentication
  slug: picsart-socialin-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Picsart Domain Security
  slug: picsart-socialin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Picsart Vulnerability Disclosure
  slug: picsart-socialin-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Picsart Trust Center
  slug: picsart-socialin-trust-center
  summary_line: SOC 2 Type 2, SOC 3, ISO/IEC 27001:2022, GDPR, CCPA/CPRA
skill_count: 5
skills:
- name: remove-an-image-background-with-picsart
  slug: picsart-socialin-remove-background
  url: https://artifacts.apis.io/picsart-socialin/skills/picsart-socialin-remove-background.md
- name: picsart-run-model
  slug: picsart-socialin-run-model
  url: https://artifacts.apis.io/picsart-socialin/skills/picsart-socialin-run-model.md
- name: generate-an-image-from-text-with-picsart-genai
  slug: picsart-socialin-text2image
  url: https://artifacts.apis.io/picsart-socialin/skills/picsart-socialin-text2image.md
- name: transcribe-a-video-s-audio-with-picsart
  slug: picsart-socialin-transcribe-video
  url: https://artifacts.apis.io/picsart-socialin/skills/picsart-socialin-transcribe-video.md
- name: upscale-and-enhance-an-image-with-picsart
  slug: picsart-socialin-upscale-enhance
  url: https://artifacts.apis.io/picsart-socialin/skills/picsart-socialin-upscale-enhance.md
slug: picsart-socialin
tags:
- Company
- Image Editing
- Video Editing
- Generative AI
- Photos
- Creative Tools
- Image Processing
- Background Removal
- Machine Learning
- Content Generation
- AI Models
- MCP
- CLI
- SDK
website: https://picsart.com/
---
