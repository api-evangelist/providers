---
access_model:
  confidence: high
  label: Paid, sales-led
  onboarding: unknown
  pricing: paid
  public: true
  source:
  - https://www.zype.com/pricing
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 43.2
  scored_at: '2026-12-26'
api_count: 15
apis:
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Ad Tags API from Zype — 2 operation(s) for ad tags.
  name: Zype Ad Tags API
  phrasing_intents:
  - id: listAdTags
    intent: List ad tags
    question: Which ad tags are set up for pre-roll ads?
  - id: createAdTag
    intent: Create an ad tag
    question: How do I add a new ad tag for pre-roll ads?
  - id: getAdTag
    intent: View an ad tag
    question: What are the settings of a specific ad tag?
  - id: updateAdTag
    intent: Update an ad tag
    question: How do I change the settings of an existing ad tag?
  - id: deleteAdTag
    intent: Delete an ad tag
    question: How do I remove an ad tag I no longer use?
  phrasing_ops: 5
  slug: zype-ad-tags-api
- baseURL: https://tve.zype.com
  baseurl_source: contract
  description: The Adobe API from Zype — 6 operation(s) for adobe.
  name: Zype Adobe API
  phrasing_intents:
  - id: postRegisterAdobeDeviceSession
    intent: Register a device for Adobe authentication
    question: How do I register a TV device's session with Adobe authentication?
  - id: postCreateZypeConsumer
    intent: Create a Zype consumer from a device session
    question: How do I turn an Adobe device session ID into a Zype consumer?
  - id: postValidateDeviceSession
    intent: Check if a device session's token is still valid
    question: Is the authentication token for my device session still unexpired?
  - id: postRetrievePreauthorizedResources
    intent: List resources preauthorized for a device session
    question: Which content has already been preauthorized for my device session?
  - id: postObtainShortMediaToken
    intent: Get a short-lived media token for Adobe TVE
    question: How do I get a short-lived media token for Adobe TVE playback?
  - id: postRemoveAdobeDeviceSession
    intent: Log out and destroy a device session
    question: How do I log a device out and remove its session?
  phrasing_ops: 6
  slug: zype-adobe-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Apps API from Zype — 1 operation(s) for apps.
  name: Zype Apps API
  phrasing_intents:
  - id: getApp
    intent: View the current app
    question: What app key is my current app using?
  phrasing_ops: 1
  slug: zype-apps-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Assets API from Zype — 16 operation(s) for assets.
  name: Zype Assets API
  phrasing_intents:
  - id: getPlayoutSchedulerBlocksV2
    intent: List scheduled blocks
    question: Which blocks are scheduled in my playout?
  - id: createPlayoutSchedulerBlockV2
    intent: Schedule a block
    question: How do I schedule a block of content?
  - id: getPlayoutSchedulerBlockV2
    intent: View a scheduled block
    question: What are the details of one scheduled block?
  - id: updateBlockV2
    intent: Update a scheduled block
    question: Can I change the details of a scheduled block?
  - id: deleteBlockV2
    intent: Delete a scheduled block
    question: How do I remove a block from the schedule?
  - id: listAdsV2
    intent: List library ads
    question: What ads are in my library?
  - id: getAdV2
    intent: View a library ad
    question: What are the details of a library ad?
  - id: listBumpersV2
    intent: List library bumpers
    question: Which bumpers are in my library?
  phrasing_ops: 27
  slug: zype-assets-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Categories API from Zype — 2 operation(s) for categories.
  name: Zype Categories API
  phrasing_intents:
  - id: listCategories
    intent: List content categories
    question: What content categories exist in my Zype account?
  - id: createCategory
    intent: Create a content category
    question: How do I create a new category for organizing content?
  - id: getCategory
    intent: View a content category
    question: What details are stored for one content category?
  - id: updateCategory
    intent: Update a content category
    question: How do I rename or edit an existing category?
  - id: deleteCategory
    intent: Delete a content category
    question: How do I remove a category I no longer use?
  phrasing_ops: 5
  slug: zype-categories-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Channels API from Zype — 4 operation(s) for channels.
  name: Zype Channels API
  phrasing_intents:
  - id: getPlayoutSchedulerChannels
    intent: List playout scheduler channels
    question: Which channels are set up in the playout scheduler?
  - id: createPlayoutSchedulerChannel
    intent: Create a playout scheduler channel
    question: How do I add a new channel to the playout scheduler?
  - id: getPlayoutSchedulerChannel
    intent: View a playout scheduler channel
    question: What are the settings of one scheduler channel?
  - id: deleteChannel
    intent: Delete a playout scheduler channel
    question: How do I remove a channel from the playout scheduler?
  - id: updateChannel
    intent: Update a playout scheduler channel
    question: How do I change the settings of an existing scheduler channel?
  - id: stopLiveChannel
    intent: Stop a live channel
    question: How do I stop a channel that is currently on air?
  - id: graphicsSync
    intent: Sync automated graphics for a channel
    question: How do I refresh the automated graphics on a channel?
  phrasing_ops: 7
  slug: zype-channels-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Consumers API from Zype — 6 operation(s) for consumers.
  name: Zype Consumers API
  phrasing_intents:
  - id: analytics-consumers
    intent: Get consumer analytics over time
    question: How many of my consumers signed in each day last month?
  - id: listConsumers
    intent: List consumers
    question: Which of my consumers have signed in recently?
  - id: createConsumer
    intent: Create a consumer
    question: How do I create a new consumer account?
  - id: getConsumer
    intent: View a consumer
    question: What are the details of a specific consumer?
  - id: updateConsumer
    intent: Update a consumer
    question: How do I change a consumer's email or password token?
  - id: deleteConsumer
    intent: Delete a consumer
    question: How do I delete a consumer account?
  - id: resetConsumerParentalAccessCode
    intent: Reset a consumer's parental access code
    question: How do I reset a consumer's parental access code?
  - id: resetPasswordFlow
    intent: Start a consumer password reset
    question: How do I send a consumer a password reset email?
  phrasing_ops: 9
  slug: zype-consumers-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: CRUD for custom groupings on the current site (e.g. country lists).
  name: Zype Content rule groups API
  phrasing_intents:
  - id: listContentRuleGroups
    intent: List custom content rule groups
    question: Which custom content rule groups have I created for my site?
  - id: createContentRuleGroup
    intent: Create a custom content rule group
    question: How do I group content by country or region for my site?
  - id: getContentRuleGroup
    intent: View a content rule group
    question: What rules are in a particular content rule group?
  - id: updateContentRuleGroup
    intent: Update a content rule group
    question: How do I change the rules in an existing content rule group?
  - id: deleteContentRuleGroup
    intent: Delete a content rule group
    question: How do I remove a custom content rule group?
  phrasing_ops: 5
  slug: zype-content-rule-groups-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Content Rule Profiles API from Zype — 4 operation(s) for content rule profiles.
  name: Zype Content Rule Profiles API
  phrasing_intents:
  - id: listContentRuleProfiles
    intent: List content rule profiles
    question: Which geo and access rule profiles are set up on my site?
  - id: createContentRuleProfile
    intent: Create a content rule profile
    question: How do I create a reusable profile for geo or access rules?
  - id: listCitiesForState
    intent: List cities in a state
    question: What cities can I target within a state for content rules?
  - id: listStatesForCountry
    intent: List states in a country
    question: Which states are available for content rules in a country?
  - id: getContentRuleProfile
    intent: View a content rule profile
    question: How do I look up one content rule profile by ID?
  - id: updateContentRuleProfile
    intent: Update a content rule profile
    question: Can I change the rules in an existing content rule profile?
  - id: deleteContentRuleProfile
    intent: Delete a content rule profile
    question: How do I delete a content rule profile I no longer use?
  phrasing_ops: 7
  slug: zype-content-rule-profiles-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: CRUD for custom country groupings on the current site.
  name: Zype Custom Regions API
  phrasing_intents:
  - id: listContentRegions
    intent: List custom content regions
    question: Which country groupings are set up as content regions on my site?
  - id: createContentRegion
    intent: Create a custom content region
    question: How do I group countries into a custom content region?
  - id: getContentRegion
    intent: View a custom content region
    question: What countries are in a particular content region?
  - id: updateContentRegion
    intent: Update a custom content region
    question: How do I change the countries in an existing content region?
  - id: deleteContentRegion
    intent: Delete a custom content region
    question: How do I remove a content region from my site?
  phrasing_ops: 5
  slug: zype-custom-regions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Destinations API from Zype — 4 operation(s) for destinations.
  name: Zype Destinations API
  phrasing_intents:
  - id: getDestinationTypes
    intent: List playout destination types
    question: Which destination types can I schedule content to?
  - id: getDestinationType
    intent: View a destination type
    question: What settings does a particular destination type require?
  - id: getChannelsDestinations
    intent: List a channel's destinations
    question: Which playout destinations are set up for a channel?
  - id: createChannelDestination
    intent: Schedule a channel to a playout destination
    question: How do I send a channel's stream to a playout destination?
  - id: getChannelDestination
    intent: View a channel's destination
    question: What settings does one destination on a channel have?
  - id: deleteChannelDestination
    intent: Unschedule a channel from a destination
    question: How do I stop a channel from being sent to a playout destination?
  - id: updateChannelDestination
    intent: Update a channel's destination
    question: Can I change the settings of a destination a channel is scheduled to?
  phrasing_ops: 7
  slug: zype-destinations-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Device Categories API from Zype — 2 operation(s) for device categories.
  name: Zype Device Categories API
  phrasing_intents:
  - id: listDeviceCategories
    intent: List device categories
    question: Which device categories are available for my platform?
  - id: getDeviceCategory
    intent: View a device category
    question: What devices are in a particular category?
  phrasing_ops: 2
  slug: zype-device-categories-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Device Linking API from Zype — 4 operation(s) for device linking.
  name: Zype Device Linking API
  phrasing_intents:
  - id: getPinStatus
    intent: Check a device pin's status
    question: Is the device pin still valid?
  - id: acquireDevicePin
    intent: Acquire a device pin
    question: How do I get a new pin for a linked device?
  - id: linkDevicePin
    intent: Link a device pin to a consumer
    question: How do I pair a device pin with a consumer?
  - id: unlinkDevicePin
    intent: Unlink a device pin from a consumer
    question: How do I remove a device pin from a consumer?
  phrasing_ops: 4
  slug: zype-device-linking-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Devices API from Zype — 2 operation(s) for devices.
  name: Zype Devices API
  phrasing_intents:
  - id: listDevices
    intent: List devices
    question: Which devices are registered on my account?
  - id: getDevice
    intent: View a device
    question: What details are stored for one device?
  phrasing_ops: 2
  slug: zype-devices-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Draft Versions API from Zype — 4 operation(s) for draft versions.
  name: Zype Draft Versions API
  phrasing_intents:
  - id: getPlayoutSchedulerChannelDraft
    intent: View a channel's draft schedule
    question: What is in the draft schedule for my channel?
  - id: getPlayoutSchedulerTrackItemGraphics
    intent: View automated graphics for a track item
    question: What graphics are set on a track item in the draft?
  - id: getPlayoutSchedulerChannelDraftsRundown
    intent: View a channel's draft rundown
    question: What is on the draft schedule for my channel?
  - id: publishPlayoutSchedulerChannelDraft
    intent: Publish a channel's draft schedule
    question: How do I publish my channel's draft schedule?
  phrasing_ops: 4
  slug: zype-draft-versions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Encoders API from Zype — 6 operation(s) for encoders.
  name: Zype Encoders API
  phrasing_intents:
  - id: listV1Encoders
    intent: List live encoders
    question: Which live encoders are set up in my account?
  - id: getV1Encoder
    intent: View a live encoder
    question: What is configured on one of my live encoders?
  - id: startV1Encoder
    intent: Start a live encoder
    question: How do I start a live encoder?
  - id: stopV1Encoder
    intent: Stop a live encoder
    question: How do I stop a live encoder?
  - id: listTargetRtmp
    intent: List an encoder's RTMP targets
    question: Which RTMP targets does my encoder push to?
  - id: getTargetRTMP
    intent: View one RTMP target of an encoder
    question: What are the settings of a specific RTMP target on my encoder?
  phrasing_ops: 6
  slug: zype-encoders-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Engagement API from Zype — 5 operation(s) for engagement.
  name: Zype Engagement API
  phrasing_intents:
  - id: plays-v3
    intent: Count how many times content was played
    question: How many times has a particular video been played?
  - id: viewers-v3
    intent: Count unique viewers of content
    question: How many unique viewers watched a video?
  - id: hours-watched-v3
    intent: Total hours content was watched
    question: How many hours have viewers spent watching a video?
  - id: view-time-v3
    intent: Average time viewers spent watching
    question: What is the average watch time for a video?
  - id: engagement
    intent: List video engagement data
    question: How many times did viewers play a particular video?
  phrasing_ops: 5
  slug: zype-engagement-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The EPG API from Zype — 6 operation(s) for epg.
  name: Zype EPG API
  phrasing_intents:
  - id: getPlayoutSchedulerChannelPublishedJsonRundownEPG
    intent: Get a channel's EPG as JSON
    question: How do I get a channel's program schedule as JSON for my app?
  - id: channelXMLTVEPG
    intent: Get a channel's EPG as XMLTV
    question: Where is a channel's program schedule in XMLTV format?
  - id: getVizioEPG
    intent: Get a channel's EPG for Vizio
    question: How do I get a channel's EPG for a Vizio TV app?
  - id: getTclEPG
    intent: Get a channel's EPG for TCL
    question: How do I get a channel's EPG for a TCL TV app?
  - id: getWurlEPG
    intent: Get a channel's EPG for Wurl
    question: How do I get a channel's EPG for a Wurl TV app?
  - id: getRokuEPG
    intent: Get a channel's EPG for Roku
    question: How do I get a channel's EPG for a Roku TV app?
  phrasing_ops: 6
  slug: zype-epg-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The GeoIP API from Zype — 1 operation(s) for geoip.
  name: Zype Geo IP API
  phrasing_intents:
  - id: getGeoIP
    intent: Look up the location of an IP address
    question: Where is a given IP address located?
  phrasing_ops: 1
  slug: zype-geoip-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: Read-only platform catalog shared across all sites.
  name: Zype Global Content Regions API
  phrasing_intents:
  - id: listGlobalContentRegions
    intent: List global content regions
    question: Which countries and regions are available for content targeting?
  - id: getGlobalContentRegion
    intent: View a global content region
    question: How do I look up one global content region by id?
  phrasing_ops: 2
  slug: zype-global-content-regions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: Read-only platform catalog shared across all sites.
  name: Zype Global content rule groups API
  phrasing_intents:
  - id: listGlobalContentRuleGroups
    intent: List global content rule groups
    question: What global content rule groups exist on the platform?
  - id: getGlobalContentRuleGroup
    intent: View a global content rule group
    question: Can I read one global content rule group by id?
  phrasing_ops: 2
  slug: zype-global-content-rule-groups-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The HLS Profiles API from Zype — 3 operation(s) for hls profiles.
  name: Zype HLS Profiles API
  phrasing_intents:
  - id: getSchedulerV1ProfilesHls
    intent: List HLS profiles
    question: Which HLS profiles are configured for playout scheduling?
  - id: createHlsProfile
    intent: Create an HLS profile
    question: How do I create a new HLS profile for playout scheduling?
  - id: getHlsProfile
    intent: View an HLS profile
    question: What settings does a specific HLS profile have?
  - id: deleteHlsProfile
    intent: Delete an HLS profile
    question: How do I remove an HLS profile I no longer use?
  - id: updateHlsProfile
    intent: Update an HLS profile
    question: How do I change the caption language settings on an existing HLS profile?
  - id: duplicateHlsProfile
    intent: Duplicate an HLS profile
    question: Can I copy an existing HLS profile to use as a starting point?
  phrasing_ops: 6
  slug: zype-hls-profiles-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Live Encoders API from Zype — 5 operation(s) for live encoders.
  name: Zype Live Encoders API
  phrasing_intents:
  - id: listEncoders
    intent: List live encoders
    question: Which live encoders do I have set up for streaming?
  - id: createEncoder
    intent: Create a live encoder
    question: How do I add a new encoder for live streaming?
  - id: getEncoder
    intent: View a live encoder
    question: What are the details of one live encoder?
  - id: updateEncoder
    intent: Update a live encoder
    question: Can I change the settings of an existing live encoder?
  - id: deleteEncoder
    intent: Delete a live encoder
    question: How do I remove an encoder I no longer stream with?
  - id: startEncoder
    intent: Start a live encoder
    question: How do I start broadcasting with an encoder?
  - id: stopEncoder
    intent: Stop a live encoder
    question: Can I stop an encoder's broadcast before the scheduled end?
  - id: syncEncoder
    intent: Sync an encoder with the provider
    question: How do I refresh my encoder's settings from the streaming provider?
  phrasing_ops: 8
  slug: zype-live-encoders-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Live Events API from Zype — 5 operation(s) for live events.
  name: Zype Live Events API
  phrasing_intents:
  - id: listLiveEvents
    intent: List live events
    question: Which live events are currently broadcasting?
  - id: createLiveEvent
    intent: Create a live event
    question: How do I set up a new live event for streaming?
  - id: getLiveEvent
    intent: View a live event
    question: What are the details of a live event?
  - id: updateLiveEvent
    intent: Update a live event
    question: Can I change the settings of an existing live event?
  - id: deleteLiveEvent
    intent: Delete a live event
    question: How do I delete a live event?
  - id: startLiveEvent
    intent: Start broadcasting a live event
    question: How do I start broadcasting a live event?
  - id: stopLiveEvent
    intent: Stop broadcasting a live event
    question: How do I end a live broadcast?
  - id: archiveLiveEvent
    intent: Archive a live event
    question: How do I archive a live event once it has ended?
  phrasing_ops: 8
  slug: zype-live-events-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The New Subscriptions API from Zype — 1 operation(s) for new subscriptions.
  name: Zype New Subscriptions API
  phrasing_intents:
  - id: new-subscriptions
    intent: List new subscriptions
    question: How many new subscriptions started this month?
  phrasing_ops: 1
  slug: zype-new-subscriptions-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The New Transactions API from Zype — 1 operation(s) for new transactions.
  name: Zype New Transactions API
  phrasing_intents:
  - id: new-transactions
    intent: List new transaction analytics
    question: How much revenue came in from new transactions this month?
  phrasing_ops: 1
  slug: zype-new-transactions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Plans API from Zype — 4 operation(s) for plans.
  name: Zype Plans API
  phrasing_intents:
  - id: listPlans
    intent: List monetization plans
    question: Which subscription plans are set up for monetization?
  - id: createPlan
    intent: Create a monetization plan
    question: How do I create a new subscription plan?
  - id: getPlan
    intent: View a monetization plan
    question: What are the details of one subscription plan?
  - id: updatePlan
    intent: Update a monetization plan
    question: How do I change an existing subscription plan?
  - id: deletePlan
    intent: Delete a monetization plan
    question: How do I delete a subscription plan?
  - id: addPlaylists
    intent: Add playlists to a tiered plan
    question: How do I make certain playlists accessible to a tiered subscription plan?
  - id: removePlaylists
    intent: Remove playlists from a subscription plan
    question: How do I stop a subscription plan from including certain playlists?
  phrasing_ops: 7
  slug: zype-plans-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Platform Dynamics API from Zype — 5 operation(s) for platform dynamics.
  name: Zype Platform Dynamics API
  phrasing_intents:
  - id: analytics-consumers-v3
    intent: Get consumer analytics
    question: What did my consumers watch over a period?
  - id: metrics-v3
    intent: Show how my OTT business changed over time
    question: What has changed in my OTT business over time?
  - id: player-requests-v3
    intent: List player requests
    question: Which browsers and operating systems played my videos?
  - id: streamHoursV3
    intent: List stream hours per video
    question: How many hours did each video stream?
  - id: playoutHours
    intent: List playout hours for a channel
    question: How many hours did my playout channel play?
  phrasing_ops: 5
  slug: zype-platform-dynamics-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Player Requests API from Zype — 1 operation(s) for player requests.
  name: Zype Player Requests API
  phrasing_intents:
  - id: player-requests
    intent: List player requests
    question: How many player requests came in from a given browser or OS?
  phrasing_ops: 1
  slug: zype-player-requests-api
- baseURL: https://player.zype.com
  baseurl_source: contract
  description: The Players API from Zype — 1 operation(s) for players.
  name: Zype Players API
  phrasing_intents:
  - id: getPlayer
    intent: Get a video player embed URL
    question: How do I get the embed URL for a video player?
  phrasing_ops: 1
  slug: zype-players-api
- baseURL: https://player.zype.com
  baseurl_source: contract
  description: The Playlist Carousel Embed API from Zype — 1 operation(s) for playlist carousel embed.
  name: Zype Playlist Carousel Embed API
  phrasing_intents:
  - id: getPlaylistCarouselEmbed
    intent: Get a playlist's carousel embed
    question: What link embeds a video carousel that can be shared on a web page?
  phrasing_ops: 1
  slug: zype-playlist-carousel-embed-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Playlist Entitlements API from Zype — 2 operation(s) for playlist entitlements.
  name: Zype Playlist Entitlements API
  phrasing_intents:
  - id: listPlaylistEntitlements
    intent: List a consumer's playlist entitlements
    question: Which playlists has a subscriber been granted access to?
  - id: createPlaylistEntitlement
    intent: Grant a consumer access to a playlist
    question: How do I give a subscriber access to a playlist?
  - id: getPlaylistEntitlement
    intent: View a playlist entitlement
    question: Can I look up one playlist entitlement for a consumer?
  - id: updatePlaylistEntitlement
    intent: Change a playlist entitlement
    question: Can I change the access settings of an existing playlist entitlement?
  - id: deletePlaylistEntitlement
    intent: Revoke a playlist entitlement
    question: How do I take away a subscriber's playlist access?
  phrasing_ops: 5
  slug: zype-playlist-entitlements-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Playlists API from Zype — 7 operation(s) for playlists.
  name: Zype Playlists API
  phrasing_intents:
  - id: listPlaylists
    intent: List playlists
    question: Which playlists are in my library?
  - id: createPlaylist
    intent: Create a playlist
    question: How do I create a new playlist?
  - id: getPlaylist
    intent: View a playlist
    question: What are the details of one playlist?
  - id: updatePlaylist
    intent: Update a playlist
    question: How do I rename or change a playlist?
  - id: deletePlaylist
    intent: Delete a playlist
    question: How do I delete a playlist?
  - id: listPlaylistVideos
    intent: List the videos in a playlist
    question: Which videos are in a playlist?
  - id: listPlaylistVideosRelative
    intent: Get videos around an anchor video in a playlist
    question: Can I see the videos immediately before and after a specific video in a playlist?
  - id: addVideosToPlaylist
    intent: Add videos to a playlist
    question: How do I add videos to a manual playlist?
  phrasing_ops: 10
  slug: zype-playlists-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Program Guides API from Zype — 3 operation(s) for program guides.
  name: Zype Program Guides API
  phrasing_intents:
  - id: listProgramGuides
    intent: List program guides
    question: What program guides exist in my Zype account?
  - id: createProgramGuide
    intent: Create a program guide
    question: How do I create a program guide for a show?
  - id: getProgramGuide
    intent: View a program guide
    question: How do I read one program guide by ID?
  - id: updateProgramGuide
    intent: Update a program guide
    question: Can I edit an existing program guide?
  - id: deleteProgramGuide
    intent: Delete a program guide
    question: How do I delete a program guide?
  - id: listProgramGuideEntries
    intent: List entries in a program guide
    question: What entries are in a program guide?
  phrasing_ops: 6
  slug: zype-program-guides-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Published Versions API from Zype — 1 operation(s) for published versions.
  name: Zype Published Versions API
  phrasing_intents:
  - id: getPlayoutSchedulerChannelPublished
    intent: View a channel's published schedule
    question: What has been published to a channel's schedule?
  phrasing_ops: 1
  slug: zype-published-versions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Recurrence Rules API from Zype — 2 operation(s) for recurrence rules.
  name: Zype Recurrence Rules API
  phrasing_intents:
  - id: getRecurrenceRules
    intent: List playout recurrence rules
    question: Which recurrence rules exist for my channels?
  - id: createRecurrenceRule
    intent: Create a playout recurrence rule
    question: How do I schedule a program to repeat on a channel?
  - id: getRecurrenceRule
    intent: View a playout recurrence rule
    question: What does a specific recurrence rule look like?
  - id: deleteRecurrenceRule
    intent: Delete a playout recurrence rule
    question: How do I stop a recurring program by deleting its rule?
  - id: updateRecurrenceRule
    intent: Update a playout recurrence rule
    question: Can I change an existing recurrence rule?
  phrasing_ops: 5
  slug: zype-recurrence-rules-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Redemption Codes API from Zype — 4 operation(s) for redemption codes.
  name: Zype Redemption Codes API
  phrasing_intents:
  - id: listRedemptionCodes
    intent: List redemption codes
    question: Which redemption codes are still available for a given pass plan?
  - id: createRedemptionCode
    intent: Create a redemption code
    question: How do I generate a one-time redemption code for a video?
  - id: getRedemptionCode
    intent: View a redemption code
    question: What are the details of a specific redemption code?
  - id: updateRedemptionCode
    intent: Update a redemption code
    question: Can I change the expiration date of an existing redemption code?
  - id: deleteRedemptionCode
    intent: Delete a redemption code
    question: How do I remove a redemption code I no longer need?
  - id: redeem
    intent: Redeem a redemption code
    question: How do I redeem a valid redemption code for a video?
  - id: bulkCreate
    intent: Create many redemption codes at once
    question: Can I generate a batch of redemption codes in one request?
  phrasing_ops: 7
  slug: zype-redemption-codes-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Revenue API from Zype — 4 operation(s) for revenue.
  name: Zype Revenue API
  phrasing_intents:
  - id: new-subscriptions-v3
    intent: List new subscriptions
    question: How many new subscriptions did I get this month?
  - id: subscriptionevents-v3
    intent: Count subscription events
    question: How many subscriptions were created between two dates?
  - id: subscriptionrevenue-v3
    intent: Get subscription revenue
    question: How much subscription revenue did I make last month?
  - id: new-transactions-v3
    intent: List new transactions
    question: What new transactions happened this month?
  phrasing_ops: 4
  slug: zype-revenue-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Revenue Models API from Zype — 2 operation(s) for revenue models.
  name: Zype Revenue Models API
  phrasing_intents:
  - id: listRevenueModels
    intent: List revenue models
    question: Which revenue models are available for monetizing my content?
  - id: getRevenueModel
    intent: View a revenue model
    question: What are the details of a specific revenue model?
  phrasing_ops: 2
  slug: zype-revenue-models-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The RTMP Profiles API from Zype — 3 operation(s) for rtmp profiles.
  name: Zype RTMP Profiles API
  phrasing_intents:
  - id: getSchedulerV1ProfilesRtmp
    intent: List RTMP profiles
    question: Which RTMP profiles are available for playout?
  - id: createRtmpProfile
    intent: Create an RTMP profile
    question: How do I add a new RTMP profile for playout?
  - id: getRtmpProfile
    intent: View an RTMP profile
    question: What rendition groups does a given RTMP profile have?
  - id: deleteRtmpProfile
    intent: Delete an RTMP profile
    question: How do I remove an RTMP profile?
  - id: updateRtmpProfile
    intent: Update an RTMP profile
    question: How do I change the rendition groups on an existing RTMP profile?
  - id: duplicateRtmpProfile
    intent: Duplicate an RTMP profile
    question: How do I copy an existing RTMP profile?
  phrasing_ops: 6
  slug: zype-rtmp-profiles-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Segments API from Zype — 2 operation(s) for segments.
  name: Zype Segments API
  phrasing_intents:
  - id: listSegments
    intent: List a video's segments
    question: What segments have been cut out of a video?
  - id: createSegment
    intent: Add a segment to a video
    question: How do I cut a new segment out of a video?
  - id: getSegment
    intent: View one segment of a video
    question: How do I look up a single segment on a video?
  - id: updateSegment
    intent: Update a video segment
    question: Can I change the start or end time of a segment?
  - id: deleteSegment
    intent: Delete a segment from a video
    question: How do I remove a segment from a video?
  phrasing_ops: 5
  slug: zype-segments-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Site Counts API from Zype — 1 operation(s) for site counts.
  name: Zype Site Counts API
  phrasing_intents:
  - id: site-counts
    intent: Get site counts over time
    question: How many subscriptions and transactions has my site had each day?
  phrasing_ops: 1
  slug: zype-site-counts-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Stream Hours API from Zype — 1 operation(s) for stream hours.
  name: Zype Stream Hours API
  phrasing_intents:
  - id: streamHours
    intent: Get stream hours for a video
    question: How many hours did a video stream on Roku?
  phrasing_ops: 1
  slug: zype-stream-hours-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Subscription Entitlements API from Zype — 1 operation(s) for subscription entitlements.
  name: Zype Subscription Entitlements API
  phrasing_intents:
  - id: listSubscriptionEntitlements
    intent: List a consumer's subscription entitlements
    question: Which subscription entitlements does a consumer have?
  phrasing_ops: 1
  slug: zype-subscription-entitlements-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Subscription Events API from Zype — 1 operation(s) for subscription events.
  name: Zype Subscription Events API
  phrasing_intents:
  - id: subscriptionevents
    intent: Count subscription events
    question: How many subscriptions were created, trials started, paused or cancelled in a date range?
  phrasing_ops: 1
  slug: zype-subscription-events-api
- baseURL: https://analytics.zype.com
  baseurl_source: contract
  description: The Subscription Revenue API from Zype — 1 operation(s) for subscription revenue.
  name: Zype Subscription Revenue API
  phrasing_intents:
  - id: subscriptionrevenue
    intent: Get subscription revenue
    question: How much subscription revenue did my property earn last month?
  phrasing_ops: 1
  slug: zype-subscription-revenue-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Subscriptions API from Zype — 4 operation(s) for subscriptions.
  name: Zype Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are active on a given plan?
  - id: createSubscription
    intent: Create a subscription
    question: How do I create a subscription for a consumer?
  - id: getSubscription
    intent: View a subscription
    question: What plan and status does a subscription have?
  - id: updateSubscription
    intent: Update a subscription
    question: Can I change the plan or payment provider of an existing subscription?
  - id: deleteSubscription
    intent: Delete a subscription
    question: How do I permanently remove a subscription?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscription?
  - id: reactivateSubscription
    intent: Reactivate a cancelled subscription
    question: Can I bring a cancelled subscription back?
  phrasing_ops: 7
  slug: zype-subscriptions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Subtitle Playlists API from Zype — 2 operation(s) for subtitle playlists.
  name: Zype Subtitle Playlists API
  phrasing_intents:
  - id: createSubtitlePlaylist
    intent: Create a subtitle playlist for a video
    question: How do I add a subtitle playlist to a video?
  - id: deleteSubtitlePlaylist
    intent: Delete a subtitle playlist
    question: How do I remove a subtitle language from a video?
  phrasing_ops: 2
  slug: zype-subtitle-playlists-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Subtitles API from Zype — 2 operation(s) for subtitles.
  name: Zype Subtitles API
  phrasing_intents:
  - id: listSubtitles
    intent: List a video's subtitles
    question: What captions are attached to a video?
  - id: createSubtitle
    intent: Add a caption track to a video
    question: How do I upload a subtitle file for a video?
  - id: getSubtitle
    intent: View a subtitle track
    question: What language and text does one caption track contain?
  - id: updateSubtitle
    intent: Update a subtitle track
    question: Can I edit an existing caption track?
  phrasing_ops: 4
  slug: zype-subtitles-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Timeline Operations API from Zype — 3 operation(s) for timeline operations.
  name: Zype Timeline Operations API
  phrasing_intents:
  - id: getPlayoutSchedulerOperations
    intent: List a channel's draft schedule operations
    question: What operations are in a channel's draft schedule?
  - id: createPlayoutSchedulerOperation
    intent: Add an operation to a channel's draft schedule
    question: How do I add a new scheduled operation to a channel's draft?
  - id: revertAllPlayoutSchedulerOperations
    intent: Clear all draft operations from a channel
    question: How do I wipe every draft operation from a channel?
  - id: getPlayoutSchedulerOperation
    intent: View one draft operation
    question: What are the details of a single draft operation?
  - id: revertPlayoutSchedulerOperation
    intent: Revert a channel's draft to an operation
    question: How do I roll a channel's draft back to a specific operation?
  phrasing_ops: 5
  slug: zype-timeline-operations-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Transactions API from Zype — 2 operation(s) for transactions.
  name: Zype Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List a consumer's transactions
    question: What transactions has a particular consumer made?
  - id: createTransaction
    intent: Record a transaction from a payment provider
    question: How do I record a payment from a consumer in Stripe or Braintree?
  - id: getTransaction
    intent: View a transaction
    question: What details are stored on one transaction?
  - id: updateTransaction
    intent: Update a transaction
    question: Can I edit an existing transaction?
  - id: deleteTransaction
    intent: Delete a transaction
    question: Can I remove a transaction?
  phrasing_ops: 5
  slug: zype-transactions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Transcriptions API from Zype — 5 operation(s) for transcriptions.
  name: Zype Transcriptions API
  phrasing_intents:
  - id: listTranscriptions
    intent: List a video's transcriptions
    question: What captions or transcripts exist for a video?
  - id: getTranslation
    intent: View one transcription or translation
    question: Can I read a single transcript or translation of a video?
  - id: transcribeVideo
    intent: Generate a transcription of a video
    question: How do I create a transcript of a video?
  - id: translateVideo
    intent: Translate a video into another language
    question: Can I translate a video's transcript into another language?
  - id: listLanguages
    intent: List languages a video can be translated into
    question: Which languages can a video be translated into?
  phrasing_ops: 5
  slug: zype-transcriptions-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The UDP Profiles API from Zype — 3 operation(s) for udp profiles.
  name: Zype UDP Profiles API
  phrasing_intents:
  - id: getSchedulerV1ProfilesUdp
    intent: List UDP profiles
    question: Which UDP profiles are configured for playout scheduling?
  - id: createUdpProfile
    intent: Create a UDP profile
    question: How do I create a UDP profile for playout scheduling?
  - id: getUdpProfile
    intent: View a UDP profile
    question: What rendition groups are in a UDP profile?
  - id: deleteUdpProfile
    intent: Delete a UDP profile
    question: How do I delete a UDP profile?
  - id: updateUdpProfile
    intent: Update a UDP profile
    question: How do I change the rendition groups in a UDP profile?
  - id: duplicateUdpProfile
    intent: Duplicate a UDP profile
    question: Can I copy an existing UDP profile?
  phrasing_ops: 6
  slug: zype-udp-profiles-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Uploads API from Zype — 3 operation(s) for uploads.
  name: Zype Uploads API
  phrasing_intents:
  - id: createUploadPlayout
    intent: Upload a video for playout scheduling
    question: How do I upload a video file for playout scheduling?
  - id: getUpload
    intent: Get a playout upload
    question: What is the status of a playout upload?
  - id: createUpload
    intent: Upload a video to the library
    question: How do I upload a video to my library?
  phrasing_ops: 3
  slug: zype-uploads-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Users API from Zype — 3 operation(s) for users.
  name: Zype Users API
  phrasing_intents:
  - id: listUsers
    intent: List admin users on the property
    question: Which admin users have access to my property?
  - id: createUser
    intent: Add an admin user to the property
    question: How do I add a new admin user to my property?
  - id: getUser
    intent: View one admin user
    question: What role and permissions does a particular admin user have?
  - id: updateUser
    intent: Update an admin user
    question: How do I change an admin user's role or permissions?
  - id: removeUser
    intent: Remove an admin user from the property
    question: How do I revoke an admin user's access to my property?
  phrasing_ops: 5
  slug: zype-users-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Video Entitlements API from Zype — 3 operation(s) for video entitlements.
  name: Zype Video Entitlements API
  phrasing_intents:
  - id: checkVideoEntitlement
    intent: Check whether a consumer can watch a video
    question: Can a given user access a specific video?
  - id: listVideoEntitlements
    intent: List a consumer's video entitlements
    question: Which videos has a particular subscriber been granted access to?
  - id: createVideoEntitlement
    intent: Grant a consumer access to a video
    question: How do I give a subscriber access to a video?
  - id: viewVideoEntitlement
    intent: View one video entitlement
    question: What does a single video entitlement record contain?
  - id: updateVideoEntitlement
    intent: Update a video entitlement
    question: Can I change the settings of an existing video entitlement?
  - id: deleteVideoEntitlement
    intent: Revoke a video entitlement
    question: How do I take away a subscriber's access to a video?
  phrasing_ops: 6
  slug: zype-video-entitlements-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Video Favorites API from Zype — 2 operation(s) for video favorites.
  name: Zype Video Favorites API
  phrasing_intents:
  - id: listVideoFavorites
    intent: List a consumer's favorite videos
    question: Which videos has a particular viewer favorited?
  - id: createVideoFavorite
    intent: Add a video to a viewer's favorites
    question: How do I let a viewer mark a video as a favorite?
  - id: deleteVideoFavorite
    intent: Remove a video from a viewer's favorites
    question: How do I unfavorite a video for a viewer?
  phrasing_ops: 3
  slug: zype-video-favorites-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Video Imports API from Zype — 3 operation(s) for video imports.
  name: Zype Video Imports API
  phrasing_intents:
  - id: listVideoImports
    intent: List video imports
    question: Which videos have been imported from YouTube or Hulu?
  - id: createVideoImport
    intent: Import a video from a URL
    question: How do I import a video from a third-party URL?
  - id: addVideoToImport
    intent: Attach a video to an import
    question: How do I attach an imported video to an existing video in the library?
  - id: getVideoImport
    intent: View a video import
    question: What is the status of a particular video import?
  phrasing_ops: 4
  slug: zype-video-imports-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Video Sources API from Zype — 2 operation(s) for video sources.
  name: Zype Video Sources API
  phrasing_intents:
  - id: listVideoSources
    intent: List video sources
    question: Which video sources are connected to my account?
  - id: createVideoSource
    intent: Create an MRSS video source
    question: How do I add an RSS feed as a video source?
  - id: getVideoSource
    intent: View a video source
    question: What type and settings does a video source have?
  - id: updateVideoSource
    intent: Update a video source
    question: Can I change the type of an existing video source?
  - id: deleteVideoSource
    intent: Delete a video source
    question: How do I remove a video source?
  phrasing_ops: 5
  slug: zype-video-sources-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Videos API from Zype — 16 operation(s) for videos.
  name: Zype Videos API
  phrasing_intents:
  - id: listVideos
    intent: List videos in the library
    question: Which videos are in my library?
  - id: createVideo
    intent: Add a video to the library
    question: How do I add a new video to my video library?
  - id: getVideo
    intent: View a video
    question: What are the details of one video in my library?
  - id: updateVideo
    intent: Update a video
    question: How do I change the title or description of an existing video?
  - id: deleteVideo
    intent: Delete a video
    question: How do I remove a video from my library?
  - id: bulkCreateAIMetadata
    intent: Generate AI metadata for many videos
    question: Can I generate AI metadata for several videos at once?
  - id: createAIMetadata
    intent: Generate AI metadata for one video
    question: How do I get AI-generated titles and descriptions for a single video?
  - id: getAIMetadata
    intent: Get an AI metadata session
    question: What did the AI suggest for a video in a particular session?
  phrasing_ops: 25
  slug: zype-videos-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Zobject Types API from Zype — 2 operation(s) for zobject types.
  name: Zype Zobject Types API
  phrasing_intents:
  - id: listZobjectTypes
    intent: List Zobject types
    question: What Zobject types are defined in my Zype account?
  - id: createZobjectType
    intent: Create a Zobject type
    question: How do I define a new custom object type?
  - id: getZobjectType
    intent: Retrieve a Zobject type
    question: What fields does a particular Zobject type have?
  - id: updateZobjectType
    intent: Update a Zobject type
    question: How do I change the fields of an existing Zobject type?
  - id: deleteZobjectType
    intent: Delete a Zobject type
    question: How do I remove a custom object type I no longer use?
  phrasing_ops: 5
  slug: zype-zobject-types-api
- baseURL: https://api.zype.com/
  baseurl_source: declared
  description: The Zobjects API from Zype — 8 operation(s) for zobjects.
  name: Zype Zobjects API
  phrasing_intents:
  - id: listZobjects
    intent: List Zobjects of a type
    question: How do I list all the Zobjects of a given type?
  - id: createZobject
    intent: Create a Zobject
    question: How do I create a new Zobject of a type?
  - id: getZobject
    intent: Retrieve a Zobject
    question: How do I look up one Zobject by ID?
  - id: updateZobject
    intent: Update a Zobject
    question: How do I change an existing Zobject?
  - id: deleteZobject
    intent: Delete a Zobject
    question: How do I delete a Zobject?
  - id: addVideoZobject
    intent: Add videos to a Zobject
    question: How do I attach videos to a Zobject?
  - id: removeVideoZobject
    intent: Remove videos from a Zobject
    question: How do I take videos out of a Zobject?
  - id: videosZobject
    intent: List videos linked to a Zobject
    question: Which videos are attached to a Zobject?
  phrasing_ops: 11
  slug: zype-zobjects-api
- baseURL: https://login.zype.com
  baseurl_source: contract
  description: The Oauth API from Zype — 3 operation(s) for oauth.
  name: Zype OAUTH API
  phrasing_intents:
  - id: retrieveAccessToken
    intent: Get an access token for a user
    question: How do I exchange a username and password for an access token?
  - id: retrieveAccessTokenStatus
    intent: Check an access token's status
    question: Is a given access token still valid?
  - id: postOauthRevoke
    intent: Revoke an access token
    question: How do I log a user out by revoking their token?
  phrasing_ops: 3
  slug: zype-oauth-api
artifact_total: 78
common:
- group: other
  href: https://artifacts.apis.io/zype/capabilities/zype-capability-edges.yml
  title: Zype Business Capability Map
  type: CapabilityMap
  url: capabilities/zype-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-platform-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-playout-scheduler-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-playout-scheduler-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-monetization-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-monetization-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-consumers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-consumers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-live-3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-live-3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-zobjects-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-zobjects-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-analytics-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-analytics-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-analytics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-content-regions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-content-regions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-content-rule-groups-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-content-rule-groups-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-content-rules-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-content-rules-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-tve-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-tve-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-login-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-login-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-player-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-player-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zype/overlays/zype-uploads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zype-uploads-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.zype.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zype.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zype.com/reference/welcome-to-the-zype-api-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zype.com/reference/welcome-to-the-zype-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zype.com/developers/zype-api
- group: operate
  title: ''
  type: Support
  url: https://www.zype.com/resources/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.zype.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.zype.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zype.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zype
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zype-inc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zype.com/pricing
- group: commercial
  href: https://artifacts.apis.io/zype/plans/zype-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zype-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.zype.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://admin.zype.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zype.com/availability-sla-and-support-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backlight.co/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zype.com
- group: design
  href: https://artifacts.apis.io/zype/lifecycle/zype-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zype-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.zype.com/security-compliance
- group: auth
  href: https://artifacts.apis.io/zype/security/zype-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zype-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.zype.com
- group: auth
  href: https://artifacts.apis.io/zype/conformance/zype-conformance.yml
  title: ''
  type: Compliance
  url: conformance/zype-conformance.yml
- group: design
  href: https://artifacts.apis.io/zype/conformance/zype-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zype-conformance.yml
- group: auth
  href: https://artifacts.apis.io/zype/security/zype-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zype-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zype/authentication/zype-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zype-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zype/scopes/zype-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zype-scopes.yml
- group: agent
  href: https://artifacts.apis.io/zype/well-known/zype-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zype-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zype/mcp/zype-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zype-mcp.yml
- group: build
  href: https://artifacts.apis.io/zype/mcp/zype-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zype-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/zype/packages/zype-packages.yml
  title: ''
  type: Packages
  url: packages/zype-packages.yml
- group: build
  href: https://artifacts.apis.io/zype/packages/zype-packages.yml
  title: ''
  type: SDKs
  url: packages/zype-packages.yml
- group: agent
  href: https://artifacts.apis.io/zype/llms/zype-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zype-llms.txt
- group: agent
  href: https://artifacts.apis.io/zype/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zype/errors/zype-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zype-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zype/conventions/zype-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zype-conventions.yml
- group: design
  href: https://artifacts.apis.io/zype/data-model/zype-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zype-data-model.yml
- group: design
  href: https://artifacts.apis.io/zype/components/zype-components.yml
  title: ''
  type: Components
  url: components/zype-components.yml
- group: operate
  href: https://artifacts.apis.io/zype/rate-limits/zype-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zype-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zype/finops/zype-finops.yml
  title: ''
  type: FinOps
  url: finops/zype-finops.yml
- group: other
  href: https://artifacts.apis.io/zype/well-known/zype-pointer-verification.yml
  title: ''
  type: PointerVerification
  url: well-known/zype-pointer-verification.yml
- group: commercial
  href: https://artifacts.apis.io/zype/terms/zype-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zype-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zype/compliance/zype-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zype-compliance.yml
created: '2025-02-12'
description: Zype is an API-first video content management and streaming platform used by enterprises and media companies to run OTT apps, FAST and linear channels, and global video distribution. The platform spans a video CMS and CRM, cloud encoding, multi-CDN delivery, AI-assisted metadata, transcription and translation, SSAI advertising and DRM, subscription and transactional monetization, consumer entitlements, TV Everywhere authentication, cloud playout scheduling with XMLTV and platform EPG export, and a no-code app builder for web, mobile and connected TV. Zype publishes fifteen OpenAPI 3.0.1 definitions covering 317 operations, an RFC 8414 OAuth authorization server advertising 148 scopes, and a first-party MCP server. Zype is a Backlight business.
finops:
- has_sources: true
  method: derived
  name: Zype Finops
  primary_unit: subscription
  service_category: ''
  slug: zype-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zype.png
layout: provider
mcp_servers:
- description: First-party Model Context Protocol server that exposes the Zype video platform (videos, transcriptions, playlists, categories, subtitles, analytics, monetization, zobjects and the player) to MCP-speak
  name: Zype MCP Client
  slug: zype-mcp-client
modified: '2026-08-28'
name: Zype
nav: Providers
network: true
overview: 'Zype publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 63 APIs, including Ad Tags API, Adobe API, Apps API, and 60 more. Tagged areas include Video, Streaming, OTT, Video CMS, and FAST.


  The Zype catalog on APIs.io includes 1 Spectral governance ruleset.


  Zype''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 52 more developer resources.'
plans:
- name: Zype Plans Pricing
  plan_count: 7
  slug: zype-plans-pricing
- name: Zype Price Estimates
  plan_count: 0
  slug: zype-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Zype Rate Limits
  slug: zype-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Zype API Rules
  rule_count: 45
  severity_counts:
    error: 28
    hint: 0
    info: 4
    warn: 13
  slug: zype-rules
scopes:
- name: Zype Scopes
  scope_count: 148
  slug: zype-scopes
  summary_line: 148 scopes
score:
  band: strong
  composite: 62.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.63
  coverage:
    artifact_dirs: 34
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 51.6
    developer_ergonomics: 64.5
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 63
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zype/zype-2026-06-20T202013.png
security:
- kind: authentication
  name: Zype Authentication
  slug: zype-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Zype Domain Security
  slug: zype-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zype Vulnerability Disclosure
  slug: zype-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Zype Trust Center
  slug: zype-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: zype-manage-subscriber
  slug: zype-manage-subscriber
  url: https://artifacts.apis.io/zype/skills/zype-manage-subscriber.md
- name: zype-program-fast-channel
  slug: zype-program-fast-channel
  url: https://artifacts.apis.io/zype/skills/zype-program-fast-channel.md
- name: zype-publish-video
  slug: zype-publish-video
  url: https://artifacts.apis.io/zype/skills/zype-publish-video.md
- name: zype-report-analytics
  slug: zype-report-analytics
  url: https://artifacts.apis.io/zype/skills/zype-report-analytics.md
slug: zype
tags:
- Video
- Streaming
- OTT
- Video CMS
- FAST
- Linear TV
- Playout
- Monetization
- Live Streaming
- Analytics
- Media and Entertainment
- DRM
- Advertising
- Encoding
- EPG
website: https://www.zype.com/
---
