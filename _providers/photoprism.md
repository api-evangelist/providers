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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 86
  human_in_the_loop: 2
  name: PhotoPrism Agentic Access
  operation_count: 150
  slug: photoprism-agentic-access
  summary_line: 150 operations · 86 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Albums API from PhotoPrism — 11 operation(s) for albums.
  name: PhotoPrism Albums API
  phrasing_intents:
  - id: SearchAlbums
    intent: Find albums by title, location or date
    question: How do I find albums by title or location?
  - id: CreateAlbum
    intent: Create a new album
    question: How do I create a new album with a title and description?
  - id: DeleteAlbum
    intent: Delete an album
    question: How do I delete an album I no longer need?
  - id: GetAlbum
    intent: Get an album's details
    question: How do I see the title, description and photos in one album?
  - id: UpdateAlbum
    intent: Rename or edit an album's metadata
    question: How do I change an album's title or description?
  - id: CloneAlbums
    intent: Copy photos from albums into another album
    question: How do I copy photos from several albums into one album?
  - id: DownloadAlbum
    intent: Download an album as a zip file
    question: How do I download all the photos in an album as a zip?
  - id: DislikeAlbum
    intent: Remove the favorite flag from an album
    question: How do I unmark an album as a favorite?
  phrasing_ops: 18
  slug: photoprism-albums-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Assets API from PhotoPrism — 1 operation(s) for assets.
  name: PhotoPrism Assets API
  phrasing_intents:
  - id: GetSvg
    intent: Get an SVG icon for UI fallbacks
    question: Can I fetch an SVG placeholder for a UI icon when the image is missing?
  phrasing_ops: 1
  slug: photoprism-assets-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Authentication API from PhotoPrism — 18 operation(s) for authentication.
  name: PhotoPrism Authentication API
  phrasing_intents:
  - id: OAuthAuthorize
    intent: Start an OAuth authorization code flow
    question: How do I get an authorization code for an OAuth app using PKCE?
  - id: OAuthConsent
    intent: Show a pending OAuth consent request
    question: What scopes is an app asking for before I approve its OAuth request?
  - id: OAuthConsentApprove
    intent: Approve a pending OAuth consent request
    question: How do I approve an OAuth app's pending authorization request?
  - id: OAuthConsentDeny
    intent: Deny a pending OAuth consent request
    question: How do I reject an OAuth app's pending authorization request?
  - id: OAuthLogout
    intent: Log out of the current session (GET)
    question: How do I log out of my current session with the GET end-session endpoint?
  - id: OAuthLogoutPost
    intent: Log out of the current session (POST)
    question: Can I log out by posting to the logout endpoint?
  - id: OAuthRevoke
    intent: Revoke an OAuth access token
    question: How do I revoke an OAuth access token?
  - id: OAuthToken
    intent: Exchange an authorization code for an access token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 24
  slug: photoprism-authentication-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Cameras API from PhotoPrism — 2 operation(s) for cameras.
  name: PhotoPrism Cameras API
  phrasing_intents:
  - id: SearchCameras
    intent: Find cameras by make or model
    question: Which cameras are made by a particular manufacturer?
  - id: UpdateCamera
    intent: Rename a camera
    question: How do I rename a camera?
  phrasing_ops: 2
  slug: photoprism-cameras-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Cluster API from PhotoPrism — 7 operation(s) for cluster.
  name: PhotoPrism Cluster API
  phrasing_intents:
  - id: ClusterSummary
    intent: Get the cluster summary
    question: What is the current state of the PhotoPrism cluster?
  - id: ClusterHealth
    intent: Check cluster health
    question: Is my PhotoPrism cluster healthy?
  - id: ClusterMetrics
    intent: Get temporary cluster metrics
    question: How many photos and users does the cluster hold right now?
  - id: ClusterListNodes
    intent: List registered cluster nodes
    question: Which nodes are registered in my PhotoPrism cluster?
  - id: ClusterNodesRegister
    intent: Register a new cluster node
    question: How do I add a new node to the cluster?
  - id: ClusterDeleteNode
    intent: Remove a cluster node
    question: How do I remove a node from the cluster?
  - id: ClusterGetNode
    intent: Get a cluster node
    question: What are the details of a specific cluster node?
  - id: ClusterUpdateNode
    intent: Update a cluster node
    question: Can I change the settings of an existing cluster node?
  phrasing_ops: 9
  slug: photoprism-cluster-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Config API from PhotoPrism — 3 operation(s) for config.
  name: PhotoPrism Config API
  phrasing_intents:
  - id: GetClientConfig
    intent: Get the client configuration
    question: What client settings does PhotoPrism use for its web interface?
  - id: GetConfigOptions
    intent: List backend configuration options
    question: Which backend configuration options can I set?
  - id: SaveConfigOptions
    intent: Update backend configuration options
    question: How do I change the default theme or language of PhotoPrism?
  - id: ConnectService
    intent: Connect an external service account
    question: How do I link my hub account to PhotoPrism?
  phrasing_ops: 4
  slug: photoprism-config-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The CORS API from PhotoPrism — 1 operation(s) for cors.
  name: PhotoPrism CORS API
  phrasing_intents:
  - id: Options
    intent: Send a CORS preflight for any path
    question: Does a browser send a preflight request for every cross-origin call?
  phrasing_ops: 1
  slug: photoprism-cors-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Debug API from PhotoPrism — 3 operation(s) for debug.
  name: PhotoPrism Debug API
  phrasing_intents:
  - id: Echo
    intent: Echo request and response headers
    question: Can I see the request and response headers as JSON?
  - id: GetStatus
    intent: Check if the server is operational
    question: Is the PhotoPrism server up and running?
  - id: GetDocs
    intent: Get the Swagger documentation
    question: Where is the Swagger documentation served?
  phrasing_ops: 3
  slug: photoprism-debug-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Download API from PhotoPrism — 3 operation(s) for download.
  name: PhotoPrism Download API
  phrasing_intents:
  - id: DownloadAlbum
    intent: Download an album as a zip archive
    question: How do I download all photos in an album as a zip?
  - id: ZipCreate
    intent: Create a zip archive of photos
    question: How do I create a zip file of photos for download?
  - id: ZipDownload
    intent: Download a created zip archive
    question: How do I download a zip archive I already created?
  phrasing_ops: 3
  slug: photoprism-download-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Faces API from PhotoPrism — 2 operation(s) for faces.
  name: PhotoPrism Faces API
  phrasing_intents:
  - id: SearchFaces
    intent: Find people detected in photos
    question: How do I find the people PhotoPrism detected in my photos?
  - id: GetFace
    intent: Get a detected face
    question: How do I look up one detected face by its ID?
  - id: UpdateFace
    intent: Hide or reassign a detected face
    question: How do I hide a face that was detected by mistake?
  phrasing_ops: 3
  slug: photoprism-faces-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Files API from PhotoPrism — 12 operation(s) for files.
  name: PhotoPrism Files API
  phrasing_intents:
  - id: GetDownload
    intent: Download a file by hash or download ID
    question: How do I download a file from PhotoPrism using its hash or download ID?
  - id: GetFile
    intent: Get details of a file by hash
    question: What are the details of a file in PhotoPrism?
  - id: GetFileBytes
    intent: Stream a file's original bytes
    question: How do I view an SVG or PDF inline instead of downloading it?
  - id: postApiV1Markers
    intent: Create a marker on a photo
    question: How do I add a face or subject marker to a photo?
  - id: UpdateMarker
    intent: Update a face or subject marker
    question: How do I change the name or subject of an existing marker?
  - id: ClearMarkerSubject
    intent: Clear the subject on a marker
    question: How do I remove the subject label from a marker?
  - id: GetPhotoDownload
    intent: Download the primary file of a photo
    question: How do I download the main file attached to a photo?
  - id: DeleteFile
    intent: Remove a file from a photo's storage
    question: How do I delete an extra file from a photo?
  phrasing_ops: 13
  slug: photoprism-files-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Folders API from PhotoPrism — 3 operation(s) for folders.
  name: PhotoPrism Folders API
  phrasing_intents:
  - id: SearchFoldersImport
    intent: List folders in the import folder
    question: Which folders are in my import folder?
  - id: SearchFoldersOriginals
    intent: List folders in the originals folder
    question: Which folders are in my originals folder?
  - id: FolderCover
    intent: Get a folder cover image
    question: How do I get a cover image for a folder?
  phrasing_ops: 3
  slug: photoprism-folders-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Images API from PhotoPrism — 6 operation(s) for images.
  name: PhotoPrism Images API
  phrasing_intents:
  - id: AlbumCover
    intent: Get an album cover image
    question: How do I get a thumbnail-sized cover image for an album?
  - id: GetDownload
    intent: Download a file by hash
    question: How do I download a file by its hash or download ID?
  - id: FolderCover
    intent: Get a folder cover image
    question: How do I get a thumbnail-sized cover image for a folder?
  - id: LabelCover
    intent: Get a label cover image
    question: How do I get a thumbnail-sized cover image for a label?
  - id: GetPhotoDownload
    intent: Download a photo's primary file
    question: How do I download the original file of a photo?
  - id: GetThumb
    intent: Get a thumbnail image of an image
    question: How do I get a thumbnail of an image in PhotoPrism?
  phrasing_ops: 6
  slug: photoprism-images-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Internal API from PhotoPrism — 1 operation(s) for internal.
  name: PhotoPrism Internal API
  phrasing_intents:
  - id: StopServer
    intent: Restart the PhotoPrism server
    question: How do I restart the PhotoPrism server as an admin?
  phrasing_ops: 1
  slug: photoprism-internal-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Labels API from PhotoPrism — 7 operation(s) for labels.
  name: PhotoPrism Labels API
  phrasing_intents:
  - id: BatchLabelsDelete
    intent: Delete several labels at once
    question: How do I remove a batch of labels from photos in one request?
  - id: SearchLabels
    intent: Find labels by name
    question: Which labels match a keyword like dog or beach?
  - id: UpdateLabel
    intent: Rename or re-prioritize a label
    question: How do I rename a label that's already in use?
  - id: DislikeLabel
    intent: Unfavorite a label
    question: How do I stop favoriting a label?
  - id: LikeLabel
    intent: Set a label as a favorite
    question: How do I mark a label as a favorite?
  - id: LabelCover
    intent: Get a label's cover image
    question: How do I fetch the cover image for a label?
  - id: AddPhotoLabel
    intent: Add a label to a photo
    question: How do I tag a photo with a new label?
  - id: RemovePhotoLabel
    intent: Remove a label from a photo
    question: How do I untag a photo by removing its label?
  phrasing_ops: 9
  slug: photoprism-labels-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Lenses API from PhotoPrism — 2 operation(s) for lenses.
  name: PhotoPrism Lenses API
  phrasing_intents:
  - id: SearchLenses
    intent: Find camera lenses
    question: How do I find lenses by make and model?
  - id: UpdateLens
    intent: Rename a lens
    question: How do I rename a lens?
  phrasing_ops: 2
  slug: photoprism-lenses-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Library API from PhotoPrism — 3 operation(s) for library.
  name: PhotoPrism Library API
  phrasing_intents:
  - id: CancelImport
    intent: Cancel the active import job
    question: How do I stop a photo import that is still running?
  - id: StartImport
    intent: Start importing photos into the library
    question: How do I import photos from a folder into PhotoPrism?
  - id: CancelIndexing
    intent: Cancel the active indexing job
    question: How do I stop the library reindexing process?
  - id: StartIndexing
    intent: Start reindexing the library
    question: How do I rebuild the PhotoPrism library index?
  phrasing_ops: 4
  slug: photoprism-library-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Links API from PhotoPrism — 2 operation(s) for links.
  name: PhotoPrism Links API
  phrasing_intents:
  - id: GetAlbumLinks
    intent: List share links for an album
    question: Which share links exist for a private album?
  - id: CreateAlbumLink
    intent: Create a share link for an album
    question: How do I let someone view an album without logging in?
  - id: DeleteAlbumLink
    intent: Delete an album share link
    question: How do I revoke a share link to an album?
  - id: UpdateAlbumLink
    intent: Update an existing album share link
    question: Can I change the expiry of a share link I already created?
  phrasing_ops: 4
  slug: photoprism-links-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Logs API from PhotoPrism — 1 operation(s) for logs.
  name: PhotoPrism Logs API
  phrasing_intents:
  - id: DeleteErrors
    intent: Clear the error log
    question: How do I clear all entries from the error log?
  - id: GetErrors
    intent: Search the error log
    question: Which errors have been logged in PhotoPrism recently?
  phrasing_ops: 2
  slug: photoprism-logs-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The MCP API from PhotoPrism — 1 operation(s) for mcp.
  name: PhotoPrism MCP API
  phrasing_intents:
  - id: ServeMCP
    intent: Send requests to the Model Context Protocol endpoint
    question: How do I send a request to the Model Context Protocol endpoint?
  phrasing_ops: 1
  slug: photoprism-mcp-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Metrics API from PhotoPrism — 1 operation(s) for metrics.
  name: PhotoPrism Metrics API
  phrasing_intents:
  - id: GetMetrics
    intent: Get Prometheus metrics for monitoring
    question: Can I scrape Prometheus metrics from my PhotoPrism instance?
  phrasing_ops: 1
  slug: photoprism-metrics-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Photos API from PhotoPrism — 17 operation(s) for photos.
  name: PhotoPrism Photos API
  phrasing_intents:
  - id: BatchPhotosApprove
    intent: Approve photos under review
    question: How do I approve several photos that are still in review?
  - id: BatchPhotosArchive
    intent: Move photos to the archive
    question: How do I archive a batch of photos?
  - id: BatchPhotosDelete
    intent: Permanently remove photos from the archive
    question: How do I permanently delete photos from the archive?
  - id: BatchPhotosEdit
    intent: Edit metadata of several photos
    question: How do I change the metadata of multiple photos at once?
  - id: BatchPhotosPrivate
    intent: Toggle private state of photos
    question: How do I make several photos private?
  - id: BatchPhotosRestore
    intent: Restore photos from the archive
    question: How do I restore photos I archived?
  - id: SearchGeo
    intent: Find photos by location
    question: Which photos were taken at a given latitude and longitude?
  - id: SearchPhotos
    intent: Search photos
    question: How do I search my photos by keyword?
  phrasing_ops: 20
  slug: photoprism-photos-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Places API from PhotoPrism — 2 operation(s) for places.
  name: PhotoPrism Places API
  phrasing_intents:
  - id: GetPlacesReverse
    intent: Look up the place at a coordinate
    question: What is the name of the place at a given latitude and longitude?
  - id: GetPlacesSearch
    intent: Search places by name
    question: How do I find places whose name matches a search term?
  phrasing_ops: 2
  slug: photoprism-places-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Services API from PhotoPrism — 4 operation(s) for services.
  name: PhotoPrism Services API
  phrasing_intents:
  - id: SearchServices
    intent: List remote service accounts
    question: Which cloud storage accounts are configured as remote services?
  - id: AddService
    intent: Add a remote service account
    question: How do I connect a new cloud storage account as a remote service?
  - id: DeleteService
    intent: Remove a remote service account
    question: How do I disconnect a cloud storage account from remote services?
  - id: GetService
    intent: Get a remote service account
    question: What URL and type does a particular remote service account use?
  - id: UpdateService
    intent: Update a remote service account
    question: How do I change the URL or credentials of an existing remote service?
  - id: GetServiceFolders
    intent: List folders on a remote service
    question: Which folders exist on a remote service account?
  - id: UploadToService
    intent: Upload files to a remote service
    question: How do I upload files to a remote service account?
  phrasing_ops: 7
  slug: photoprism-services-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  conformant_ops: 1
  description: The Settings API from PhotoPrism — 2 operation(s) for settings.
  name: PhotoPrism Settings API
  phrasing_intents:
  - id: GetConfigOptions
    intent: List backend configuration options
    question: Which backend settings can I configure in PhotoPrism?
  - id: SaveConfigOptions
    intent: Update backend configuration options
    question: How do I change the backend app name or theme?
  - id: GetSettings
    intent: Get user app settings
    question: What user interface and import settings are saved for me?
  - id: SaveSettings
    intent: Save user app settings
    question: How do I save my user interface and search settings?
  phrasing_ops: 4
  slug: photoprism-settings-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Sharing API from PhotoPrism — 3 operation(s) for sharing.
  name: PhotoPrism Sharing API
  phrasing_intents:
  - id: ShareToken
    intent: Open a shared album by token
    question: How do I open a shared photo album with a share token?
  - id: ShareTokenShared
    intent: Open a shared photo or folder
    question: How do I open a specific photo inside a shared album?
  - id: SharePreview
    intent: Get a preview image of a shared item
    question: Can I get a thumbnail preview of a shared photo?
  phrasing_ops: 3
  slug: photoprism-sharing-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Stacks API from PhotoPrism — 2 operation(s) for stacks.
  name: PhotoPrism Stacks API
  phrasing_intents:
  - id: PhotoPrimary
    intent: Set a photo's primary file
    question: How do I make one file the main image of a photo?
  - id: PhotoUnstack
    intent: Remove a file from a photo stack
    question: How do I take one file out of a stacked photo?
  phrasing_ops: 2
  slug: photoprism-stacks-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Subjects API from PhotoPrism — 3 operation(s) for subjects.
  name: PhotoPrism Subjects API
  phrasing_intents:
  - id: SearchSubjects
    intent: Find people or things in my library
    question: Who are the people or things in my photo library?
  - id: GetSubject
    intent: Get a subject's details
    question: What are the details of one subject in my library?
  - id: UpdateSubject
    intent: Update a subject's properties
    question: Can I change a person's name or bio in my library?
  - id: DislikeSubject
    intent: Remove a subject's favorite flag
    question: Can I remove the favorite flag from a subject?
  - id: LikeSubject
    intent: Mark a subject as a favorite
    question: Can I mark a person as a favorite in my library?
  phrasing_ops: 5
  slug: photoprism-subjects-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Users API from PhotoPrism — 11 operation(s) for users.
  name: PhotoPrism Users API
  phrasing_intents:
  - id: UpdateUser
    intent: Update a user's profile
    question: How do I change a user's email or role?
  - id: UploadUserAvatar
    intent: Upload a user's avatar image
    question: How do I set a profile picture for a user?
  - id: FindUserGrants
    intent: List apps connected to a user
    question: Which third-party apps have access to a user's account?
  - id: DeleteUserGrant
    intent: Disconnect an app from a user
    question: How do I revoke an app's access to a user's account?
  - id: CreateUserPasscode
    intent: Create a 2FA passcode for a user
    question: How do I generate a new two-factor passcode for a user?
  - id: ActivateUserPasscode
    intent: Activate 2FA with a verified passcode
    question: How do I turn on two-factor authentication for a user?
  - id: ConfirmUserPasscode
    intent: Verify a new 2FA passcode
    question: How do I verify a new two-factor passcode?
  - id: DeactivateUserPasscode
    intent: Deactivate 2FA and remove the passcode
    question: How do I turn off two-factor authentication for a user?
  phrasing_ops: 12
  slug: photoprism-users-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Videos API from PhotoPrism — 1 operation(s) for videos.
  name: PhotoPrism Videos API
  phrasing_intents:
  - id: GetVideo
    intent: Stream a video by hash
    question: How do I stream a video file by its SHA1 hash?
  phrasing_ops: 1
  slug: photoprism-videos-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The Vision API from PhotoPrism — 4 operation(s) for vision.
  name: PhotoPrism Vision API
  phrasing_intents:
  - id: PostVisionCaption
    intent: Generate a caption for an image
    question: Can I get a descriptive caption for a photo?
  - id: PostVisionFace
    intent: Get face embeddings from a face image
    question: Can I get the embedding vector for a person's face?
  - id: PostVisionLabels
    intent: Label an image with keywords
    question: Can I get suitable labels for a photo?
  - id: PostVisionNsfw
    intent: Check an image for adult content
    question: Is this image inappropriate or adult content?
  phrasing_ops: 4
  slug: photoprism-vision-api
- baseURL: https://demo.photoprism.app
  baseurl_source: declared
  description: The WebSocket API from PhotoPrism — 1 operation(s) for websocket.
  name: PhotoPrism WebSocket API
  phrasing_intents:
  - id: WebSocket
    intent: Open a WebSocket for real-time events
    question: How do I get real-time events from PhotoPrism?
  phrasing_ops: 1
  slug: photoprism-websocket-api
artifact_total: 41
common:
- group: other
  href: https://artifacts.apis.io/photoprism/capabilities/photoprism-capability-edges.yml
  title: PhotoPrism Business Capability Map
  type: CapabilityMap
  url: capabilities/photoprism-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-photoprism-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-photoprism-security.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-blog-security.txt
- group: agent
  href: https://artifacts.apis.io/photoprism/agentic-access/photoprism-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/photoprism-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/photoprism/plans/photoprism-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/photoprism-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/photoprism/rules/photoprism-rules.yml
  title: ''
  type: Spectral
  url: rules/photoprism-rules.yml
- group: design
  href: https://artifacts.apis.io/photoprism/vocabulary/photoprism-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/photoprism-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/photoprism/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/photoprism/data-model/photoprism-data-model.yml
  title: ''
  type: DataModel
  url: data-model/photoprism-data-model.yml
- group: operate
  href: https://artifacts.apis.io/photoprism/changelog/photoprism-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/photoprism-changelog.yml
- group: auth
  href: https://artifacts.apis.io/photoprism/authentication/photoprism-authentication.yml
  title: ''
  type: Authentication
  url: authentication/photoprism-authentication.yml
- group: design
  href: https://artifacts.apis.io/photoprism/errors/photoprism-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/photoprism-problem-types.yml
- group: design
  href: https://artifacts.apis.io/photoprism/conformance/photoprism-conformance.yml
  title: ''
  type: Conformance
  url: conformance/photoprism-conformance.yml
- group: agent
  href: https://artifacts.apis.io/photoprism/llms/photoprism-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/photoprism-llms.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-www-security.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-try-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-try-security.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-security.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-link-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-link-security.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-docs-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-docs-de-security.txt
- group: auth
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/photoprism-api-security.txt
- group: agent
  href: https://artifacts.apis.io/photoprism/well-known/photoprism-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/photoprism-well-known.yml
- group: other
  href: https://artifacts.apis.io/photoprism/hosts/photoprism-hosts.yml
  title: ''
  type: Hosts
  url: hosts/photoprism-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.photoprism.app/plus/kb/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.photoprism.app/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://blog.photoprism.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.photoprism.dev/
- group: auth
  href: https://artifacts.apis.io/photoprism/security/photoprism-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/photoprism-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/photoprism/security/photoprism-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/photoprism-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://photoprism.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.photoprism.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.photoprism.app/developer-guide/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.photoprism.app/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.photoprism.app/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.photoprism.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.photoprism.app/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/photoprism
- group: commercial
  href: https://artifacts.apis.io/photoprism/terms/photoprism-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/photoprism-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/photoprism/privacy/photoprism-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/photoprism-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/photoprism/eligibility/photoprism-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/photoprism-eligibility.yml
created: '2026-10-28'
description: PhotoPrism is an AI‑powered, privacy‑first, self‑hosted application that lets users browse, organize, and share photos and videos. It automatically tags and indexes media using machine‑learning, enabling powerful search and discovery without compromising personal data. Users can run PhotoPrism on their own servers or in the cloud, ensuring full control over their digital assets while benefiting from modern AI features and a sleek web interface.
finops:
- has_sources: true
  method: derived
  name: PhotoPrism Finops
  primary_unit: subscription
  service_category: ''
  slug: photoprism-finops
  template: false
image: https://www.photoprism.app/static/icons/logo/512.png
layout: provider
modified: '2026-10-28'
name: PhotoPrism
nav: Providers
network: true
overview: 'PhotoPrism publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Albums API, Assets API, Authentication API, and 29 more. Tagged areas include Company, Photo Management, Artificial Intelligence, Self-Hosted, and Open Source.


  The PhotoPrism catalog on APIs.io includes 1 Spectral governance ruleset.


  PhotoPrism''s developer surface includes changelog, authentication, engineering blog, documentation, API reference, getting-started guide, support, and 33 more developer resources.'
plans:
- name: PhotoPrism Plans Pricing
  plan_count: 3
  slug: photoprism-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: PhotoPrism Rate Limits
  slug: photoprism-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: PhotoPrism API Rules
  rule_count: 12
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 6
  slug: photoprism-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.26
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 55.5
    developer_ergonomics: 62.1
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/photoprism/photoprism-2026-11-03T141203.png
security:
- kind: authentication
  name: PhotoPrism Authentication
  slug: photoprism-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PhotoPrism Domain Security
  slug: photoprism-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PhotoPrism Vulnerability Disclosure
  slug: photoprism-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: album-management
  slug: photoprism-album-management
  url: https://artifacts.apis.io/photoprism/skills/photoprism-album-management.md
slug: photoprism
tags:
- Company
- Photo Management
- Artificial Intelligence
- Self-Hosted
- Open Source
website: https://photoprism.app/
---
