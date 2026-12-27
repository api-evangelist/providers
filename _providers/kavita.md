---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 251
  human_in_the_loop: 7
  name: Kavita Agentic Access
  operation_count: 524
  slug: kavita-agentic-access
  summary_line: 524 operations · 251 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Kavita provides a set of APIs for managing digital library content.
  name: Kavita API
  slug: kavita-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: All Account matters
  name: Kavita Account API
  phrasing_intents:
  - id: getApiAccountOidcAuthenticated
    intent: Check if OIDC cookies are present
    question: Are my OpenID Connect cookies still valid for the current session?
  - id: postApiAccountClearOidcLink
    intent: Remove my OIDC link
    question: How do I unlink my OpenID Connect account from Kavita?
  - id: getApiAccount
    intent: Get my current user account
    question: What username and roles does the logged-in user have?
  - id: postApiAccountResetPassword
    intent: Change my password
    question: How do I change my password on Kavita?
  - id: postApiAccountRegister
    intent: Register the first admin user
    question: How do I create the first admin account on a new Kavita server?
  - id: postApiAccountLogin
    intent: Log in and get a JWT token
    question: How do I log in and get a JWT token back?
  - id: getApiAccountRefreshAccount
    intent: Get an up-to-date user account
    question: How do I refresh my user account details after a change?
  - id: postApiAccountRefreshToken
    intent: Refresh my JWT token
    question: How do I get a new JWT token when the old one expires?
  phrasing_ops: 28
  slug: kavita-account-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Activity API from Kavita — 1 operation(s) for activity.
  name: Kavita Activity API
  phrasing_intents:
  - id: getApiActivityCurrent
    intent: List active reading sessions
    question: Which books are currently being read on the server?
  phrasing_ops: 1
  slug: kavita-activity-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Admin API from Kavita — 1 operation(s) for admin.
  name: Kavita Admin API
  phrasing_intents:
  - id: getApiAdminExists
    intent: Check whether an admin account exists
    question: Is there already an admin user set up on Kavita?
  phrasing_ops: 1
  slug: kavita-admin-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Annotation API from Kavita — 12 operation(s) for annotation.
  name: Kavita Annotation API
  phrasing_intents:
  - id: postApiAnnotationAllFiltered
    intent: Search annotations across the library
    question: How do I find annotations that match a series, reading list or person?
  - id: getApiAnnotationAll
    intent: List annotations on a chapter
    question: What annotations exist on a particular chapter?
  - id: getApiAnnotationAllForSeries
    intent: List annotations across a series
    question: Can I see every annotation made across a whole manga series?
  - id: getApiAnnotationByAnnotationId
    intent: Get one annotation
    question: How do I look up a single annotation by its ID?
  - id: postApiAnnotationCreate
    intent: Create an annotation on a chapter
    question: How do I highlight a passage and leave a comment on a chapter?
  - id: postApiAnnotationUpdate
    intent: Update an annotation
    question: Can I change the comment or spoiler flag on an annotation I made?
  - id: postApiAnnotationLike
    intent: Like an annotation
    question: How do I like an annotation I found helpful?
  - id: postApiAnnotationUnlike
    intent: Remove my like on an annotation
    question: Can I take back a like I gave on an annotation?
  phrasing_ops: 12
  slug: kavita-annotation-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Book API from Kavita — 4 operation(s) for book.
  name: Kavita Book API
  phrasing_intents:
  - id: getApiBookByChapterIdBookInfo
    intent: Get book info for the reader
    question: How do I get the title and author for an EPUB or PDF chapter?
  - id: getApiBookByChapterIdBookResources
    intent: Fetch resources inside an EPUB chapter
    question: Can I pull the images or CSS files embedded in an EPUB chapter?
  - id: getApiBookByChapterIdChapters
    intent: Get chapter mappings for an EPUB
    question: How do I build a table of contents from chapter mappings?
  - id: getApiBookByChapterIdBookPage
    intent: Get a single page of an EPUB
    question: How do I fetch one page of an EPUB chapter?
  phrasing_ops: 4
  slug: kavita-book-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: Responsible for the CBL import flow
  name: Kavita Cbl API
  phrasing_intents:
  - id: postApiCblSync
    intent: Queue a CBL reading list for sync
    question: How do I sync a CBL reading list in the background?
  - id: postApiCblFileImport
    intent: Save a CBL file to disk without importing
    question: How do I save a CBL file to disk without importing it?
  - id: postApiCblUploadCblFile
    intent: Download a CBL file from a URL and save it
    question: How do I download a CBL file from a URL and save it?
  - id: postApiCblRepoImport
    intent: Download CBL files from a GitHub repo
    question: How do I download CBL files from a GitHub repo and save them?
  - id: postApiCblReValidate
    intent: Re-validate a saved CBL file
    question: How do I re-validate a CBL file that's already saved on disk?
  - id: postApiCblFinalizeImport
    intent: Finalize importing a saved CBL file
    question: How do I finalize the import of a CBL file I already saved?
  - id: getApiCblRemapRules
    intent: List my CBL remapping rules
    question: Which CBL remapping rules have I created?
  - id: postApiCblRemapRules
    intent: Create or update a CBL remapping rule
    question: How do I map a CBL series name to a Kavita series?
  phrasing_ops: 14
  slug: kavita-cbl-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Chapter API from Kavita — 4 operation(s) for chapter.
  name: Kavita Chapter API
  phrasing_intents:
  - id: getApiChapter
    intent: Get a chapter
    question: How do I look up one chapter by its ID?
  - id: deleteApiChapter
    intent: Delete a chapter
    question: How do I remove a single chapter?
  - id: postApiChapterDeleteMultiple
    intent: Delete several chapters and orphaned volumes
    question: How do I delete multiple chapters and any volumes that end up with no chapters?
  - id: postApiChapterUpdate
    intent: Update a chapter's metadata
    question: How do I change a chapter's title, summary or genres?
  - id: getApiChapterChapterDetailPlus
    intent: Get ratings and reviews for a chapter
    question: How do I see ratings and reviews for one chapter?
  phrasing_ops: 5
  slug: kavita-chapter-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: APIs for Collections
  name: Kavita Collection API
  phrasing_intents:
  - id: getApiCollection
    intent: List my collection tags
    question: What collection tags have I created in Kavita?
  - id: deleteApiCollection
    intent: Remove a collection tag
    question: How do I delete a collection tag I no longer use?
  - id: getApiCollectionSingle
    intent: Get one collection tag
    question: What title and summary does one collection tag have?
  - id: getApiCollectionAllSeries
    intent: Find collections a series belongs to
    question: Which collections contain a particular series?
  - id: getApiCollectionNameExists
    intent: Check if a collection name is taken
    question: Is a collection name already in use?
  - id: postApiCollectionUpdate
    intent: Rename or reconfigure a collection tag
    question: How do I rename an existing collection tag?
  - id: postApiCollectionPromoteMultiple
    intent: Promote or un-promote several collections
    question: Can I promote a batch of collections at once?
  - id: postApiCollectionDeleteMultiple
    intent: Delete several collections at once
    question: Can I delete multiple collections in one call?
  phrasing_ops: 12
  slug: kavita-collection-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ColorScape API from Kavita — 3 operation(s) for colorscape.
  name: Kavita Color Scape API
  phrasing_intents:
  - id: getApiColorScapeSeries
    intent: Get a series' color scape
    question: What colors are used in a series' cover art?
  - id: getApiColorScapeVolume
    intent: Get a volume's color scape
    question: What colors does a volume use on its cover?
  - id: getApiColorScapeChapter
    intent: Get a chapter's color scape
    question: What colors are used in a chapter's cover art?
  phrasing_ops: 3
  slug: kavita-colorscape-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: Responsible for interacting and creating Devices
  name: Kavita Device API
  phrasing_intents:
  - id: postApiDeviceCreate
    intent: Register a new reading device
    question: How do I register a new PocketBook or Kindle as a Kavita reading device?
  - id: postApiDeviceUpdate
    intent: Update a registered reading device
    question: Can I change the name or email of a device I already registered?
  - id: deleteApiDevice
    intent: Unregister a device
    question: How do I unregister a device from my account?
  - id: getApiDevice
    intent: List my registered devices
    question: Which devices have I registered with Kavita?
  - id: postApiDeviceSendTo
    intent: Send chapters to a device
    question: How do I push specific chapters to a device?
  - id: postApiDeviceSendSeriesTo
    intent: Send a whole series to a device
    question: Can I send an entire series to a device in one request?
  - id: getApiDeviceClientDevices
    intent: List my client devices
    question: Which devices are currently connected to my Kavita account?
  - id: getApiDeviceClientAllDevices
    intent: List all devices across the user
    question: Can I see every device my account has ever used?
  phrasing_ops: 10
  slug: kavita-device-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: All APIs related to downloading entities from the system. Requires Download Role or Admin Role.
  name: Kavita Download API
  phrasing_intents:
  - id: getApiDownloadVolumeSize
    intent: Get the size of a volume
    question: How many bytes does a manga volume take up?
  - id: postApiDownloadBulkVolumeSize
    intent: Get the sizes of several volumes
    question: Can I check the sizes of a list of volumes at once?
  - id: getApiDownloadChapterSize
    intent: Get the size of a chapter
    question: How big is a single chapter in bytes?
  - id: postApiDownloadBulkChapterSize
    intent: Get the sizes of several chapters
    question: Can I find out how big a batch of chapters is?
  - id: getApiDownloadSeriesSize
    intent: Get the size of a series
    question: How many bytes does an entire series take up?
  - id: getApiDownloadReadinglistSize
    intent: Get the size of a reading list
    question: How big is the reading list I'm working on?
  - id: postApiDownloadBulkReadinglistSize
    intent: Get the sizes of several reading lists
    question: Can I check the sizes of a list of reading lists at once?
  - id: postApiDownloadBulkSeriesSize
    intent: Get the sizes of several series
    question: Can I find out how big a batch of series is?
  phrasing_ops: 12
  slug: kavita-download-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Email API from Kavita — 1 operation(s) for email.
  name: Kavita Email API
  phrasing_intents:
  - id: getApiEmailAll
    intent: List all email settings
    question: What email settings are configured in Kavita?
  phrasing_ops: 1
  slug: kavita-email-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Filter API from Kavita — 11 operation(s) for filter.
  name: Kavita Filter API
  phrasing_intents:
  - id: postApiFilterUpdateSeries
    intent: Create or update a series filter
    question: How do I save a filter that finds series matching certain statements?
  - id: postApiFilterUpdateReadingList
    intent: Create or update a reading list filter
    question: How do I save a filter for my reading lists?
  - id: postApiFilterUpdatePerson
    intent: Create or update a person filter
    question: How do I save a filter for people in my library?
  - id: postApiFilterUpdateAnnotation
    intent: Create or update an annotation filter
    question: How do I save a filter for annotations?
  - id: getApiFilter
    intent: List all smart filters
    question: What smart filters have I saved?
  - id: deleteApiFilter
    intent: Delete a smart filter
    question: How do I delete a smart filter I no longer use?
  - id: postApiFilterEncodeSeries
    intent: Encode a series filter into a string
    question: How do I turn a series filter into a string I can share?
  - id: postApiFilterEncodeReadingList
    intent: Encode a reading list filter into a string
    question: How do I encode a reading list filter for sharing?
  phrasing_ops: 12
  slug: kavita-filter-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Font API from Kavita — 4 operation(s) for font.
  name: Kavita Font API
  phrasing_intents:
  - id: getApiFontAll
    intent: List all fonts
    question: Which fonts are available for Kavita to render?
  - id: getApiFont
    intent: Get a font file
    question: How do I download a specific font file?
  - id: deleteApiFont
    intent: Remove a font family
    question: How do I remove a font family from the system?
  - id: postApiFontUpload
    intent: Upload a font file
    question: How do I upload a custom font file?
  - id: postApiFontUploadByUrl
    intent: Add a font from a URL
    question: Can I add a font by pointing to its URL?
  phrasing_ops: 5
  slug: kavita-font-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Health API from Kavita — 1 operation(s) for health.
  name: Kavita Health API
  phrasing_intents:
  - id: getApiHealth
    intent: Check the Kavita server health
    question: Is my Kavita server up and responding?
  phrasing_ops: 1
  slug: kavita-health-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: Responsible for servicing up images stored in Kavita for entities
  name: Kavita Image API
  phrasing_intents:
  - id: getApiImageChapterCover
    intent: Get a chapter's cover image
    question: How do I get the cover image for a chapter?
  - id: getApiImageLibraryCover
    intent: Get a library's cover image
    question: How do I get the cover image for a library?
  - id: getApiImageVolumeCover
    intent: Get a volume's cover image
    question: How do I get the cover image for a volume?
  - id: getApiImageSeriesCover
    intent: Get a series' cover image
    question: How do I get the cover image for a series?
  - id: getApiImageCollectionCover
    intent: Get a collection's cover image
    question: How do I get the cover image for a collection?
  - id: getApiImageReadinglistCover
    intent: Get a reading list's cover image
    question: How do I get the cover image for a reading list?
  - id: getApiImageBookmark
    intent: Get a bookmark's thumbnail image
    question: How do I get the thumbnail image of a bookmarked page in a chapter?
  - id: getApiImageWebLink
    intent: Get the image for a web link
    question: How do I get the image associated with a web link?
  phrasing_ops: 15
  slug: kavita-image-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The KavitaPlusAudit API from Kavita — 6 operation(s) for kavitaplusaudit.
  name: Kavita Kavita Plus Audit API
  phrasing_intents:
  - id: postApiKavitaPlusAuditEntries
    intent: List Kavita+ audit events
    question: Which Kavita+ audit events happened on a series?
  - id: getApiKavitaPlusAuditEntriesSeriesBySeriesId
    intent: Get audit events for one series
    question: What happened in the Kavita+ audit for a single series?
  - id: getApiKavitaPlusAuditStats
    intent: Get admin audit aggregate stats
    question: What are the aggregate Kavita+ audit stats for the admin feed?
  - id: getApiKavitaPlusAuditMyStats
    intent: Get my Kavita+ activity stats
    question: What are my own Kavita+ activity stats?
  - id: postApiKavitaPlusAuditMyActivity
    intent: List my Kavita+ activity
    question: What has my own Kavita+ activity been?
  - id: getApiKavitaPlusAuditFailedScrobbleEvents
    intent: List failed scrobble events for Kavita Plus
    question: Which failed scrobble events does Kavita Plus audit log?
  phrasing_ops: 6
  slug: kavita-kavitaplusaudit-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The endpoint to interface with Koreader's Progress Sync plugin.
  name: Kavita Koreader API
  phrasing_intents:
  - id: getApiKoreaderByApiKeyUsersAuth
    intent: Authenticate a Kobo reader API key
    question: How do I check that a Kobo reader API key is valid?
  - id: putApiKoreaderByApiKeySyncsProgress
    intent: Sync a reader's book progress
    question: How do I send a Kobo reader's reading progress back to Kavita?
  - id: getApiKoreaderByApiKeySyncsProgressByEbookHash
    intent: Get a reader's progress on a book
    question: How far has a Kobo reader progressed on a particular book?
  phrasing_ops: 3
  slug: kavita-koreader-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Library API from Kavita — 25 operation(s) for library.
  name: Kavita Library API
  phrasing_intents:
  - id: postApiLibraryCreate
    intent: Create a library
    question: How do I add a new manga or comic library?
  - id: getApiLibraryList
    intent: List directories in a library path
    question: What directories are in a given library path?
  - id: postApiLibraryHasFilesAtRoot
    intent: Check for files at library roots
    question: Are there supported files at the root of my library folders?
  - id: getApiLibrary
    intent: Get a library
    question: What type and name does a specific library have?
  - id: getApiLibraryLibraries
    intent: List all libraries
    question: Which libraries exist on the server?
  - id: getApiLibraryUserLibraries
    intent: List libraries a user has access to
    question: Which libraries can a particular user access?
  - id: getApiLibraryJumpBar
    intent: Get a library's jump bar
    question: How do I get the jump bar for a library?
  - id: postApiLibraryGrantAccess
    intent: Grant a user access to a library
    question: How do I give a user access to a library?
  phrasing_ops: 25
  slug: kavita-library-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The License API from Kavita — 12 operation(s) for license.
  name: Kavita License API
  phrasing_intents:
  - id: getApiLicenseValidLicense
    intent: Check whether the license is valid
    question: Is my Kavita+ license still valid?
  - id: getApiLicenseHasLicense
    intent: Check whether any license is registered
    question: Has a license been registered with this Kavita instance?
  - id: getApiLicenseInfo
    intent: Get the latest license info
    question: What does the latest Kavita+ license info say?
  - id: deleteApiLicense
    intent: Remove the Kavita+ license
    question: How do I remove the Kavita+ license from my server?
  - id: postApiLicense
    intent: Register a Kavita+ license
    question: How do I register a Kavita+ license on my server?
  - id: postApiLicenseReset
    intent: Break the registration link to Kavita+
    question: How do I unlink this instance from Kavita+?
  - id: postApiLicenseResendLicense
    intent: Resend the welcome email
    question: How do I resend the welcome email to the license holder?
  - id: getApiLicenseProviderHealth
    intent: Check Kavita+ provider health
    question: Are the Kavita+ providers up and healthy?
  phrasing_ops: 13
  slug: kavita-license-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Locale API from Kavita — 1 operation(s) for locale.
  name: Kavita Locale API
  phrasing_intents:
  - id: getApiLocale
    intent: List locales available on the server
    question: Which locales does Kavita support?
  phrasing_ops: 1
  slug: kavita-locale-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: All things centered around Managing the Kavita instance, that isn't aligned with an entity
  name: Kavita Manage API
  phrasing_intents:
  - id: postApiManageSeriesMetadata
    intent: Find series that match metadata
    question: Which of my series have metadata matches?
  - id: getApiManageMatchedSeriesCounts
    intent: Count matched series
    question: How many of my series have metadata matches?
  phrasing_ops: 2
  slug: kavita-manage-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Metadata API from Kavita — 14 operation(s) for metadata.
  name: Kavita Metadata API
  phrasing_intents:
  - id: getApiMetadataGenres
    intent: List metadata genres
    question: What genres are available in my Kavita library?
  - id: postApiMetadataGenresWithCounts
    intent: List genres with series counts
    question: How many series and chapters use each genre?
  - id: getApiMetadataPeopleByRole
    intent: List people by role
    question: Who are the writers or artists in my library?
  - id: getApiMetadataPeople
    intent: List metadata people
    question: Who are the creators in my library?
  - id: getApiMetadataTags
    intent: List metadata tags
    question: What tags are used across my library?
  - id: getApiMetadataReadinglistTags
    intent: List reading list tags
    question: What tags are used on my reading lists?
  - id: postApiMetadataTagsWithCounts
    intent: List tags with series counts
    question: How many series and chapters use each tag?
  - id: getApiMetadataAgeRatings
    intent: List age ratings
    question: What age ratings are available in my library?
  phrasing_ops: 14
  slug: kavita-metadata-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The OAuth API from Kavita — 2 operation(s) for oauth.
  name: Kavita OAuth API
  phrasing_intents:
  - id: getApiOAuthStart
    intent: Start the KavitaPlus OAuth login
    question: How do I start the KavitaPlus OAuth login flow?
  - id: getApiOAuthCallback
    intent: Complete the KavitaPlus OAuth callback
    question: How do I finish the KavitaPlus OAuth login after the redirect?
  phrasing_ops: 2
  slug: kavita-oauth-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Oidc API from Kavita — 2 operation(s) for oidc.
  name: Kavita Oidc API
  phrasing_intents:
  - id: getOidcLogin
    intent: Start an OIDC login
    question: How do I send a user to the OpenID Connect login page?
  - id: getOidcLogout
    intent: Log the user out of OIDC
    question: How do I log a user out of the OpenID Connect session?
  phrasing_ops: 2
  slug: kavita-oidc-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Opds API from Kavita — 21 operation(s) for opds.
  name: Kavita Opds API
  phrasing_intents:
  - id: postApiOpdsByApiKey
    intent: Post to the OPDS catalogue
    question: Is there a POST form of the OPDS catalogue?
  - id: getApiOpdsByApiKey
    intent: Get the OPDS catalogue
    question: How do I get the OPDS catalogue for my Kavita library?
  - id: getApiOpdsByApiKeySmartFiltersByFilterId
    intent: Get one smart filter
    question: How do I fetch a single smart filter by its ID?
  - id: getApiOpdsByApiKeySmartFilters
    intent: List smart filters
    question: What smart filters have I saved?
  - id: getApiOpdsByApiKeyLibraries
    intent: List OPDS libraries
    question: Which libraries are available through OPDS?
  - id: getApiOpdsByApiKeyWantToRead
    intent: Get OPDS want-to-read list
    question: What do I have on my want-to-read list?
  - id: getApiOpdsByApiKeyCollections
    intent: List OPDS collections
    question: Which collections do I have in OPDS?
  - id: getApiOpdsByApiKeyCollectionsByCollectionId
    intent: List series in an OPDS collection
    question: What series are in a particular OPDS collection?
  phrasing_ops: 22
  slug: kavita-opds-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: For the Panels app explicitly
  name: Kavita Panels API
  phrasing_intents:
  - id: postApiPanelsSaveProgress
    intent: Save a chapter's reading progress
    question: How do I save where a reader left off in a chapter?
  - id: getApiPanelsGetProgress
    intent: Get a chapter's reading progress
    question: What page has a reader reached in a chapter?
  phrasing_ops: 2
  slug: kavita-panels-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Person API from Kavita — 10 operation(s) for person.
  name: Kavita Person API
  phrasing_intents:
  - id: getApiPerson
    intent: Look up a person by name
    question: How do I find a person by name in Kavita?
  - id: getApiPersonSearch
    intent: Search people by name or alias
    question: How do I find a person by name or alias?
  - id: getApiPersonRoles
    intent: List roles for a person
    question: What roles are assigned to a person?
  - id: postApiPersonAll
    intent: Browse authors and artists
    question: How do I browse all authors and artists in Kavita?
  - id: postApiPersonUpdate
    intent: Update a person's profile
    question: How do I change a person's name or aliases?
  - id: getApiPersonCoversdbImage
    intent: Get a CoversDB image for a person
    question: Can I get a CoversDB image for a person?
  - id: getApiPersonSeriesKnownFor
    intent: List series a person is known for
    question: Which series is a person most known for?
  - id: getApiPersonChaptersByRole
    intent: List chapters a person worked on by role
    question: Which chapters did a person work on in a given role?
  phrasing_ops: 10
  slug: kavita-person-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Plugin API from Kavita — 5 operation(s) for plugin.
  name: Kavita Plugin API
  phrasing_intents:
  - id: postApiPluginAuthenticate
    intent: Authenticate a plugin with Kavita
    question: How does a plugin authenticate against the Kavita server?
  - id: getApiPluginVersion
    intent: Get the Kavita server version
    question: Which version of Kavita is my server running?
  - id: getApiPluginAuthkeyExpires
    intent: Check when the plugin auth key expires
    question: When does the auth key my plugin uses expire?
  - id: getApiPluginParse
    intent: Parse a media name into its parts
    question: How do I break a media title like 'Naruto S01E01' into its show, season and episode?
  - id: postApiPluginParseBulk
    intent: Parse many media names at once
    question: Can I parse a whole list of media titles in one request?
  phrasing_ops: 5
  slug: kavita-plugin-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: Responsible for providing external ratings for Series
  name: Kavita Rating API
  phrasing_intents:
  - id: postApiRatingSeries
    intent: Rate a series
    question: How do I rate an entire series?
  - id: postApiRatingChapter
    intent: Rate a chapter
    question: How do I rate a single chapter?
  - id: getApiRatingOverallSeries
    intent: Get a series' overall rating
    question: What is the overall rating for a series?
  - id: getApiRatingOverallChapter
    intent: Get a chapter's overall rating
    question: What is the overall rating for a chapter?
  phrasing_ops: 4
  slug: kavita-rating-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: For all things regarding reading, mainly focusing on non-Book related entities
  name: Kavita Reader API
  phrasing_intents:
  - id: getApiReaderPdf
    intent: Get the PDF of a chapter
    question: How do I fetch the full PDF of a manga chapter for reading?
  - id: getApiReaderImage
    intent: Get one page image of a chapter
    question: How do I load a single page of a manga chapter as an image?
  - id: getApiReaderThumbnail
    intent: Get a thumbnail of a chapter page
    question: How do I get a small thumbnail of a page in a chapter?
  - id: getApiReaderBookmarkImage
    intent: Get an image from a user's bookmarks
    question: How do I read a page from my own bookmarked manga?
  - id: getApiReaderFileDimensions
    intent: Get page dimensions of a chapter
    question: How many pages does a chapter have and what are their sizes?
  - id: getApiReaderChapterInfo
    intent: Get information about a chapter
    question: What do I need to know before starting to read a chapter?
  - id: getApiReaderBookmarkInfo
    intent: Get bookmark info for a series
    question: What chapters in a series have bookmarks?
  - id: postApiReaderMarkChapterRead
    intent: Mark a chapter as read
    question: How do I mark one chapter as read so it stops showing in my unread list?
  phrasing_ops: 39
  slug: kavita-reader-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ReadingProfile API from Kavita — 12 operation(s) for readingprofile.
  name: Kavita Reading Profile API
  phrasing_intents:
  - id: getApiReadingProfileAll
    intent: List all reading profiles
    question: Which reading profiles are defined for my user?
  - id: getApiReadingProfileByLibraryIdBySeriesId
    intent: Find the reading profile for a series
    question: What reading profile applies to a particular series?
  - id: getApiReadingProfileSeries
    intent: List reading profiles bound to a series
    question: Which reading profiles are bound to a series?
  - id: postApiReadingProfileSeries
    intent: Set the implicit profile for a series
    question: How do I change the reader settings for a series during reading?
  - id: getApiReadingProfileLibrary
    intent: List reading profiles bound to a library
    question: Which reading profiles are bound to a library?
  - id: postApiReadingProfileCreate
    intent: Create a reading profile
    question: How do I create a new reading profile?
  - id: postApiReadingProfilePromote
    intent: Promote an implicit profile to a user profile
    question: How do I turn an implicit profile into a user profile?
  - id: postApiReadingProfileUpdateParent
    intent: Update a series' non-implicit profile
    question: How do I change the reader settings on a series' bound profile?
  phrasing_ops: 16
  slug: kavita-readingprofile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Review API from Kavita — 4 operation(s) for review.
  name: Kavita Review API
  phrasing_intents:
  - id: postApiReviewSeries
    intent: Review a series
    question: How do I rate a series I've read?
  - id: deleteApiReviewSeries
    intent: Delete a series review
    question: How do I remove my review on a series?
  - id: postApiReviewChapter
    intent: Review a chapter
    question: How do I rate a single chapter of a series?
  - id: deleteApiReviewChapter
    intent: Delete a chapter review
    question: How do I remove my review on a chapter?
  - id: getApiReviewAll
    intent: List all my reviews
    question: What have I reviewed across all my series?
  - id: getApiReviewMySeries
    intent: Get my series reviews
    question: Which series have I reviewed?
  phrasing_ops: 6
  slug: kavita-review-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Scrobbling API from Kavita — 19 operation(s) for scrobbling.
  name: Kavita Scrobbling API
  phrasing_intents:
  - id: getApiScrobblingScrobbleSettings
    intent: List my scrobble providers
    question: Which scrobble providers are set up for my Kavita account?
  - id: postApiScrobblingUpdateScrobbleSettings
    intent: Update scrobble settings for a provider
    question: How do I sync my Kavita progress with a specific scrobble provider?
  - id: postApiScrobblingUpdateUserScrobbleProvider
    intent: Authenticate a scrobble provider
    question: How do I connect my AniList or MyAnimeList account to Kavita?
  - id: postApiScrobblingGenerateScrobbleEvents
    intent: Generate scrobble events for one provider
    question: Can I generate scrobble events from my history for just one provider?
  - id: postApiScrobblingGenerateScrobbleEventsAll
    intent: Generate scrobble events for all providers
    question: How do I generate scrobble events for every scrobble provider at once?
  - id: getApiScrobblingTokenExpired
    intent: Check if a scrobble provider token has expired
    question: Has my AniList token expired?
  - id: getApiScrobblingExpiredTokens
    intent: List my expired scrobble tokens
    question: Which scrobble provider tokens have expired for my account?
  - id: getApiScrobblingScrobbleErrors
    intent: List scrobbling errors
    question: What scrobbling errors have happened on my Kavita instance?
  phrasing_ops: 19
  slug: kavita-scrobbling-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: Responsible for the Search interface from the UI
  name: Kavita Search API
  phrasing_intents:
  - id: getApiSearchSeriesForMangafile
    intent: Find the series a manga file belongs to
    question: Which manga series does a given manga file belong to?
  - id: getApiSearchSeriesForChapter
    intent: Find the series a chapter belongs to
    question: Which manga series does a chapter belong to?
  - id: getApiSearchSearch
    intent: Search manga, chapters and files
    question: How do I search manga series, chapters and files by text?
  - id: getApiSearchChaptersBySeries
    intent: List chapters of a manga series
    question: What chapters exist for a manga series?
  phrasing_ops: 4
  slug: kavita-search-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Series API from Kavita — 31 operation(s) for series.
  name: Kavita Series API
  phrasing_intents:
  - id: postApiSeriesV2
    intent: Search series with filters
    question: How do I find series that match certain statements?
  - id: getApiSeriesBySeriesId
    intent: Get a series by ID
    question: How do I fetch one series by its ID?
  - id: deleteApiSeriesBySeriesId
    intent: Delete a series
    question: How do I remove a series from Kavita?
  - id: postApiSeriesDeleteMultiple
    intent: Delete several series at once
    question: How do I delete multiple series from Kavita in one request?
  - id: getApiSeriesVolumes
    intent: List a series's volumes with progress
    question: How do I see every volume of a series with reading progress?
  - id: getApiSeriesVolume
    intent: Get one volume of a series
    question: How do I fetch a single volume by its ID?
  - id: getApiSeriesChapter
    intent: Get one chapter of a series
    question: How do I fetch a single chapter by its ID?
  - id: postApiSeriesUpdate
    intent: Update a series
    question: How do I rename a series or change its sort name?
  phrasing_ops: 33
  slug: kavita-series-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Server API from Kavita — 22 operation(s) for server.
  name: Kavita Server API
  phrasing_intents:
  - id: postApiServerClearCache
    intent: Clear the Kavita cache
    question: How do I clear the Kavita cache manually?
  - id: postApiServerCleanupWantToRead
    intent: Clear want-to-read series
    question: How do I remove want-to-read series I no longer care about?
  - id: postApiServerCleanup
    intent: Run nightly maintenance
    question: Can I run the nightly maintenance tasks on demand?
  - id: postApiServerBackupDb
    intent: Back up the database
    question: How do I back up the Kavita database manually?
  - id: postApiServerAnalyzeFiles
    intent: Re-analyze files for statistics
    question: Why do my v0.7 statistics not work, and how do I fix it?
  - id: getApiServerServerInfoSlim
    intent: Get basic server info
    question: What version and build is my Kavita server running?
  - id: postApiServerConvertMedia
    intent: Schedule media conversion
    question: How do I trigger media conversion for my books?
  - id: getApiServerLogs
    intent: Download log files as a zip
    question: How do I download all Kavita log files?
  phrasing_ops: 22
  slug: kavita-server-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Settings API from Kavita — 18 operation(s) for settings.
  name: Kavita Settings API
  phrasing_intents:
  - id: getApiSettingsBaseUrl
    intent: Get the instance base URL
    question: What base URL is set for this Kavita instance?
  - id: getApiSettings
    intent: Get the server settings
    question: What are the current server settings?
  - id: postApiSettings
    intent: Update server settings
    question: How do I change the server port or logging level?
  - id: postApiSettingsReset
    intent: Reset all server settings to defaults
    question: How do I restore all server settings to their defaults?
  - id: postApiSettingsResetIpAddresses
    intent: Reset the allowed IP addresses
    question: How do I clear the list of allowed IP addresses?
  - id: postApiSettingsResetBaseUrl
    intent: Reset the base URL
    question: How do I remove the base URL setting?
  - id: getApiSettingsIsEmailSetup
    intent: Check if email is set up
    question: Is email configured on this server?
  - id: getApiSettingsTaskFrequencies
    intent: List task scheduling frequencies
    question: What cron values can I use for scheduled tasks?
  phrasing_ops: 20
  slug: kavita-settings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Stats API from Kavita — 34 operation(s) for stats.
  name: Kavita Stats API
  phrasing_intents:
  - id: getApiStatsServerStats
    intent: Get overall Kavita server stats
    question: How many books, comics and manga does my Kavita server hold?
  - id: getApiStatsServerCountPublicationStatus
    intent: Count items by publication status
    question: How many comics are still in publication versus finished?
  - id: getApiStatsServerCountMangaFormat
    intent: Count manga by format
    question: How many manga are in digital format versus print?
  - id: getApiStatsPopularDecades
    intent: List the most popular decades for series
    question: Which decades are the most popular for series on my server?
  - id: getApiStatsPopularLibraries
    intent: List the most popular libraries
    question: Which libraries are the most popular on my server?
  - id: getApiStatsPopularSeries
    intent: List the most popular series
    question: Which series are the most popular on my server?
  - id: getApiStatsPopularReadingList
    intent: List the top 5 most popular reading lists
    question: What are the top 5 most popular reading lists?
  - id: getApiStatsPopularGenres
    intent: List the most popular genres
    question: Which genres are the most popular on my server?
  phrasing_ops: 34
  slug: kavita-stats-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: Responsible for anything that deals with Streams (SmartFilters, ExternalSource, DashboardStream, SideNavStream)
  name: Kavita Stream API
  phrasing_intents:
  - id: getApiStreamDashboard
    intent: Get the user's stream dashboard layout
    question: What does my Kavita stream dashboard currently look like?
  - id: getApiStreamSidenav
    intent: Get the user's side navigation
    question: What items appear in my side nav?
  - id: getApiStreamExternalSources
    intent: List external sources
    question: Which external sources are connected to my Kavita account?
  - id: postApiStreamCreateExternalSource
    intent: Create an external source
    question: How do I add a new external source like a library host?
  - id: postApiStreamUpdateExternalSource
    intent: Update an existing external source
    question: Can I change the host or API key of an external source?
  - id: postApiStreamExternalSourceExists
    intent: Check if an external source host is unique
    question: Is a given external source host already taken by another user?
  - id: deleteApiStreamDeleteExternalSource
    intent: Delete an external source
    question: How do I remove an external source from my account?
  - id: postApiStreamAddDashboardStream
    intent: Add a smart filter to the dashboard
    question: How do I put a smart filter on my dashboard?
  phrasing_ops: 17
  slug: kavita-stream-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: All APIs are for Tachiyomi extension and app. They have hacks for our implementation and should not be used for any other purposes.
  name: Kavita Tachiyomi API
  phrasing_intents:
  - id: getApiTachiyomiLatestChapter
    intent: Get the latest Tachiyomi chapter of a series
    question: What is the latest chapter of a manga series in Tachiyomi?
  - id: postApiTachiyomiMarkChapterUntilAsRead
    intent: Mark chapters up to a number as read
    question: How do I mark all chapters of a series up to a certain number as read?
  phrasing_ops: 2
  slug: kavita-tachiyomi-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Theme API from Kavita — 6 operation(s) for theme.
  name: Kavita Theme API
  phrasing_intents:
  - id: getApiTheme
    intent: List all themes
    question: Which themes are available to choose from?
  - id: deleteApiTheme
    intent: Delete a theme
    question: Can I delete a theme that users are still using?
  - id: postApiThemeUpdateDefault
    intent: Set a theme as the default
    question: How do I make a theme the default one for new users?
  - id: getApiThemeDownloadContent
    intent: Get a theme's CSS content
    question: What CSS does a theme use?
  - id: getApiThemeBrowse
    intent: Browse downloadable themes
    question: Where can I find new themes to install?
  - id: postApiThemeDownloadTheme
    intent: Download a theme from upstream
    question: How do I install a theme from the theme store?
  - id: postApiThemeUploadTheme
    intent: Upload a theme file
    question: How do I install a custom theme file?
  phrasing_ops: 7
  slug: kavita-theme-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Upload API from Kavita — 13 operation(s) for upload.
  name: Kavita Upload API
  phrasing_intents:
  - id: postApiUploadUploadByUrl
    intent: Upload an image from a URL for covers
    question: How do I upload a cover image from a URL for a series or chapter?
  - id: postApiUploadUploadChapterCover
    intent: Upload a chapter cover image
    question: How do I set a cover image for a single chapter?
  - id: postApiUploadUploadVolumeCover
    intent: Upload a volume cover image
    question: How do I upload a cover for a volume?
  - id: postApiUploadUploadSeriesCover
    intent: Upload a series cover image
    question: How do I upload a cover image for a series?
  - id: postApiUploadUploadByFile
    intent: Upload an image file for covers
    question: How do I upload a cover image from a file on my computer?
  - id: postApiUploadSeries
    intent: Replace a series cover with a base64 image
    question: How do I replace a series cover with a base64-encoded image?
  - id: postApiUploadCollection
    intent: Replace a collection cover with a base64 image
    question: How do I replace a collection's cover image?
  - id: postApiUploadReadingList
    intent: Replace a reading list cover
    question: How do I upload a cover image for a reading list?
  phrasing_ops: 13
  slug: kavita-upload-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Users API from Kavita — 10 operation(s) for users.
  name: Kavita Users API
  phrasing_intents:
  - id: deleteApiUsersDeleteUser
    intent: Delete a user account
    question: How do I remove a user from my Kavita server?
  - id: getApiUsers
    intent: List all users on the server
    question: Who are all the users on my Kavita server?
  - id: getApiUsersProfileInfo
    intent: Get a user's profile information
    question: What profile information is stored for a user?
  - id: getApiUsersHasProfileShared
    intent: Check if a user shares their profile
    question: Is a user's profile sharing turned on?
  - id: getApiUsersHasReadingProgress
    intent: Check if a user has reading progress
    question: Does a user have any reading progress in a library?
  - id: getApiUsersHasLibraryAccess
    intent: Check if a user has library access
    question: Can a user access a particular library?
  - id: postApiUsersUpdatePreferences
    intent: Update a user's preferences
    question: How do I change my theme and locale settings in Kavita?
  - id: getApiUsersGetPreferences
    intent: Get a user's preferences
    question: What preferences are saved for the current user?
  phrasing_ops: 10
  slug: kavita-users-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Volume API from Kavita — 3 operation(s) for volume.
  name: Kavita Volume API
  phrasing_intents:
  - id: getApiVolume
    intent: Get a volume by ID
    question: How do I look up one volume by its ID?
  - id: deleteApiVolume
    intent: Delete a volume
    question: How do I remove a volume from the database?
  - id: postApiVolumeUpdate
    intent: Update a volume's metadata
    question: How do I update the metadata of a volume?
  - id: postApiVolumeMultiple
    intent: Delete several volumes at once
    question: How do I delete many volumes in one request?
  phrasing_ops: 4
  slug: kavita-volume-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: Responsible for all things Want To Read
  name: Kavita Want To Read API
  phrasing_intents:
  - id: postApiWantToReadV2
    intent: Search the want-to-read list
    question: Which series does the logged-in user have on their want-to-read list?
  - id: getApiWantToRead
    intent: Check whether a series is on want-to-read
    question: Is a particular series on my want-to-read list?
  - id: postApiWantToReadAddSeries
    intent: Add series to want-to-read
    question: How do I add series to my want-to-read list?
  - id: postApiWantToReadRemoveSeries
    intent: Remove series from want-to-read
    question: How do I take series off my want-to-read list?
  phrasing_ops: 4
  slug: kavita-wanttoread-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Reading List API from Kavita — 26 operation(s) for reading list.
  name: Kavita Reading List API
  phrasing_intents:
  - id: getApiReadingList
    intent: Get one reading list
    question: How do I fetch a single reading list by its ID?
  - id: deleteApiReadingList
    intent: Delete a reading list
    question: How do I delete a reading list?
  - id: postApiReadingListLists
    intent: List a user's reading lists
    question: What reading lists do I have?
  - id: postApiReadingListAll
    intent: Search a user's reading lists
    question: How do I search reading lists by a series or person?
  - id: getApiReadingListListsForSeries
    intent: Find reading lists a series is in
    question: Which reading lists contain a particular series?
  - id: getApiReadingListListsForChapter
    intent: Find reading lists a chapter is in
    question: Which reading lists include a given chapter?
  - id: getApiReadingListItems
    intent: List items in a reading list
    question: What items are in a reading list?
  - id: postApiReadingListUpdatePosition
    intent: Reorder an item in a reading list
    question: How do I move an item to a new position in a reading list?
  phrasing_ops: 27
  slug: kavita-reading-list-api
artifact_total: 53
common:
- group: other
  href: https://artifacts.apis.io/kavita/capabilities/kavita-capability-edges.yml
  title: Kavita Business Capability Map
  type: CapabilityMap
  url: capabilities/kavita-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kavita/agentic-access/kavita-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kavita-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kavita/rules/kavita-rules.yml
  title: ''
  type: Spectral
  url: rules/kavita-rules.yml
- group: design
  href: https://artifacts.apis.io/kavita/json-ld/kavita-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kavita-context.jsonld
- group: design
  href: https://artifacts.apis.io/kavita/vocabulary/kavita-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kavita-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kavita/data-model/kavita-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kavita-data-model.yml
- group: design
  href: https://artifacts.apis.io/kavita/conformance/kavita-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kavita-conformance.yml
- group: other
  href: https://artifacts.apis.io/kavita/hosts/kavita-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kavita-hosts.yml
- group: other
  href: https://artifacts.apis.io/kavita/vendors/kavita-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kavita-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kavita/authentication/kavita-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kavita-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kavita/security/kavita-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kavita-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kavitareader.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wiki.kavitareader.com/
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.kavitareader.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://wiki.kavitareader.com/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/b52wT37kt7
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kareadita
created: '2026-10-28'
description: Kavita is an open-source, self‑hosted digital library platform that lets users organize, read, and share EPUB, PDF, comics, and manga collections. It offers built‑in readers with multiple viewing modes, OPDS support, rich metadata handling, user management via OIDC or native logins, and extensive customization options. The platform is free, privacy‑friendly, and can be deployed quickly to serve personal or community reading needs.
image: https://www.kavitareader.com/assets/images/og-image.png
jsonld:
- class_count: 120
  name: Kavita Context
  property_count: 333
  slug: kavita-context
layout: provider
modified: '2026-10-28'
name: Kavita
nav: Providers
network: true
overview: 'Kavita publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Account API, Activity API, Admin API, and 45 more. Tagged areas include Company, Digital Library, Open Source, Self-Hosted, and EPUB.


  The Kavita catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kavita''s developer surface includes authentication, documentation, getting-started guide, support, and 13 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Kavita API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: kavita-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 51.7
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kavita/kavita-2026-11-03T134332.png
security:
- kind: authentication
  name: Kavita Authentication
  slug: kavita-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kavita Domain Security
  slug: kavita-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kavita
tags:
- Company
- Digital Library
- Open Source
- Self-Hosted
- EPUB
- PDF
website: https://kavitareader.com/
---
