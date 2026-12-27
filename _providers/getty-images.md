---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Affiliates API from Getty Images — 2 operation(s) for affiliates.
  name: Getty Images Affiliates API
  phrasing_intents:
  - id: getV3AffiliatesSearchImages
    intent: Search affiliate images
    question: How do I find stock photos for an affiliate site?
  - id: getV3AffiliatesSearchVideos
    intent: Search affiliate videos
    question: How do I find stock videos for an affiliate site?
  phrasing_ops: 2
  slug: getty-images-affiliates-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Ai API from Getty Images — 17 operation(s) for ai.
  name: Getty Images Ai API
  phrasing_intents:
  - id: postV3AiImageGenerations
    intent: Generate images from a text prompt
    question: How do I generate a new image from a text prompt?
  - id: getV3AiImageGenerationsByGenerationRequestId
    intent: Get images from a completed generation request
    question: Where do I get the images after a generation request finishes?
  - id: postV3AiImageGenerationsByGenerationRequestIdImagesByIndexVariations
    intent: Generate variations of a generated image
    question: Can I create variations of an image I already generated?
  - id: postBetaAiFileRegistrations
    intent: Register a file for image generation
    question: How do I register a file I uploaded so I can use it in image generation?
  - id: getBetaAiFileRegistrationsByFileRegistrationId
    intent: Get a registered file's details
    question: What details were stored when I registered a file?
  - id: postV3AiImageGenerationsRefine
    intent: Refine a creative image with a prompt and mask
    question: How do I edit content inside a creative image with a prompt and mask?
  - id: postV3AiImageGenerationsExtend
    intent: Extend a creative image beyond its borders
    question: Can I extend a creative image so it fills more of the frame?
  - id: postV3AiImageGenerationsBackgroundRemoval
    intent: Remove the background from a creative image
    question: How do I remove the background from a creative image?
  phrasing_ops: 18
  slug: getty-images-ai-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Artists API from Getty Images — 2 operation(s) for artists.
  name: Getty Images Artists API
  phrasing_intents:
  - id: getV3ArtistsImages
    intent: Search a photographer's images
    question: How do I find the photos taken by a particular photographer?
  - id: getV3ArtistsVideos
    intent: Search a photographer's videos
    question: How do I find the videos a photographer has shot?
  phrasing_ops: 2
  slug: getty-images-artists-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Assets API from Getty Images — 8 operation(s) for assets.
  name: Getty Images Assets API
  phrasing_intents:
  - id: putV3AssetChangesChangeSets
    intent: Get asset change notifications
    question: How do I get notified about new, updated or deleted assets for my channel?
  - id: deleteV3AssetChangesChangeSetsByChangeSetId
    intent: Confirm asset change notifications
    question: How do I acknowledge receipt of asset change notifications?
  - id: getV3AssetChangesChannels
    intent: List asset change notification channels
    question: Which channels can I receive asset change notifications for?
  - id: postV3AssetLicensingByAssetId
    intent: License an asset with iStock credits
    question: How do I license an asset using my iStock credits?
  - id: getV3AssetManagementAssetsSendEvents
    intent: Get asset management send events
    question: What asset management events have been sent for my account?
  phrasing_ops: 5
  slug: getty-images-assets-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Boards API from Getty Images — 6 operation(s) for boards.
  name: Getty Images Boards API
  phrasing_intents:
  - id: getV3Boards
    intent: List my boards
    question: Which boards have I been invited to as an editor?
  - id: postV3Boards
    intent: Create a board
    question: How do I create a new board to organize images?
  - id: getV3BoardsByBoardId
    intent: Get a board's assets and metadata
    question: What images are on a particular board?
  - id: deleteV3BoardsByBoardId
    intent: Delete a board
    question: How do I delete a board I no longer need?
  - id: putV3BoardsByBoardId
    intent: Rename or edit a board
    question: How do I rename an existing board?
  - id: putV3BoardsByBoardIdAssets
    intent: Add several images to a board
    question: How do I add multiple images to a board at once?
  - id: deleteV3BoardsByBoardIdAssets
    intent: Remove several images from a board
    question: How do I remove specific images from a board?
  - id: putV3BoardsByBoardIdAssetsByAssetId
    intent: Add one image to a board
    question: How do I add a single image to a board?
  phrasing_ops: 14
  slug: getty-images-boards-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Collections API from Getty Images — 1 operation(s) for collections.
  name: Getty Images Collections API
  phrasing_intents:
  - id: getV3Collections
    intent: List collections on my account
    question: Which image collections are available to my Getty Images account?
  phrasing_ops: 1
  slug: getty-images-collections-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Countries API from Getty Images — 1 operation(s) for countries.
  name: Getty Images Countries API
  phrasing_intents:
  - id: getV3Countries
    intent: List countries with codes
    question: Which countries and their two-letter codes does Getty Images support?
  phrasing_ops: 1
  slug: getty-images-countries-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Customers API from Getty Images — 1 operation(s) for customers.
  name: Getty Images Customers API
  phrasing_intents:
  - id: getV3CustomersCurrent
    intent: Get the current authenticated user's name
    question: What first, middle and last name does the authenticated user have?
  phrasing_ops: 1
  slug: getty-images-customers-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Downloads API from Getty Images — 5 operation(s) for downloads.
  name: Getty Images Downloads API
  phrasing_intents:
  - id: getV3Downloads
    intent: List my downloaded assets
    question: Which images and videos have I downloaded?
  - id: postV3DownloadsImagesById
    intent: Download an image
    question: How do I download a licensed image?
  - id: postV3DownloadsVideosById
    intent: Download a video
    question: How do I download a licensed video?
  phrasing_ops: 3
  slug: getty-images-downloads-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Events API from Getty Images — 4 operation(s) for events.
  name: Getty Images Events API
  phrasing_intents:
  - id: getV3Events
    intent: Get metadata for several events
    question: Can I fetch the full metadata for a list of events at once?
  - id: getV3EventsById
    intent: Get metadata for one event
    question: What details are returned for a single event?
  phrasing_ops: 2
  slug: getty-images-events-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Images API from Getty Images — 15 operation(s) for images.
  name: Getty Images API
  phrasing_intents:
  - id: getV3Images
    intent: Get metadata for several images at once
    question: Can I fetch the metadata for a batch of image IDs in one call?
  - id: getV3ImagesById
    intent: Get metadata for one image
    question: How do I look up the metadata for a single image?
  - id: getV3ImagesByIdDownloadhistory
    intent: See who in my company downloaded an image
    question: Can I see the download history of an image across my whole company?
  - id: getV3ImagesByIdSameSeries
    intent: Find other images from the same shoot
    question: Which other images were shot in the same series as this one?
  - id: getV3ImagesByIdSimilar
    intent: Find images similar to one
    question: Can I find images similar to a given asset?
  phrasing_ops: 5
  slug: getty-images-images-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Orders API from Getty Images — 1 operation(s) for orders.
  name: Getty Images Orders API
  phrasing_intents:
  - id: getV3OrdersById
    intent: Get an order's metadata
    question: How do I look up the details of an order by its ID?
  phrasing_ops: 1
  slug: getty-images-orders-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Products API from Getty Images — 1 operation(s) for products.
  name: Getty Images Products API
  phrasing_intents:
  - id: getV3Products
    intent: List products available to my account
    question: Which products can I license through my Getty Images account?
  phrasing_ops: 1
  slug: getty-images-products-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Purchased API from Getty Images — 1 operation(s) for purchased.
  name: Getty Images Purchased API
  phrasing_intents:
  - id: getV3PurchasedAssets
    intent: List previously purchased images and video
    question: Which images and videos have I purchased on Getty?
  phrasing_ops: 1
  slug: getty-images-purchased-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Search API from Getty Images — 11 operation(s) for search.
  name: Getty Images Search API
  phrasing_intents:
  - id: getV3SearchEvents
    intent: Search news, sports and entertainment events
    question: Which events have Getty Images coverage for a given phrase?
  - id: getV3SearchImagesCreative
    intent: Search creative stock images
    question: How do I find royalty-free photos by keyword?
  - id: getV3SearchImagesCreativeByImage
    intent: Find creative images similar to a photo
    question: Can I upload an image and find similar creative photos?
  - id: getV3SearchImagesEditorial
    intent: Search editorial stock images
    question: How do I find photos of a celebrity or event for a news story?
  - id: getV3SearchVideosCreative
    intent: Search creative stock video
    question: How do I find royalty-free video clips of a location?
  - id: getV3SearchVideosCreativeByImage
    intent: Find creative videos similar to a frame
    question: Can I upload a frame grab and find similar creative videos?
  - id: getV3SearchVideosEditorial
    intent: Search editorial video clips
    question: How do I find news or sports video clips of a person?
  - id: putV3SearchByImageUploadsByFileName
    intent: Upload an image for search by image
    question: How do I upload a photo before searching similar creative images?
  phrasing_ops: 9
  slug: getty-images-search-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Usage API from Getty Images — 1 operation(s) for usage.
  name: Getty Images Usage API
  phrasing_intents:
  - id: putV3UsageBatchesById
    intent: Report usage for a batch of assets
    question: How do I report how many times a set of assets were used?
  phrasing_ops: 1
  slug: getty-images-usage-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Videos API from Getty Images — 11 operation(s) for videos.
  name: Getty Images Videos API
  phrasing_intents:
  - id: getV3Videos
    intent: Get metadata for several videos at once
    question: Can I fetch detailed metadata for a batch of video IDs in one call?
  - id: getV3VideosById
    intent: Get metadata for one video
    question: How do I get the full details of a single video by its ID?
  - id: getV3VideosByIdDownloadhistory
    intent: See a customer's download history for a video
    question: Which users in my company have downloaded a particular video?
  - id: getV3VideosByIdSameSeries
    intent: Find other videos from the same series
    question: Which other videos come from the same shoot as this one?
  - id: getV3VideosByIdSimilar
    intent: Find videos similar to one
    question: What videos are similar to a given video?
  phrasing_ops: 5
  slug: getty-images-videos-api
- description: The Downloads API from Getty Images — 1 operation(s) for downloads.
  name: Getty Images Downloads API
  slug: getty-downloads-api
- description: The Images API from Getty Images — 2 operation(s) for images.
  name: Getty Images API
  slug: getty-images-api
- description: The Reference API from Getty Images — 1 operation(s) for reference.
  name: Getty Images Reference API
  slug: getty-reference-api
- description: The Search API from Getty Images — 4 operation(s) for search.
  name: Getty Images Search API
  slug: getty-search-api
- description: The Videos API from Getty Images — 2 operation(s) for videos.
  name: Getty Images Videos API
  slug: getty-videos-api
- description: The Getty Images MCP Server is a remote Model Context Protocol endpoint at https://mcp.gettyimages.com/v1 that gives AI agents tools for authenticating with OAuth 2.0, searching images and videos with
  name: Getty Images MCP Server
  slug: getty-images-mcp-server
- description: Getty Images serves a SCIM 2.0 (RFC 7643 / RFC 7644) user-provisioning surface at https://scim.gettyimages.com/v2 for enterprise customers who manage Getty Images users from their own identity provide
  name: Getty Images SCIM API
  slug: getty-images-scim-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The AffiliateSearch API from Getty Images — 2 operation(s) for affiliatesearch.
  name: Getty Images Affiliate Search API
  phrasing_intents:
  - id: getV3AffiliatesSearchImages
    intent: Search affiliate images
    question: How do I find royalty-free images for my website through the affiliate program?
  - id: getV3AffiliatesSearchVideos
    intent: Search affiliate videos
    question: How do I find royalty-free videos for my website through the affiliate program?
  phrasing_ops: 2
  slug: getty-images-affiliatesearch-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The AiGenerator API from Getty Images — 19 operation(s) for aigenerator.
  name: Getty Images AI Generator API
  phrasing_intents:
  - id: postV3AiImageGenerations
    intent: Generate images from a text prompt
    question: How do I generate a set of AI images from a text prompt?
  - id: getV3AiImageGenerationsByGenerationRequestId
    intent: Get images from a completed generation request
    question: How do I retrieve the images a generation request produced?
  - id: postV3AiImageGenerationsByGenerationRequestIdImagesByIndexVariations
    intent: Generate variations of a generated image
    question: Can I create variations of an image I already generated?
  - id: postV3AiFileRegistrations
    intent: Register a file for image generation
    question: How do I register an uploaded image so I can use it as a reference?
  - id: getV3AiFileRegistrations
    intent: List registered files for image generation
    question: Which files have I registered for image generation?
  - id: getV3AiFileRegistrationsByFileRegistrationId
    intent: Get a registered file
    question: What details are stored for one registered file?
  - id: deleteV3AiFileRegistrationsByFileRegistrationId
    intent: Archive a registered file
    question: How do I archive a file I no longer want to use for generation?
  - id: postV3AiImageGenerationsRefine
    intent: Refine an image with a prompt and mask
    question: Can I edit a generated image with a prompt and a mask?
  phrasing_ops: 22
  slug: getty-images-aigenerator-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The AssetChanges API from Getty Images — 3 operation(s) for assetchanges.
  name: Getty Images Asset Changes API
  phrasing_intents:
  - id: putV3AssetChangesChangeSets
    intent: Get asset change notifications
    question: How do I pull new, updated or deleted asset notifications for my channel?
  - id: deleteV3AssetChangesChangeSetsByChangeSetId
    intent: Confirm asset change notifications
    question: How do I acknowledge I've received asset change notifications?
  - id: getV3AssetChangesChannels
    intent: List asset change notification channels
    question: Which channels receive asset change notifications?
  phrasing_ops: 3
  slug: getty-images-assetchanges-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The AssetLicensing API from Getty Images — 1 operation(s) for assetlicensing.
  name: Getty Images Asset Licensing API
  phrasing_intents:
  - id: postV3AssetLicensingByAssetId
    intent: Buy extended licenses for an asset with iStock credits
    question: How do I buy an extended license for an image using my iStock credits?
  phrasing_ops: 1
  slug: getty-images-assetlicensing-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The ImageMatch API from Getty Images — 1 operation(s) for imagematch.
  name: Getty Images Image Match API
  phrasing_intents:
  - id: getV3ImageMatchSearch
    intent: Find a matching image in the catalog
    question: Can I check whether a given image already exists in the Getty Images catalog?
  phrasing_ops: 1
  slug: getty-images-imagematch-api
- baseURL: https://api.gettyimages.com
  baseurl_source: declared
  description: The Purchases API from Getty Images — 1 operation(s) for purchases.
  name: Getty Images Purchases API
  phrasing_intents:
  - id: getV3PurchasedAssets
    intent: List previously purchased images and video
    question: Which images and videos have I bought before?
  phrasing_ops: 1
  slug: getty-images-purchases-api
artifact_total: 94
collections:
- collection_type: open
  name: Getty Images Affiliates API
  slug: open-getty-images-affiliates-api
- collection_type: open
  name: Getty Images Ai API
  slug: open-getty-images-ai-api
- collection_type: open
  name: Getty Images Ai Generator API
  slug: open-getty-images-ai-generator-api
- collection_type: open
  name: Getty Images Artists API
  slug: open-getty-images-artists-api
- collection_type: open
  name: Getty Images Assets API
  slug: open-getty-images-assets-api
- collection_type: open
  name: Getty Images Background API
  slug: open-getty-images-background-api
- collection_type: open
  name: Getty Images Batches API
  slug: open-getty-images-batches-api
- collection_type: open
  name: Getty Images Boards API
  slug: open-getty-images-boards-api
- collection_type: open
  name: Getty Images Change API
  slug: open-getty-images-change-api
- collection_type: open
  name: Getty Images Changes API
  slug: open-getty-images-changes-api
- collection_type: open
  name: Getty Images Channels API
  slug: open-getty-images-channels-api
- collection_type: open
  name: Getty Images Collections API
  slug: open-getty-images-collections-api
- collection_type: open
  name: Getty Images Color API
  slug: open-getty-images-color-api
- collection_type: open
  name: Getty Images Comments API
  slug: open-getty-images-comments-api
- collection_type: open
  name: Getty Images Compositions API
  slug: open-getty-images-compositions-api
- collection_type: open
  name: Getty Images Countries API
  slug: open-getty-images-countries-api
- collection_type: open
  name: Getty Images Creative API
  slug: open-getty-images-creative-api
- collection_type: open
  name: Getty Images Current API
  slug: open-getty-images-current-api
- collection_type: open
  name: Getty Images Customers API
  slug: open-getty-images-customers-api
- collection_type: open
  name: Getty Images Downloads API
  slug: open-getty-images-downloads-api
- collection_type: open
  name: Getty Images Editorial API
  slug: open-getty-images-editorial-api
- collection_type: open
  name: Getty Images Events API
  slug: open-getty-images-events-api
- collection_type: open
  name: Getty Images Extend API
  slug: open-getty-images-extend-api
- collection_type: open
  name: Getty Images Files API
  slug: open-getty-images-files-api
- collection_type: open
  name: Getty Images Generation API
  slug: open-getty-images-generation-api
- collection_type: open
  name: Getty Images Generations API
  slug: open-getty-images-generations-api
- collection_type: open
  name: Getty Images History API
  slug: open-getty-images-history-api
- collection_type: open
  name: Getty Images Image API
  slug: open-getty-images-image-api
- collection_type: open
  name: Getty Images API
  slug: open-getty-images-images-api
- collection_type: open
  name: Getty Images Index API
  slug: open-getty-images-index-api
- collection_type: open
  name: Getty Images Influence API
  slug: open-getty-images-influence-api
- collection_type: open
  name: Getty Images Licensing API
  slug: open-getty-images-licensing-api
- collection_type: open
  name: Getty Images Management API
  slug: open-getty-images-management-api
- collection_type: open
  name: Getty Images Name API
  slug: open-getty-images-name-api
- collection_type: open
  name: Getty Images Objects API
  slug: open-getty-images-objects-api
- collection_type: open
  name: Getty Images Orders API
  slug: open-getty-images-orders-api
- collection_type: open
  name: Getty Images Products API
  slug: open-getty-images-products-api
- collection_type: open
  name: Getty Images Purchased API
  slug: open-getty-images-purchased-api
- collection_type: open
  name: Getty Images Refine API
  slug: open-getty-images-refine-api
- collection_type: open
  name: Getty Images Registrations API
  slug: open-getty-images-registrations-api
- collection_type: open
  name: Getty Images Removal API
  slug: open-getty-images-removal-api
- collection_type: open
  name: Getty Images Request API
  slug: open-getty-images-request-api
- collection_type: open
  name: Getty Images Search API
  slug: open-getty-images-search-api
- collection_type: open
  name: Getty Images Send API
  slug: open-getty-images-send-api
- collection_type: open
  name: Getty Images Series API
  slug: open-getty-images-series-api
- collection_type: open
  name: Getty Images Set API
  slug: open-getty-images-set-api
- collection_type: open
  name: Getty Images Sets API
  slug: open-getty-images-sets-api
- collection_type: open
  name: Getty Images Similar API
  slug: open-getty-images-similar-api
- collection_type: open
  name: Getty Images Uploads API
  slug: open-getty-images-uploads-api
- collection_type: open
  name: Getty Images Usage API
  slug: open-getty-images-usage-api
- collection_type: open
  name: Getty Images Variations API
  slug: open-getty-images-variations-api
- collection_type: open
  name: Getty Images Videos API
  slug: open-getty-images-videos-api
common:
- group: company
  title: ''
  type: Blog
  url: https://newsroom.gettyimages.com/en
- group: company
  title: ''
  type: BlogRSS
  url: https://newsroom.gettyimages.com/en/feed.rss
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-ai-generator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-ai-generator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-background-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-background-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-batches-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-batches-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-change-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-change-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-changes-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-changes-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-channels-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-channels-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-color-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-color-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-comments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-comments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-compositions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-compositions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-creative-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-creative-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-current-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-current-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-editorial-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-editorial-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-extend-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-extend-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-files-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-files-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-generation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-generation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-generations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-generations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-history-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-history-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-image-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-image-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-index-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-index-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-influence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-influence-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-licensing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-licensing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-name-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-name-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-objects-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-objects-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-refine-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-refine-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-registrations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-registrations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-removal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-removal-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-request-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-request-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-send-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-send-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-series-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-series-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-set-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-set-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-sets-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-sets-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-similar-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-similar-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-uploads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-uploads-overlay.yaml
- group: other
  href: https://artifacts.apis.io/getty-images/overlays/getty-images-variations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getty-images-variations-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/getty-images/scopes/getty-images-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getty-images-scopes.yml
- group: auth
  href: https://artifacts.apis.io/getty-images/authentication/getty-images-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getty-images-authentication.yml
- group: other
  href: https://artifacts.apis.io/getty-images/capabilities/getty-images-capability-edges.yml
  title: Getty Images Business Capability Map
  type: CapabilityMap
  url: capabilities/getty-images-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/getty-images/security/getty-images-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getty-images-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getty-images/security/getty-images-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getty-images-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gettyimages
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getty-images
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gettyimages.com/docs/
- group: company
  title: ''
  type: Website
  url: https://www.gettyimages.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.gettyimages.com/
- group: docs
  href: https://artifacts.apis.io/getty-images/openapi/_original/getty-images-swagger-v3-openapi.json
  title: Getty Images API v3 — provider-published OpenAPI 3.0.4 (harvested verbatim)
  type: OpenAPI
  url: openapi/_original/getty-images-swagger-v3-openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.gettyimages.com/swagger
- group: start
  title: ''
  type: Console
  url: https://api.gettyimages.com/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.gettyimages.com/docs/gettingstarted/
- group: build
  href: https://artifacts.apis.io/getty-images/packages/getty-images-packages.yml
  title: ''
  type: Packages
  url: packages/getty-images-packages.yml
- group: build
  href: https://artifacts.apis.io/getty-images/packages/getty-images-packages.yml
  title: ''
  type: SDKs
  url: packages/getty-images-packages.yml
- group: agent
  href: https://artifacts.apis.io/getty-images/well-known/getty-images-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getty-images-well-known.yml
- group: auth
  href: https://artifacts.apis.io/getty-images/well-known/getty-images-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getty-images-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.gettyimages.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/getty-images/mcp/getty-images-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getty-images-mcp.yml
- group: build
  href: https://artifacts.apis.io/getty-images/mcp/getty-images-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/getty-images-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getty-images/llms/getty-images-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getty-images-llms.txt
- group: design
  href: https://artifacts.apis.io/getty-images/conformance/getty-images-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getty-images-conformance.yml
- group: design
  href: https://artifacts.apis.io/getty-images/errors/getty-images-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getty-images-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getty-images/lifecycle/getty-images-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getty-images-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.gettyimages.com/status/
- group: design
  href: https://artifacts.apis.io/getty-images/conventions/getty-images-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getty-images-conventions.yml
- group: operate
  href: https://artifacts.apis.io/getty-images/changelog/getty-images-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getty-images-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.gettyimages.com/release-notes/
- group: design
  href: https://artifacts.apis.io/getty-images/components/getty-images-components.yml
  title: ''
  type: Components
  url: components/getty-images-components.yml
- group: design
  href: https://artifacts.apis.io/getty-images/data-model/getty-images-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getty-images-data-model.yml
- group: agent
  href: https://artifacts.apis.io/getty-images/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/getty-images/plans/getty-images-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getty-images-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getty-images/rate-limits/getty-images-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getty-images-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getty-images/finops/getty-images-finops.yml
  title: ''
  type: FinOps
  url: finops/getty-images-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://www.gettyimages.com/customer-support
- group: start
  title: ''
  type: Login
  url: https://www.gettyimages.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gettyimages.com/company/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gettyimages.com/company/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/getty-images/terms/getty-images-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getty-images-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getty-images/privacy/getty-images-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getty-images-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getty-images/eligibility/getty-images-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getty-images-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getty-images/ai-preferences/getty-images-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getty-images-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getty-images/data-license/getty-images-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getty-images-data-license.yml
created: '2024-11-13'
description: 'The Getty Images API brings the best visual content straight to you and your customers, letting you integrate outstanding images, videos, and illustrations from Getty Images and iStock directly into your platform. One REST API at version 3 — 67 paths and 76 operations across creative and editorial image and video search, reverse image search, asset metadata, licensing and download, collaborative boards, pull-based catalogue synchronisation via Asset Changes, and Generative AI by Getty Images (text-to-image, refine, extend, object and background removal, reference-image influence). A remote MCP server at https://mcp.gettyimages.com/v1 exposes search, metadata and download to AI agents. Enterprise identity is served by a live SCIM 2.0 surface and SAML 2.0 SSO. Access is sales-gated: credentials are issued by a Getty Images account representative against an existing content licence agreement, with no self-service sign-up, no free tier and no published API pricing.'
finops:
- has_sources: true
  method: derived
  name: Getty Images Finops
  primary_unit: ''
  service_category: ''
  slug: getty-images-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getty-images.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gettyimages.com over HTTP requiring OAuth.
  name: Getty Images MCP Server
  slug: getty-images-mcp-server
modified: '2026-10-06'
name: Getty Images
nav: Providers
network: true
overview: 'Getty Images publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Affiliates API, Ai API, Artists API, and 27 more. Tagged areas include Image, Media, Photos, Video, and Stock Photography.


  The Getty Images catalog on APIs.io includes 1 Spectral governance ruleset.


  Getty Images'' developer surface includes engineering blog, authentication, documentation, API reference, developer console, getting-started guide, changelog, and 74 more developer resources.'
plans:
- name: Getty Images Plans Pricing
  plan_count: 0
  slug: getty-images-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: Getty Images Rate Limits
  slug: getty-images-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Getty Images API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 11
  slug: getty-images-rules
scopes:
- name: Getty Images Scopes
  scope_count: 0
  slug: getty-images-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.49
      facet: regulatory
      mean: 15.1
      score: 38.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.83
  coverage:
    artifact_dirs: 40
    catalog_earned: 58.9
    catalog_earned_first_party: 12.0
    catalog_gap: 56.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 50.2
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 66.7
  previous_composite: 55.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 91.3
      total: 23
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getty-images/getty-images-2026-06-20T181816.png
security:
- kind: authentication
  name: Getty Images Authentication
  slug: getty-images-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Getty Images Domain Security
  slug: getty-images-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Getty Images Vulnerability Disclosure
  slug: getty-images-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: getty-images-generate-image
  slug: getty-images-generate-image
  url: https://artifacts.apis.io/getty-images/skills/getty-images-generate-image.md
- name: getty-images-search-and-license
  slug: getty-images-search-and-license
  url: https://artifacts.apis.io/getty-images/skills/getty-images-search-and-license.md
- name: getty-images-sync-catalog
  slug: getty-images-sync-catalog
  url: https://artifacts.apis.io/getty-images/skills/getty-images-sync-catalog.md
slug: getty-images
tags:
- Image
- Media
- Photos
- Video
- Stock Photography
- Artificial Intelligence
- Search
- Content Licensing
- Digital Asset Management
- MCP
website: https://www.gettyimages.com/
---
