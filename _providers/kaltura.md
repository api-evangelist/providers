---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1233
  human_in_the_loop: 29
  name: Kaltura Agentic Access
  operation_count: 1236
  slug: kaltura-agentic-access
  summary_line: 1236 operations · 1233 acting · 29 human-in-the-loop
api_count: 2
apis:
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Manage access control profiles
  name: Kaltura Access Control Profile API
  phrasing_intents:
  - id: accessControlProfile.add
    intent: Create an access control profile
    question: How do I create a new access control profile for a partner?
  - id: accessControlProfile.delete
    intent: Delete an access control profile
    question: How do I delete an access control profile by its ID?
  - id: accessControlProfile.get
    intent: Get an access control profile
    question: How do I look up one access control profile by ID?
  - id: accessControlProfile.list
    intent: List access control profiles
    question: Which access control profiles exist for my partner?
  - id: accessControlProfile.update
    intent: Update an access control profile
    question: How do I change the settings of an existing access control profile?
  phrasing_ops: 5
  slug: kaltura-accesscontrolprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: api for getting analytics data
  name: Kaltura Analytics API
  phrasing_intents:
  - id: analytics.query
    intent: Run an analytics query
    question: How do I pull analytics data for a specific date range?
  phrasing_ops: 1
  slug: kaltura-analytics-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Annotation service - Video Annotation
  name: Kaltura Annotation API
  phrasing_intents:
  - id: annotation.add
    intent: Add an annotation to an entry
    question: How do I attach a new annotation to a media entry?
  - id: annotation.addFromBulk
    intent: Import multiple annotations from XML
    question: Can I upload a batch of cue points as XML?
  - id: annotation.clone
    intent: Copy a cue point to another entry
    question: How do I duplicate a cue point from one entry onto another?
  - id: annotation.count
    intent: Count cue points matching a filter
    question: How many annotations exist on my videos?
  - id: annotation.delete
    intent: Delete a cue point and its children
    question: How do I remove a cue point and everything under it?
  - id: annotation.get
    intent: Get a cue point by ID
    question: What are the details of one cue point?
  - id: annotation.list
    intent: List annotations matching a filter
    question: Which annotations exist that match a given filter?
  - id: annotation.serveBulk
    intent: Download cue point annotations as XML
    question: How do I export several cue point annotations as XML definitions?
  phrasing_ops: 11
  slug: kaltura-annotation-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The announcement API from Kaltura — 6 operation(s) for announcement.
  name: Kaltura Announcement API
  phrasing_intents:
  - id: announcement.add
    intent: Schedule a system announcement
    question: How do I schedule a push notification announcement for the future?
  - id: announcement.delete
    intent: Delete a scheduled announcement
    question: Can I delete an announcement that is still waiting to be sent?
  - id: announcement.enableSystemAnnouncements
    intent: Turn on system announcements
    question: How do I enable system announcements for my account?
  - id: announcement.list
    intent: List all system announcements
    question: What system announcements are scheduled in my account?
  - id: announcement.update
    intent: Update a scheduled announcement
    question: Can I change the message of an announcement before it goes out?
  - id: announcement.updateStatus
    intent: Change an announcement's status
    question: Can I mark an announcement as sent or paused?
  phrasing_ops: 6
  slug: kaltura-announcement-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Aspera service
  name: Kaltura Aspera API
  phrasing_intents:
  - id: aspera.getFaspUrl
    intent: Get an Aspera URL for a flavor
    question: How do I get an Aspera download URL for a media file?
  phrasing_ops: 1
  slug: kaltura-aspera-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The asset API from Kaltura — 9 operation(s) for asset.
  name: Kaltura Asset API
  phrasing_intents:
  - id: asset.add
    intent: Add a media or EPG asset
    question: How do I upload a new video asset to Kaltura OTT?
  - id: asset.count
    intent: Count assets matching a filter
    question: How many media assets match a given filter?
  - id: asset.delete
    intent: Delete a media or EPG asset
    question: How do I remove an old video asset?
  - id: asset.get
    intent: Get a media or EPG asset
    question: How do I look up a video asset by its external ID?
  - id: asset.getAdsContext
    intent: Get ad control data for an asset
    question: What ad control data does a video asset need before playback?
  - id: asset.getPlaybackContext
    intent: Get player playback data for an asset
    question: What does the player need to play a video asset?
  - id: asset.list
    intent: List media or EPG assets
    question: Which media assets match a filter?
  - id: asset.removeMetasAndTags
    intent: Remove metadata and tags from an asset
    question: How do I strip metadata and tags from a video asset?
  phrasing_ops: 9
  slug: kaltura-asset-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The assetComment API from Kaltura — 2 operation(s) for assetcomment.
  name: Kaltura Asset Comment API
  phrasing_intents:
  - id: assetComment.add
    intent: Comment on an asset
    question: How do I add a comment to a video asset?
  - id: assetComment.list
    intent: List comments on an asset
    question: What comments have been left on a video asset?
  phrasing_ops: 2
  slug: kaltura-assetcomment-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The assetFile API from Kaltura — 2 operation(s) for assetfile.
  name: Kaltura Asset File API
  phrasing_intents:
  - id: assetFile.getContext
    intent: Get the context of an asset file
    question: What context is attached to a given asset file?
  - id: assetFile.playManifest
    intent: Get a playback manifest for an asset file
    question: How do I get a manifest to play an asset file?
  phrasing_ops: 2
  slug: kaltura-assetfile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The assetHistory API from Kaltura — 2 operation(s) for assethistory.
  name: Kaltura Asset History API
  phrasing_intents:
  - id: assetHistory.clean
    intent: Clear a user's viewing history
    question: How do I wipe a user's watched history?
  - id: assetHistory.list
    intent: List recently watched media
    question: What has a user watched recently?
  phrasing_ops: 2
  slug: kaltura-assethistory-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The assetStatistics API from Kaltura — 1 operation(s) for assetstatistics.
  name: Kaltura Asset Statistics API
  phrasing_intents:
  - id: assetStatistics.query
    intent: Get statistics for assets
    question: How do I get playback statistics for a list of assets?
  phrasing_ops: 1
  slug: kaltura-assetstatistics-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The assetStruct API from Kaltura — 4 operation(s) for assetstruct.
  name: Kaltura Asset Struct API
  phrasing_intents:
  - id: assetStruct.add
    intent: Add an asset structure
    question: How do I create a new asset structure for organizing my content?
  - id: assetStruct.delete
    intent: Delete an asset structure
    question: How do I remove an asset structure I no longer use?
  - id: assetStruct.list
    intent: List asset structures
    question: What asset structures exist in my account?
  - id: assetStruct.update
    intent: Update an asset structure
    question: How do I change an existing asset structure?
  phrasing_ops: 4
  slug: kaltura-assetstruct-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Retrieve information and invoke actions on attachment Asset
  name: Kaltura Attachment Asset API
  phrasing_intents:
  - id: attachmentAsset.add
    intent: Add an attachment asset to an entry
    question: How do I attach a file to an entry as an attachment asset?
  - id: attachmentAsset.delete
    intent: Delete an attachment asset
    question: How do I remove an attachment asset from an entry?
  - id: attachmentAsset.get
    intent: Get an attachment asset
    question: What are the details of an attachment asset?
  - id: attachmentAsset.getRemotePaths
    intent: List remote storage paths for an attachment asset
    question: Where are the remote storage copies of an attachment asset?
  - id: attachmentAsset.getUrl
    intent: Get a download URL for an attachment asset
    question: How do I get a download link for an attachment asset?
  - id: attachmentAsset.list
    intent: List attachment assets
    question: Which attachment assets exist in my Kaltura account?
  - id: attachmentAsset.serve
    intent: Serve an attachment asset for download
    question: How do I serve an attachment asset so it can be downloaded?
  - id: attachmentAsset.setContent
    intent: Replace the content of an attachment asset
    question: How do I replace the file behind an attachment asset?
  phrasing_ops: 9
  slug: kaltura-attachmentasset-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Att Uverse Service
  name: Kaltura Att Uverse API
  phrasing_intents:
  - id: attUverse.getFeed
    intent: Get an Att Uverse feed
    question: Can I fetch the feed for an Att Uverse distribution profile?
  phrasing_ops: 1
  slug: kaltura-attuverse-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: AVN service
  name: Kaltura Avn API
  phrasing_intents:
  - id: avn.getFeed
    intent: Get the AVN feed for a distribution profile
    question: How do I fetch the AVN feed for a video distribution profile?
  phrasing_ops: 1
  slug: kaltura-avn-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Base Entry Service
  name: Kaltura Base Entry API
  phrasing_intents:
  - id: baseEntry.add
    intent: Add an entry when the type is unknown
    question: How do I add a video entry to my media library when I don't know its type?
  - id: baseEntry.addContent
    intent: Attach content to an entry in NO_MEDIA status
    question: How do I attach a media file to an entry that has no media yet?
  - id: baseEntry.addFromUploadedFile
    intent: Add an entry from an uploaded file
    question: How do I upload a file and create an entry from it in one step?
  - id: baseEntry.anonymousRank
    intent: Anonymously rank an entry
    question: Can a viewer rank an entry anonymously without logging in?
  - id: baseEntry.approve
    intent: Approve an entry and mark pending flags
    question: How do I approve a pending entry so it becomes playable?
  - id: baseEntry.clone
    intent: Clone an entry
    question: How do I make a copy of an entry with its attributes?
  - id: baseEntry.count
    intent: Count entries matching a filter
    question: How many entries match a given filter?
  - id: baseEntry.delete
    intent: Delete an entry
    question: How do I permanently delete an entry?
  phrasing_ops: 28
  slug: kaltura-baseentry-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: batch service lets you handle different batch process from remote machines. As opposed to other objects in the system, locking mechanism is critical in this case. For this reason the GetExclusiveXX, U
  name: Kaltura Batch API
  phrasing_intents:
  - id: batch.addBulkUploadResult
    intent: Add a bulk upload result
    question: How do I record the results of a bulk upload job?
  - id: batch.addMediaInfo
    intent: Add media info for bulk import
    question: How do I import media info into Kaltura in bulk?
  - id: batch.checkEntryIsDone
    intent: Check whether an entry is done converting
    question: Has my entry finished converting and is ready?
  - id: batch.checkFileExists
    intent: Check whether a file exists at a path
    question: Does a file exist at a given local path?
  - id: batch.cleanExclusiveJobs
    intent: Mark expired exclusive jobs as fatal errors
    question: How do I clean up exclusive jobs that have expired?
  - id: batch.countBulkUploadEntries
    intent: Count entries created and errored in a bulk upload
    question: How many entries did a bulk upload create and how many failed?
  - id: batch.extendLockExpiration
    intent: Extend the lock expiration on a batch job
    question: How do I keep a batch job locked longer?
  - id: batch.freeExclusiveJob
    intent: Release an exclusive batch job
    question: How do I release a batch job so others can claim it?
  phrasing_ops: 21
  slug: kaltura-batch-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: batch service lets you handle different batch process from remote machines. As opposed to other objects in the system, locking mechanism is critical in this case. For this reason the GetExclusiveXX, U
  name: Kaltura Batchcontrol API
  phrasing_intents:
  - id: batchcontrol.configLoaded
    intent: Mark a batch config as loaded
    question: How does a remote scheduler tell the batch control that its configuration is loaded?
  - id: batchcontrol.getCommand
    intent: Get a batch command's status
    question: What is the current status of a batch command?
  - id: batchcontrol.getFullStatus
    intent: Get status of all schedulers and queues
    question: How are all my schedulers and queues doing right now?
  - id: batchcontrol.getOrCreateScheduler
    intent: Get or create a batch scheduler
    question: How do I get a scheduler or create it if it doesn't exist?
  - id: batchcontrol.kill
    intent: Force-stop a batch job on a worker
    question: How do I force a batch job to stop on a remote worker?
  - id: batchcontrol.listCommands
    intent: List batch control commands
    question: Which batch commands are running or queued?
  - id: batchcontrol.listSchedulers
    intent: List batch schedulers
    question: What schedulers are registered in batch control?
  - id: batchcontrol.listWorkers
    intent: List batch workers
    question: Which workers are handling batch jobs?
  phrasing_ops: 15
  slug: kaltura-batchcontrol-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Sending beacons on objects
  name: Kaltura Beacon API
  phrasing_intents:
  - id: beacon.add
    intent: Add a beacon
    question: How do I register a beacon with Kaltura Beacon?
  - id: beacon.enhanceSearch
    intent: Search beacons with enhanced filters
    question: Can I search beacons using an enhanced filter?
  - id: beacon.list
    intent: List beacons
    question: Which beacons are registered in my partner account?
  - id: beacon.searchScheduledResource
    intent: Find scheduled resources for a beacon
    question: How do I find scheduled resources for a beacon?
  phrasing_ops: 4
  slug: kaltura-beacon-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The bookmark API from Kaltura — 2 operation(s) for bookmark.
  name: Kaltura Bookmark API
  phrasing_intents:
  - id: bookmark.add
    intent: Record a viewer's playback position
    question: How do I save a viewer's playback position so they can resume later?
  - id: bookmark.list
    intent: Get a viewer's playback position
    question: Where did a viewer leave off watching an asset?
  phrasing_ops: 2
  slug: kaltura-bookmark-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Bulk upload service is used to upload & manage bulk uploads
  name: Kaltura Bulk API
  phrasing_intents:
  - id: bulk.abort
    intent: Abort a bulk upload job
    question: How do I stop a bulk upload and its child jobs?
  - id: bulk.get
    intent: Get a bulk upload job
    question: What is the status of a bulk upload job?
  - id: bulk.list
    intent: List bulk upload jobs
    question: Which bulk upload jobs have I run?
  - id: bulk.serve
    intent: Download the original file of a bulk upload
    question: How do I download the original file a bulk upload job processed?
  - id: bulk.serveLog
    intent: Download the log of a bulk upload job
    question: Where do I get the log file a bulk upload job produced?
  phrasing_ops: 5
  slug: kaltura-bulk-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Bulk upload service is used to upload & manage bulk uploads using CSV files. This service manages only entry bulk uploads.
  name: Kaltura Bulk Upload API
  phrasing_intents:
  - id: bulkUpload.abort
    intent: Abort a bulk upload batch
    question: How do I cancel a bulk upload and all its child jobs?
  - id: bulkUpload.add
    intent: Upload a batch of videos to bulk upload
    question: How do I bulk upload a list of videos from a CSV file?
  - id: bulkUpload.get
    intent: Get a bulk upload batch
    question: What is the status of a bulk upload batch?
  - id: bulkUpload.list
    intent: List bulk upload batches
    question: Which bulk upload batches have I submitted?
  - id: bulkUpload.serve
    intent: Download the original bulk upload file
    question: How do I download the original CSV file I bulk uploaded?
  - id: bulkUpload.serveLog
    intent: Download the bulk upload log
    question: Where do I get the log file for a bulk upload?
  phrasing_ops: 6
  slug: kaltura-bulkupload-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The bumper API from Kaltura — 4 operation(s) for bumper.
  name: Kaltura Bumper API
  phrasing_intents:
  - id: bumper.add
    intent: Add a bumper to an entry
    question: How do I add a bumper clip to a video entry?
  - id: bumper.delete
    intent: Remove a bumper from an entry
    question: How do I remove a bumper from a video entry?
  - id: bumper.get
    intent: Get the bumper on an entry
    question: What bumper is attached to a video entry?
  - id: bumper.update
    intent: Update a bumper on an entry
    question: How do I change the bumper on an entry?
  phrasing_ops: 4
  slug: kaltura-bumper-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Business-process case service lets you get information about processes
  name: Kaltura Business Process Case API
  phrasing_intents:
  - id: businessProcessCase.abort
    intent: Abort a business process case
    question: How do I cancel a business process case that is still running?
  - id: businessProcessCase.list
    intent: List business process cases
    question: Which business process cases are running on an entry?
  - id: businessProcessCase.serveDiagram
    intent: Serve a business process case diagram
    question: Can I get the diagram of a business process case?
  phrasing_ops: 3
  slug: kaltura-businessprocesscase-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Business-Process server service lets you create and manage servers
  name: Kaltura Business Process Server API
  phrasing_intents:
  - id: businessProcessServer.add
    intent: Add a business process server
    question: How do I register a new business process server?
  - id: businessProcessServer.delete
    intent: Delete a business process server
    question: How do I remove a business process server object?
  - id: businessProcessServer.get
    intent: Get a business process server
    question: What are the details of one business process server?
  - id: businessProcessServer.list
    intent: List business process servers
    question: Which business process servers are registered?
  - id: businessProcessServer.update
    intent: Update a business process server
    question: How do I change an existing business process server?
  - id: businessProcessServer.updateStatus
    intent: Update a business process server's status
    question: How do I change the status of a business process server?
  phrasing_ops: 6
  slug: kaltura-businessprocessserver-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Retrieve information and invoke actions on caption Asset
  name: Kaltura Caption Asset API
  phrasing_intents:
  - id: captionAsset.add
    intent: Add a caption asset to an entry
    question: How do I upload a caption file so it can be served with a video?
  - id: captionAsset.delete
    intent: Delete a caption asset
    question: How do I remove a caption track from an entry?
  - id: captionAsset.export
    intent: Export a caption asset to storage
    question: How do I export a caption file to a storage profile?
  - id: captionAsset.get
    intent: Get a caption asset
    question: What language and status does a caption asset have?
  - id: captionAsset.getRemotePaths
    intent: List remote storage paths for a caption asset
    question: Where is a caption asset stored remotely?
  - id: captionAsset.getUrl
    intent: Get a download URL for a caption asset
    question: How do I get a download link for a caption file?
  - id: captionAsset.list
    intent: List caption assets
    question: What captions have been uploaded to my Kaltura account?
  - id: captionAsset.serve
    intent: Serve a caption file by its ID
    question: How do I stream a caption file directly by its ID?
  phrasing_ops: 14
  slug: kaltura-captionasset-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Search caption asset items
  name: Kaltura Caption Asset Item API
  phrasing_intents:
  - id: captionAssetItem.list
    intent: List caption items in a caption asset
    question: Which caption items are in a caption asset?
  - id: captionAssetItem.parse
    intent: Parse caption content for indexing
    question: How do I parse caption text so it can be searched?
  - id: captionAssetItem.search
    intent: Search caption items by text
    question: Can I search caption items by free text?
  - id: captionAssetItem.searchEntries
    intent: Find entries with matching captions
    question: Which entries contain captions matching a keyword?
  phrasing_ops: 4
  slug: kaltura-captionassetitem-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage Caption Params
  name: Kaltura Caption Params API
  phrasing_intents:
  - id: captionParams.add
    intent: Add a caption parameter set
    question: How do I create a new caption parameter set for captions?
  - id: captionParams.delete
    intent: Delete a caption parameter set
    question: How do I delete a caption parameter set?
  - id: captionParams.get
    intent: Get a caption parameter set
    question: How do I look up one caption parameter set by ID?
  - id: captionParams.list
    intent: List caption parameter sets
    question: Which caption parameter sets exist for my partner?
  - id: captionParams.update
    intent: Update a caption parameter set
    question: How do I change an existing caption parameter set?
  phrasing_ops: 5
  slug: kaltura-captionparams-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The captureSpace API from Kaltura — 3 operation(s) for capturespace.
  name: Kaltura Capture Space API
  phrasing_intents:
  - id: captureSpace.clientUpdates
    intent: Check the Capture Space client for updates
    question: Is there a newer version of the Capture Space client?
  - id: captureSpace.serveInstall
    intent: Serve the Capture Space installation file
    question: Where do I download the Capture Space installer?
  - id: captureSpace.serveUpdate
    intent: Serve the Capture Space update file
    question: Where do I download the Capture Space update?
  phrasing_ops: 3
  slug: kaltura-capturespace-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage Categories
  name: Kaltura Category API
  phrasing_intents:
  - id: category.add
    intent: Create a category
    question: How do I create a new category in Kaltura?
  - id: category.addFromBulkUpload
    intent: Import categories from a file
    question: How do I bulk import categories from a CSV file?
  - id: category.clone
    intent: Clone a category
    question: How do I copy a category into another partner's account?
  - id: category.delete
    intent: Delete a category
    question: How do I delete a category?
  - id: category.exportToCsv
    intent: Export categories to CSV
    question: How do I export all my categories to a CSV file?
  - id: category.get
    intent: Get a category
    question: How do I look up one category by its ID?
  - id: category.index
    intent: Index a category
    question: How do I index a category for search?
  - id: category.list
    intent: List categories
    question: What categories exist in my account?
  phrasing_ops: 11
  slug: kaltura-category-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage CategoryEntry - assign entry to category
  name: Kaltura Category Entry API
  phrasing_intents:
  - id: categoryEntry.activate
    intent: Activate a category entry pending moderation
    question: How do I approve a video that's waiting in a category's moderation queue?
  - id: categoryEntry.add
    intent: Add a video to a category
    question: How do I put a video into a category?
  - id: categoryEntry.addFromBulkUpload
    intent: Add category entries from a bulk upload
    question: How do I add many entries to a category from a bulk upload?
  - id: categoryEntry.delete
    intent: Remove an entry from a category
    question: How do I take a video out of a category?
  - id: categoryEntry.index
    intent: Index a category entry by ID
    question: How do I index a category entry by its ID?
  - id: categoryEntry.list
    intent: List entries in a category
    question: Which entries are in a particular category?
  - id: categoryEntry.reject
    intent: Reject a category entry pending moderation
    question: How do I reject a video in a category's moderation queue?
  - id: categoryEntry.syncPrivacyContext
    intent: Sync an entry's privacy with its category
    question: How do I make a category entry follow the category's privacy settings?
  phrasing_ops: 9
  slug: kaltura-categoryentry-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage CategoryUser - membership of a user in a category
  name: Kaltura Category User API
  phrasing_intents:
  - id: categoryUser.activate
    intent: Activate a user in a category
    question: How do I activate a user who was deactivated in a category?
  - id: categoryUser.add
    intent: Add a user to a category
    question: How do I add a single user to a category?
  - id: categoryUser.addFromBulkUpload
    intent: Bulk add users to a category from a file
    question: How do I add many users to a category at once from a CSV?
  - id: categoryUser.copyFromCategory
    intent: Copy members from a parent category
    question: How do I copy all members from a parent category into a child category?
  - id: categoryUser.deactivate
    intent: Deactivate a user in a category
    question: How do I deactivate a user who is still in a category?
  - id: categoryUser.delete
    intent: Delete a user from a category
    question: How do I remove a user from a category entirely?
  - id: categoryUser.get
    intent: Get a user's category membership
    question: What category membership does a specific user have?
  - id: categoryUser.index
    intent: Index a user in a category
    question: How do I index a user so they show up in a category search?
  phrasing_ops: 10
  slug: kaltura-categoryuser-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The cdnAdapterProfile API from Kaltura — 5 operation(s) for cdnadapterprofile.
  name: Kaltura Cdn Adapter Profile API
  phrasing_intents:
  - id: cdnAdapterProfile.add
    intent: Add a CDN adapter profile
    question: How do I add a new CDN adapter profile for my partner?
  - id: cdnAdapterProfile.delete
    intent: Delete a CDN adapter profile
    question: How do I remove a CDN adapter profile by its ID?
  - id: cdnAdapterProfile.generateSharedSecret
    intent: Generate a shared secret for a CDN adapter
    question: How do I generate a shared secret for a CDN adapter profile?
  - id: cdnAdapterProfile.list
    intent: List CDN adapter profiles
    question: Which CDN adapter profiles does my partner have?
  - id: cdnAdapterProfile.update
    intent: Update a CDN adapter profile
    question: How do I change the details of an existing CDN adapter profile?
  phrasing_ops: 5
  slug: kaltura-cdnadapterprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The cdnPartnerSettings API from Kaltura — 2 operation(s) for cdnpartnersettings.
  name: Kaltura Cdn Partner Settings API
  phrasing_intents:
  - id: cdnPartnerSettings.get
    intent: Get the partner's CDN settings
    question: What default CDN adapters are configured for my partner?
  - id: cdnPartnerSettings.update
    intent: Update the partner's CDN settings
    question: How do I change the default CDN adapters for my partner?
  phrasing_ops: 2
  slug: kaltura-cdnpartnersettings-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The cDVRAdapterProfile API from Kaltura — 5 operation(s) for cdvradapterprofile.
  name: Kaltura cDVRAdapterProfile API
  phrasing_intents:
  - id: cDVRAdapterProfile.add
    intent: Add a C-DVR adapter profile
    question: How do I add a C-DVR adapter profile for a CDN?
  - id: cDVRAdapterProfile.delete
    intent: Delete a C-DVR adapter profile
    question: How do I remove a C-DVR adapter profile?
  - id: cDVRAdapterProfile.generateSharedSecret
    intent: Generate a C-DVR adapter shared secret
    question: How do I generate a shared secret for a C-DVR adapter?
  - id: cDVRAdapterProfile.list
    intent: List C-DVR adapter profiles
    question: Which C-DVR adapter profiles does my partner have?
  - id: cDVRAdapterProfile.update
    intent: Update a C-DVR adapter profile
    question: How do I change the details of an existing C-DVR adapter?
  phrasing_ops: 5
  slug: kaltura-cdvradapterprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The channel API from Kaltura — 5 operation(s) for channel.
  name: Kaltura Channel API
  phrasing_intents:
  - id: channel.add
    intent: Create a channel
    question: How do I create a new channel for my partner?
  - id: channel.delete
    intent: Delete a channel
    question: How do I delete a channel by its ID?
  - id: channel.get
    intent: Get a channel
    question: How do I look up a single channel by ID?
  - id: channel.list
    intent: List a partner's channels
    question: Which channels does my partner have?
  - id: channel.update
    intent: Update a channel
    question: How do I change a channel's details?
  phrasing_ops: 5
  slug: kaltura-channel-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The collection API from Kaltura — 1 operation(s) for collection.
  name: Kaltura Collection API
  phrasing_intents:
  - id: collection.list
    intent: List collections
    question: Which collections are available to me?
  phrasing_ops: 1
  slug: kaltura-collection-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Comcast Mrss Service
  name: Kaltura Comcast Mrss API
  phrasing_intents:
  - id: comcastMrss.getFeed
    intent: Get a Comcast MRSS feed
    question: How do I get the MRSS feed for a Comcast distribution profile?
  phrasing_ops: 1
  slug: kaltura-comcastmrss-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The compensation API from Kaltura — 3 operation(s) for compensation.
  name: Kaltura Compensation API
  phrasing_intents:
  - id: compensation.add
    intent: Add a renewal compensation
    question: How do I give a household a fixed amount off each subscription renewal?
  - id: compensation.delete
    intent: Delete a compensation
    question: How do I remove a compensation from a household?
  - id: compensation.get
    intent: Get a compensation
    question: What amount and iterations does a compensation have?
  phrasing_ops: 3
  slug: kaltura-compensation-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The configurationGroup API from Kaltura — 5 operation(s) for configurationgroup.
  name: Kaltura Configuration Group API
  phrasing_intents:
  - id: configurationGroup.add
    intent: Create a configuration group
    question: How do I create a new configuration group for my devices?
  - id: configurationGroup.delete
    intent: Remove a configuration group
    question: How do I delete a configuration group and its device associations?
  - id: configurationGroup.get
    intent: Get a configuration group's details
    question: What tags and device configurations belong to a configuration group?
  - id: configurationGroup.list
    intent: List configuration groups
    question: Which configuration groups exist in my account?
  - id: configurationGroup.update
    intent: Rename a configuration group
    question: How do I rename an existing configuration group?
  phrasing_ops: 5
  slug: kaltura-configurationgroup-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The configurationGroupDevice API from Kaltura — 4 operation(s) for configurationgroupdevice.
  name: Kaltura Configuration Group Device API
  phrasing_intents:
  - id: configurationGroupDevice.add
    intent: Associate devices with a configuration group
    question: How do I assign a device to a configuration group?
  - id: configurationGroupDevice.delete
    intent: Remove a device from a configuration group
    question: How do I detach a device from its configuration group?
  - id: configurationGroupDevice.get
    intent: Find the group a device belongs to
    question: Which configuration group is a given device associated with?
  - id: configurationGroupDevice.list
    intent: List devices in a configuration group
    question: What devices are assigned to a configuration group?
  phrasing_ops: 4
  slug: kaltura-configurationgroupdevice-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The configurationGroupTag API from Kaltura — 4 operation(s) for configurationgrouptag.
  name: Kaltura Configuration Group Tag API
  phrasing_intents:
  - id: configurationGroupTag.add
    intent: Add a tag to a configuration group
    question: How do I attach a tag to a configuration group?
  - id: configurationGroupTag.delete
    intent: Remove a tag from a configuration group
    question: How do I detach a tag from a configuration group?
  - id: configurationGroupTag.get
    intent: Find the group a tag is on
    question: Which configuration group is a given tag associated with?
  - id: configurationGroupTag.list
    intent: List tags on a configuration group
    question: What tags are attached to a configuration group?
  phrasing_ops: 4
  slug: kaltura-configurationgrouptag-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The configurations API from Kaltura — 6 operation(s) for configurations.
  name: Kaltura Configurations API
  phrasing_intents:
  - id: configurations.add
    intent: Add a device configuration to a group
    question: How do I add a new device configuration to a configuration group?
  - id: configurations.delete
    intent: Delete a device configuration
    question: How do I remove a device configuration from a group?
  - id: configurations.get
    intent: Get a device configuration
    question: What settings does a particular device configuration have?
  - id: configurations.list
    intent: List device configurations in a group
    question: Which device configurations belong to a configuration group?
  - id: configurations.serveByDevice
    intent: Get the config a device should use
    question: Which device configuration should a given device use?
  - id: configurations.update
    intent: Update a device configuration
    question: How do I change the settings of an existing device configuration?
  phrasing_ops: 6
  slug: kaltura-configurations-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The confMaps API from Kaltura — 7 operation(s) for confmaps.
  name: Kaltura Conf Maps API
  phrasing_intents:
  - id: confMaps.add
    intent: Add a configuration map
    question: Can I add a configuration map to a partner?
  - id: confMaps.get
    intent: Get a configuration map
    question: How do I fetch one configuration map by filter?
  - id: confMaps.getBatchMap
    intent: Get a host's configuration map
    question: How do I get the configuration map for a given host name?
  - id: confMaps.getCacheVersionId
    intent: Get the config map cache version
    question: How do I get the cache key for the configuration maps?
  - id: confMaps.getMapNames
    intent: List configuration map names
    question: Which configuration map names exist?
  - id: confMaps.list
    intent: List configuration maps
    question: How do I list all configuration maps?
  - id: confMaps.update
    intent: Update a configuration map
    question: How do I update an existing configuration map?
  phrasing_ops: 7
  slug: kaltura-confmaps-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The contentDistributionBatch API from Kaltura — 3 operation(s) for contentdistributionbatch.
  name: Kaltura Content Distribution Batch API
  phrasing_intents:
  - id: contentDistributionBatch.createRequiredJobs
    intent: Create distribution jobs for dirty entries
    question: How do I generate distribution jobs for entries whose distribution flags are dirty?
  - id: contentDistributionBatch.getAssetUrl
    intent: Get a valid URL for a distribution asset
    question: How do I get a valid download URL for a distribution asset?
  - id: contentDistributionBatch.updateSunStatus
    intent: Update an entry's distribution status in the search engine
    question: How do I update the distribution status of an entry in the search engine?
  phrasing_ops: 3
  slug: kaltura-contentdistributionbatch-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage Conversion Profiles
  name: Kaltura Conversion Profile API
  phrasing_intents:
  - id: conversionProfile.add
    intent: Create a conversion profile
    question: How do I create a new conversion profile for video transcoding?
  - id: conversionProfile.delete
    intent: Delete a conversion profile
    question: How do I delete a conversion profile I no longer use?
  - id: conversionProfile.get
    intent: Get a conversion profile
    question: What settings does a specific conversion profile have?
  - id: conversionProfile.getDefault
    intent: Get the default conversion profile
    question: What conversion profile is set as the default for my partner?
  - id: conversionProfile.list
    intent: List conversion profiles
    question: Which conversion profiles exist in my partner account?
  - id: conversionProfile.setAsDefault
    intent: Set a conversion profile as default
    question: How do I make a conversion profile the default for my partner?
  - id: conversionProfile.update
    intent: Update a conversion profile
    question: How do I change the settings of an existing conversion profile?
  phrasing_ops: 7
  slug: kaltura-conversionprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Manage the connection between Conversion Profiles and Asset Params
  name: Kaltura Conversion Profile Asset Params API
  phrasing_intents:
  - id: conversionProfileAssetParams.list
    intent: List asset parameters of a conversion profile
    question: What asset parameters are defined for a conversion profile?
  - id: conversionProfileAssetParams.update
    intent: Update asset parameters of a conversion profile
    question: How do I change the asset parameters of a conversion profile?
  phrasing_ops: 2
  slug: kaltura-conversionprofileassetparams-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The country API from Kaltura — 1 operation(s) for country.
  name: Kaltura Country API
  phrasing_intents:
  - id: country.list
    intent: List countries
    question: Which countries are available for my partner?
  phrasing_ops: 1
  slug: kaltura-country-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The coupon API from Kaltura — 1 operation(s) for coupon.
  name: Kaltura Coupon API
  phrasing_intents:
  - id: coupon.get
    intent: Look up a coupon
    question: What are the details of a coupon code?
  phrasing_ops: 1
  slug: kaltura-coupon-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Cue Point service
  name: Kaltura Cue Point API
  phrasing_intents:
  - id: cuePoint.add
    intent: Add a cue point to a video
    question: How do I add a cue point to a video at a specific timecode?
  - id: cuePoint.addFromBulk
    intent: Import many cue points from XML
    question: How do I bulk import cue points from an XML file?
  - id: cuePoint.clone
    intent: Clone a cue point to another entry
    question: How do I copy an existing cue point to a different video?
  - id: cuePoint.count
    intent: Count cue points matching a filter
    question: How many cue points exist on my videos?
  - id: cuePoint.delete
    intent: Delete a cue point and its children
    question: How do I delete a cue point and all its child cue points?
  - id: cuePoint.get
    intent: Get a cue point by ID
    question: How do I fetch one cue point by its ID?
  - id: cuePoint.list
    intent: List cue points on a video
    question: Which cue points are set on a given video?
  - id: cuePoint.serveBulk
    intent: Download cue points as XML
    question: Can I export several cue points as XML definitions to read offline?
  phrasing_ops: 11
  slug: kaltura-cuepoint-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The currency API from Kaltura — 1 operation(s) for currency.
  name: Kaltura Currency API
  phrasing_intents:
  - id: currency.list
    intent: List currencies available to the partner
    question: Which currencies can my partner accept payments in?
  phrasing_ops: 1
  slug: kaltura-currency-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Data service lets you manage data content (textual content)
  name: Kaltura Data API
  phrasing_intents:
  - id: data.add
    intent: Add a data entry
    question: How do I add a new data entry to my Kaltura partner account?
  - id: data.addContent
    intent: Upload content to a data entry
    question: How do I attach a file resource to an existing data entry?
  - id: data.delete
    intent: Delete a data entry
    question: How do I delete a data entry I no longer need?
  - id: data.get
    intent: Get a data entry
    question: How do I fetch one data entry by its ID?
  - id: data.list
    intent: List data entries
    question: Which data entries do I have in my account?
  - id: data.serve
    intent: Download the content of a data entry
    question: How do I download the file stored in a data entry?
  - id: data.update
    intent: Update a data entry
    question: How do I update the name or description of an existing data entry?
  phrasing_ops: 7
  slug: kaltura-data-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: delivery service is used to control delivery objects
  name: Kaltura Delivery Profile API
  phrasing_intents:
  - id: deliveryProfile.add
    intent: Add a delivery profile
    question: How do I create a new delivery profile for a player or CDN?
  - id: deliveryProfile.clone
    intent: Clone an existing delivery profile
    question: Can I duplicate an existing delivery profile?
  - id: deliveryProfile.get
    intent: Get a delivery profile
    question: How do I look up one delivery profile by ID?
  - id: deliveryProfile.list
    intent: List delivery profiles
    question: Which delivery profiles are available for my partner?
  - id: deliveryProfile.update
    intent: Update a delivery profile
    question: How do I change the settings of an existing delivery profile?
  phrasing_ops: 5
  slug: kaltura-deliveryprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The deviceBrand API from Kaltura — 1 operation(s) for devicebrand.
  name: Kaltura Device Brand API
  phrasing_intents:
  - id: deviceBrand.list
    intent: List device brands
    question: Which device brands can I target for my Kaltura OTT app?
  phrasing_ops: 1
  slug: kaltura-devicebrand-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The deviceFamily API from Kaltura — 1 operation(s) for devicefamily.
  name: Kaltura Device Family API
  phrasing_intents:
  - id: deviceFamily.list
    intent: List device families
    question: Which device families are available for my Kaltura OTT account?
  phrasing_ops: 1
  slug: kaltura-devicefamily-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Distribution Profile service
  name: Kaltura Distribution Profile API
  phrasing_intents:
  - id: distributionProfile.add
    intent: Create a distribution profile
    question: How do I add a new distribution profile for a content distribution provider?
  - id: distributionProfile.delete
    intent: Delete a distribution profile
    question: How do I delete a distribution profile by its ID?
  - id: distributionProfile.get
    intent: Get a distribution profile
    question: What are the settings of a specific distribution profile?
  - id: distributionProfile.list
    intent: List all distribution profiles
    question: Which distribution profiles exist across my account?
  - id: distributionProfile.listByPartner
    intent: List a partner's distribution profiles
    question: Which distribution profiles belong to a particular partner?
  - id: distributionProfile.update
    intent: Update a distribution profile
    question: How do I change the settings of an existing distribution profile?
  - id: distributionProfile.updateStatus
    intent: Activate or deactivate a distribution profile
    question: How do I turn a distribution profile on or off?
  phrasing_ops: 7
  slug: kaltura-distributionprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Distribution Provider service
  name: Kaltura Distribution Provider API
  phrasing_intents:
  - id: distributionProvider.list
    intent: List content distribution providers
    question: Which content distribution providers are available for publishing videos?
  phrasing_ops: 1
  slug: kaltura-distributionprovider-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Document service lets you upload and manage document files
  name: Kaltura Documents API
  phrasing_intents:
  - id: documents.addFromEntry
    intent: Copy a video entry into a new document entry
    question: How do I create a document entry from an existing video entry?
  - id: documents.addFromFlavorAsset
    intent: Create a document entry from a flavor asset
    question: How do I turn a converted video flavor into a document entry?
  - id: documents.addFromUploadedFile
    intent: Create a document entry from an uploaded file
    question: How do I create a document entry after uploading a file?
  - id: documents.approveReplace
    intent: Approve a pending document replacement
    question: How do I accept a replacement I was asked to review?
  - id: documents.cancelReplace
    intent: Cancel a pending document replacement
    question: How do I decline a document replacement I was asked to review?
  - id: documents.convert
    intent: Convert a document entry
    question: How do I convert a document entry to another format?
  - id: documents.convertPptToSwf
    intent: Convert a PowerPoint document to SWF
    question: How do I convert a PowerPoint file into a SWF animation?
  - id: documents.delete
    intent: Delete a document entry
    question: How do I delete a document entry?
  phrasing_ops: 15
  slug: kaltura-documents-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: DoubleClick Service
  name: Kaltura Double Click API
  phrasing_intents:
  - id: doubleClick.getFeed
    intent: Get a DoubleClick feed for a distribution profile
    question: How do I pull the DoubleClick feed for a distribution profile?
  - id: doubleClick.getFeedByEntryId
    intent: Get a DoubleClick feed for an entry
    question: How do I get the DoubleClick feed for a single entry?
  phrasing_ops: 2
  slug: kaltura-doubleclick-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Retrieve information and invoke actions on Flavor Asset
  name: Kaltura Drm License Access API
  phrasing_intents:
  - id: drmLicenseAccess.getAccess
    intent: Get a license for an entry
    question: How do I get a license for a video entry?
  phrasing_ops: 1
  slug: kaltura-drmlicenseaccess-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The drmPolicy API from Kaltura — 5 operation(s) for drmpolicy.
  name: Kaltura Drm Policy API
  phrasing_intents:
  - id: drmPolicy.add
    intent: Create a DRM policy
    question: How do I add a new DRM policy for a partner?
  - id: drmPolicy.delete
    intent: Delete a DRM policy
    question: How do I delete a DRM policy I no longer use?
  - id: drmPolicy.get
    intent: Get a DRM policy
    question: What does a particular DRM policy contain?
  - id: drmPolicy.list
    intent: List DRM policies
    question: Which DRM policies exist for my partner?
  - id: drmPolicy.update
    intent: Update a DRM policy
    question: How do I change an existing DRM policy?
  phrasing_ops: 5
  slug: kaltura-drmpolicy-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: DropFolder service lets you create and manage drop folders
  name: Kaltura Drop Folder API
  phrasing_intents:
  - id: dropFolder.add
    intent: Add a new drop folder
    question: How do I add a new folder where files are dropped for processing?
  - id: dropFolder.delete
    intent: Mark a drop folder as deleted
    question: How do I mark a drop folder as deleted?
  - id: dropFolder.freeExclusiveDropFolder
    intent: Free an exclusive drop folder
    question: How do I release an exclusive drop folder so others can use it?
  - id: dropFolder.get
    intent: Get a drop folder
    question: How do I look up one drop folder by ID?
  - id: dropFolder.getExclusiveDropFolder
    intent: Get an exclusive drop folder
    question: How do I get a drop folder that is currently exclusive?
  - id: dropFolder.list
    intent: List drop folders
    question: Which drop folders do I have set up?
  - id: dropFolder.update
    intent: Update a drop folder
    question: How do I change the settings of an existing drop folder?
  - id: dropFolder.updateBasicFields
    intent: Update basic fields of a drop folder
    question: Can I update just the basic fields of a drop folder?
  phrasing_ops: 9
  slug: kaltura-dropfolder-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: DropFolderFile service lets you create and manage drop folder files
  name: Kaltura Drop Folder File API
  phrasing_intents:
  - id: dropFolderFile.add
    intent: Add a file to a drop folder
    question: How do I add a file to a drop folder so it gets ingested?
  - id: dropFolderFile.delete
    intent: Delete a drop folder file
    question: Can I delete a file from my drop folder?
  - id: dropFolderFile.get
    intent: Get a drop folder file
    question: How do I look up one file in my drop folder?
  - id: dropFolderFile.ignore
    intent: Ignore a drop folder file
    question: Can I tell the system to ignore a file in my drop folder?
  - id: dropFolderFile.list
    intent: List files in a drop folder
    question: Which files are sitting in my drop folder?
  - id: dropFolderFile.update
    intent: Update a drop folder file
    question: Can I change an existing file in my drop folder?
  - id: dropFolderFile.updateStatus
    intent: Set the processing status of a drop folder file
    question: How do I change the processing status of a file in a Kaltura drop folder?
  phrasing_ops: 7
  slug: kaltura-dropfolderfile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The email API from Kaltura — 1 operation(s) for email.
  name: Kaltura Email API
  phrasing_intents:
  - id: email.send
    intent: Send an email notification
    question: How do I send a notification email through Kaltura OTT?
  phrasing_ops: 1
  slug: kaltura-email-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: EmailIngestionProfile service lets you manage email ingestion profile records
  name: Kaltura EmailIngestionProfile API
  phrasing_intents:
  - id: EmailIngestionProfile.add
    intent: Create an email ingestion profile
    question: How do I set up an email inbox that ingests videos into Kaltura?
  - id: EmailIngestionProfile.addMediaEntry
    intent: Add a media entry from an email
    question: How do I turn an email into a media entry?
  - id: EmailIngestionProfile.delete
    intent: Delete an email ingestion profile
    question: How do I remove an email inbox profile?
  - id: EmailIngestionProfile.get
    intent: Get an email ingestion profile
    question: What settings does a given email inbox profile have?
  - id: EmailIngestionProfile.getByEmailAddress
    intent: Find an email ingestion profile by email address
    question: Which email inbox profile handles a particular email address?
  - id: EmailIngestionProfile.update
    intent: Update an email ingestion profile
    question: How do I change the settings of an existing email inbox profile?
  phrasing_ops: 6
  slug: kaltura-emailingestionprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The engagement API from Kaltura — 4 operation(s) for engagement.
  name: Kaltura Engagement API
  phrasing_intents:
  - id: engagement.add
    intent: Add an engagement
    question: How do I add a new engagement for a partner?
  - id: engagement.delete
    intent: Delete an engagement
    question: How do I remove an engagement by its adapter ID?
  - id: engagement.get
    intent: Get an engagement
    question: How do I look up one engagement by its ID?
  - id: engagement.list
    intent: List all engagements
    question: Which engagements exist for my partner?
  phrasing_ops: 4
  slug: kaltura-engagement-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The engagementAdapter API from Kaltura — 6 operation(s) for engagementadapter.
  name: Kaltura Engagement Adapter API
  phrasing_intents:
  - id: engagementAdapter.add
    intent: Add an engagement adapter
    question: How do I add a new engagement adapter for a partner?
  - id: engagementAdapter.delete
    intent: Delete an engagement adapter
    question: How do I remove an engagement adapter I no longer use?
  - id: engagementAdapter.generateSharedSecret
    intent: Generate a shared secret for an adapter
    question: How do I generate a new shared secret for an engagement adapter?
  - id: engagementAdapter.get
    intent: Get one engagement adapter
    question: What are the details of a single engagement adapter?
  - id: engagementAdapter.list
    intent: List engagement adapters
    question: Which engagement adapters are configured for my partner?
  - id: engagementAdapter.update
    intent: Update an engagement adapter
    question: How do I change the details of an existing engagement adapter?
  phrasing_ops: 6
  slug: kaltura-engagementadapter-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The entitlement API from Kaltura — 10 operation(s) for entitlement.
  name: Kaltura Entitlement API
  phrasing_intents:
  - id: entitlement.cancel
    intent: Cancel a subscription, PPV or collection immediately
    question: Can I cancel a subscription or PPV right away before the cancellation window?
  - id: entitlement.cancelRenewal
    intent: Cancel a subscription at the next renewal
    question: Can I stop a subscription from renewing at its next billing period?
  - id: entitlement.cancelScheduledSubscription
    intent: Cancel a scheduled subscription
    question: Can I cancel a subscription that hasn't started yet?
  - id: entitlement.externalReconcile
    intent: Reconcile entitlements with an external source
    question: How do I sync my household's entitlements with an external entitlement system?
  - id: entitlement.forceCancel
    intent: Force-cancel a subscription, PPV or collection
    question: Can I cancel a subscription or PPV even after the cancellation window?
  - id: entitlement.getNextRenewal
    intent: Get the next renewal date for a subscription
    question: When is the next renewal for my subscription?
  - id: entitlement.grant
    intent: Grant a household a PPV or subscription
    question: How do I grant a household a PPV or subscription?
  - id: entitlement.list
    intent: List entitled media items for a household
    question: What media items is my household entitled to?
  phrasing_ops: 10
  slug: kaltura-entitlement-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Entry Distribution service
  name: Kaltura Entry Distribution API
  phrasing_intents:
  - id: entryDistribution.add
    intent: Add an entry distribution
    question: How do I add a new entry distribution to a content distribution provider?
  - id: entryDistribution.delete
    intent: Delete an entry distribution
    question: How do I remove an entry distribution from a provider?
  - id: entryDistribution.get
    intent: Get an entry distribution
    question: What are the settings of a specific entry distribution?
  - id: entryDistribution.list
    intent: List entry distributions
    question: Which entry distributions exist for my partner?
  - id: entryDistribution.retrySubmit
    intent: Retry a failed entry distribution submit
    question: How do I retry a failed submission of an entry distribution?
  - id: entryDistribution.serveReturnedData
    intent: Get returned data from an entry distribution
    question: How do I retrieve the data a provider returned for an entry distribution?
  - id: entryDistribution.serveSentData
    intent: Get sent data for an entry distribution
    question: How do I see what an entry distribution sent to a provider?
  - id: entryDistribution.submitAdd
    intent: Submit an entry distribution to a provider
    question: How do I submit a new entry distribution to its provider?
  phrasing_ops: 13
  slug: kaltura-entrydistribution-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Base class for entry server node
  name: Kaltura Entry Server Node API
  phrasing_intents:
  - id: entryServerNode.get
    intent: Get an entry server node
    question: What is the status of a registered entry server node?
  - id: entryServerNode.list
    intent: List entry server nodes
    question: Which entry server nodes are registered in my partner account?
  - id: entryServerNode.update
    intent: Update an entry server node
    question: How do I change the settings of an existing entry server node?
  - id: entryServerNode.updateStatus
    intent: Change an entry server node's status
    question: How do I mark an entry server node as active or inactive?
  - id: entryServerNode.validateRegisteredEntryServerNode
    intent: Check an entry server node is still registered
    question: Is a given entry server node still registered?
  phrasing_ops: 5
  slug: kaltura-entryservernode-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Entry Vendor Task Service
  name: Kaltura Entry Vendor Task API
  phrasing_intents:
  - id: entryVendorTask.abort
    intent: Cancel a pending vendor task
    question: How do I cancel a vendor task that is still pending moderation?
  - id: entryVendorTask.add
    intent: Add a vendor task for a video
    question: How do I send a new video to a vendor for processing?
  - id: entryVendorTask.approve
    intent: Approve a vendor task for execution
    question: How do I approve a vendor task so it starts processing?
  - id: entryVendorTask.exportToCsv
    intent: Export vendor tasks to a CSV
    question: Can I export all vendor tasks to a CSV file?
  - id: entryVendorTask.extendAccessKey
    intent: Extend an expired vendor access key
    question: How do I renew the access key a vendor partner used?
  - id: entryVendorTask.get
    intent: Get a vendor task
    question: What are the details of one vendor task?
  - id: entryVendorTask.getJobs
    intent: List reach vendor jobs for a partner
    question: Which automated captioning jobs are still pending for my partner?
  - id: entryVendorTask.getServeUrl
    intent: Get a serve URL for vendor tasks
    question: How do I get a download link for vendor tasks?
  phrasing_ops: 14
  slug: kaltura-entryvendortask-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The eSearch API from Kaltura — 4 operation(s) for esearch.
  name: Kaltura eSearch API
  phrasing_intents:
  - id: eSearch.searchCategory
    intent: Search categories with Elasticsearch
    question: How do I find categories matching a name with Elasticsearch?
  - id: eSearch.searchEntry
    intent: Search entries with Elasticsearch
    question: How do I find videos matching a keyword using Elasticsearch?
  - id: eSearch.searchGroup
    intent: Search groups with Elasticsearch
    question: How do I find groups matching a name with Elasticsearch?
  - id: eSearch.searchUser
    intent: Search users with Elasticsearch
    question: How do I find users matching a name with Elasticsearch?
  phrasing_ops: 4
  slug: kaltura-esearch-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Event notification template service lets you create and manage event notification templates
  name: Kaltura Event Notification Template API
  phrasing_intents:
  - id: eventNotificationTemplate.add
    intent: Create a backend event notification template
    question: How do I register a new backend event type for notifications?
  - id: eventNotificationTemplate.clone
    intent: Clone an existing notification template
    question: Can I duplicate an existing notification template instead of creating a new one?
  - id: eventNotificationTemplate.delete
    intent: Delete a notification template
    question: How do I remove a notification template I no longer need?
  - id: eventNotificationTemplate.dispatch
    intent: Dispatch a notification template to a scope
    question: How do I send a notification template's messages to a specific scope?
  - id: eventNotificationTemplate.get
    intent: Get a notification template
    question: What does a particular notification template contain?
  - id: eventNotificationTemplate.list
    intent: List notification templates
    question: Which notification templates exist in my partner account?
  - id: eventNotificationTemplate.listByPartner
    intent: List notification templates for a partner
    question: Can I list notification templates scoped to a specific partner?
  - id: eventNotificationTemplate.listTemplates
    intent: List partner event notification templates
    question: Which partner-level notification templates are available?
  phrasing_ops: 12
  slug: kaltura-eventnotificationtemplate-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The exportTask API from Kaltura — 5 operation(s) for exporttask.
  name: Kaltura Export Task API
  phrasing_intents:
  - id: exportTask.add
    intent: Add a bulk export task
    question: How do I start a bulk export of my media?
  - id: exportTask.delete
    intent: Delete a bulk export task
    question: Can I cancel an export task I no longer need?
  - id: exportTask.get
    intent: Get a bulk export task
    question: What is the status of a bulk export task?
  - id: exportTask.list
    intent: List bulk export tasks
    question: Which bulk export tasks have I queued?
  - id: exportTask.update
    intent: Update a bulk export task
    question: Can I change the settings of an existing export task?
  phrasing_ops: 5
  slug: kaltura-exporttask-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The externalChannelProfile API from Kaltura — 4 operation(s) for externalchannelprofile.
  name: Kaltura External Channel Profile API
  phrasing_intents:
  - id: externalChannelProfile.add
    intent: Add an external channel profile
    question: How do I add an external channel profile for an OSS adapter?
  - id: externalChannelProfile.delete
    intent: Delete an external channel profile
    question: How do I remove an external channel profile by its ID?
  - id: externalChannelProfile.list
    intent: List external channel profiles
    question: Which external channel profiles exist for my partner?
  - id: externalChannelProfile.update
    intent: Update an external channel profile
    question: How do I change the details of an existing external channel?
  phrasing_ops: 4
  slug: kaltura-externalchannelprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The favorite API from Kaltura — 3 operation(s) for favorite.
  name: Kaltura Favorite API
  phrasing_intents:
  - id: favorite.add
    intent: Add a favorite
    question: How do I add a video to my favorites?
  - id: favorite.delete
    intent: Remove a favorite
    question: How do I remove a video from my favorites?
  - id: favorite.list
    intent: List my favorites
    question: What have I favorited?
  phrasing_ops: 3
  slug: kaltura-favorite-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Manage file assets
  name: Kaltura File Asset API
  phrasing_intents:
  - id: fileAsset.add
    intent: Add a file asset
    question: How do I upload a new file asset to Kaltura?
  - id: fileAsset.delete
    intent: Delete a file asset
    question: How do I delete a file asset by its ID?
  - id: fileAsset.get
    intent: Get a file asset
    question: How do I look up one file asset by ID?
  - id: fileAsset.list
    intent: List file assets
    question: Which file assets do I have in my account?
  - id: fileAsset.serve
    intent: Serve a file asset
    question: How do I stream or download a file asset by ID?
  - id: fileAsset.setContent
    intent: Set the content of a file asset
    question: How do I replace the content of an existing file asset?
  - id: fileAsset.update
    intent: Update a file asset
    question: How do I edit an existing file asset?
  phrasing_ops: 7
  slug: kaltura-fileasset-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: System user service
  name: Kaltura File Sync API
  phrasing_intents:
  - id: fileSync.deleteLocalFileSyncs
    intent: Delete local file syncs
    question: How do I remove local file sync records that are older than a time range?
  - id: fileSync.list
    intent: List file sync records
    question: Which file sync records exist for a given filter?
  - id: fileSync.lockFileSyncs
    intent: Lock file syncs for a worker
    question: How do I lock file syncs for a periodic worker?
  - id: fileSync.update
    intent: Update a file sync record
    question: How do I update a single file sync record?
  phrasing_ops: 4
  slug: kaltura-filesync-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The filesyncImportBatch API from Kaltura — 2 operation(s) for filesyncimportbatch.
  name: Kaltura Filesync Import Batch API
  phrasing_intents:
  - id: filesyncImportBatch.extendFileSyncLock
    intent: Extend a file sync lock
    question: How do I keep a file sync lock from expiring?
  - id: filesyncImportBatch.lockPendingFileSyncs
    intent: Lock pending file syncs for import
    question: How does the file sync worker lock files waiting to be imported?
  phrasing_ops: 2
  slug: kaltura-filesyncimportbatch-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Retrieve information and invoke actions on Flavor Asset
  name: Kaltura Flavor Asset API
  phrasing_intents:
  - id: flavorAsset.add
    intent: Add a flavor asset to an entry
    question: How do I add a new flavor asset to an entry?
  - id: flavorAsset.convert
    intent: Convert an entry using a flavor params ID
    question: How do I create a new flavor asset from an entry using a specific flavor params ID?
  - id: flavorAsset.delete
    intent: Delete a flavor asset
    question: How do I delete a flavor asset by its ID?
  - id: flavorAsset.deleteLocalContent
    intent: Delete local syncs of a flavor asset
    question: How do I delete all local file syncs for a flavor asset?
  - id: flavorAsset.export
    intent: Export a flavor asset to a storage profile
    question: How do I export a flavor asset to a storage profile?
  - id: flavorAsset.get
    intent: Get a flavor asset by ID
    question: How do I look up one flavor asset by its ID?
  - id: flavorAsset.getByEntryId
    intent: List flavor assets for an entry
    question: Which flavor assets exist for an entry?
  - id: flavorAsset.getDownloadUrl
    intent: Get a download URL for a flavor asset
    question: How do I get a download link for a flavor asset?
  phrasing_ops: 19
  slug: kaltura-flavorasset-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage Flavor Params
  name: Kaltura Flavor Params API
  phrasing_intents:
  - id: flavorParams.add
    intent: Create a video flavor parameter set
    question: How do I define a new video flavor parameter set for transcoding?
  - id: flavorParams.delete
    intent: Delete a video flavor parameter set
    question: How do I remove a video flavor parameter set?
  - id: flavorParams.get
    intent: Get a video flavor parameter set
    question: How do I look up one video flavor parameter set by ID?
  - id: flavorParams.getByConversionProfileId
    intent: List video flavor parameters for a conversion profile
    question: Which video flavor parameters belong to a conversion profile?
  - id: flavorParams.list
    intent: List video flavor parameter sets
    question: What video flavor parameter sets exist in my account?
  - id: flavorParams.update
    intent: Update a video flavor parameter set
    question: How do I change an existing video flavor parameter set?
  phrasing_ops: 6
  slug: kaltura-flavorparams-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Flavor Params Output service
  name: Kaltura Flavor Params Output API
  phrasing_intents:
  - id: flavorParamsOutput.get
    intent: Get a flavor params output
    question: How do I look up one flavor params output object by ID?
  - id: flavorParamsOutput.list
    intent: List flavor params output objects
    question: Which output profiles are defined for my media flavors?
  phrasing_ops: 2
  slug: kaltura-flavorparamsoutput-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The followTvSeries API from Kaltura — 4 operation(s) for followtvseries.
  name: Kaltura Follow Tv Series API
  phrasing_intents:
  - id: followTvSeries.add
    intent: Follow a TV series
    question: How do I follow a TV series so I get notified when new episodes drop?
  - id: followTvSeries.delete
    intent: Stop following a TV series
    question: How do I unfollow a TV series I'm no longer watching?
  - id: followTvSeries.deleteWithToken
    intent: Unfollow a TV series with a token
    question: Can I unfollow a series using a token instead of my session key?
  - id: followTvSeries.list
    intent: List TV series I follow
    question: Which TV series am I currently following?
  phrasing_ops: 4
  slug: kaltura-followtvseries-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Generic Distribution Provider service
  name: Kaltura Generic Distribution Provider API
  phrasing_intents:
  - id: genericDistributionProvider.add
    intent: Add a generic distribution provider
    question: How do I add a new generic distribution provider for content distribution?
  - id: genericDistributionProvider.delete
    intent: Delete a generic distribution provider
    question: How do I remove a generic distribution provider I no longer use?
  - id: genericDistributionProvider.get
    intent: Get a generic distribution provider
    question: What settings does a particular generic distribution provider have?
  - id: genericDistributionProvider.list
    intent: List generic distribution providers
    question: Which generic distribution providers do I have set up?
  - id: genericDistributionProvider.update
    intent: Update a generic distribution provider
    question: How do I change the settings of an existing generic distribution provider?
  phrasing_ops: 5
  slug: kaltura-genericdistributionprovider-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Generic Distribution Provider Actions service
  name: Kaltura Generic Distribution Provider Action API
  phrasing_intents:
  - id: genericDistributionProviderAction.add
    intent: Add a generic distribution provider action
    question: How do I add a new action to a generic distribution provider?
  - id: genericDistributionProviderAction.addMrssTransform
    intent: Add an MRSS transform to a distribution action
    question: How do I add an XSL transform file to a generic distribution provider action?
  - id: genericDistributionProviderAction.addMrssTransformFromFile
    intent: Add an MRSS XSL transform file to a generic action
    question: How do I add an XSL file for MRSS transformations to a generic distribution provider action?
  - id: genericDistributionProviderAction.addMrssValidate
    intent: Add an MRSS validation schema to a distribution action
    question: How do I add an XSD schema to validate MRSS output?
  - id: genericDistributionProviderAction.addMrssValidateFromFile
    intent: Add an MRSS validation schema from a file
    question: Can I upload an MRSS validation schema file instead of pasting XSD?
  - id: genericDistributionProviderAction.addResultsTransform
    intent: Add a results transform via the transform data
    question: How do I register a results transform for a generic distribution action by sending the transform data?
  - id: genericDistributionProviderAction.addResultsTransformFromFile
    intent: Add a results transform file to a generic action
    question: How do I load a transformation file onto a generic distribution provider action?
  - id: genericDistributionProviderAction.delete
    intent: Delete a generic distribution provider action
    question: How do I remove a distribution provider action by its ID?
  phrasing_ops: 14
  slug: kaltura-genericdistributionprovideraction-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The group API from Kaltura — 6 operation(s) for group.
  name: Kaltura Group API
  phrasing_intents:
  - id: group.add
    intent: Create a user group
    question: How do I create a new user group in Kaltura?
  - id: group.clone
    intent: Clone a user group
    question: How do I duplicate an existing user group?
  - id: group.delete
    intent: Delete a user group
    question: How do I delete a user group?
  - id: group.get
    intent: Get a user group
    question: What are the details of a particular user group?
  - id: group.list
    intent: List user groups
    question: Which user groups exist in my account?
  - id: group.update
    intent: Update a user group
    question: How do I rename or change a user group?
  phrasing_ops: 6
  slug: kaltura-group-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The homeNetwork API from Kaltura — 4 operation(s) for homenetwork.
  name: Kaltura Home Network API
  phrasing_intents:
  - id: homeNetwork.add
    intent: Add a home network to a household
    question: How do I add another home network to a household?
  - id: homeNetwork.delete
    intent: Delete a household's home network
    question: How do I remove a home network from a household?
  - id: homeNetwork.list
    intent: List a household's home networks
    question: Which home networks are registered to a household?
  - id: homeNetwork.update
    intent: Update a household's home network
    question: How do I rename or edit an existing home network?
  phrasing_ops: 4
  slug: kaltura-homenetwork-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The household API from Kaltura — 8 operation(s) for household.
  name: Kaltura Household API
  phrasing_intents:
  - id: household.add
    intent: Create a household
    question: How do I create a household for a user?
  - id: household.delete
    intent: Delete a household (full)
    question: How do I fully delete a household and all its users, devices and payment methods?
  - id: household.get
    intent: Get a household's details
    question: What are the details of a household?
  - id: household.purge
    intent: Purge a household
    question: How do I purge a household so all its users, devices and payment methods are deleted?
  - id: household.resetFrequency
    intent: Reset a household's removal frequency
    question: How do I reset the time limit on removing users or devices from a household?
  - id: household.resume
    intent: Resume a suspended household
    question: How do I resume a household service to its previous settings?
  - id: household.suspend
    intent: Suspend a household
    question: How do I suspend a household service?
  - id: household.update
    intent: Rename or redescribe a household
    question: How do I rename a household or change its description?
  phrasing_ops: 8
  slug: kaltura-household-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The householdDevice API from Kaltura — 9 operation(s) for householddevice.
  name: Kaltura Household Device API
  phrasing_intents:
  - id: householdDevice.add
    intent: Add a device to a household
    question: How do I register a new device to my household account?
  - id: householdDevice.addByPin
    intent: Register a household device with a pin
    question: How do I register a device to a household using the pin code on its screen?
  - id: householdDevice.delete
    intent: Remove a device from a household
    question: How do I remove a device from my household?
  - id: householdDevice.generatePin
    intent: Generate a PIN for a device
    question: How do I generate a PIN to add a device to a household?
  - id: householdDevice.get
    intent: Check a device's registration status
    question: Is a particular device registered to my household?
  - id: householdDevice.list
    intent: List devices in a household
    question: Which devices are registered to my household?
  - id: householdDevice.loginWithPin
    intent: Sign in to a household device with a PIN
    question: How do I sign in to a household device with a PIN?
  - id: householdDevice.update
    intent: Rename a household device
    question: Can I rename a device registered to my household?
  phrasing_ops: 9
  slug: kaltura-householddevice-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The householdLimitations API from Kaltura — 1 operation(s) for householdlimitations.
  name: Kaltura Household Limitations API
  phrasing_intents:
  - id: householdLimitations.get
    intent: Get a household limitations module
    question: How do I fetch the household limitations module by its id?
  phrasing_ops: 1
  slug: kaltura-householdlimitations-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The householdPaymentGateway API from Kaltura — 8 operation(s) for householdpaymentgateway.
  name: Kaltura Household Payment Gateway API
  phrasing_intents:
  - id: householdPaymentGateway.disable
    intent: Disable a household payment gateway
    question: How do I turn off a payment gateway for a household?
  - id: householdPaymentGateway.enable
    intent: Enable a household payment gateway
    question: How do I turn on a payment gateway for a household?
  - id: householdPaymentGateway.getChargeID
    intent: Get a household's charge ID for a gateway
    question: What billing account identifier does a household have for a payment gateway?
  - id: householdPaymentGateway.invoke
    intent: Invoke a household payment gateway
    question: How do I invoke a payment gateway for a household?
  - id: householdPaymentGateway.list
    intent: List payment gateways for a household
    question: Which payment gateways are configured for my household?
  - id: householdPaymentGateway.resume
    intent: Resume a suspended household payment gateway
    question: How do I reactivate a payment gateway that was suspended?
  - id: householdPaymentGateway.setChargeID
    intent: Set a household's charge ID for a gateway
    question: How do I set a household's billing account identifier for a payment gateway?
  - id: householdPaymentGateway.suspend
    intent: Suspend a household payment gateway
    question: How do I suspend a payment gateway on a household?
  phrasing_ops: 8
  slug: kaltura-householdpaymentgateway-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The householdPaymentMethod API from Kaltura — 5 operation(s) for householdpaymentmethod.
  name: Kaltura Household Payment Method API
  phrasing_intents:
  - id: householdPaymentMethod.add
    intent: Add a payment method to the household
    question: How do I add a new card or bank account to the household payment methods?
  - id: householdPaymentMethod.forceRemove
    intent: Force remove a household payment method
    question: How do I force remove a payment method from the household?
  - id: householdPaymentMethod.list
    intent: List the household's payment methods
    question: Which payment methods are on file for the household?
  - id: householdPaymentMethod.remove
    intent: Remove a household payment method
    question: How do I unlink a saved payment method from the household's billing?
  - id: householdPaymentMethod.setAsDefault
    intent: Set a household payment method as default
    question: How do I make one payment method the default for the household?
  phrasing_ops: 5
  slug: kaltura-householdpaymentmethod-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The householdPremiumService API from Kaltura — 1 operation(s) for householdpremiumservice.
  name: Kaltura Household Premium Service API
  phrasing_intents:
  - id: householdPremiumService.list
    intent: List premium services allowed for a household
    question: Which premium services can a household subscribe to?
  phrasing_ops: 1
  slug: kaltura-householdpremiumservice-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The householdQuota API from Kaltura — 1 operation(s) for householdquota.
  name: Kaltura Household Quota API
  phrasing_intents:
  - id: householdQuota.get
    intent: Get a household's playback quota
    question: How many simultaneous streams is my household allowed?
  phrasing_ops: 1
  slug: kaltura-householdquota-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The householdUser API from Kaltura — 3 operation(s) for householduser.
  name: Kaltura Household User API
  phrasing_intents:
  - id: householdUser.add
    intent: Add a user to a household
    question: How do I add a new user to a household?
  - id: householdUser.delete
    intent: Remove a user from a household
    question: How do I remove a user from a household?
  - id: householdUser.list
    intent: List users in a household
    question: Who are the users in my household?
  phrasing_ops: 3
  slug: kaltura-householduser-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The image API from Kaltura — 4 operation(s) for image.
  name: Kaltura Image API
  phrasing_intents:
  - id: image.add
    intent: Add a new image
    question: How do I upload a new image for my video?
  - id: image.delete
    intent: Delete an image
    question: How do I remove an image I uploaded?
  - id: image.list
    intent: List images
    question: Which images have I uploaded?
  - id: image.setContent
    intent: Replace an image's content
    question: How do I replace the file behind an existing image?
  phrasing_ops: 4
  slug: kaltura-image-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The imageType API from Kaltura — 4 operation(s) for imagetype.
  name: Kaltura Image Type API
  phrasing_intents:
  - id: imageType.add
    intent: Add a custom image type
    question: How do I add a new image type for thumbnails or banners?
  - id: imageType.delete
    intent: Delete an image type
    question: How do I remove an image type I no longer use?
  - id: imageType.list
    intent: List image types
    question: What image types are available for my partner?
  - id: imageType.update
    intent: Update an image type
    question: How do I rename or change an existing image type?
  phrasing_ops: 4
  slug: kaltura-imagetype-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The inboxMessage API from Kaltura — 3 operation(s) for inboxmessage.
  name: Kaltura Inbox Message API
  phrasing_intents:
  - id: inboxMessage.get
    intent: Get an inbox message
    question: How do I read a single inbox message?
  - id: inboxMessage.list
    intent: List inbox messages
    question: Which inbox messages have I received?
  - id: inboxMessage.updateStatus
    intent: Update an inbox message's status
    question: How do I mark an inbox message as read?
  phrasing_ops: 3
  slug: kaltura-inboxmessage-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Integration service lets you dispatch integration tasks
  name: Kaltura Integration API
  phrasing_intents:
  - id: integration.dispatch
    intent: Dispatch an integration task
    question: How do I send an integration task to Kaltura?
  - id: integration.notify
    intent: Notify the integration of an event
    question: How do I notify the integration of an event?
  phrasing_ops: 2
  slug: kaltura-integration-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The interactivity API from Kaltura — 4 operation(s) for interactivity.
  name: Kaltura Interactivity API
  phrasing_intents:
  - id: interactivity.add
    intent: Add interactivity to an entry
    question: How do I add interactive elements to a video entry?
  - id: interactivity.delete
    intent: Delete interactivity from an entry
    question: How do I remove interactivity from a video entry?
  - id: interactivity.get
    intent: Get interactivity on an entry
    question: What interactivity is attached to a video entry?
  - id: interactivity.update
    intent: Update an existing interactivity object
    question: How do I edit an interactivity object that already exists?
  phrasing_ops: 4
  slug: kaltura-interactivity-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: batch service lets you handle different batch process from remote machines. As opposed to other objects in the system, locking mechanism is critical in this case. For this reason the GetExclusiveXX, U
  name: Kaltura Jobs API
  phrasing_intents:
  - id: jobs.abortBulkUpload
    intent: Abort a bulk upload job
    question: How do I stop a bulk upload that's still in progress?
  - id: jobs.abortCaptureThumb
    intent: Abort a thumbnail capture job
    question: How do I cancel the thumbnail capture for an entry?
  - id: jobs.abortConvert
    intent: Abort a media conversion job
    question: How do I stop a video conversion that's still running?
  - id: jobs.abortConvertCollection
    intent: Abort a convert collection job
    question: How do I cancel a convert collection task?
  - id: jobs.abortConvertProfile
    intent: Abort a convert profile job
    question: How do I stop a convert profile task?
  - id: jobs.abortExtractMedia
    intent: Abort an extract media job
    question: How do I cancel the media extraction for an entry?
  - id: jobs.abortImport
    intent: Abort an import job
    question: How do I stop an import that's still running?
  - id: jobs.abortJob
    intent: Abort any type of job
    question: How do I cancel a generic job of a given type?
  phrasing_ops: 65
  slug: kaltura-jobs-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The language API from Kaltura — 1 operation(s) for language.
  name: Kaltura Language API
  phrasing_intents:
  - id: language.list
    intent: List languages available for OTT
    question: Which languages can I use for captions and metadata in Kaltura OTT?
  phrasing_ops: 1
  slug: kaltura-language-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The licensedUrl API from Kaltura — 1 operation(s) for licensedurl.
  name: Kaltura Licensed URL API
  phrasing_intents:
  - id: licensedUrl.get
    intent: Get a licensed playback URL for an asset
    question: How do I get a URL that a viewer can play a program, media file or recording from?
  phrasing_ops: 1
  slug: kaltura-licensedurl-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Allows user to 'like' or 'unlike' and entry
  name: Kaltura Like API
  phrasing_intents:
  - id: like.checkLikeExists
    intent: Check whether a user liked an entry
    question: Has a given user already liked this video entry?
  - id: like.like
    intent: Like an entry
    question: How do I like a video or entry on the platform?
  - id: like.list
    intent: List likes on entries
    question: Which entries has a user liked?
  - id: like.unlike
    intent: Remove a like from an entry
    question: How do I remove my like from a video?
  phrasing_ops: 4
  slug: kaltura-like-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Enable serving live conversion profile to the Wowza servers as XML
  name: Kaltura Live Conversion Profile API
  phrasing_intents:
  - id: liveConversionProfile.serve
    intent: Get a Wowza live profile for a stream
    question: How do I get the Wowza transcoding profile for a live stream?
  phrasing_ops: 1
  slug: kaltura-liveconversionprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The liveReports API from Kaltura — 4 operation(s) for livereports.
  name: Kaltura Live Reports API
  phrasing_intents:
  - id: liveReports.exportToCsv
    intent: Export a live report to CSV
    question: How do I download a live report as a CSV file?
  - id: liveReports.getEvents
    intent: List events from a live report
    question: What events are showing up in my live report?
  - id: liveReports.getReport
    intent: Get a live report
    question: Can I fetch a live report by its filter?
  - id: liveReports.serveReport
    intent: Serve a live report
    question: Can I serve a live report by its ID?
  phrasing_ops: 4
  slug: kaltura-livereports-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Stats Service
  name: Kaltura Live Stats API
  phrasing_intents:
  - id: liveStats.collect
    intent: Send a live stats event
    question: How do I send a live stats event from the player to analytics?
  phrasing_ops: 1
  slug: kaltura-livestats-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Live Stream service lets you manage live stream entries
  name: Kaltura Live Stream API
  phrasing_intents:
  - id: liveStream.add
    intent: Add a live stream entry
    question: How do I create a new live stream entry?
  - id: liveStream.addLiveStreamPushPublishConfiguration
    intent: Add a push publish configuration to a live stream
    question: How do I push a live stream's output to another server?
  - id: liveStream.allocateConferenceRoom
    intent: Allocate a conference room for a live stream
    question: How do I reserve a conference room for a live stream?
  - id: liveStream.appendRecording
    intent: Append a recorded chunk to a live stream
    question: How do I append a recorded video segment to a live stream?
  - id: liveStream.archive
    intent: Archive a recorded live stream
    question: How do I archive a live stream that was recorded?
  - id: liveStream.authenticate
    intent: Authenticate a live stream against its token
    question: How do I authenticate a live stream entry against its stream token?
  - id: liveStream.createPeriodicSyncPoints
    intent: Create sync points on a live stream
    question: How do I insert periodic metadata sync points into a live stream?
  - id: liveStream.createRecordedEntry
    intent: Create a recorded entry for a live stream
    question: How do I create a recorded entry for a live stream that doesn't have one?
  phrasing_ops: 24
  slug: kaltura-livestream-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Media service lets you upload and manage media files (images / videos & audio)
  name: Kaltura Media API
  phrasing_intents:
  - id: media.add
    intent: Add a new media entry
    question: How do I upload a new video file and create a media entry for it?
  - id: media.addContent
    intent: Add content to an empty media entry
    question: How do I attach the actual video file to a media entry that has no content?
  - id: media.addFromBulk
    intent: Add a media entry from a bulk upload
    question: Can I add a media entry by importing a URL that was already uploaded in a bulk job?
  - id: media.addFromEntry
    intent: Copy an existing media entry
    question: How do I duplicate an existing video entry?
  - id: media.addFromFlavorAsset
    intent: Add a media entry from a flavor asset
    question: How do I create a new media entry from an existing flavor asset?
  - id: media.addFromRecordedWebcam
    intent: Add a media entry from a recorded webcam
    question: How do I add a video that was recorded on the server from a webcam token?
  - id: media.addFromSearchResult
    intent: Add a media entry from a search result
    question: How do I add a media entry by importing a video from a search provider's result?
  - id: media.addFromUploadedFile
    intent: Add a media entry from an uploaded file
    question: How do I add a media entry after a file has been uploaded with an upload token?
  phrasing_ops: 33
  slug: kaltura-media-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The mediaFileType API from Kaltura — 4 operation(s) for mediafiletype.
  name: Kaltura Media File Type API
  phrasing_intents:
  - id: mediaFileType.add
    intent: Add a media file type
    question: How do I add a new media file type for video files?
  - id: mediaFileType.delete
    intent: Delete a media file type
    question: How do I remove a media file type I no longer support?
  - id: mediaFileType.list
    intent: List media file types
    question: Which media file types are defined in my account?
  - id: mediaFileType.update
    intent: Update a media file type
    question: How do I change the settings of an existing media file type?
  phrasing_ops: 4
  slug: kaltura-mediafiletype-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The meta API from Kaltura — 4 operation(s) for meta.
  name: Kaltura Meta API
  phrasing_intents:
  - id: meta.add
    intent: Add a meta entry for an asset
    question: How do I attach metadata to a video asset?
  - id: meta.delete
    intent: Delete a meta entry
    question: How do I remove metadata from an asset?
  - id: meta.list
    intent: List an account's meta entries
    question: What metadata entries exist for my account?
  - id: meta.update
    intent: Update an existing meta entry
    question: How do I change an existing meta entry?
  phrasing_ops: 4
  slug: kaltura-meta-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Metadata service
  name: Kaltura Metadata API
  phrasing_intents:
  - id: metadata.add
    intent: Add metadata to an object
    question: How do I attach XML metadata to a video or entry?
  - id: metadata.addFromBulk
    intent: Bulk add metadata from a URL
    question: Can I load metadata XML into an object from a remote URL?
  - id: metadata.addFromFile
    intent: Add metadata from an uploaded file
    question: How do I upload an XML file to attach metadata to an entry?
  - id: metadata.addFromUrl
    intent: Import metadata XML from a URL
    question: How do I load metadata XML from a remote URL into an entry?
  - id: metadata.delete
    intent: Delete metadata
    question: How do I remove metadata from an object?
  - id: metadata.get
    intent: Get a metadata object
    question: How do I fetch the XML of a metadata object?
  - id: metadata.index
    intent: Index metadata for search
    question: How do I make metadata searchable?
  - id: metadata.invalidate
    intent: Mark metadata as invalid
    question: How do I invalidate old metadata so it's ignored?
  phrasing_ops: 13
  slug: kaltura-metadata-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The metadataBatch API from Kaltura — 2 operation(s) for metadatabatch.
  name: Kaltura Metadata Batch API
  phrasing_intents:
  - id: metadataBatch.getExclusiveTransformMetadataJobs
    intent: Pull transform metadata jobs
    question: How do I pull transform metadata jobs for a lock key?
  - id: metadataBatch.getTransformMetadataObjects
    intent: Upgrade metadata objects to a version
    question: How do I find metadata objects that need upgrading to a version?
  phrasing_ops: 2
  slug: kaltura-metadatabatch-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Metadata Profile service
  name: Kaltura Metadata Profile API
  phrasing_intents:
  - id: metadataProfile.add
    intent: Add a metadata profile with its XSD
    question: How do I register a new metadata profile for my Kaltura objects?
  - id: metadataProfile.addFromFile
    intent: Add a metadata profile from an XSD file
    question: Can I upload a metadata profile definition from an XSD file?
  - id: metadataProfile.delete
    intent: Delete a metadata profile
    question: How do I remove a metadata profile I no longer use?
  - id: metadataProfile.get
    intent: Get a metadata profile
    question: What does a specific metadata profile contain?
  - id: metadataProfile.list
    intent: List metadata profiles
    question: Which metadata profiles exist in my account?
  - id: metadataProfile.listFields
    intent: List the fields of a metadata profile
    question: What fields does a given metadata profile define?
  - id: metadataProfile.revert
    intent: Revert a metadata profile to an earlier version
    question: Can I roll back a metadata profile to a previous version?
  - id: metadataProfile.serve
    intent: Download a metadata profile's XSD file
    question: Where do I download the XSD file for a metadata profile?
  phrasing_ops: 13
  slug: kaltura-metadataprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Ndn Service
  name: Kaltura Ndn API
  phrasing_intents:
  - id: ndn.getFeed
    intent: Get an NDN feed for a hash
    question: How do I fetch the NDN feed for a given hash?
  phrasing_ops: 1
  slug: kaltura-ndn-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The notificationsPartnerSettings API from Kaltura — 2 operation(s) for notificationspartnersettings.
  name: Kaltura Notifications Partner Settings API
  phrasing_intents:
  - id: notificationsPartnerSettings.get
    intent: Get partner notification settings
    question: What notification settings are configured for my partner account?
  - id: notificationsPartnerSettings.update
    intent: Update partner notification settings
    question: How do I change the notification settings for my partner account?
  phrasing_ops: 2
  slug: kaltura-notificationspartnersettings-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The notificationsSettings API from Kaltura — 3 operation(s) for notificationssettings.
  name: Kaltura Notifications Settings API
  phrasing_intents:
  - id: notificationsSettings.get
    intent: Get a user's notification settings
    question: What notification settings does a user have?
  - id: notificationsSettings.update
    intent: Update a user's notification settings
    question: How do I change a user's notification settings?
  - id: notificationsSettings.updateWithToken
    intent: Update notification settings with a token
    question: Can I update notification settings using a token instead of a session key?
  phrasing_ops: 3
  slug: kaltura-notificationssettings-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The ossAdapterProfile API from Kaltura — 6 operation(s) for ossadapterprofile.
  name: Kaltura Oss Adapter Profile API
  phrasing_intents:
  - id: ossAdapterProfile.add
    intent: Add an OSS adapter profile
    question: How do I register a new OSS adapter for my partner?
  - id: ossAdapterProfile.delete
    intent: Delete an OSS adapter profile
    question: How do I remove an OSS adapter profile?
  - id: ossAdapterProfile.generateSharedSecret
    intent: Generate a shared secret for an OSS adapter
    question: How do I generate a new shared secret for an OSS adapter?
  - id: ossAdapterProfile.get
    intent: Get an OSS adapter profile
    question: What details are stored on a single OSS adapter profile?
  - id: ossAdapterProfile.list
    intent: List OSS adapter profiles
    question: Which OSS adapter profiles does my partner have?
  - id: ossAdapterProfile.update
    intent: Update an OSS adapter profile
    question: How do I change the details of an existing OSS adapter?
  phrasing_ops: 6
  slug: kaltura-ossadapterprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The ottCategory API from Kaltura — 1 operation(s) for ottcategory.
  name: Kaltura Ott Category API
  phrasing_intents:
  - id: ottCategory.get
    intent: Get an OTT category and its channels
    question: What channels are in a given OTT category?
  phrasing_ops: 1
  slug: kaltura-ottcategory-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The ottUser API from Kaltura — 18 operation(s) for ottuser.
  name: Kaltura Ott User API
  phrasing_intents:
  - id: ottUser.activate
    intent: Activate an unverified OTT user account
    question: How do I activate a user's account with an activation token?
  - id: ottUser.addRole
    intent: Give a user an additional role
    question: How do I grant a user a new role?
  - id: ottUser.anonymousLogin
    intent: Get tokens for anonymous OTT access
    question: How do I get a session key for a guest user?
  - id: ottUser.delete
    intent: Permanently delete an OTT user
    question: How do I delete a user account permanently?
  - id: ottUser.get
    intent: Get an OTT user's profile
    question: What are the details of a specific OTT user?
  - id: ottUser.getEncryptedUserId
    intent: Get a user's SHA1-encrypted ID
    question: How do I get a user's ID encrypted with SHA1?
  - id: ottUser.list
    intent: List OTT users
    question: Which users exist in my OTT master account?
  - id: ottUser.login
    intent: Log in an OTT user with username and password
    question: How do I sign in a user with a username and password?
  phrasing_ops: 18
  slug: kaltura-ottuser-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The parentalRule API from Kaltura — 4 operation(s) for parentalrule.
  name: Kaltura Parental Rule API
  phrasing_intents:
  - id: parentalRule.disable
    intent: Disable a parental rule for a user
    question: How do I turn off a parental rule for a specific user?
  - id: parentalRule.disableDefault
    intent: Disable a default parental rule
    question: How do I disable a parental rule that was set at the account level?
  - id: parentalRule.enable
    intent: Enable a parental rule for a user
    question: How do I turn on a parental rule for a user?
  - id: parentalRule.list
    intent: List parental rules for a user or household
    question: Which parental rules are applied to the signed-in user?
  phrasing_ops: 4
  slug: kaltura-parentalrule-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: partner service allows you to change/manage your partner personal details and settings as well
  name: Kaltura Partner API
  phrasing_intents:
  - id: partner.count
    intent: Count sub-publishers under a partner
    question: How many sub-publishers does my partner account have?
  - id: partner.get
    intent: Get a partner account
    question: How do I look up a partner's details by its ID?
  - id: partner.getInfo
    intent: Get full info for the current partner
    question: What information is available for the partner I'm signed in as?
  - id: partner.getPublicInfo
    intent: Get a partner's public info
    question: How do I look up the public details of a partner account by its id?
  - id: partner.getSecrets
    intent: Get a partner's secret and admin secrets
    question: How do I retrieve the secret and admin secrets for a partner?
  - id: partner.getStatistics
    intent: Get a partner's usage statistics
    question: What are the usage statistics for my partner account?
  - id: partner.getUsage
    intent: Get a partner's streaming usage graph
    question: How much streaming usage has my partner had this month?
  - id: partner.list
    intent: List sub-publishers of a partner
    question: Which sub-publishers does my partner account manage?
  phrasing_ops: 13
  slug: kaltura-partner-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Partner Catalog Item Service
  name: Kaltura PartnerCatalogItem API
  phrasing_intents:
  - id: PartnerCatalogItem.add
    intent: Assign a catalog item to an account
    question: How do I assign an existing catalog item to my partner account?
  - id: PartnerCatalogItem.delete
    intent: Remove a catalog item from an account
    question: How do I remove a catalog item from my partner account?
  phrasing_ops: 2
  slug: kaltura-partnercatalogitem-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The paymentGatewayProfile API from Kaltura — 6 operation(s) for paymentgatewayprofile.
  name: Kaltura Payment Gateway Profile API
  phrasing_intents:
  - id: paymentGatewayProfile.add
    intent: Add a payment gateway profile
    question: How do I add a new payment gateway for my partner?
  - id: paymentGatewayProfile.delete
    intent: Delete a payment gateway profile
    question: How do I remove a payment gateway profile by its ID?
  - id: paymentGatewayProfile.generateSharedSecret
    intent: Generate a payment gateway shared secret
    question: How do I generate a new shared secret for a payment gateway?
  - id: paymentGatewayProfile.getConfiguration
    intent: Get a payment gateway's configuration
    question: What configuration does a payment gateway profile have?
  - id: paymentGatewayProfile.list
    intent: List payment gateway profiles
    question: Which payment gateways are configured for my partner?
  - id: paymentGatewayProfile.update
    intent: Update a payment gateway profile
    question: How do I change the details of an existing payment gateway?
  phrasing_ops: 6
  slug: kaltura-paymentgatewayprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The paymentMethodProfile API from Kaltura — 4 operation(s) for paymentmethodprofile.
  name: Kaltura Payment Method Profile API
  phrasing_intents:
  - id: paymentMethodProfile.add
    intent: Add a saved payment method
    question: How do I let a user save a card for future payments?
  - id: paymentMethodProfile.delete
    intent: Delete a saved payment method
    question: How do I remove a saved card from a user's account?
  - id: paymentMethodProfile.list
    intent: List a user's saved payment methods
    question: Which payment methods are saved on a user's account?
  - id: paymentMethodProfile.update
    intent: Update a saved payment method
    question: How do I change the details of a saved card?
  phrasing_ops: 4
  slug: kaltura-paymentmethodprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Permission service lets you create and manage user permissions
  name: Kaltura Permission API
  phrasing_intents:
  - id: permission.add
    intent: Add a custom permission
    question: How do I create a new permission object in my account?
  - id: permission.delete
    intent: Delete a permission object
    question: How do I remove a permission object I no longer need?
  - id: permission.get
    intent: Get a permission object
    question: What does a specific permission object contain?
  - id: permission.getCurrentPermissions
    intent: List permissions for the current session
    question: Which permissions apply to my current session?
  - id: permission.list
    intent: List account permissions
    question: Which permission objects are defined on my account?
  - id: permission.update
    intent: Update a permission object
    question: How do I change an existing permission object?
  phrasing_ops: 6
  slug: kaltura-permission-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: PermissionItem service lets you create and manage permission items
  name: Kaltura Permission Item API
  phrasing_intents:
  - id: permissionItem.add
    intent: Add a permission item
    question: How do I create a new permission item for a partner?
  - id: permissionItem.delete
    intent: Delete a permission item
    question: How do I remove a permission item I no longer need?
  - id: permissionItem.get
    intent: Get a permission item
    question: What does a specific permission item contain?
  - id: permissionItem.list
    intent: List a partner's permission items
    question: Which permission items exist for my partner account?
  - id: permissionItem.update
    intent: Update a permission item
    question: How do I change an existing permission item?
  phrasing_ops: 5
  slug: kaltura-permissionitem-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The personalFeed API from Kaltura — 1 operation(s) for personalfeed.
  name: Kaltura Personal Feed API
  phrasing_intents:
  - id: personalFeed.list
    intent: List a user's personal feeds
    question: Which feeds are saved to my personal feed?
  phrasing_ops: 1
  slug: kaltura-personalfeed-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The pexip API from Kaltura — 3 operation(s) for pexip.
  name: Kaltura Pexip API
  phrasing_intents:
  - id: pexip.generateSipUrl
    intent: Generate a SIP URL for a media entry
    question: How do I get a SIP dial-in URL for a media entry?
  - id: pexip.handleIncomingCall
    intent: Handle an incoming SIP call
    question: What happens when a SIP call comes in for a media entry?
  - id: pexip.listRooms
    intent: List Pexip rooms
    question: Which Pexip rooms are available for my media entries?
  phrasing_ops: 3
  slug: kaltura-pexip-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The pin API from Kaltura — 3 operation(s) for pin.
  name: Kaltura Pin API
  phrasing_intents:
  - id: pin.get
    intent: Get a parental or purchase PIN
    question: What parental PIN is set for my household?
  - id: pin.update
    intent: Set a parental or purchase PIN
    question: How do I set a new parental PIN for my household?
  - id: pin.validate
    intent: Validate a parental or purchase PIN
    question: Is the PIN I entered correct for this user?
  phrasing_ops: 3
  slug: kaltura-pin-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Playlist service lets you create,manage and play your playlists Playlists could be static (containing a fixed list of entries) or dynamic (based on a filter)
  name: Kaltura Playlist API
  phrasing_intents:
  - id: playlist.add
    intent: Create a playlist
    question: How do I create a new playlist of videos?
  - id: playlist.clone
    intent: Clone an existing playlist
    question: Can I make a copy of a playlist I already have?
  - id: playlist.delete
    intent: Delete a playlist
    question: How do I delete a playlist?
  - id: playlist.execute
    intent: Play a playlist
    question: How do I get the entries of a playlist for playback?
  - id: playlist.executeFromContent
    intent: Build a playlist from content
    question: Can I build a playlist on the fly from a list of entries?
  - id: playlist.executeFromFilters
    intent: Build a playlist from filters
    question: Can I build a playlist from media filters instead of content?
  - id: playlist.get
    intent: Get a playlist
    question: How do I retrieve one playlist by its ID?
  - id: playlist.getStatsFromContent
    intent: Count entries in content-based playlist
    question: How many entries does a playlist built from content contain?
  phrasing_ops: 10
  slug: kaltura-playlist-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The playReadyDrm API from Kaltura — 4 operation(s) for playreadydrm.
  name: Kaltura Play Ready Drm API
  phrasing_intents:
  - id: playReadyDrm.generateKey
    intent: Generate a PlayReady encryption key
    question: How do I get the content key and key ID for PlayReady DRM?
  - id: playReadyDrm.getContentKeys
    intent: Get PlayReady content keys for key ids
    question: How do I retrieve the content keys for several PlayReady key ids?
  - id: playReadyDrm.getEntryContentKey
    intent: Get the PlayReady key for an entry
    question: What PlayReady key id and content key does an entry have?
  - id: playReadyDrm.getLicenseDetails
    intent: Get PlayReady license policy and dates
    question: What PlayReady license policy and dates apply to a device and key id?
  phrasing_ops: 4
  slug: kaltura-playreadydrm-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Poll service The poll service works against the cache entirely no DB instance should be used here
  name: Kaltura Poll API
  phrasing_intents:
  - id: poll.add
    intent: Create a poll
    question: How do I create a new poll?
  - id: poll.getVote
    intent: Get a user's vote on a poll
    question: Has a particular user voted on a poll?
  - id: poll.getVotes
    intent: Get votes for specific answers
    question: How many votes did each of several answers get?
  - id: poll.resetVotes
    intent: Reset all votes on a poll
    question: How do I clear every vote from a poll?
  - id: poll.vote
    intent: Cast a vote on a poll
    question: How do I vote on a poll?
  phrasing_ops: 5
  slug: kaltura-poll-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The ppv API from Kaltura — 1 operation(s) for ppv.
  name: Kaltura Ppv API
  phrasing_intents:
  - id: ppv.get
    intent: Get a pay-per-view object
    question: How do I look up a pay-per-view item by its internal ID?
  phrasing_ops: 1
  slug: kaltura-ppv-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The priceDetails API from Kaltura — 1 operation(s) for pricedetails.
  name: Kaltura Price Details API
  phrasing_intents:
  - id: priceDetails.list
    intent: List pricing details
    question: What prices are available for my OTT content?
  phrasing_ops: 1
  slug: kaltura-pricedetails-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The pricePlan API from Kaltura — 2 operation(s) for priceplan.
  name: Kaltura Price Plan API
  phrasing_intents:
  - id: pricePlan.list
    intent: List price plans
    question: Which price plans are available for my OTT account?
  - id: pricePlan.update
    intent: Update a price plan
    question: How do I change the price or currency of an existing price plan?
  phrasing_ops: 2
  slug: kaltura-priceplan-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The purchaseSettings API from Kaltura — 2 operation(s) for purchasesettings.
  name: Kaltura Purchase Settings API
  phrasing_intents:
  - id: purchaseSettings.get
    intent: Get purchase settings
    question: What purchase settings are defined at the account, household or user level?
  - id: purchaseSettings.update
    intent: Set a purchase PIN
    question: How do I set a purchase PIN for a household?
  phrasing_ops: 2
  slug: kaltura-purchasesettings-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Allows user to handle quizzes
  name: Kaltura Quiz API
  phrasing_intents:
  - id: quiz.add
    intent: Add a quiz to an entry
    question: How do I attach a quiz to a video entry?
  - id: quiz.get
    intent: Get a quiz on an entry
    question: What questions and answers does a quiz on an entry contain?
  - id: quiz.getUrl
    intent: Get a PDF download link for a quiz
    question: Can I get a downloadable PDF link for a quiz?
  - id: quiz.list
    intent: List quizzes on entries
    question: Which entries in my account have quizzes?
  - id: quiz.serve
    intent: Generate a PDF of a quiz
    question: How do I turn a quiz into a printable PDF?
  - id: quiz.update
    intent: Update a quiz on an entry
    question: Can I change the questions in a quiz that's already on an entry?
  phrasing_ops: 6
  slug: kaltura-quiz-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Allows user to manipulate their entry rating
  name: Kaltura Rating API
  phrasing_intents:
  - id: rating.checkRating
    intent: Check a video's rating
    question: What is the average rating for a video?
  - id: rating.getRatingCounts
    intent: Count ratings for videos
    question: How many 1-star ratings has a video received?
  - id: rating.rate
    intent: Rate a video
    question: How do I give a video a star rating?
  - id: rating.removeRating
    intent: Remove a rating
    question: Can I clear my rating on a video?
  phrasing_ops: 4
  slug: kaltura-rating-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The ratio API from Kaltura — 2 operation(s) for ratio.
  name: Kaltura Ratio API
  phrasing_intents:
  - id: ratio.add
    intent: Add a group ratio
    question: How do I add a new ratio to a group?
  - id: ratio.list
    intent: List group ratios
    question: What ratios are available for my groups?
  phrasing_ops: 2
  slug: kaltura-ratio-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Reach Profile Service
  name: Kaltura Reach Profile API
  phrasing_intents:
  - id: reachProfile.add
    intent: Add a partner-specific reach profile
    question: How do I add a new reach profile for a partner?
  - id: reachProfile.delete
    intent: Delete a reach profile
    question: How do I delete a reach profile by its ID?
  - id: reachProfile.get
    intent: Get a reach profile
    question: How do I retrieve one reach profile by ID?
  - id: reachProfile.list
    intent: List reach profiles
    question: Which reach profiles exist for my partner?
  - id: reachProfile.syncCredit
    intent: Sync a reach profile's credit
    question: How do I sync the credit on a reach profile?
  - id: reachProfile.update
    intent: Update a reach profile
    question: How do I change an existing reach profile?
  - id: reachProfile.updateStatus
    intent: Update a reach profile's status
    question: How do I change the status of a reach profile?
  phrasing_ops: 7
  slug: kaltura-reachprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The recommendationProfile API from Kaltura — 5 operation(s) for recommendationprofile.
  name: Kaltura Recommendation Profile API
  phrasing_intents:
  - id: recommendationProfile.add
    intent: Create a recommendation engine
    question: How do I add a recommendation engine for personalized content?
  - id: recommendationProfile.delete
    intent: Delete a recommendation engine
    question: How do I remove a recommendation engine I no longer use?
  - id: recommendationProfile.generateSharedSecret
    intent: Generate a shared secret for a recommendation engine
    question: How do I generate a shared secret for a recommendation engine?
  - id: recommendationProfile.list
    intent: List recommendation engines
    question: Which recommendation engines does my partner have?
  - id: recommendationProfile.update
    intent: Update a recommendation engine
    question: How do I change the details of an existing recommendation engine?
  phrasing_ops: 5
  slug: kaltura-recommendationprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The recording API from Kaltura — 6 operation(s) for recording.
  name: Kaltura Recording API
  phrasing_intents:
  - id: recording.add
    intent: Request a recording of a program
    question: How do I start a recording of a scheduled program?
  - id: recording.cancel
    intent: Cancel a scheduled recording
    question: How do I stop a recording that is still scheduled?
  - id: recording.delete
    intent: Delete a recorded program
    question: How do I remove a program I recorded?
  - id: recording.get
    intent: Get a recording by ID
    question: What are the details of a specific recording?
  - id: recording.list
    intent: List recordings for a household
    question: Which recordings are in my household?
  - id: recording.protect
    intent: Protect a recording from cleanup
    question: How do I keep a recording from being deleted by the cleanup process?
  phrasing_ops: 6
  slug: kaltura-recording-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The region API from Kaltura — 1 operation(s) for region.
  name: Kaltura Region API
  phrasing_intents:
  - id: region.list
    intent: List regions
    question: Which regions are available for my partner?
  phrasing_ops: 1
  slug: kaltura-region-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The registrySettings API from Kaltura — 1 operation(s) for registrysettings.
  name: Kaltura Registry Settings API
  phrasing_intents:
  - id: registrySettings.list
    intent: List registry settings
    question: What registry settings are configured in my Kaltura OTT account?
  phrasing_ops: 1
  slug: kaltura-registrysettings-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The reminder API from Kaltura — 4 operation(s) for reminder.
  name: Kaltura Reminder API
  phrasing_intents:
  - id: reminder.add
    intent: Add a future email reminder
    question: How do I schedule a reminder to go out at a future date?
  - id: reminder.delete
    intent: Delete a reminder by ID
    question: How do I cancel a reminder that hasn't gone out yet?
  - id: reminder.deleteWithToken
    intent: Delete a reminder by token
    question: Can I delete a reminder using a token instead of an ID?
  - id: reminder.list
    intent: List reminders
    question: Which reminders are scheduled for my partner?
  phrasing_ops: 4
  slug: kaltura-reminder-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Manage response profiles
  name: Kaltura Response Profile API
  phrasing_intents:
  - id: responseProfile.add
    intent: Add a response profile
    question: How do I add a new response profile to a partner?
  - id: responseProfile.clone
    intent: Clone a response profile
    question: Can I duplicate an existing response profile?
  - id: responseProfile.delete
    intent: Delete a response profile
    question: How do I delete a response profile by id?
  - id: responseProfile.get
    intent: Get a response profile
    question: How do I fetch one response profile by id?
  - id: responseProfile.list
    intent: List response profiles
    question: Which response profiles exist for my partner?
  - id: responseProfile.recalculate
    intent: Recalculate cached objects on a response profile
    question: How do I force a recalculation of cached objects on a response profile?
  - id: responseProfile.update
    intent: Update a response profile
    question: How do I change an existing response profile?
  - id: responseProfile.updateStatus
    intent: Change a response profile's status
    question: How do I activate or deactivate a response profile?
  phrasing_ops: 8
  slug: kaltura-responseprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Schedule task service lets you create and manage scheduled task profiles
  name: Kaltura Scheduled Task Profile API
  phrasing_intents:
  - id: scheduledTaskProfile.add
    intent: Create a scheduled task profile
    question: How do I schedule a recurring task like a report export?
  - id: scheduledTaskProfile.delete
    intent: Delete a scheduled task profile
    question: How do I remove a scheduled task profile I no longer need?
  - id: scheduledTaskProfile.get
    intent: Get a scheduled task profile
    question: What are the settings of one scheduled task profile?
  - id: scheduledTaskProfile.getDryRunResults
    intent: Get dry run results for a scheduled task profile
    question: Did my scheduled task profile run successfully in a dry run?
  - id: scheduledTaskProfile.list
    intent: List scheduled task profiles
    question: Which scheduled task profiles do I have set up?
  - id: scheduledTaskProfile.requestDryRun
    intent: Dry-run a scheduled task profile
    question: Can I test a scheduled task profile without running it for real?
  - id: scheduledTaskProfile.serveDryRunResults
    intent: Serve dry run results for a scheduled task profile
    question: How do I retrieve dry run results once the test is done?
  - id: scheduledTaskProfile.update
    intent: Update a scheduled task profile
    question: How do I change the schedule of an existing scheduled task profile?
  phrasing_ops: 8
  slug: kaltura-scheduledtaskprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The ScheduleEvent service enables you to create and manage (update, delete, retrieve, etc.) scheduled recording events.
  name: Kaltura Schedule Event API
  phrasing_intents:
  - id: scheduleEvent.add
    intent: Schedule a new event
    question: How do I schedule a new live event?
  - id: scheduleEvent.addFromBulkUpload
    intent: Schedule events from a bulk upload
    question: Can I schedule many events at once from a file?
  - id: scheduleEvent.cancel
    intent: Cancel a scheduled event
    question: How do I cancel a scheduled event?
  - id: scheduleEvent.delete
    intent: Delete a scheduled event
    question: How do I delete a scheduled event?
  - id: scheduleEvent.get
    intent: Get a scheduled event
    question: What are the details of one scheduled event?
  - id: scheduleEvent.getConflicts
    intent: Find conflicting events for resources
    question: Which events conflict with a given event on these resources?
  - id: scheduleEvent.list
    intent: List scheduled events
    question: What events are scheduled?
  - id: scheduleEvent.update
    intent: Update a scheduled event
    question: How do I change an existing scheduled event?
  phrasing_ops: 9
  slug: kaltura-scheduleevent-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: 'The ScheduleEventResource service enables you create and manage (update, delete, retrieve, etc.) the connections between recording events and the resources required for these events (cameras, capture '
  name: Kaltura Schedule Event Resource API
  phrasing_intents:
  - id: scheduleEventResource.add
    intent: Add an event resource to the schedule
    question: How do I schedule a new event resource?
  - id: scheduleEventResource.delete
    intent: Remove a resource from a schedule event
    question: How do I detach a resource from a schedule event?
  - id: scheduleEventResource.get
    intent: Get a resource on a schedule event
    question: What resource is attached to a particular schedule event?
  - id: scheduleEventResource.list
    intent: List scheduled event resources
    question: Which scheduled event resources exist for my partner?
  - id: scheduleEventResource.update
    intent: Update a resource on a schedule event
    question: How do I change the details of a resource on a schedule event?
  phrasing_ops: 5
  slug: kaltura-scheduleeventresource-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The ScheduleResource service enables you to create and manage (update, delete, retrieve, etc.) the resources required for scheduled events (cameras, capture devices, etc.).
  name: Kaltura Schedule Resource API
  phrasing_intents:
  - id: scheduleResource.add
    intent: Add a schedule resource
    question: How do I add a new resource for scheduling calendar events?
  - id: scheduleResource.addFromBulkUpload
    intent: Bulk add schedule resources
    question: Can I upload many schedule resources in one bulk job?
  - id: scheduleResource.delete
    intent: Delete a schedule resource
    question: How do I remove a schedule resource?
  - id: scheduleResource.get
    intent: Get a schedule resource
    question: What are the details of one schedule resource?
  - id: scheduleResource.list
    intent: List schedule resources
    question: Which schedule resources exist for my account?
  - id: scheduleResource.update
    intent: Update a schedule resource
    question: How do I change an existing schedule resource?
  phrasing_ops: 6
  slug: kaltura-scheduleresource-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Expose the schema definitions for syndication MRSS, bulk upload XML and other schema types.
  name: Kaltura Schema API
  phrasing_intents:
  - id: schema.serve
    intent: Serve an XSD schema
    question: How do I download the XSD schema for a given type?
  phrasing_ops: 1
  slug: kaltura-schema-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The seriesRecording API from Kaltura — 7 operation(s) for seriesrecording.
  name: Kaltura Series Recording API
  phrasing_intents:
  - id: seriesRecording.add
    intent: Record a whole series or season
    question: How do I record every episode of a TV series in one request?
  - id: seriesRecording.cancel
    intent: Cancel a scheduled series recording
    question: How do I stop a series recording that is still scheduled?
  - id: seriesRecording.cancelByEpgId
    intent: Cancel a series recording by EPG id
    question: Can I cancel a series recording using an EPG id?
  - id: seriesRecording.cancelBySeasonNumber
    intent: Cancel a series season's recordings
    question: Can I cancel all recordings for one season of a series?
  - id: seriesRecording.delete
    intent: Delete a series recording
    question: How do I delete a series recording regardless of its status?
  - id: seriesRecording.deleteBySeasonNumber
    intent: Delete a series season's recordings
    question: Can I delete all recordings for one season of a series?
  - id: seriesRecording.list
    intent: List series recordings
    question: Which series recordings are set up for my household?
  phrasing_ops: 7
  slug: kaltura-seriesrecording-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Kaltura Sharepoint Extension Service
  name: Kaltura Sharepoint Extension API
  phrasing_intents:
  - id: sharepointExtension.isVersionSupported
    intent: Check if the SharePoint plugin supports a server version
    question: Does the Kaltura SharePoint server plugin support the major.minor.build version I'm running?
  - id: sharepointExtension.listUiconfs
    intent: List UI configurations for the SharePoint extension
    question: Which UI configurations are available for the SharePoint extension?
  phrasing_ops: 2
  slug: kaltura-sharepointextension-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The social API from Kaltura — 8 operation(s) for social.
  name: Kaltura Social API
  phrasing_intents:
  - id: social.UpdateConfiguration
    intent: Update social network configuration
    question: How do I change the configuration of the social networking features?
  - id: social.get
    intent: List social accounts
    question: Which social accounts are connected to my partner?
  - id: social.getByToken
    intent: Look up a social user by token
    question: How do I find the user behind an external social token?
  - id: social.getConfiguration
    intent: Get social network configuration
    question: What social network settings are configured for my partner?
  - id: social.login
    intent: Log in with a social token
    question: How do I log in a user with their social token?
  - id: social.merge
    intent: Connect a user to a social account
    question: How do I link an existing user to their social account?
  - id: social.register
    intent: Create a user from a social token
    question: How do I create a new user from a social token?
  - id: social.unmerge
    intent: Disconnect a user from a social account
    question: How do I unlink a user from their social account?
  phrasing_ops: 8
  slug: kaltura-social-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The socialAction API from Kaltura — 3 operation(s) for socialaction.
  name: Kaltura Social Action API
  phrasing_intents:
  - id: socialAction.add
    intent: Record a user's social action
    question: How do I record a like or share a user made on a video?
  - id: socialAction.delete
    intent: Delete a user's social action
    question: How do I remove a like a user posted on a video?
  - id: socialAction.list
    intent: List a user's social actions
    question: What likes or shares has a user made on videos?
  phrasing_ops: 3
  slug: kaltura-socialaction-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The socialComment API from Kaltura — 1 operation(s) for socialcomment.
  name: Kaltura Social Comment API
  phrasing_intents:
  - id: socialComment.list
    intent: List social comments on an asset
    question: How do I get the social comments left on a video?
  phrasing_ops: 1
  slug: kaltura-socialcomment-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The socialFriendActivity API from Kaltura — 1 operation(s) for socialfriendactivity.
  name: Kaltura Social Friend Activity API
  phrasing_intents:
  - id: socialFriendActivity.list
    intent: List a user's social friend activity
    question: Which friends have I interacted with on the social feed?
  phrasing_ops: 1
  slug: kaltura-socialfriendactivity-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The sso API from Kaltura — 6 operation(s) for sso.
  name: Kaltura SSO API
  phrasing_intents:
  - id: sso.add
    intent: Add a single sign-on configuration
    question: How do I set up SSO for my Kaltura partner account?
  - id: sso.delete
    intent: Delete a single sign-on configuration
    question: How do I remove an SSO configuration?
  - id: sso.get
    intent: Get a single sign-on configuration
    question: What are the settings of one SSO configuration?
  - id: sso.list
    intent: List single sign-on configurations
    question: Which SSO configurations are set up for my account?
  - id: sso.login
    intent: Get a single sign-on login URL
    question: How do I generate a redirect URL for a user to log in with SSO?
  - id: sso.update
    intent: Update a single sign-on configuration
    question: How do I change the settings of an existing SSO configuration?
  phrasing_ops: 6
  slug: kaltura-sso-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Stats Service
  name: Kaltura Stats API
  phrasing_intents:
  - id: stats.collect
    intent: Send a playback event to analytics
    question: How do I send a playback event from my player to Kaltura analytics?
  - id: stats.kmcCollect
    intent: Report an event from the KMC
    question: Can I send KMC events to analytics through the stats endpoint?
  - id: stats.reportDeviceCapabilities
    intent: Report device capabilities
    question: How do I report a player's device capabilities to Kaltura?
  - id: stats.reportError
    intent: Report a playback error
    question: How do I report a playback error to analytics?
  - id: stats.reportKceError
    intent: Report a Kaltura CE error
    question: How do I report an error from the Kaltura CE player?
  phrasing_ops: 5
  slug: kaltura-stats-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The Storage Profile service allows you to export your Kaltura content to external storage volumes. This service is disabled by default, please contact your account manager if you wish to enable it for
  name: Kaltura Storage Profile API
  phrasing_intents:
  - id: storageProfile.add
    intent: Add a storage profile
    question: How do I add a new storage profile for my partner?
  - id: storageProfile.get
    intent: Get a storage profile
    question: How do I look up one storage profile by its ID?
  - id: storageProfile.list
    intent: List storage profiles
    question: Which storage profiles exist for my partner?
  - id: storageProfile.lockPendingFileSyncs
    intent: Lock pending file syncs for a storage profile
    question: How do I lock pending file syncs for a storage profile?
  - id: storageProfile.update
    intent: Update a storage profile
    question: How do I change an existing storage profile?
  - id: storageProfile.updateStatus
    intent: Update a storage profile's status
    question: How do I change the status of a storage profile?
  phrasing_ops: 6
  slug: kaltura-storageprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The subscription API from Kaltura — 2 operation(s) for subscription.
  name: Kaltura Subscription API
  phrasing_intents:
  - id: subscription.list
    intent: List subscriptions by ID or file
    question: How do I find the subscription tied to a particular file ID?
  - id: subscription.validateCoupon
    intent: Check a subscription coupon code
    question: Is a given subscription coupon code still valid?
  phrasing_ops: 2
  slug: kaltura-subscription-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The subscriptionSet API from Kaltura — 5 operation(s) for subscriptionset.
  name: Kaltura Subscription Set API
  phrasing_intents:
  - id: subscriptionSet.add
    intent: Create a subscription set
    question: How do I create a subscription set for my OTT service?
  - id: subscriptionSet.delete
    intent: Delete a subscription set
    question: How do I remove a subscription set I no longer offer?
  - id: subscriptionSet.get
    intent: Get a subscription set
    question: What details are stored on a subscription set?
  - id: subscriptionSet.list
    intent: List subscription sets
    question: Which subscription sets are defined in my account?
  - id: subscriptionSet.update
    intent: Update a subscription set
    question: How do I change the details of an existing subscription set?
  phrasing_ops: 5
  slug: kaltura-subscriptionset-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Synacor HBO Service
  name: Kaltura Synacor Hbo API
  phrasing_intents:
  - id: synacorHbo.getFeed
    intent: Get a Synacor HBO feed
    question: How do I pull the HBO feed for a Synacor distribution profile?
  phrasing_ops: 1
  slug: kaltura-synacorhbo-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage Syndication Feeds
  name: Kaltura Syndication Feed API
  phrasing_intents:
  - id: syndicationFeed.add
    intent: Add a syndication feed
    question: How do I syndicate my videos to a feed?
  - id: syndicationFeed.delete
    intent: Delete a syndication feed
    question: How do I stop syndication by deleting a feed?
  - id: syndicationFeed.get
    intent: Get a syndication feed
    question: What are the settings of a syndication feed?
  - id: syndicationFeed.getEntryCount
    intent: Count entries in a syndication feed
    question: How many entries does a syndication feed have?
  - id: syndicationFeed.list
    intent: List syndication feeds
    question: Which syndication feeds do I have?
  - id: syndicationFeed.requestConversion
    intent: Convert entries in a syndication feed
    question: How do I convert all entries in a syndication feed?
  - id: syndicationFeed.update
    intent: Update a syndication feed
    question: How do I change an existing syndication feed?
  phrasing_ops: 7
  slug: kaltura-syndicationfeed-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: System partner service
  name: Kaltura System Partner API
  phrasing_intents:
  - id: systemPartner.get
    intent: Get a partner's details
    question: How do I look up the details of a partner account?
  - id: systemPartner.getAdminSession
    intent: Get an admin session for a partner
    question: How do I get an admin session for a partner's account?
  - id: systemPartner.getConfiguration
    intent: Get a partner's configuration
    question: What configuration settings does a partner have?
  - id: systemPartner.getPackages
    intent: List packages available to a partner
    question: Which packages are available for our partner account?
  - id: systemPartner.getPackagesClassOfService
    intent: List packages by class of service
    question: What packages exist for each class of service?
  - id: systemPartner.getPackagesVertical
    intent: List packages by vertical
    question: Which packages are offered in each vertical?
  - id: systemPartner.getPlayerDeliveryTypes
    intent: List player delivery types
    question: What delivery types can a player use?
  - id: systemPartner.getPlayerEmbedCodeTypes
    intent: List player embed code types
    question: What embed code types can a player use?
  phrasing_ops: 14
  slug: kaltura-systempartner-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Retrieve information and invoke actions on Thumb Asset
  name: Kaltura Thumb Asset API
  phrasing_intents:
  - id: thumbAsset.add
    intent: Add a thumbnail asset from a thumbnail asset object
    question: How do I upload a thumbnail asset object to a video entry?
  - id: thumbAsset.addFromImage
    intent: Add a thumbnail from image file data
    question: How do I upload a thumbnail image file to a video?
  - id: thumbAsset.addFromUrl
    intent: Add a thumbnail from a URL
    question: How do I generate a thumbnail image for an entry from a URL?
  - id: thumbAsset.delete
    intent: Delete a thumbnail asset
    question: How do I remove a thumbnail from a video?
  - id: thumbAsset.export
    intent: Export a thumbnail to storage
    question: How do I export a thumbnail to a storage profile?
  - id: thumbAsset.generate
    intent: Generate thumbnails from a source asset
    question: How do I generate thumbnails from a video's source asset?
  - id: thumbAsset.generateByEntryId
    intent: Generate thumbnails from a thumbnail parameters profile
    question: How do I generate thumbnails using a thumbnail parameters profile?
  - id: thumbAsset.get
    intent: Get a thumbnail asset
    question: How do I fetch one thumbnail asset by its ID?
  phrasing_ops: 18
  slug: kaltura-thumbasset-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The thumbnail API from Kaltura — 1 operation(s) for thumbnail.
  name: Kaltura Thumbnail API
  phrasing_intents:
  - id: thumbnail.transform
    intent: Get a transformed video thumbnail
    question: How do I get a thumbnail of a video at a specific time?
  phrasing_ops: 1
  slug: kaltura-thumbnail-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage Thumb Params
  name: Kaltura Thumb Params API
  phrasing_intents:
  - id: thumbParams.add
    intent: Create thumbnail generation parameters
    question: How do I define how thumbnails are generated for my videos?
  - id: thumbParams.delete
    intent: Delete thumbnail parameters
    question: How do I remove a thumbnail parameter set?
  - id: thumbParams.get
    intent: Get thumbnail parameters
    question: What settings does a particular thumbnail parameter set have?
  - id: thumbParams.getByConversionProfileId
    intent: List thumbnail parameters for a conversion profile
    question: Which thumbnail parameters are used by a given conversion profile?
  - id: thumbParams.list
    intent: List thumbnail parameters
    question: What thumbnail generation parameter sets exist in my account?
  - id: thumbParams.update
    intent: Update thumbnail parameters
    question: How do I change the settings of an existing thumbnail parameter set?
  phrasing_ops: 6
  slug: kaltura-thumbparams-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Thumbnail Params Output service
  name: Kaltura Thumb Params Output API
  phrasing_intents:
  - id: thumbParamsOutput.get
    intent: Get a thumbnail output profile
    question: How do I fetch one thumbnail output profile by ID?
  - id: thumbParamsOutput.list
    intent: List thumbnail output profiles
    question: Which thumbnail output profiles exist for my partner?
  phrasing_ops: 2
  slug: kaltura-thumbparamsoutput-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The timeShiftedTvPartnerSettings API from Kaltura — 2 operation(s) for timeshiftedtvpartnersettings.
  name: Kaltura Time Shifted Tv Partner Settings API
  phrasing_intents:
  - id: timeShiftedTvPartnerSettings.get
    intent: Get time-shifted TV settings
    question: What catch-up and C-DVR settings does my account have?
  - id: timeShiftedTvPartnerSettings.update
    intent: Update time-shifted TV settings
    question: How do I turn on catch-up TV for my account?
  phrasing_ops: 2
  slug: kaltura-timeshiftedtvpartnersettings-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Time Warner Service
  name: Kaltura Time Warner API
  phrasing_intents:
  - id: timeWarner.getFeed
    intent: Get a Time Warner distribution feed
    question: How do I pull the distribution feed for a Time Warner profile?
  phrasing_ops: 1
  slug: kaltura-timewarner-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The topic API from Kaltura — 4 operation(s) for topic.
  name: Kaltura Topic API
  phrasing_intents:
  - id: topic.delete
    intent: Delete a topic
    question: How do I delete a topic?
  - id: topic.get
    intent: Get a topic
    question: What are the details of a topic?
  - id: topic.list
    intent: List topics
    question: Which topics exist?
  - id: topic.updateStatus
    intent: Turn automatic issue notifications on or off for a topic
    question: How do I switch automatic issue notifications on a topic?
  phrasing_ops: 4
  slug: kaltura-topic-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The transaction API from Kaltura — 7 operation(s) for transaction.
  name: Kaltura Transaction API
  phrasing_intents:
  - id: transaction.downgrade
    intent: Downgrade a household's subscription
    question: How do I downgrade a household's subscription to a lower tier?
  - id: transaction.getPurchaseSessionId
    intent: Get a purchase session identifier
    question: How do I retrieve the purchase session ID for a transaction?
  - id: transaction.purchase
    intent: Purchase a product or subscription for a household
    question: How do I charge a household for a new product or subscription?
  - id: transaction.setWaiver
    intent: Set a waiver on a transaction
    question: How do I waive a transaction for a household?
  - id: transaction.updateStatus
    intent: Update a pending purchase transaction
    question: How do I mark a pending purchase as failed or succeeded?
  - id: transaction.upgrade
    intent: Upgrade a household's subscription
    question: How do I upgrade a household's subscription to a higher tier?
  - id: transaction.validateReceipt
    intent: Validate an in-app purchase receipt
    question: How do I verify an in-app purchase receipt and grant entitlements?
  phrasing_ops: 7
  slug: kaltura-transaction-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: TVCom service
  name: Kaltura tvCom API
  phrasing_intents:
  - id: tvCom.getFeed
    intent: Get a TV.com feed for a distribution profile
    question: How do I pull the TV.com feed for a Kaltura TV distribution profile?
  phrasing_ops: 1
  slug: kaltura-tvcom-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: UiConf service lets you create and manage your UIConfs for the various flash components This service is used by the KMC-ApplicationStudio
  name: Kaltura uiConf API
  phrasing_intents:
  - id: uiConf.add
    intent: Create a UI configuration
    question: How do I add a new UI configuration for a player?
  - id: uiConf.clone
    intent: Clone a UI configuration
    question: How do I duplicate an existing UI configuration?
  - id: uiConf.delete
    intent: Delete a UI configuration
    question: How do I remove a UI configuration I no longer use?
  - id: uiConf.get
    intent: Get a UI configuration
    question: What settings does a particular UI configuration have?
  - id: uiConf.getAvailableTypes
    intent: List UI configuration types
    question: Which object types can UI configurations be created for?
  - id: uiConf.list
    intent: List UI configurations
    question: Which UI configurations exist for my partner?
  - id: uiConf.listTemplates
    intent: List UI configuration templates
    question: What template UI configurations are available?
  - id: uiConf.update
    intent: Update a UI configuration
    question: How do I change the settings of an existing UI configuration?
  phrasing_ops: 8
  slug: kaltura-uiconf-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Unicorn Service
  name: Kaltura Unicorn API
  phrasing_intents:
  - id: unicorn.notify
    intent: Notify the unicorn distribution service
    question: How do I send a notification to the unicorn distribution service?
  phrasing_ops: 1
  slug: kaltura-unicorn-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The unifiedPayment API from Kaltura — 1 operation(s) for unifiedpayment.
  name: Kaltura Unified Payment API
  phrasing_intents:
  - id: unifiedPayment.getNextRenewal
    intent: Get the next subscription renewal
    question: When does the user's subscription renew next?
  phrasing_ops: 1
  slug: kaltura-unifiedpayment-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The upload API from Kaltura — 2 operation(s) for upload.
  name: Kaltura Upload API
  phrasing_intents:
  - id: upload.getUploadedFileTokenByFileName
    intent: Get a token for an uploaded file
    question: How do I get the upload token for a file I already uploaded?
  - id: upload.upload
    intent: Upload a file to the media library
    question: How do I upload a video file to Kaltura for processing?
  phrasing_ops: 2
  slug: kaltura-upload-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Manage partner users on Kaltura's side The userId in kaltura is the unique ID in the partner's system, and the [partnerId,Id] couple are unique key in kaltura's DB
  name: Kaltura User API
  phrasing_intents:
  - id: user.add
    intent: Add a user to the account
    question: How do I add a new user to my Kaltura account?
  - id: user.addFromBulkUpload
    intent: Bulk add users from a file
    question: Can I import many users at once from a file?
  - id: user.checkLoginDataExists
    intent: Check whether login data exists
    question: Is a given email already taken as a login?
  - id: user.delete
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: user.disableLogin
    intent: Disable a user's password login
    question: Can I stop a user logging in with their email and password?
  - id: user.enableLogin
    intent: Enable a user's password login
    question: How do I let a user log in again with their email and password?
  - id: user.exportToCsv
    intent: Export users to a CSV
    question: Can I download a CSV of all users?
  - id: user.generateQrCode
    intent: Generate a user QR code
    question: Can I get a QR code for a user's login?
  phrasing_ops: 23
  slug: kaltura-user-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The userAssetRule API from Kaltura — 1 operation(s) for userassetrule.
  name: Kaltura User Asset Rule API
  phrasing_intents:
  - id: userAssetRule.list
    intent: List rules that apply to a user and asset
    question: Which parental, geo, device or user-type rules apply to a given user and asset?
  phrasing_ops: 1
  slug: kaltura-userassetrule-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The userAssetsListItem API from Kaltura — 3 operation(s) for userassetslistitem.
  name: Kaltura User Assets List Item API
  phrasing_intents:
  - id: userAssetsListItem.add
    intent: Add an item to the user's private asset list
    question: How do I save a video to my private Kaltura asset list?
  - id: userAssetsListItem.delete
    intent: Remove an item from a user's private asset list
    question: How do I remove a video from a user's private asset list?
  - id: userAssetsListItem.get
    intent: Get an item from a user's private asset list
    question: How do I look up an item in a user's private asset list?
  phrasing_ops: 3
  slug: kaltura-userassetslistitem-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The userEntry API from Kaltura — 7 operation(s) for userentry.
  name: Kaltura User Entry API
  phrasing_intents:
  - id: userEntry.add
    intent: Add a user entry
    question: How do I add a user entry to the Kaltura database?
  - id: userEntry.bulkDelete
    intent: Delete user entries in bulk
    question: How do I delete several user entries at once?
  - id: userEntry.delete
    intent: Delete a user entry
    question: How do I delete one user entry by id?
  - id: userEntry.get
    intent: Get a user entry
    question: How do I look up one user entry by id?
  - id: userEntry.list
    intent: List user entries
    question: Which user entries exist in my partner account?
  - id: userEntry.submitQuiz
    intent: Submit a quiz
    question: How do I submit a learner's quiz answers?
  - id: userEntry.update
    intent: Update a user entry
    question: How do I update an existing user entry?
  phrasing_ops: 7
  slug: kaltura-userentry-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The userInterest API from Kaltura — 4 operation(s) for userinterest.
  name: Kaltura User Interest API
  phrasing_intents:
  - id: userInterest.add
    intent: Add a user interest
    question: How do I record a user's interest in a video or channel?
  - id: userInterest.delete
    intent: Delete a user interest
    question: How do I remove a user's interest in a video?
  - id: userInterest.deleteWithToken
    intent: Delete a user interest with a token
    question: Can I delete a user interest using a partner token instead of a session key?
  - id: userInterest.list
    intent: List a partner's user interests
    question: Which interests have partner users recorded?
  phrasing_ops: 4
  slug: kaltura-userinterest-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The userLoginPin API from Kaltura — 4 operation(s) for userloginpin.
  name: Kaltura User Login Pin API
  phrasing_intents:
  - id: userLoginPin.add
    intent: Generate a login PIN for a user
    question: How do I generate a one-time login PIN for a user?
  - id: userLoginPin.delete
    intent: Delete a single login PIN
    question: Can I delete one specific login PIN code?
  - id: userLoginPin.deleteAll
    intent: Delete all login PINs for a user
    question: Can I expire every login PIN a user has at once?
  - id: userLoginPin.update
    intent: Replace a login PIN
    question: Can I replace an existing login PIN with a new one?
  phrasing_ops: 4
  slug: kaltura-userloginpin-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Uverse Service
  name: Kaltura Uverse API
  phrasing_intents:
  - id: uverse.getFeed
    intent: Get a Uverse distribution feed
    question: How do I fetch the Uverse feed for a distribution profile?
  phrasing_ops: 1
  slug: kaltura-uverse-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Uverse Click To Order Service
  name: Kaltura Uverse Click To Order API
  phrasing_intents:
  - id: uverseClickToOrder.getFeed
    intent: Get a Uverse click-to-order feed
    question: How do I pull the Uverse click-to-order feed for a distribution profile?
  phrasing_ops: 1
  slug: kaltura-uverseclicktoorder-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Utility service for the Multi-publishers console
  name: Kaltura Var Console API
  phrasing_intents:
  - id: varConsole.getPartnerUsage
    intent: Get VAR sub-publisher usage
    question: How much have my VAR sub-publishers used?
  - id: varConsole.updateStatus
    intent: Change a sub-publisher's status
    question: How do I suspend a sub-publisher?
  phrasing_ops: 2
  slug: kaltura-varconsole-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Vendor Catalog Item Service
  name: Kaltura Vendor Catalog Item API
  phrasing_intents:
  - id: vendorCatalogItem.add
    intent: Add a vendor catalog item
    question: How do I add a new service catalog item for my vendor?
  - id: vendorCatalogItem.addFromBulkUpload
    intent: Add catalog items from a bulk upload
    question: Can I bulk import several vendor catalog items at once?
  - id: vendorCatalogItem.delete
    intent: Delete a vendor catalog item
    question: How do I remove a vendor catalog item?
  - id: vendorCatalogItem.get
    intent: Get a vendor catalog item
    question: What details are stored on one vendor catalog item?
  - id: vendorCatalogItem.getServeUrl
    intent: Get a serve URL for a vendor catalog item
    question: Can I get a URL to serve a vendor catalog item?
  - id: vendorCatalogItem.list
    intent: List vendor catalog items
    question: Which vendor catalog items do I have?
  - id: vendorCatalogItem.serve
    intent: Serve a vendor catalog item
    question: Can I serve a vendor catalog item to a viewer?
  - id: vendorCatalogItem.update
    intent: Update a vendor catalog item
    question: Can I change the details of an existing vendor catalog item?
  phrasing_ops: 9
  slug: kaltura-vendorcatalogitem-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The vendorIntegration API from Kaltura — 5 operation(s) for vendorintegration.
  name: Kaltura Vendor Integration API
  phrasing_intents:
  - id: vendorIntegration.add
    intent: Add a vendor integration
    question: How do I connect my vendor catalog to Kaltura?
  - id: vendorIntegration.delete
    intent: Delete a vendor integration
    question: How do I remove a vendor catalog integration?
  - id: vendorIntegration.get
    intent: Get a vendor integration
    question: What settings does a vendor integration have?
  - id: vendorIntegration.update
    intent: Update a vendor catalog item
    question: How do I change the settings of an existing vendor catalog item?
  - id: vendorIntegration.updateStatus
    intent: Change a vendor catalog item's status
    question: How do I pause or activate a vendor catalog item?
  phrasing_ops: 5
  slug: kaltura-vendorintegration-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The virtualEvent API from Kaltura — 5 operation(s) for virtualevent.
  name: Kaltura Virtual Event API
  phrasing_intents:
  - id: virtualEvent.add
    intent: Create a virtual event
    question: How do I set up a new virtual event?
  - id: virtualEvent.delete
    intent: Delete a virtual event
    question: How do I delete a virtual event I no longer need?
  - id: virtualEvent.get
    intent: Get a virtual event
    question: How do I look up one virtual event by id?
  - id: virtualEvent.list
    intent: List virtual events
    question: Which virtual events exist in my account?
  - id: virtualEvent.update
    intent: Update a virtual event
    question: How do I change the details of an existing virtual event?
  phrasing_ops: 5
  slug: kaltura-virtualevent-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Virus scan profile service
  name: Kaltura Virus Scan Profile API
  phrasing_intents:
  - id: virusScanProfile.add
    intent: Add a virus scan profile
    question: How do I add a virus scan profile for my partner?
  - id: virusScanProfile.delete
    intent: Delete a virus scan profile
    question: How do I delete a virus scan profile?
  - id: virusScanProfile.get
    intent: Get a virus scan profile
    question: How do I look up one virus scan profile by ID?
  - id: virusScanProfile.list
    intent: List virus scan profiles
    question: Which virus scan profiles exist for my partner?
  - id: virusScanProfile.scan
    intent: Scan a flavor asset for viruses
    question: How do I scan a flavor asset for viruses with a virus scan profile?
  - id: virusScanProfile.update
    intent: Update a virus scan profile
    question: How do I change an existing virus scan profile?
  phrasing_ops: 6
  slug: kaltura-virusscanprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The volatileInteractivity API from Kaltura — 4 operation(s) for volatileinteractivity.
  name: Kaltura Volatile Interactivity API
  phrasing_intents:
  - id: volatileInteractivity.add
    intent: Add volatile interactivity to an entry
    question: How do I attach a volatile interactivity object to a video entry?
  - id: volatileInteractivity.delete
    intent: Delete volatile interactivity from an entry
    question: How do I remove volatile interactivity from a video entry?
  - id: volatileInteractivity.get
    intent: Get volatile interactivity on an entry
    question: What volatile interactivity is attached to a video entry?
  - id: volatileInteractivity.update
    intent: Update volatile interactivity on an entry
    question: How do I change the interactivity on an entry?
  phrasing_ops: 4
  slug: kaltura-volatileinteractivity-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The webexVendor API from Kaltura — 5 operation(s) for webexvendor.
  name: Kaltura Webex Vendor API
  phrasing_intents:
  - id: webexVendor.fetchRegistrationPage
    intent: Fetch the Webex registration page
    question: How do I get the Webex registration page for a partner?
  - id: webexVendor.list
    intent: List Webex integration settings
    question: Which Webex integration settings exist for my partner?
  - id: webexVendor.oauthValidation
    intent: Validate a Webex OAuth token
    question: How do I validate a Webex OAuth token before saving it?
  - id: webexVendor.preOauthValidation
    intent: Check Webex OAuth before registration
    question: Can I check a Webex OAuth token is valid before the partner registers?
  - id: webexVendor.submitRegistration
    intent: Submit Webex registration
    question: How do I register my partner's Webex account?
  phrasing_ops: 5
  slug: kaltura-webexvendor-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: WidevineDrmService serves as a license proxy to a Widevine license server
  name: Kaltura Widevine Drm API
  phrasing_intents:
  - id: widevineDrm.getLicense
    intent: Get a Widevine license for encrypted playback
    question: How do I get a Widevine license for an encrypted video?
  phrasing_ops: 1
  slug: kaltura-widevinedrm-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: widget service for full widget management
  name: Kaltura Widget API
  phrasing_intents:
  - id: widget.add
    intent: Add a new widget
    question: How do I create a new widget for an entry or Kaltura show?
  - id: widget.clone
    intent: Clone an existing widget
    question: How do I duplicate a widget I already have?
  - id: widget.get
    intent: Get a widget by ID
    question: How do I fetch one widget's settings?
  - id: widget.list
    intent: List widgets
    question: Which widgets are available in my account?
  - id: widget.update
    intent: Update an existing widget
    question: How do I change the settings of a widget I already created?
  phrasing_ops: 5
  slug: kaltura-widget-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The zoomVendor API from Kaltura — 9 operation(s) for zoomvendor.
  name: Kaltura Zoom Vendor API
  phrasing_intents:
  - id: zoomVendor.deAuthorization
    intent: Disconnect a Zoom integration
    question: How do I disconnect Zoom from my partner account?
  - id: zoomVendor.fetchRegistrationPage
    intent: Fetch the Zoom registration page
    question: Where do I get the link to connect Zoom to my partner account?
  - id: zoomVendor.get
    intent: Get the Zoom integration setting
    question: What Zoom integration settings are configured for my partner?
  - id: zoomVendor.list
    intent: List Zoom integration settings
    question: Which Zoom integration settings do I have?
  - id: zoomVendor.localRegistrationPage
    intent: Generate a local Zoom registration page
    question: Can I generate a local registration page for Zoom from a JWT?
  - id: zoomVendor.oauthValidation
    intent: Validate a Zoom OAuth code
    question: How do I validate a Zoom OAuth code and redirect to the right registration page?
  - id: zoomVendor.preOauthValidation
    intent: Check Zoom OAuth pre-validation
    question: Is the Zoom OAuth pre-validation step needed before registration?
  - id: zoomVendor.recordingComplete
    intent: Notify Zoom that a recording is done
    question: How do I tell Zoom a recording has finished?
  phrasing_ops: 9
  slug: kaltura-zoomvendor-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage Access Controls
  name: Kaltura Access Control API
  phrasing_intents:
  - id: accessControl.add
    intent: Create an access control profile
    question: How do I create a new access control profile for a partner?
  - id: accessControl.delete
    intent: Delete an access control profile
    question: How do I remove an access control profile?
  - id: accessControl.get
    intent: Get an access control profile
    question: What settings does a particular access control profile have?
  - id: accessControl.list
    intent: List access control profiles
    question: Which access control profiles exist for my partner?
  - id: accessControl.update
    intent: Update an access control profile
    question: How do I change the settings of an existing access control profile?
  phrasing_ops: 5
  slug: kaltura-access-control-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Manage details for the administrative user
  name: Kaltura Admin User API
  phrasing_intents:
  - id: adminUser.login
    intent: Log in as an admin user
    question: How do I get an admin session to log in to the KMC?
  - id: adminUser.resetPassword
    intent: Reset an admin user's password
    question: How do I reset an admin user's password and email them the new one?
  - id: adminUser.setInitialPassword
    intent: Set the initial password for a new admin user
    question: How do I give the initial password to a new admin user?
  - id: adminUser.updatePassword
    intent: Update an admin user's password
    question: How do I change an admin user's password?
  phrasing_ops: 4
  slug: kaltura-admin-user-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The appToken API from Kaltura, for apptoken.
  name: Kaltura App Token API
  phrasing_intents:
  - id: appToken.add
    intent: Create an application authentication token
    question: How do I generate a new app token for my Kaltura partner?
  - id: appToken.delete
    intent: Delete an application authentication token
    question: How do I revoke an app token I no longer use?
  - id: appToken.get
    intent: Get an application authentication token
    question: What are the details of one app token?
  - id: appToken.startSession
    intent: Start a session from an app token
    question: How do I start a session using an app token?
  - id: appToken.list
    intent: List application authentication tokens
    question: Which app tokens exist in my partner account?
  - id: appToken.update
    intent: Update an application authentication token
    question: How do I change the settings of an existing app token?
  phrasing_ops: 6
  slug: kaltura-apptoken-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The Audit Trail service allows you to keep track of changes made to various Kaltura objects. This service is disabled by default.
  name: Kaltura Audit Trail API
  phrasing_intents:
  - id: auditTrail.add
    intent: Add an audit trail entry
    question: How do I log an audit trail entry for a Kaltura object?
  - id: auditTrail.get
    intent: Get an audit trail entry
    question: How do I fetch one audit trail object by id?
  - id: auditTrail.list
    intent: List audit trail entries
    question: Which audit trail entries were created for a given object?
  phrasing_ops: 3
  slug: kaltura-audit-trail-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The drmProfile API from Kaltura, for drmprofile.
  name: Kaltura Drm Profile API
  phrasing_intents:
  - id: drmProfile.list
    intent: List DRM profiles
    question: Which DRM adapters are configured for my partner?
  - id: drmProfile.add
    intent: Add a DRM profile
    question: How do I add a new DRM profile for a video platform?
  - id: drmProfile.delete
    intent: Delete a DRM profile
    question: How do I remove a DRM profile?
  - id: drmProfile.get
    intent: Get a DRM profile
    question: What settings does a specific DRM profile have?
  - id: drmProfile.getByProvider
    intent: Get a DRM profile by provider
    question: Which DRM profile does a given provider use?
  - id: drmProfile.list
    intent: List DRM profiles with a filter
    question: Can I list DRM profiles matching a filter?
  - id: drmProfile.update
    intent: Update a DRM profile
    question: How do I change an existing DRM profile?
  phrasing_ops: 7
  slug: kaltura-drmprofile-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Export CSV service is used to manage CSV exports of objects
  name: Kaltura Export Csv API
  phrasing_intents:
  - id: exportcsv.serveCsv
    intent: Export a CSV report
    question: How do I download a CSV of my report data?
  phrasing_ops: 1
  slug: kaltura-export-csv-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: External media service lets you upload and manage embed codes and external playable content
  name: Kaltura external Media API
  phrasing_intents:
  - id: externalMedia.add
    intent: Add an external media entry
    question: How do I add an external video link to my media library?
  - id: externalMedia.count
    intent: Count external media entries
    question: How many external media entries do I have?
  - id: externalMedia.delete
    intent: Delete an external media entry
    question: How do I remove an external media entry?
  - id: externalMedia.get
    intent: Get an external media entry
    question: How do I look up one external media entry by ID?
  - id: externalMedia.list
    intent: List external media entries
    question: Which external media entries are in my library?
  - id: externalMedia.update
    intent: Update an external media entry
    question: How do I change the details of an external media entry?
  phrasing_ops: 6
  slug: kaltura-external-media-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Add & Manage GroupUser
  name: Kaltura Group User API
  phrasing_intents:
  - id: groupUser.add
    intent: Add a user to a group
    question: How do I add a user to a group in Kaltura?
  - id: groupUser.delete
    intent: Remove a user from a group
    question: How do I remove a user from a group?
  - id: groupUser.list
    intent: List users in a group
    question: Which users belong to a particular group?
  - id: groupUser.sync
    intent: Sync a user with groups
    question: How do I add a user to several groups at once?
  - id: groupUser.update
    intent: Update a group user
    question: How do I change a group user's role?
  phrasing_ops: 5
  slug: kaltura-group-user-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The media File API from Kaltura, for media file.
  name: Kaltura media File API
  phrasing_intents:
  - id: mediaFile.add
    intent: Add a media file
    question: How do I upload a new media file for OTT playback?
  - id: mediaFile.delete
    intent: Delete a media file
    question: How do I remove a media file I no longer need?
  - id: mediaFile.list
    intent: List media files
    question: Which media files are in my library?
  - id: mediaFile.update
    intent: Update a media file
    question: How do I change the details of an existing media file?
  phrasing_ops: 4
  slug: kaltura-media-file-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Media Info service
  name: Kaltura Media Info API
  phrasing_intents:
  - id: mediaInfo.list
    intent: List media info objects
    question: Can I get the media info for all my videos?
  phrasing_ops: 1
  slug: kaltura-media-info-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Message Template API from Kaltura, for message template.
  name: Kaltura Message Template API
  phrasing_intents:
  - id: messageTemplate.get
    intent: Get a push or inbox message template
    question: What does my app's push notification template currently say?
  - id: messageTemplate.update
    intent: Update a push or inbox message template
    question: How do I change the text of my push notifications?
  phrasing_ops: 2
  slug: kaltura-message-template-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Notification API from Kaltura, for notification.
  name: Kaltura Notification API
  phrasing_intents:
  - id: notification.register
    intent: Register a notification listener
    question: How do I register a callback for notifications?
  - id: notification.sendPush
    intent: Send a push notification to a user
    question: How do I push a message to a user's devices?
  - id: notification.sendSms
    intent: Send an SMS notification
    question: How do I text a user a notification?
  - id: notification.setDevicePushToken
    intent: Register a device's push token
    question: How do I register a device so push notifications go to it?
  - id: notification.getClientNotification
    intent: Get a client notification for an entry
    question: What notifications are waiting for a specific entry?
  phrasing_ops: 5
  slug: kaltura-notification-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Partner Configuration API from Kaltura, for partner configuration.
  name: Kaltura Partner Configuration API
  phrasing_intents:
  - id: partnerConfiguration.update
    intent: Update partner configuration
    question: How do I change the configuration of my Kaltura partner account?
  phrasing_ops: 1
  slug: kaltura-partner-configuration-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Product Price API from Kaltura, for product price.
  name: Kaltura Product Price API
  phrasing_intents:
  - id: productPrice.list
    intent: Get prices and purchase status for products
    question: What does a user need to pay for each subscription or media file?
  phrasing_ops: 1
  slug: kaltura-product-price-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Report API from Kaltura, for report.
  name: Kaltura Report API
  phrasing_intents:
  - id: report.get
    intent: Get a device configuration retrieval log
    question: How do I pull the retrieval log for a single device?
  - id: report.list
    intent: List device configuration retrieval logs
    question: Which devices have retrieval logs in the config log?
  - id: report.execute
    intent: Run a report and return its result
    question: How do I run a report and get its result back?
  - id: report.exportToCsv
    intent: Export a report to a CSV file
    question: How do I export a Kaltura report to CSV by passing report parameters?
  - id: report.getBaseTotal
    intent: Get the base total for a storage report
    question: What is the base total for a storage report?
  - id: report.getCsv
    intent: Get a report's CSV data
    question: Can I fetch the CSV data for a report by its ID?
  - id: report.getCsvFromStringParams
    intent: Get a report's CSV from string parameters
    question: Can I pass report parameters as a string like param1=value1;param2=value2?
  - id: report.getGraphs
    intent: Get graph data for a report
    question: Can I get the graph data for a report?
  phrasing_ops: 12
  slug: kaltura-report-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The searchHistory API from Kaltura, for searchhistory.
  name: Kaltura Search History API
  phrasing_intents:
  - id: searchHistory.clean
    intent: Clear a user's search history
    question: How do I wipe a user's search history clean?
  - id: searchHistory.delete
    intent: Delete one search history item
    question: Can I remove a single search term from a user's history?
  - id: searchHistory.list
    intent: List a user's recent search history
    question: What has a user searched for most recently?
  - id: searchHistory.delete
    intent: Delete a search history item by search term
    question: How do I remove a search history item using the search term itself?
  - id: searchHistory.list
    intent: List search history by search term
    question: Can I find search history entries by their text?
  phrasing_ops: 5
  slug: kaltura-searchhistory-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Server Node service
  name: Kaltura Server Node API
  phrasing_intents:
  - id: serverNode.add
    intent: Add a server node
    question: How do I add a new server node to my Kaltura deployment?
  - id: serverNode.delete
    intent: Delete a server node
    question: How do I remove a server node from the deployment?
  - id: serverNode.disable
    intent: Disable a server node
    question: How do I disable a server node without deleting it?
  - id: serverNode.enable
    intent: Enable a disabled server node
    question: How do I bring a disabled server node back online?
  - id: serverNode.get
    intent: Get a server node
    question: What are the details of one server node?
  - id: serverNode.getFullPath
    intent: Get a server node's full path
    question: How do I get the full path of an edge server node?
  - id: serverNode.list
    intent: List server nodes
    question: Which server nodes are registered in my deployment?
  - id: serverNode.markOffline
    intent: Mark a server node offline
    question: How do I mark a server node as offline?
  phrasing_ops: 10
  slug: kaltura-server-node-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Session API from Kaltura, for session.
  name: Kaltura Session API
  phrasing_intents:
  - id: session.get
    intent: Parse a session key
    question: How do I parse a session key to see which user it belongs to?
  - id: session.revoke
    intent: Revoke a user's session keys
    question: How do I invalidate all of a user's session keys at once?
  - id: session.switchUser
    intent: Switch a session to another user
    question: How do I switch a session to another user within the same household?
  - id: session.end
    intent: End a session on the server
    question: How do I end my session on the Kaltura server and invalidate the session key?
  - id: session.impersonate
    intent: Impersonate a partner user
    question: How do I impersonate a partner user with a secret key?
  - id: session.impersonateByKs
    intent: Impersonate a user from an existing session
    question: How do I impersonate a user using an existing session key?
  - id: session.start
    intent: Start a session with a secret key
    question: How do I start a session with my partner secret key?
  - id: session.startWidgetSession
    intent: Start a session for flash widgets
    question: How do I start a session for Kaltura's flash widgets?
  phrasing_ops: 8
  slug: kaltura-session-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Short link service
  name: Kaltura Short Link API
  phrasing_intents:
  - id: shortLink.add
    intent: Create a short link
    question: How do I create a short link for a video?
  - id: shortLink.delete
    intent: Delete a short link
    question: How do I delete a short link I no longer need?
  - id: shortLink.get
    intent: Get a short link
    question: What URL and expiry does a short link point to?
  - id: shortLink.goto
    intent: Follow a short link
    question: How do I follow a short link to its target?
  - id: shortLink.list
    intent: List short links
    question: Which short links exist for my partner?
  - id: shortLink.update
    intent: Update a short link
    question: How do I change the expiry of an existing short link?
  phrasing_ops: 6
  slug: kaltura-short-link-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The System API from Kaltura, for system.
  name: Kaltura System API
  phrasing_intents:
  - id: system.getTime
    intent: Get the server's current time
    question: What is the current server time?
  - id: system.getVersion
    intent: Get the server version
    question: Which version of the server is running?
  - id: system.ping
    intent: Ping the server to confirm it's up
    question: Is the server up and responding?
  - id: system.getHealthCheck
    intent: Get a health check of the server
    question: Is the server healthy?
  - id: system.pingDatabase
    intent: Ping the database
    question: Is the database responding?
  phrasing_ops: 5
  slug: kaltura-system-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Tag API from Kaltura, for tag.
  name: Kaltura Tag API
  phrasing_intents:
  - id: tag.add
    intent: Add a new tag
    question: How do I add a new tag to my Kaltura partner?
  - id: tag.delete
    intent: Delete an existing tag
    question: How do I remove a tag I no longer use?
  - id: tag.list
    intent: List my partner's tags
    question: What tags exist in my Kaltura partner account?
  - id: tag.update
    intent: Update an existing tag
    question: How do I rename an existing tag?
  - id: tag.deletePending
    intent: Remove unused tags with zero instances
    question: How do I clean up tags that no entry references?
  - id: tag.indexCategoryEntryTags
    intent: Reindex entry tags for a category
    question: How do I reindex the tags on entries in a category?
  - id: tag.search
    intent: Search tags across the partner
    question: How do I find tags that match a name?
  phrasing_ops: 7
  slug: kaltura-tag-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The Transaction History API from Kaltura, for transaction history.
  name: Kaltura Transaction History API
  phrasing_intents:
  - id: transactionHistory.list
    intent: List a user's transaction history
    question: How do I see a user's transaction history?
  phrasing_ops: 1
  slug: kaltura-transaction-history-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The uploadToken API from Kaltura, for uploadtoken.
  name: Kaltura Upload Token API
  phrasing_intents:
  - id: uploadToken.add
    intent: Create an upload token for file upload
    question: How do I get a token to upload a file to Kaltura?
  - id: uploadToken.upload
    intent: Upload a file using an upload token
    question: How do I upload a file once I have an upload token?
  - id: uploadToken.delete
    intent: Delete an upload token
    question: How do I revoke an upload token I no longer need?
  - id: uploadToken.get
    intent: Get an upload token
    question: What are the details of a specific upload token?
  - id: uploadToken.list
    intent: List upload tokens
    question: Which upload tokens have I created?
  phrasing_ops: 5
  slug: kaltura-uploadtoken-api
- baseURL: https://tvpapi-us-preprod.ott.kaltura.com/api_v3
  baseurl_source: declared
  description: The User Role API from Kaltura, for user role.
  name: Kaltura User Role API
  phrasing_intents:
  - id: userRole.add
    intent: Create a user role
    question: How do I create a new role for a partner user?
  - id: userRole.delete
    intent: Delete a user role
    question: How do I remove a role from a partner?
  - id: userRole.list
    intent: List user roles
    question: Which roles exist for my partner?
  - id: userRole.update
    intent: Update a user role
    question: How do I change an existing role's settings?
  - id: userRole.clone
    intent: Duplicate a user role
    question: How do I copy an existing role to create a new one?
  - id: userRole.get
    intent: Get a user role
    question: How do I look up a role by its ID?
  phrasing_ops: 6
  slug: kaltura-user-role-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: The User Score API from Kaltura, for user score.
  name: Kaltura User Score API
  phrasing_intents:
  - id: userScore.delete
    intent: Delete a player's score in a game
    question: Can I remove a single player's score from a game?
  - id: userScore.list
    intent: List players' scores in a game
    question: What are the top scores a player has achieved in a game?
  - id: userScore.update
    intent: Set a user's score
    question: How do I set a player's score on a game object?
  phrasing_ops: 3
  slug: kaltura-user-score-api
- baseURL: https://www.kaltura.com/api_v3
  baseurl_source: declared
  description: Internal Service is used for actions that are used internally in Kaltura applications and might be changed in the future without any notice.
  name: Kaltura x Internal API
  phrasing_intents:
  - id: xInternal.xAddBulkDownload
    intent: Start a bulk download of entries
    question: How do I download several media entries as one zip file?
  phrasing_ops: 1
  slug: kaltura-x-internal-api
artifact_total: 764
collections:
- collection_type: open
  name: Kaltura OTT accessControl API
  slug: open-kaltura-accesscontrol-api
- collection_type: open
  name: Kaltura OTT accessControl accessControlProfile API
  slug: open-kaltura-accesscontrolprofile-api
- collection_type: open
  name: Kaltura OTT accessControl adminUser API
  slug: open-kaltura-adminuser-api
- collection_type: open
  name: Kaltura OTT accessControl analytics API
  slug: open-kaltura-analytics-api
- collection_type: open
  name: Kaltura OTT accessControl annotation API
  slug: open-kaltura-annotation-api
- collection_type: open
  name: Kaltura OTT accessControl announcement API
  slug: open-kaltura-announcement-api
- collection_type: open
  name: Kaltura OTT accessControl appToken API
  slug: open-kaltura-apptoken-api
- collection_type: open
  name: Kaltura OTT accessControl aspera API
  slug: open-kaltura-aspera-api
- collection_type: open
  name: Kaltura OTT accessControl asset API
  slug: open-kaltura-asset-api
- collection_type: open
  name: Kaltura OTT accessControl assetComment API
  slug: open-kaltura-assetcomment-api
- collection_type: open
  name: Kaltura OTT accessControl assetFile API
  slug: open-kaltura-assetfile-api
- collection_type: open
  name: Kaltura OTT accessControl assetHistory API
  slug: open-kaltura-assethistory-api
- collection_type: open
  name: Kaltura OTT accessControl assetStatistics API
  slug: open-kaltura-assetstatistics-api
- collection_type: open
  name: Kaltura OTT accessControl assetStruct API
  slug: open-kaltura-assetstruct-api
- collection_type: open
  name: Kaltura OTT accessControl attachmentAsset API
  slug: open-kaltura-attachmentasset-api
- collection_type: open
  name: Kaltura OTT accessControl attUverse API
  slug: open-kaltura-attuverse-api
- collection_type: open
  name: Kaltura OTT accessControl auditTrail API
  slug: open-kaltura-audittrail-api
- collection_type: open
  name: Kaltura OTT accessControl avn API
  slug: open-kaltura-avn-api
- collection_type: open
  name: Kaltura OTT accessControl baseEntry API
  slug: open-kaltura-baseentry-api
- collection_type: open
  name: Kaltura OTT accessControl batch API
  slug: open-kaltura-batch-api
- collection_type: open
  name: Kaltura OTT accessControl batchcontrol API
  slug: open-kaltura-batchcontrol-api
- collection_type: open
  name: Kaltura OTT accessControl beacon API
  slug: open-kaltura-beacon-api
- collection_type: open
  name: Kaltura OTT accessControl bookmark API
  slug: open-kaltura-bookmark-api
- collection_type: open
  name: Kaltura OTT accessControl bulk API
  slug: open-kaltura-bulk-api
- collection_type: open
  name: Kaltura OTT accessControl bulkUpload API
  slug: open-kaltura-bulkupload-api
- collection_type: open
  name: Kaltura OTT accessControl bumper API
  slug: open-kaltura-bumper-api
- collection_type: open
  name: Kaltura OTT accessControl businessProcessCase API
  slug: open-kaltura-businessprocesscase-api
- collection_type: open
  name: Kaltura OTT accessControl businessProcessServer API
  slug: open-kaltura-businessprocessserver-api
- collection_type: open
  name: Kaltura OTT accessControl captionAsset API
  slug: open-kaltura-captionasset-api
- collection_type: open
  name: Kaltura OTT accessControl captionAssetItem API
  slug: open-kaltura-captionassetitem-api
- collection_type: open
  name: Kaltura OTT accessControl captionParams API
  slug: open-kaltura-captionparams-api
- collection_type: open
  name: Kaltura OTT accessControl captureSpace API
  slug: open-kaltura-capturespace-api
- collection_type: open
  name: Kaltura OTT accessControl category API
  slug: open-kaltura-category-api
- collection_type: open
  name: Kaltura OTT accessControl categoryEntry API
  slug: open-kaltura-categoryentry-api
- collection_type: open
  name: Kaltura OTT accessControl categoryUser API
  slug: open-kaltura-categoryuser-api
- collection_type: open
  name: Kaltura OTT accessControl cdnAdapterProfile API
  slug: open-kaltura-cdnadapterprofile-api
- collection_type: open
  name: Kaltura OTT accessControl cdnPartnerSettings API
  slug: open-kaltura-cdnpartnersettings-api
- collection_type: open
  name: Kaltura OTT accessControl cDVRAdapterProfile API
  slug: open-kaltura-cdvradapterprofile-api
- collection_type: open
  name: Kaltura OTT accessControl channel API
  slug: open-kaltura-channel-api
- collection_type: open
  name: Kaltura OTT accessControl collection API
  slug: open-kaltura-collection-api
- collection_type: open
  name: Kaltura OTT accessControl comcastMrss API
  slug: open-kaltura-comcastmrss-api
- collection_type: open
  name: Kaltura OTT accessControl compensation API
  slug: open-kaltura-compensation-api
- collection_type: open
  name: Kaltura OTT accessControl configurationGroup API
  slug: open-kaltura-configurationgroup-api
- collection_type: open
  name: Kaltura OTT accessControl configurationGroupDevice API
  slug: open-kaltura-configurationgroupdevice-api
- collection_type: open
  name: Kaltura OTT accessControl configurationGroupTag API
  slug: open-kaltura-configurationgrouptag-api
- collection_type: open
  name: Kaltura OTT accessControl configurations API
  slug: open-kaltura-configurations-api
- collection_type: open
  name: Kaltura OTT accessControl confMaps API
  slug: open-kaltura-confmaps-api
- collection_type: open
  name: Kaltura OTT accessControl contentDistributionBatch API
  slug: open-kaltura-contentdistributionbatch-api
- collection_type: open
  name: Kaltura OTT accessControl conversionProfile API
  slug: open-kaltura-conversionprofile-api
- collection_type: open
  name: Kaltura OTT accessControl conversionProfileAssetParams API
  slug: open-kaltura-conversionprofileassetparams-api
- collection_type: open
  name: Kaltura OTT accessControl country API
  slug: open-kaltura-country-api
- collection_type: open
  name: Kaltura OTT accessControl coupon API
  slug: open-kaltura-coupon-api
- collection_type: open
  name: Kaltura OTT accessControl cuePoint API
  slug: open-kaltura-cuepoint-api
- collection_type: open
  name: Kaltura OTT accessControl currency API
  slug: open-kaltura-currency-api
- collection_type: open
  name: Kaltura OTT accessControl data API
  slug: open-kaltura-data-api
- collection_type: open
  name: Kaltura OTT accessControl deliveryProfile API
  slug: open-kaltura-deliveryprofile-api
- collection_type: open
  name: Kaltura OTT accessControl deviceBrand API
  slug: open-kaltura-devicebrand-api
- collection_type: open
  name: Kaltura OTT accessControl deviceFamily API
  slug: open-kaltura-devicefamily-api
- collection_type: open
  name: Kaltura OTT accessControl distributionProfile API
  slug: open-kaltura-distributionprofile-api
- collection_type: open
  name: Kaltura OTT accessControl distributionProvider API
  slug: open-kaltura-distributionprovider-api
- collection_type: open
  name: Kaltura OTT accessControl documents API
  slug: open-kaltura-documents-api
- collection_type: open
  name: Kaltura OTT accessControl doubleClick API
  slug: open-kaltura-doubleclick-api
- collection_type: open
  name: Kaltura OTT accessControl drmLicenseAccess API
  slug: open-kaltura-drmlicenseaccess-api
- collection_type: open
  name: Kaltura OTT accessControl drmPolicy API
  slug: open-kaltura-drmpolicy-api
- collection_type: open
  name: Kaltura OTT accessControl drmProfile API
  slug: open-kaltura-drmprofile-api
- collection_type: open
  name: Kaltura OTT accessControl dropFolder API
  slug: open-kaltura-dropfolder-api
- collection_type: open
  name: Kaltura OTT accessControl dropFolderFile API
  slug: open-kaltura-dropfolderfile-api
- collection_type: open
  name: Kaltura OTT accessControl email API
  slug: open-kaltura-email-api
- collection_type: open
  name: Kaltura OTT accessControl EmailIngestionProfile API
  slug: open-kaltura-emailingestionprofile-api
- collection_type: open
  name: Kaltura OTT accessControl engagement API
  slug: open-kaltura-engagement-api
- collection_type: open
  name: Kaltura OTT accessControl engagementAdapter API
  slug: open-kaltura-engagementadapter-api
- collection_type: open
  name: Kaltura OTT accessControl entitlement API
  slug: open-kaltura-entitlement-api
- collection_type: open
  name: Kaltura OTT accessControl entryDistribution API
  slug: open-kaltura-entrydistribution-api
- collection_type: open
  name: Kaltura OTT accessControl entryServerNode API
  slug: open-kaltura-entryservernode-api
- collection_type: open
  name: Kaltura OTT accessControl entryVendorTask API
  slug: open-kaltura-entryvendortask-api
- collection_type: open
  name: Kaltura OTT accessControl eSearch API
  slug: open-kaltura-esearch-api
- collection_type: open
  name: Kaltura OTT accessControl eventNotificationTemplate API
  slug: open-kaltura-eventnotificationtemplate-api
- collection_type: open
  name: Kaltura OTT accessControl exportcsv API
  slug: open-kaltura-exportcsv-api
- collection_type: open
  name: Kaltura OTT accessControl exportTask API
  slug: open-kaltura-exporttask-api
- collection_type: open
  name: Kaltura OTT accessControl externalChannelProfile API
  slug: open-kaltura-externalchannelprofile-api
- collection_type: open
  name: Kaltura OTT accessControl externalMedia API
  slug: open-kaltura-externalmedia-api
- collection_type: open
  name: Kaltura OTT accessControl favorite API
  slug: open-kaltura-favorite-api
- collection_type: open
  name: Kaltura OTT accessControl fileAsset API
  slug: open-kaltura-fileasset-api
- collection_type: open
  name: Kaltura OTT accessControl fileSync API
  slug: open-kaltura-filesync-api
- collection_type: open
  name: Kaltura OTT accessControl filesyncImportBatch API
  slug: open-kaltura-filesyncimportbatch-api
- collection_type: open
  name: Kaltura OTT accessControl flavorAsset API
  slug: open-kaltura-flavorasset-api
- collection_type: open
  name: Kaltura OTT accessControl flavorParams API
  slug: open-kaltura-flavorparams-api
- collection_type: open
  name: Kaltura OTT accessControl flavorParamsOutput API
  slug: open-kaltura-flavorparamsoutput-api
- collection_type: open
  name: Kaltura OTT accessControl followTvSeries API
  slug: open-kaltura-followtvseries-api
- collection_type: open
  name: Kaltura OTT accessControl genericDistributionProvider API
  slug: open-kaltura-genericdistributionprovider-api
- collection_type: open
  name: Kaltura OTT accessControl genericDistributionProviderAction API
  slug: open-kaltura-genericdistributionprovideraction-api
- collection_type: open
  name: Kaltura OTT accessControl group API
  slug: open-kaltura-group-api
- collection_type: open
  name: Kaltura OTT accessControl groupUser API
  slug: open-kaltura-groupuser-api
- collection_type: open
  name: Kaltura OTT accessControl homeNetwork API
  slug: open-kaltura-homenetwork-api
- collection_type: open
  name: Kaltura OTT accessControl household API
  slug: open-kaltura-household-api
- collection_type: open
  name: Kaltura OTT accessControl householdDevice API
  slug: open-kaltura-householddevice-api
- collection_type: open
  name: Kaltura OTT accessControl householdLimitations API
  slug: open-kaltura-householdlimitations-api
- collection_type: open
  name: Kaltura OTT accessControl householdPaymentGateway API
  slug: open-kaltura-householdpaymentgateway-api
- collection_type: open
  name: Kaltura OTT accessControl householdPaymentMethod API
  slug: open-kaltura-householdpaymentmethod-api
- collection_type: open
  name: Kaltura OTT accessControl householdPremiumService API
  slug: open-kaltura-householdpremiumservice-api
- collection_type: open
  name: Kaltura OTT accessControl householdQuota API
  slug: open-kaltura-householdquota-api
- collection_type: open
  name: Kaltura OTT accessControl householdUser API
  slug: open-kaltura-householduser-api
- collection_type: open
  name: Kaltura OTT accessControl image API
  slug: open-kaltura-image-api
- collection_type: open
  name: Kaltura OTT accessControl imageType API
  slug: open-kaltura-imagetype-api
- collection_type: open
  name: Kaltura OTT accessControl inboxMessage API
  slug: open-kaltura-inboxmessage-api
- collection_type: open
  name: Kaltura OTT accessControl integration API
  slug: open-kaltura-integration-api
- collection_type: open
  name: Kaltura OTT accessControl interactivity API
  slug: open-kaltura-interactivity-api
- collection_type: open
  name: Kaltura OTT accessControl jobs API
  slug: open-kaltura-jobs-api
- collection_type: open
  name: Kaltura OTT accessControl language API
  slug: open-kaltura-language-api
- collection_type: open
  name: Kaltura OTT accessControl licensedUrl API
  slug: open-kaltura-licensedurl-api
- collection_type: open
  name: Kaltura OTT accessControl like API
  slug: open-kaltura-like-api
- collection_type: open
  name: Kaltura OTT accessControl liveConversionProfile API
  slug: open-kaltura-liveconversionprofile-api
- collection_type: open
  name: Kaltura OTT accessControl liveReports API
  slug: open-kaltura-livereports-api
- collection_type: open
  name: Kaltura OTT accessControl liveStats API
  slug: open-kaltura-livestats-api
- collection_type: open
  name: Kaltura OTT accessControl liveStream API
  slug: open-kaltura-livestream-api
- collection_type: open
  name: Kaltura OTT accessControl media API
  slug: open-kaltura-media-api
- collection_type: open
  name: Kaltura OTT accessControl mediaFile API
  slug: open-kaltura-mediafile-api
- collection_type: open
  name: Kaltura OTT accessControl mediaFileType API
  slug: open-kaltura-mediafiletype-api
- collection_type: open
  name: Kaltura OTT accessControl mediaInfo API
  slug: open-kaltura-mediainfo-api
- collection_type: open
  name: Kaltura OTT accessControl messageTemplate API
  slug: open-kaltura-messagetemplate-api
- collection_type: open
  name: Kaltura OTT accessControl meta API
  slug: open-kaltura-meta-api
- collection_type: open
  name: Kaltura OTT accessControl metadata API
  slug: open-kaltura-metadata-api
- collection_type: open
  name: Kaltura OTT accessControl metadataBatch API
  slug: open-kaltura-metadatabatch-api
- collection_type: open
  name: Kaltura OTT accessControl metadataProfile API
  slug: open-kaltura-metadataprofile-api
- collection_type: open
  name: Kaltura OTT accessControl ndn API
  slug: open-kaltura-ndn-api
- collection_type: open
  name: Kaltura OTT accessControl notification API
  slug: open-kaltura-notification-api
- collection_type: open
  name: Kaltura OTT accessControl notificationsPartnerSettings API
  slug: open-kaltura-notificationspartnersettings-api
- collection_type: open
  name: Kaltura OTT accessControl notificationsSettings API
  slug: open-kaltura-notificationssettings-api
- collection_type: open
  name: Kaltura OTT accessControl ossAdapterProfile API
  slug: open-kaltura-ossadapterprofile-api
- collection_type: open
  name: Kaltura OTT accessControl ottCategory API
  slug: open-kaltura-ottcategory-api
- collection_type: open
  name: Kaltura OTT accessControl ottUser API
  slug: open-kaltura-ottuser-api
- collection_type: open
  name: Kaltura OTT accessControl parentalRule API
  slug: open-kaltura-parentalrule-api
- collection_type: open
  name: Kaltura OTT accessControl partner API
  slug: open-kaltura-partner-api
- collection_type: open
  name: Kaltura OTT accessControl PartnerCatalogItem API
  slug: open-kaltura-partnercatalogitem-api
- collection_type: open
  name: Kaltura OTT accessControl partnerConfiguration API
  slug: open-kaltura-partnerconfiguration-api
- collection_type: open
  name: Kaltura OTT accessControl paymentGatewayProfile API
  slug: open-kaltura-paymentgatewayprofile-api
- collection_type: open
  name: Kaltura OTT accessControl paymentMethodProfile API
  slug: open-kaltura-paymentmethodprofile-api
- collection_type: open
  name: Kaltura OTT accessControl permission API
  slug: open-kaltura-permission-api
- collection_type: open
  name: Kaltura OTT accessControl permissionItem API
  slug: open-kaltura-permissionitem-api
- collection_type: open
  name: Kaltura OTT accessControl personalFeed API
  slug: open-kaltura-personalfeed-api
- collection_type: open
  name: Kaltura OTT accessControl pexip API
  slug: open-kaltura-pexip-api
- collection_type: open
  name: Kaltura OTT accessControl pin API
  slug: open-kaltura-pin-api
- collection_type: open
  name: Kaltura OTT accessControl playlist API
  slug: open-kaltura-playlist-api
- collection_type: open
  name: Kaltura OTT accessControl playReadyDrm API
  slug: open-kaltura-playreadydrm-api
- collection_type: open
  name: Kaltura OTT accessControl poll API
  slug: open-kaltura-poll-api
- collection_type: open
  name: Kaltura OTT accessControl ppv API
  slug: open-kaltura-ppv-api
- collection_type: open
  name: Kaltura OTT accessControl priceDetails API
  slug: open-kaltura-pricedetails-api
- collection_type: open
  name: Kaltura OTT accessControl pricePlan API
  slug: open-kaltura-priceplan-api
- collection_type: open
  name: Kaltura OTT accessControl productPrice API
  slug: open-kaltura-productprice-api
- collection_type: open
  name: Kaltura OTT accessControl purchaseSettings API
  slug: open-kaltura-purchasesettings-api
- collection_type: open
  name: Kaltura OTT accessControl quiz API
  slug: open-kaltura-quiz-api
- collection_type: open
  name: Kaltura OTT accessControl rating API
  slug: open-kaltura-rating-api
- collection_type: open
  name: Kaltura OTT accessControl ratio API
  slug: open-kaltura-ratio-api
- collection_type: open
  name: Kaltura OTT accessControl reachProfile API
  slug: open-kaltura-reachprofile-api
- collection_type: open
  name: Kaltura OTT accessControl recommendationProfile API
  slug: open-kaltura-recommendationprofile-api
- collection_type: open
  name: Kaltura OTT accessControl recording API
  slug: open-kaltura-recording-api
- collection_type: open
  name: Kaltura OTT accessControl region API
  slug: open-kaltura-region-api
- collection_type: open
  name: Kaltura OTT accessControl registrySettings API
  slug: open-kaltura-registrysettings-api
- collection_type: open
  name: Kaltura OTT accessControl reminder API
  slug: open-kaltura-reminder-api
- collection_type: open
  name: Kaltura OTT accessControl report API
  slug: open-kaltura-report-api
- collection_type: open
  name: Kaltura OTT accessControl responseProfile API
  slug: open-kaltura-responseprofile-api
- collection_type: open
  name: Kaltura OTT accessControl scheduledTaskProfile API
  slug: open-kaltura-scheduledtaskprofile-api
- collection_type: open
  name: Kaltura OTT accessControl scheduleEvent API
  slug: open-kaltura-scheduleevent-api
- collection_type: open
  name: Kaltura OTT accessControl scheduleEventResource API
  slug: open-kaltura-scheduleeventresource-api
- collection_type: open
  name: Kaltura OTT accessControl scheduleResource API
  slug: open-kaltura-scheduleresource-api
- collection_type: open
  name: Kaltura OTT accessControl schema API
  slug: open-kaltura-schema-api
- collection_type: open
  name: Kaltura OTT accessControl searchHistory API
  slug: open-kaltura-searchhistory-api
- collection_type: open
  name: Kaltura OTT accessControl seriesRecording API
  slug: open-kaltura-seriesrecording-api
- collection_type: open
  name: Kaltura OTT accessControl serverNode API
  slug: open-kaltura-servernode-api
- collection_type: open
  name: Kaltura OTT accessControl session API
  slug: open-kaltura-session-api
- collection_type: open
  name: Kaltura OTT accessControl sharepointExtension API
  slug: open-kaltura-sharepointextension-api
- collection_type: open
  name: Kaltura OTT accessControl shortLink API
  slug: open-kaltura-shortlink-api
- collection_type: open
  name: Kaltura OTT accessControl social API
  slug: open-kaltura-social-api
- collection_type: open
  name: Kaltura OTT accessControl socialAction API
  slug: open-kaltura-socialaction-api
- collection_type: open
  name: Kaltura OTT accessControl socialComment API
  slug: open-kaltura-socialcomment-api
- collection_type: open
  name: Kaltura OTT accessControl socialFriendActivity API
  slug: open-kaltura-socialfriendactivity-api
- collection_type: open
  name: Kaltura OTT accessControl sso API
  slug: open-kaltura-sso-api
- collection_type: open
  name: Kaltura OTT accessControl stats API
  slug: open-kaltura-stats-api
- collection_type: open
  name: Kaltura OTT accessControl storageProfile API
  slug: open-kaltura-storageprofile-api
- collection_type: open
  name: Kaltura OTT accessControl subscription API
  slug: open-kaltura-subscription-api
- collection_type: open
  name: Kaltura OTT accessControl subscriptionSet API
  slug: open-kaltura-subscriptionset-api
- collection_type: open
  name: Kaltura OTT accessControl synacorHbo API
  slug: open-kaltura-synacorhbo-api
- collection_type: open
  name: Kaltura OTT accessControl syndicationFeed API
  slug: open-kaltura-syndicationfeed-api
- collection_type: open
  name: Kaltura OTT accessControl system API
  slug: open-kaltura-system-api
- collection_type: open
  name: Kaltura OTT accessControl systemPartner API
  slug: open-kaltura-systempartner-api
- collection_type: open
  name: Kaltura OTT accessControl tag API
  slug: open-kaltura-tag-api
- collection_type: open
  name: Kaltura OTT accessControl thumbAsset API
  slug: open-kaltura-thumbasset-api
- collection_type: open
  name: Kaltura OTT accessControl thumbnail API
  slug: open-kaltura-thumbnail-api
- collection_type: open
  name: Kaltura OTT accessControl thumbParams API
  slug: open-kaltura-thumbparams-api
- collection_type: open
  name: Kaltura OTT accessControl thumbParamsOutput API
  slug: open-kaltura-thumbparamsoutput-api
- collection_type: open
  name: Kaltura OTT accessControl timeShiftedTvPartnerSettings API
  slug: open-kaltura-timeshiftedtvpartnersettings-api
- collection_type: open
  name: Kaltura OTT accessControl timeWarner API
  slug: open-kaltura-timewarner-api
- collection_type: open
  name: Kaltura OTT accessControl topic API
  slug: open-kaltura-topic-api
- collection_type: open
  name: Kaltura OTT accessControl transaction API
  slug: open-kaltura-transaction-api
- collection_type: open
  name: Kaltura OTT accessControl transactionHistory API
  slug: open-kaltura-transactionhistory-api
- collection_type: open
  name: Kaltura OTT accessControl tvCom API
  slug: open-kaltura-tvcom-api
- collection_type: open
  name: Kaltura OTT accessControl uiConf API
  slug: open-kaltura-uiconf-api
- collection_type: open
  name: Kaltura OTT accessControl unicorn API
  slug: open-kaltura-unicorn-api
- collection_type: open
  name: Kaltura OTT accessControl unifiedPayment API
  slug: open-kaltura-unifiedpayment-api
- collection_type: open
  name: Kaltura OTT accessControl upload API
  slug: open-kaltura-upload-api
- collection_type: open
  name: Kaltura OTT accessControl uploadToken API
  slug: open-kaltura-uploadtoken-api
- collection_type: open
  name: Kaltura OTT accessControl user API
  slug: open-kaltura-user-api
- collection_type: open
  name: Kaltura OTT accessControl userAssetRule API
  slug: open-kaltura-userassetrule-api
- collection_type: open
  name: Kaltura OTT accessControl userAssetsListItem API
  slug: open-kaltura-userassetslistitem-api
- collection_type: open
  name: Kaltura OTT accessControl userEntry API
  slug: open-kaltura-userentry-api
- collection_type: open
  name: Kaltura OTT accessControl userInterest API
  slug: open-kaltura-userinterest-api
- collection_type: open
  name: Kaltura OTT accessControl userLoginPin API
  slug: open-kaltura-userloginpin-api
- collection_type: open
  name: Kaltura OTT accessControl userRole API
  slug: open-kaltura-userrole-api
- collection_type: open
  name: Kaltura OTT accessControl userScore API
  slug: open-kaltura-userscore-api
- collection_type: open
  name: Kaltura OTT accessControl uverse API
  slug: open-kaltura-uverse-api
- collection_type: open
  name: Kaltura OTT accessControl uverseClickToOrder API
  slug: open-kaltura-uverseclicktoorder-api
- collection_type: open
  name: Kaltura OTT accessControl varConsole API
  slug: open-kaltura-varconsole-api
- collection_type: open
  name: Kaltura OTT accessControl vendorCatalogItem API
  slug: open-kaltura-vendorcatalogitem-api
- collection_type: open
  name: Kaltura OTT accessControl vendorIntegration API
  slug: open-kaltura-vendorintegration-api
- collection_type: open
  name: Kaltura OTT accessControl virtualEvent API
  slug: open-kaltura-virtualevent-api
- collection_type: open
  name: Kaltura OTT accessControl virusScanProfile API
  slug: open-kaltura-virusscanprofile-api
- collection_type: open
  name: Kaltura OTT accessControl volatileInteractivity API
  slug: open-kaltura-volatileinteractivity-api
- collection_type: open
  name: Kaltura OTT accessControl webexVendor API
  slug: open-kaltura-webexvendor-api
- collection_type: open
  name: Kaltura OTT accessControl widevineDrm API
  slug: open-kaltura-widevinedrm-api
- collection_type: open
  name: Kaltura OTT accessControl widget API
  slug: open-kaltura-widget-api
- collection_type: open
  name: Kaltura OTT accessControl xInternal API
  slug: open-kaltura-xinternal-api
- collection_type: open
  name: Kaltura OTT accessControl zoomVendor API
  slug: open-kaltura-zoomvendor-api
common:
- group: agent
  href: https://artifacts.apis.io/kaltura/mcp/kaltura-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kaltura-mcp.yml
- group: design
  href: https://artifacts.apis.io/kaltura/rules/kaltura-rules.yml
  title: ''
  type: Spectral
  url: rules/kaltura-rules.yml
- group: design
  href: https://artifacts.apis.io/kaltura/rules/kaltura-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/kaltura-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/kaltura/json-ld/kaltura-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kaltura-context.jsonld
- group: design
  href: https://artifacts.apis.io/kaltura/vocabulary/kaltura-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kaltura-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kaltura/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kaltura/data-model/kaltura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kaltura-data-model.yml
- group: design
  href: https://artifacts.apis.io/kaltura/conformance/kaltura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kaltura-conformance.yml
- group: other
  href: https://artifacts.apis.io/kaltura/overlays/kaltura-access-control-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kaltura-access-control-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/kaltura/llms/kaltura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaltura-llms.txt
- group: other
  href: https://artifacts.apis.io/kaltura/hosts/kaltura-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaltura-hosts.yml
- group: build
  href: https://artifacts.apis.io/kaltura/integrations/kaltura-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kaltura-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kaltura/vendors/kaltura-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaltura-vendors.yml
- group: build
  href: https://artifacts.apis.io/kaltura/packages/kaltura-packages.yml
  title: ''
  type: SDKs
  url: packages/kaltura-packages.yml
- group: build
  href: https://artifacts.apis.io/kaltura/packages/kaltura-packages.yml
  title: ''
  type: Packages
  url: packages/kaltura-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://knowledge.kaltura.com/help/content-hubs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corp.kaltura.com/legal/privacy/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://corp.kaltura.com/press/
- group: start
  title: ''
  type: Login
  url: https://videos.kaltura.com/user/login
- group: other
  title: ''
  type: Leadership
  url: https://corp.kaltura.com/company/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kaltura.com/docs/getting-started/authentication/ks-overview
- group: other
  href: https://artifacts.apis.io/kaltura/capabilities/kaltura-capability-edges.yml
  title: Kaltura Business Capability Map
  type: CapabilityMap
  url: capabilities/kaltura-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kaltura/agentic-access/kaltura-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kaltura-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kaltura/security/kaltura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaltura-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kaltura/authentication/kaltura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kaltura-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://corp.kaltura.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kaltura.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.kaltura.com/api-docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/kaltura
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kaltura
- group: company
  title: ''
  type: Blog
  url: https://corp.kaltura.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://corp.kaltura.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kaltura.com/
- group: other
  title: ''
  type: X
  url: https://x.com/kaltura
- group: commercial
  href: https://artifacts.apis.io/kaltura/plans/kaltura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kaltura-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kaltura/rate-limits/kaltura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kaltura-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kaltura/finops/kaltura-finops.yml
  title: ''
  type: FinOps
  url: finops/kaltura-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kaltura/kaltura-agents-api-guides
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kaltura/deck-presenter-agent-builder
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/kaltura/intelligent-agents-sdk
created: '2026-06-13'
description: Kaltura is an enterprise‑grade video platform that offers a comprehensive suite of REST APIs for video management, live streaming, transcoding, player customization, analytics, virtual classrooms, and AI‑driven avatar experiences. It enables developers to ingest, process, deliver, and monetize video content at scale across web, mobile, and OTT environments, while providing tools for interactive digital experiences, AI avatars, and adaptive learning journeys for enterprises.
examples:
- key_count: 8
  name: Ottservice_Announcement_Action_Add_Post
  slug: ottservice_announcement_action_add_post
- key_count: 8
  name: Ottservice_Announcement_Action_Delete_Post
  slug: ottservice_announcement_action_delete_post
- key_count: 8
  name: Ottservice_Announcement_Action_Enablesystemannouncements_Post
  slug: ottservice_announcement_action_enableSystemAnnouncements_post
- key_count: 8
  name: Ottservice_Announcement_Action_List_Post
  slug: ottservice_announcement_action_list_post
- key_count: 8
  name: Ottservice_Announcement_Action_Updatestatus_Post
  slug: ottservice_announcement_action_updateStatus_post
- key_count: 8
  name: Ottservice_Announcement_Action_Update_Post
  slug: ottservice_announcement_action_update_post
- key_count: 8
  name: Ottservice_Apptoken_Action_Add_Post
  slug: ottservice_apptoken_action_add_post
- key_count: 8
  name: Ottservice_Apptoken_Action_Delete_Post
  slug: ottservice_apptoken_action_delete_post
- key_count: 8
  name: Ottservice_Apptoken_Action_Get_Post
  slug: ottservice_apptoken_action_get_post
- key_count: 8
  name: Ottservice_Apptoken_Action_Startsession_Post
  slug: ottservice_apptoken_action_startSession_post
- key_count: 8
  name: Service_Analytics_Action_Query_Post
  slug: service_analytics_action_query_post
- key_count: 8
  name: Service_Category_Action_List_Post
  slug: service_category_action_list_post
- key_count: 8
  name: Service_Media_Action_Addcontent_Post
  slug: service_media_action_addContent_post
- key_count: 8
  name: Service_Media_Action_Get_Post
  slug: service_media_action_get_post
- key_count: 8
  name: Service_Media_Action_List_Post
  slug: service_media_action_list_post
- key_count: 8
  name: Service_Session_Action_Start_Post
  slug: service_session_action_start_post
- key_count: 8
  name: Service_Upload_Action_Upload_Post
  slug: service_upload_action_upload_post
- key_count: 8
  name: Service_User_Action_List_Post
  slug: service_user_action_list_post
finops:
- has_sources: true
  method: derived
  name: Kaltura Finops
  primary_unit: ''
  service_category: ''
  slug: kaltura-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kaltura.png
json_schemas:
- name: KalturaAccessControl
  property_count: 9
  slug: KalturaAccessControl
- name: KalturaCategory
  property_count: 36
  slug: KalturaCategory
- name: KalturaConversionProfile
  property_count: 26
  slug: KalturaConversionProfile
- name: KalturaFlavorAsset
  property_count: 14
  slug: KalturaFlavorAsset
- name: KalturaLiveStreamEntry
  property_count: 26
  slug: KalturaLiveStreamEntry
- name: KalturaMediaEntry
  property_count: 14
  slug: KalturaMediaEntry
- name: KalturaPlaybackContext
  property_count: 6
  slug: KalturaPlaybackContext
- name: KalturaSchedulerConfig
  property_count: 14
  slug: KalturaSchedulerConfig
- name: KalturaUploadToken
  property_count: 13
  slug: KalturaUploadToken
- name: KalturaUser
  property_count: 21
  slug: KalturaUser
- name: KalturaAccessControlProfileFilter
  property_count: 11
  slug: kaltura-kaltura-access-control-profile-filter
- name: KalturaAccessControlProfileListResponse
  property_count: 3
  slug: kaltura-kaltura-access-control-profile-list-response
- name: KalturaAccessControlProfile
  property_count: 9
  slug: kaltura-kaltura-access-control-profile
- name: KalturaAnalyticsFilter
  property_count: 7
  slug: kaltura-kaltura-analytics-filter
- name: KalturaAnnotationListResponse
  property_count: 3
  slug: kaltura-kaltura-annotation-list-response
- name: KalturaAnnotation
  property_count: 29
  slug: kaltura-kaltura-annotation
- name: KalturaAnnouncementFilter
  property_count: 2
  slug: kaltura-kaltura-announcement-filter
- name: KalturaAnnouncementListResponse
  property_count: 2
  slug: kaltura-kaltura-announcement-list-response
- name: KalturaAnnouncement
  property_count: 13
  slug: kaltura-kaltura-announcement
- name: KalturaAppToken
  property_count: 13
  slug: kaltura-kaltura-app-token-2
- name: KalturaAppTokenFilter
  property_count: 12
  slug: kaltura-kaltura-app-token-filter
- name: KalturaAppTokenListResponse
  property_count: 3
  slug: kaltura-kaltura-app-token-list-response
- name: KalturaAppToken
  property_count: 8
  slug: kaltura-kaltura-app-token
- name: KalturaAssetCommentFilter
  property_count: 4
  slug: kaltura-kaltura-asset-comment-filter
- name: KalturaAssetCommentListResponse
  property_count: 2
  slug: kaltura-kaltura-asset-comment-list-response
- name: KalturaAssetComment
  property_count: 8
  slug: kaltura-kaltura-asset-comment
- name: KalturaAssetCount
  property_count: 3
  slug: kaltura-kaltura-asset-count
- name: KalturaAssetFileContext
  property_count: 3
  slug: kaltura-kaltura-asset-file-context
- name: KalturaAssetFilter
  property_count: 4
  slug: kaltura-kaltura-asset-filter
- name: KalturaAssetHistoryFilter
  property_count: 6
  slug: kaltura-kaltura-asset-history-filter
- name: KalturaAssetHistoryListResponse
  property_count: 2
  slug: kaltura-kaltura-asset-history-list-response
- name: KalturaAsset
  property_count: 16
  slug: kaltura-kaltura-asset
- name: KalturaAssetStatisticsListResponse
  property_count: 2
  slug: kaltura-kaltura-asset-statistics-list-response
- name: KalturaAssetStatisticsQuery
  property_count: 4
  slug: kaltura-kaltura-asset-statistics-query
- name: KalturaAssetStructFilter
  property_count: 5
  slug: kaltura-kaltura-asset-struct-filter
- name: KalturaAssetStructListResponse
  property_count: 2
  slug: kaltura-kaltura-asset-struct-list-response
- name: KalturaAssetStruct
  property_count: 8
  slug: kaltura-kaltura-asset-struct
- name: KalturaAttachmentAssetListResponse
  property_count: 3
  slug: kaltura-kaltura-attachment-asset-list-response
- name: KalturaAttachmentAsset
  property_count: 20
  slug: kaltura-kaltura-attachment-asset
- name: KalturaBaseEntryFilter
  property_count: 93
  slug: kaltura-kaltura-base-entry-filter
- name: KalturaBaseEntryListResponse
  property_count: 3
  slug: kaltura-kaltura-base-entry-list-response
- name: KalturaBaseEntry
  property_count: 52
  slug: kaltura-kaltura-base-entry
- name: KalturaBasicFieldsDropFolder
  property_count: 1
  slug: kaltura-kaltura-basic-fields-drop-folder
- name: KalturaBatchJobFilter
  property_count: 48
  slug: kaltura-kaltura-batch-job-filter
- name: KalturaBatchJobListResponse
  property_count: 3
  slug: kaltura-kaltura-batch-job-list-response
- name: KalturaBatchJobResponse
  property_count: 2
  slug: kaltura-kaltura-batch-job-response
- name: KalturaBatchJob
  property_count: 38
  slug: kaltura-kaltura-batch-job
- name: KalturaBeaconFilter
  property_count: 10
  slug: kaltura-kaltura-beacon-filter
- name: KalturaBeacon
  property_count: 8
  slug: kaltura-kaltura-beacon
- name: KalturaBookmarkFilter
  property_count: 4
  slug: kaltura-kaltura-bookmark-filter
- name: KalturaBookmarkListResponse
  property_count: 2
  slug: kaltura-kaltura-bookmark-list-response
- name: KalturaBookmark
  property_count: 7
  slug: kaltura-kaltura-bookmark
- name: KalturaBulkServiceData
  property_count: 1
  slug: kaltura-kaltura-bulk-service-data
- name: KalturaBulkUploadCategoryEntryData
  property_count: 1
  slug: kaltura-kaltura-bulk-upload-category-entry-data
- name: KalturaBulkUploadFilter
  property_count: 10
  slug: kaltura-kaltura-bulk-upload-filter
- name: KalturaBulkUploadListResponse
  property_count: 3
  slug: kaltura-kaltura-bulk-upload-list-response
- name: KalturaBulkUploadResult
  property_count: 17
  slug: kaltura-kaltura-bulk-upload-result
- name: KalturaBulkUpload
  property_count: 18
  slug: kaltura-kaltura-bulk-upload
- name: KalturaBumper
  property_count: 3
  slug: kaltura-kaltura-bumper
- name: KalturaBusinessProcessCase
  property_count: 5
  slug: kaltura-kaltura-business-process-case
- name: KalturaBusinessProcessServerFilter
  property_count: 22
  slug: kaltura-kaltura-business-process-server-filter
- name: KalturaBusinessProcessServerListResponse
  property_count: 3
  slug: kaltura-kaltura-business-process-server-list-response
- name: KalturaBusinessProcessServer
  property_count: 11
  slug: kaltura-kaltura-business-process-server
- name: KalturaCaptionAssetItemFilter
  property_count: 42
  slug: kaltura-kaltura-caption-asset-item-filter
- name: KalturaCaptionAssetItemListResponse
  property_count: 3
  slug: kaltura-kaltura-caption-asset-item-list-response
- name: KalturaCaptionAssetListResponse
  property_count: 3
  slug: kaltura-kaltura-caption-asset-list-response
- name: KalturaCaptionAsset
  property_count: 28
  slug: kaltura-kaltura-caption-asset
- name: KalturaCaptionParamsFilter
  property_count: 11
  slug: kaltura-kaltura-caption-params-filter
- name: KalturaCaptionParamsListResponse
  property_count: 3
  slug: kaltura-kaltura-caption-params-list-response
- name: KalturaCaptionParams
  property_count: 19
  slug: kaltura-kaltura-caption-params
- name: KalturaCaptureSpaceUpdateResponse
  property_count: 1
  slug: kaltura-kaltura-capture-space-update-response
- name: KalturaCategoryEntryFilter
  property_count: 14
  slug: kaltura-kaltura-category-entry-filter
- name: KalturaCategoryEntry
  property_count: 6
  slug: kaltura-kaltura-category-entry
- name: KalturaCategoryFilter
  property_count: 51
  slug: kaltura-kaltura-category-filter
- name: KalturaCategory
  property_count: 36
  slug: kaltura-kaltura-category
- name: KalturaCategoryUserFilter
  property_count: 25
  slug: kaltura-kaltura-category-user-filter
- name: KalturaCategoryUserListResponse
  property_count: 3
  slug: kaltura-kaltura-category-user-list-response
- name: KalturaCategoryUser
  property_count: 10
  slug: kaltura-kaltura-category-user
- name: KalturaCDNAdapterProfileListResponse
  property_count: 2
  slug: kaltura-kaltura-cdnadapter-profile-list-response
- name: KalturaCDNAdapterProfile
  property_count: 8
  slug: kaltura-kaltura-cdnadapter-profile
- name: KalturaCDNPartnerSettings
  property_count: 2
  slug: kaltura-kaltura-cdnpartner-settings
- name: KalturaCDVRAdapterProfileListResponse
  property_count: 2
  slug: kaltura-kaltura-cdvradapter-profile-list-response
- name: KalturaCDVRAdapterProfile
  property_count: 8
  slug: kaltura-kaltura-cdvradapter-profile
- name: KalturaChannelListResponse
  property_count: 2
  slug: kaltura-kaltura-channel-list-response
- name: KalturaChannel
  property_count: 10
  slug: kaltura-kaltura-channel
- name: KalturaChannelsFilter
  property_count: 5
  slug: kaltura-kaltura-channels-filter
- name: KalturaCollectionFilter
  property_count: 4
  slug: kaltura-kaltura-collection-filter
- name: KalturaCollectionListResponse
  property_count: 2
  slug: kaltura-kaltura-collection-list-response
- name: KalturaCompensation
  property_count: 7
  slug: kaltura-kaltura-compensation
- name: KalturaConfMaps
  property_count: 12
  slug: kaltura-kaltura-conf-maps
- name: KalturaConfigurationGroupDeviceFilter
  property_count: 3
  slug: kaltura-kaltura-configuration-group-device-filter
- name: KalturaConfigurationGroupDeviceListResponse
  property_count: 2
  slug: kaltura-kaltura-configuration-group-device-list-response
- name: KalturaConfigurationGroupDevice
  property_count: 3
  slug: kaltura-kaltura-configuration-group-device
- name: KalturaConfigurationGroupListResponse
  property_count: 2
  slug: kaltura-kaltura-configuration-group-list-response
- name: KalturaConfigurationGroup
  property_count: 7
  slug: kaltura-kaltura-configuration-group
- name: KalturaConfigurationGroupTagFilter
  property_count: 3
  slug: kaltura-kaltura-configuration-group-tag-filter
- name: KalturaConfigurationGroupTagListResponse
  property_count: 2
  slug: kaltura-kaltura-configuration-group-tag-list-response
- name: KalturaConfigurationGroupTag
  property_count: 3
  slug: kaltura-kaltura-configuration-group-tag
- name: KalturaConfigurationsFilter
  property_count: 3
  slug: kaltura-kaltura-configurations-filter
- name: KalturaConfigurationsListResponse
  property_count: 2
  slug: kaltura-kaltura-configurations-list-response
- name: KalturaConfigurations
  property_count: 9
  slug: kaltura-kaltura-configurations
- name: KalturaContentResource
  property_count: 1
  slug: kaltura-kaltura-content-resource
- name: KalturaControlPanelCommandFilter
  property_count: 14
  slug: kaltura-kaltura-control-panel-command-filter
- name: KalturaControlPanelCommand
  property_count: 17
  slug: kaltura-kaltura-control-panel-command
- name: KalturaConversionAttribute
  property_count: 3
  slug: kaltura-kaltura-conversion-attribute
- name: KalturaConversionProfileAssetParamsFilter
  property_count: 15
  slug: kaltura-kaltura-conversion-profile-asset-params-filter
- name: KalturaConversionProfileAssetParamsListResponse
  property_count: 3
  slug: kaltura-kaltura-conversion-profile-asset-params-list-response
- name: KalturaConversionProfileAssetParams
  property_count: 13
  slug: kaltura-kaltura-conversion-profile-asset-params
- name: KalturaConversionProfileFilter
  property_count: 16
  slug: kaltura-kaltura-conversion-profile-filter
- name: KalturaConversionProfileListResponse
  property_count: 3
  slug: kaltura-kaltura-conversion-profile-list-response
- name: KalturaConversionProfile
  property_count: 26
  slug: kaltura-kaltura-conversion-profile
- name: KalturaCountryFilter
  property_count: 5
  slug: kaltura-kaltura-country-filter
- name: KalturaCountryListResponse
  property_count: 2
  slug: kaltura-kaltura-country-list-response
- name: KalturaCoupon
  property_count: 2
  slug: kaltura-kaltura-coupon
- name: KalturaCuePointFilter
  property_count: 34
  slug: kaltura-kaltura-cue-point-filter
- name: KalturaCuePointListResponse
  property_count: 3
  slug: kaltura-kaltura-cue-point-list-response
- name: KalturaCuePoint
  property_count: 20
  slug: kaltura-kaltura-cue-point
- name: KalturaCurrencyFilter
  property_count: 3
  slug: kaltura-kaltura-currency-filter
- name: KalturaCurrencyListResponse
  property_count: 2
  slug: kaltura-kaltura-currency-list-response
- name: KalturaDataCenterContentResource
  property_count: 1
  slug: kaltura-kaltura-data-center-content-resource
- name: KalturaDataEntryFilter
  property_count: 93
  slug: kaltura-kaltura-data-entry-filter
- name: KalturaDataEntry
  property_count: 54
  slug: kaltura-kaltura-data-entry
- name: KalturaDataListResponse
  property_count: 3
  slug: kaltura-kaltura-data-list-response
- name: KalturaDeliveryProfileFilter
  property_count: 17
  slug: kaltura-kaltura-delivery-profile-filter
- name: KalturaDeliveryProfileListResponse
  property_count: 3
  slug: kaltura-kaltura-delivery-profile-list-response
- name: KalturaDeliveryProfile
  property_count: 21
  slug: kaltura-kaltura-delivery-profile
- name: KalturaDeviceBrandListResponse
  property_count: 2
  slug: kaltura-kaltura-device-brand-list-response
- name: KalturaDeviceFamilyListResponse
  property_count: 2
  slug: kaltura-kaltura-device-family-list-response
- name: KalturaDevicePin
  property_count: 1
  slug: kaltura-kaltura-device-pin
- name: KalturaDistributionProfileFilter
  property_count: 11
  slug: kaltura-kaltura-distribution-profile-filter
- name: KalturaDistributionProfileListResponse
  property_count: 3
  slug: kaltura-kaltura-distribution-profile-list-response
- name: KalturaDistributionProfile
  property_count: 27
  slug: kaltura-kaltura-distribution-profile
- name: KalturaDistributionProviderFilter
  property_count: 5
  slug: kaltura-kaltura-distribution-provider-filter
- name: KalturaDistributionProviderListResponse
  property_count: 3
  slug: kaltura-kaltura-distribution-provider-list-response
- name: KalturaDocumentEntryFilter
  property_count: 97
  slug: kaltura-kaltura-document-entry-filter
- name: KalturaDocumentEntry
  property_count: 54
  slug: kaltura-kaltura-document-entry
- name: KalturaDocumentListResponse
  property_count: 3
  slug: kaltura-kaltura-document-list-response
- name: KalturaDrmLicenseAccessDetails
  property_count: 4
  slug: kaltura-kaltura-drm-license-access-details
- name: KalturaDrmPolicyFilter
  property_count: 13
  slug: kaltura-kaltura-drm-policy-filter
- name: KalturaDrmPolicyListResponse
  property_count: 3
  slug: kaltura-kaltura-drm-policy-list-response
- name: KalturaDrmPolicy
  property_count: 15
  slug: kaltura-kaltura-drm-policy
- name: KalturaDropFolderFileFilter
  property_count: 30
  slug: kaltura-kaltura-drop-folder-file-filter
- name: KalturaDropFolderFileListResponse
  property_count: 3
  slug: kaltura-kaltura-drop-folder-file-list-response
- name: KalturaDropFolderFile
  property_count: 25
  slug: kaltura-kaltura-drop-folder-file
- name: KalturaDropFolderFilter
  property_count: 33
  slug: kaltura-kaltura-drop-folder-filter
- name: KalturaDropFolderListResponse
  property_count: 3
  slug: kaltura-kaltura-drop-folder-list-response
- name: KalturaDropFolder
  property_count: 30
  slug: kaltura-kaltura-drop-folder
- name: KalturaEmailIngestionProfile
  property_count: 16
  slug: kaltura-kaltura-email-ingestion-profile
- name: KalturaEmailMessage
  property_count: 9
  slug: kaltura-kaltura-email-message
- name: KalturaEngagementAdapterListResponse
  property_count: 2
  slug: kaltura-kaltura-engagement-adapter-list-response
- name: KalturaEngagementAdapter
  property_count: 7
  slug: kaltura-kaltura-engagement-adapter
- name: KalturaEngagementFilter
  property_count: 4
  slug: kaltura-kaltura-engagement-filter
- name: KalturaEngagementListResponse
  property_count: 2
  slug: kaltura-kaltura-engagement-list-response
- name: KalturaEngagement
  property_count: 9
  slug: kaltura-kaltura-engagement
- name: KalturaEntitlementFilter
  property_count: 5
  slug: kaltura-kaltura-entitlement-filter
- name: KalturaEntitlementListResponse
  property_count: 2
  slug: kaltura-kaltura-entitlement-list-response
- name: KalturaEntitlementRenewal
  property_count: 4
  slug: kaltura-kaltura-entitlement-renewal
- name: KalturaEntitlement
  property_count: 14
  slug: kaltura-kaltura-entitlement
- name: KalturaEntryContextDataResult
  property_count: 19
  slug: kaltura-kaltura-entry-context-data-result
- name: KalturaEntryDistribution
  property_count: 28
  slug: kaltura-kaltura-entry-distribution
- name: KalturaEntryServerNodeFilter
  property_count: 17
  slug: kaltura-kaltura-entry-server-node-filter
- name: KalturaEntryServerNodeListResponse
  property_count: 3
  slug: kaltura-kaltura-entry-server-node-list-response
- name: KalturaEntryServerNode
  property_count: 9
  slug: kaltura-kaltura-entry-server-node
- name: KalturaEntryVendorTaskFilter
  property_count: 28
  slug: kaltura-kaltura-entry-vendor-task-filter
- name: KalturaEntryVendorTaskListResponse
  property_count: 3
  slug: kaltura-kaltura-entry-vendor-task-list-response
- name: KalturaEntryVendorTask
  property_count: 30
  slug: kaltura-kaltura-entry-vendor-task
- name: KalturaESearchCategoryResponse
  property_count: 3
  slug: kaltura-kaltura-esearch-category-response
- name: KalturaESearchEntryParams
  property_count: 6
  slug: kaltura-kaltura-esearch-entry-params
- name: KalturaESearchEntryResponse
  property_count: 4
  slug: kaltura-kaltura-esearch-entry-response
- name: KalturaESearchGroupResponse
  property_count: 3
  slug: kaltura-kaltura-esearch-group-response
- name: KalturaESearchUserResponse
  property_count: 3
  slug: kaltura-kaltura-esearch-user-response
- name: KalturaEventNotificationScope
  property_count: 3
  slug: kaltura-kaltura-event-notification-scope
- name: KalturaEventNotificationTemplateFilter
  property_count: 17
  slug: kaltura-kaltura-event-notification-template-filter
- name: KalturaEventNotificationTemplateListResponse
  property_count: 3
  slug: kaltura-kaltura-event-notification-template-list-response
- name: KalturaEventNotificationTemplate
  property_count: 17
  slug: kaltura-kaltura-event-notification-template
- name: KalturaExportTaskFilter
  property_count: 3
  slug: kaltura-kaltura-export-task-filter
- name: KalturaExportTaskListResponse
  property_count: 2
  slug: kaltura-kaltura-export-task-list-response
- name: KalturaExportTask
  property_count: 10
  slug: kaltura-kaltura-export-task
- name: KalturaExportToCsvOptions
  property_count: 3
  slug: kaltura-kaltura-export-to-csv-options
- name: KalturaExternalChannelProfileListResponse
  property_count: 2
  slug: kaltura-kaltura-external-channel-profile-list-response
- name: KalturaExternalChannelProfile
  property_count: 7
  slug: kaltura-kaltura-external-channel-profile
- name: KalturaFavoriteFilter
  property_count: 5
  slug: kaltura-kaltura-favorite-filter
- name: KalturaFavoriteListResponse
  property_count: 2
  slug: kaltura-kaltura-favorite-list-response
- name: KalturaFavorite
  property_count: 3
  slug: kaltura-kaltura-favorite
- name: KalturaFileAssetFilter
  property_count: 15
  slug: kaltura-kaltura-file-asset-filter
- name: KalturaFileAssetListResponse
  property_count: 3
  slug: kaltura-kaltura-file-asset-list-response
- name: KalturaFileAsset
  property_count: 11
  slug: kaltura-kaltura-file-asset
- name: KalturaFileSyncFilter
  property_count: 33
  slug: kaltura-kaltura-file-sync-filter
- name: KalturaFileSyncListResponse
  property_count: 3
  slug: kaltura-kaltura-file-sync-list-response
- name: KalturaFileSync
  property_count: 28
  slug: kaltura-kaltura-file-sync
- name: KalturaFilterPager
  property_count: 3
  slug: kaltura-kaltura-filter-pager
- name: KalturaFlavorAssetListResponse
  property_count: 3
  slug: kaltura-kaltura-flavor-asset-list-response
- name: KalturaFlavorAsset
  property_count: 29
  slug: kaltura-kaltura-flavor-asset
- name: KalturaFlavorAssetWithParams
  property_count: 3
  slug: kaltura-kaltura-flavor-asset-with-params
- name: KalturaFlavorParamsFilter
  property_count: 10
  slug: kaltura-kaltura-flavor-params-filter
- name: KalturaFlavorParamsListResponse
  property_count: 3
  slug: kaltura-kaltura-flavor-params-list-response
- name: KalturaFlavorParamsOutputFilter
  property_count: 14
  slug: kaltura-kaltura-flavor-params-output-filter
- name: KalturaFlavorParamsOutputListResponse
  property_count: 3
  slug: kaltura-kaltura-flavor-params-output-list-response
- name: KalturaFlavorParamsOutput
  property_count: 60
  slug: kaltura-kaltura-flavor-params-output
- name: KalturaFlavorParams
  property_count: 54
  slug: kaltura-kaltura-flavor-params
- name: KalturaFollowTvSeriesFilter
  property_count: 2
  slug: kaltura-kaltura-follow-tv-series-filter
- name: KalturaFollowTvSeriesListResponse
  property_count: 2
  slug: kaltura-kaltura-follow-tv-series-list-response
- name: KalturaFollowTvSeries
  property_count: 6
  slug: kaltura-kaltura-follow-tv-series
- name: KalturaFreeJobResponse
  property_count: 3
  slug: kaltura-kaltura-free-job-response
- name: KalturaGenericDataCenterContentResource
  property_count: 1
  slug: kaltura-kaltura-generic-data-center-content-resource
- name: KalturaGenericDistributionProviderActionFilter
  property_count: 13
  slug: kaltura-kaltura-generic-distribution-provider-action-filter
- name: KalturaGenericDistributionProviderActionListResponse
  property_count: 3
  slug: kaltura-kaltura-generic-distribution-provider-action-list-response
- name: KalturaGenericDistributionProviderAction
  property_count: 17
  slug: kaltura-kaltura-generic-distribution-provider-action
- name: KalturaGenericDistributionProviderFilter
  property_count: 17
  slug: kaltura-kaltura-generic-distribution-provider-filter
- name: KalturaGenericDistributionProviderListResponse
  property_count: 3
  slug: kaltura-kaltura-generic-distribution-provider-list-response
- name: KalturaGenericDistributionProvider
  property_count: 22
  slug: kaltura-kaltura-generic-distribution-provider
- name: KalturaGroupFilter
  property_count: 31
  slug: kaltura-kaltura-group-filter
- name: KalturaGroupListResponse
  property_count: 3
  slug: kaltura-kaltura-group-list-response
- name: KalturaGroup
  property_count: 30
  slug: kaltura-kaltura-group
- name: KalturaHomeNetworkListResponse
  property_count: 2
  slug: kaltura-kaltura-home-network-list-response
- name: KalturaHomeNetwork
  property_count: 4
  slug: kaltura-kaltura-home-network
- name: KalturaHouseholdDeviceFilter
  property_count: 4
  slug: kaltura-kaltura-household-device-filter
- name: KalturaHouseholdDeviceListResponse
  property_count: 2
  slug: kaltura-kaltura-household-device-list-response
- name: KalturaHouseholdDevice
  property_count: 8
  slug: kaltura-kaltura-household-device
- name: KalturaHouseholdLimitations
  property_count: 11
  slug: kaltura-kaltura-household-limitations
- name: KalturaHouseholdPaymentGatewayListResponse
  property_count: 2
  slug: kaltura-kaltura-household-payment-gateway-list-response
- name: KalturaHouseholdPaymentMethodListResponse
  property_count: 2
  slug: kaltura-kaltura-household-payment-method-list-response
- name: KalturaHouseholdPaymentMethod
  property_count: 6
  slug: kaltura-kaltura-household-payment-method
- name: KalturaHouseholdPremiumServiceListResponse
  property_count: 2
  slug: kaltura-kaltura-household-premium-service-list-response
- name: KalturaHouseholdQuota
  property_count: 3
  slug: kaltura-kaltura-household-quota
- name: KalturaHousehold
  property_count: 15
  slug: kaltura-kaltura-household
- name: KalturaHouseholdUserFilter
  property_count: 3
  slug: kaltura-kaltura-household-user-filter
- name: KalturaHouseholdUserListResponse
  property_count: 2
  slug: kaltura-kaltura-household-user-list-response
- name: KalturaHouseholdUser
  property_count: 6
  slug: kaltura-kaltura-household-user
- name: KalturaImageFilter
  property_count: 6
  slug: kaltura-kaltura-image-filter
- name: KalturaImageListResponse
  property_count: 2
  slug: kaltura-kaltura-image-list-response
- name: KalturaImage
  property_count: 9
  slug: kaltura-kaltura-image
- name: KalturaImageTypeFilter
  property_count: 4
  slug: kaltura-kaltura-image-type-filter
- name: KalturaImageTypeListResponse
  property_count: 2
  slug: kaltura-kaltura-image-type-list-response
- name: KalturaImageType
  property_count: 6
  slug: kaltura-kaltura-image-type
- name: KalturaInboxMessageFilter
  property_count: 5
  slug: kaltura-kaltura-inbox-message-filter
- name: KalturaInboxMessageListResponse
  property_count: 2
  slug: kaltura-kaltura-inbox-message-list-response
- name: KalturaInboxMessage
  property_count: 6
  slug: kaltura-kaltura-inbox-message
- name: KalturaIntegrationJobData
  property_count: 6
  slug: kaltura-kaltura-integration-job-data
- name: KalturaInteractivityDataFilter
  property_count: 3
  slug: kaltura-kaltura-interactivity-data-filter
- name: KalturaInteractivity
  property_count: 5
  slug: kaltura-kaltura-interactivity
- name: KalturaKeyValue
  property_count: 3
  slug: kaltura-kaltura-key-value
- name: KalturaLanguageFilter
  property_count: 3
  slug: kaltura-kaltura-language-filter
- name: KalturaLanguageListResponse
  property_count: 2
  slug: kaltura-kaltura-language-list-response
- name: KalturaLicensedUrlBaseRequest
  property_count: 1
  slug: kaltura-kaltura-licensed-url-base-request
- name: KalturaLicensedUrl
  property_count: 2
  slug: kaltura-kaltura-licensed-url
- name: KalturaLikeFilter
  property_count: 8
  slug: kaltura-kaltura-like-filter
- name: KalturaLikeListResponse
  property_count: 3
  slug: kaltura-kaltura-like-list-response
- name: KalturaLiveEntry
  property_count: 93
  slug: kaltura-kaltura-live-entry
- name: KalturaLiveReportExportParams
  property_count: 4
  slug: kaltura-kaltura-live-report-export-params
- name: KalturaLiveReportExportResponse
  property_count: 2
  slug: kaltura-kaltura-live-report-export-response
- name: KalturaLiveReportInputFilter
  property_count: 5
  slug: kaltura-kaltura-live-report-input-filter
- name: KalturaLiveStatsEvent
  property_count: 11
  slug: kaltura-kaltura-live-stats-event
- name: KalturaLiveStatsListResponse
  property_count: 3
  slug: kaltura-kaltura-live-stats-list-response
- name: KalturaLiveStreamConfiguration
  property_count: 5
  slug: kaltura-kaltura-live-stream-configuration
- name: KalturaLiveStreamDetails
  property_count: 5
  slug: kaltura-kaltura-live-stream-details
- name: KalturaLiveStreamEntryFilter
  property_count: 114
  slug: kaltura-kaltura-live-stream-entry-filter
- name: KalturaLiveStreamEntry
  property_count: 118
  slug: kaltura-kaltura-live-stream-entry
- name: KalturaLockFileSyncsResponse
  property_count: 4
  slug: kaltura-kaltura-lock-file-syncs-response
- name: KalturaLoginResponse
  property_count: 2
  slug: kaltura-kaltura-login-response
- name: KalturaMailJobData
  property_count: 18
  slug: kaltura-kaltura-mail-job-data
- name: KalturaMediaEntryFilter
  property_count: 111
  slug: kaltura-kaltura-media-entry-filter
- name: KalturaMediaEntry
  property_count: 73
  slug: kaltura-kaltura-media-entry
- name: KalturaMediaInfo
  property_count: 42
  slug: kaltura-kaltura-media-info
- name: KalturaModerationFlag
  property_count: 11
  slug: kaltura-kaltura-moderation-flag
- name: KalturaPager
  property_count: 3
  slug: kaltura-kaltura-pager
- name: KalturaPartnerFilter
  property_count: 21
  slug: kaltura-kaltura-partner-filter
- name: KalturaPaymentGatewayConfiguration
  property_count: 1
  slug: kaltura-kaltura-payment-gateway-configuration
- name: KalturaPlaybackContextOptions
  property_count: 4
  slug: kaltura-kaltura-playback-context-options
- name: KalturaPushNotificationData
  property_count: 3
  slug: kaltura-kaltura-push-notification-data
- name: KalturaRemotePathListResponse
  property_count: 3
  slug: kaltura-kaltura-remote-path-list-response
- name: KalturaReportGraph
  property_count: 2
  slug: kaltura-kaltura-report-graph
- name: KalturaReportResponse
  property_count: 2
  slug: kaltura-kaltura-report-response
- name: KalturaResource
  property_count: 1
  slug: kaltura-kaltura-resource
- name: KalturaSchedulerConfig
  property_count: 14
  slug: kaltura-kaltura-scheduler-config
- name: KalturaScheduler
  property_count: 10
  slug: kaltura-kaltura-scheduler
- name: KalturaSchedulerStatus
  property_count: 8
  slug: kaltura-kaltura-scheduler-status
- name: KalturaSearchAssetFilter
  property_count: 8
  slug: kaltura-kaltura-search-asset-filter
- name: KalturaSessionInfo
  property_count: 7
  slug: kaltura-kaltura-session-info
- name: KalturaWorkerQueueFilter
  property_count: 4
  slug: kaltura-kaltura-worker-queue-filter
- name: OTTRequest
  property_count: 2
  slug: kaltura-ottrequest
- name: KalturaAnnouncement
  property_count: 13
  slug: ott-KalturaAnnouncement
- name: KalturaAsset
  property_count: 16
  slug: ott-KalturaAsset
- name: KalturaBaseChannel
  property_count: 2
  slug: ott-KalturaBaseChannel
- name: KalturaEntitlement
  property_count: 14
  slug: ott-KalturaEntitlement
- name: KalturaHousehold
  property_count: 15
  slug: ott-KalturaHousehold
- name: KalturaMediaFile
  property_count: 20
  slug: ott-KalturaMediaFile
- name: KalturaOTTUser
  property_count: 14
  slug: ott-KalturaOTTUser
- name: KalturaRecording
  property_count: 8
  slug: ott-KalturaRecording
- name: KalturaSubscription
  property_count: 31
  slug: ott-KalturaSubscription
jsonld:
- class_count: 13
  name: Kaltura Context
  property_count: 13
  slug: kaltura-context
layout: provider
mcp_servers:
- description: Remote MCP server at genie.nvp1.ovp.kaltura.com.
  name: Kaltura MCP Server
  slug: kaltura-mcp-yml
modified: '2026-06-13'
name: Kaltura
nav: Providers
network: true
overview: 'Kaltura publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 222 APIs, including Access Control Profile API, Analytics API, Annotation API, and 219 more. Tagged areas include Video, Live Streaming, Transcoding, Media Management, and Player.


  The Kaltura catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Kaltura''s developer surface includes support, getting-started guide, authentication, documentation, API reference, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Kaltura Plans Pricing
  plan_count: 8
  slug: kaltura-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Kaltura Rate Limits
  slug: kaltura-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Kaltura — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: kaltura-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Kaltura API Rules
  rule_count: 54
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 13
  slug: kaltura-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.24
  coverage:
    artifact_dirs: 37
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 59.8
    discoverability: 78.3
    operational_transparency: 26.2
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 56.3
      derived: 0
      marker_coverage: 0.0
      total: 222
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/kaltura/kaltura-2026-06-20T183911.png
security:
- kind: authentication
  name: Kaltura Authentication
  slug: kaltura-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kaltura Domain Security
  slug: kaltura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: kaltura-event-notification-template-create
  slug: kaltura-event-notification-template-create
  url: https://artifacts.apis.io/kaltura/skills/kaltura-event-notification-template-create.md
- name: kaltura-systempartner-configure
  slug: kaltura-systempartner-configure
  url: https://artifacts.apis.io/kaltura/skills/kaltura-systempartner-configure.md
slug: kaltura
tags:
- Video
- Live Streaming
- Transcoding
- Media Management
- Player
- Analytics
- Virtual Classroom
- OTT
- Open Source
website: https://corp.kaltura.com/
---
