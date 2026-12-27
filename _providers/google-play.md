---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 3
  name: Google Play Developer Agentic Access
  operation_count: 189
  slug: google-play-agentic-access
  summary_line: 189 operations · 118 acting · 3 human-in-the-loop
api_count: 34
apis:
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Accesstokens API from Google Play Developer — 2 operation(s) for accesstokens.
  name: Google Play Developer Accesstokens API
  phrasing_intents:
  - id: games.accesstokens.generatePlayGroupingApiToken
    intent: Generate a Play Grouping API token
    question: How do I get a Play Grouping API token for a PGS user?
  - id: games.accesstokens.generateRecallPlayGroupingApiToken
    intent: Generate a Play Grouping API token from a recall session
    question: Can I generate a grouping token from a Recall session ID?
  phrasing_ops: 2
  slug: google-play-accesstokens-api
- baseURL: https://playcustomapp.googleapis.com
  baseurl_source: declared
  description: The Accounts API from Google Play Developer — 1 operation(s) for accounts.
  name: Google Play Developer Accounts API
  phrasing_intents:
  - id: playcustomapp.accounts.customApps.create
    intent: Create a custom app for custom app publishing
    question: How do I publish a custom Android app to my custom app publishing account?
  phrasing_ops: 1
  slug: google-play-accounts-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The AchievementDefinitions API from Google Play Developer — 1 operation(s) for achievementdefinitions.
  name: Google Play Developer Achievement Definitions API
  phrasing_intents:
  - id: games.achievementDefinitions.list
    intent: List achievement definitions
    question: What achievement definitions exist for my game?
  phrasing_ops: 1
  slug: google-play-achievementdefinitions-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Achievements API from Google Play Developer — 6 operation(s) for achievements.
  name: Google Play Developer Achievements API
  phrasing_intents:
  - id: games.achievements.updateMultiple
    intent: Update several achievements at once
    question: How do I update multiple achievements for a player in one request?
  - id: games.achievements.reveal
    intent: Reveal an achievement
    question: How do I show a hidden achievement to the player?
  - id: games.achievements.increment
    intent: Increment an achievement's steps
    question: How do I give a player more steps toward an achievement?
  - id: games.achievements.setStepsAtLeast
    intent: Set an achievement's steps to a minimum
    question: How do I set an achievement's steps to at least a number?
  - id: games.achievements.list
    intent: List a player's achievements
    question: What progress has the current player made on each achievement?
  - id: games.achievements.unlock
    intent: Unlock an achievement
    question: How do I unlock an achievement for the current player?
  phrasing_ops: 6
  slug: google-play-achievements-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Applications API from Google Play Developer — 8 operation(s) for applications.
  name: Google Play Developer Applications API
  phrasing_intents:
  - id: androidpublisher.applications.dataSafety
    intent: Declare an app's data safety labels
    question: How do I declare what data an app collects for its Safety Label?
  - id: androidpublisher.applications.deviceTierConfigs.get
    intent: Get one device tier config
    question: What device groups and tiers are in a particular device tier config?
  - id: androidpublisher.applications.deviceTierConfigs.list
    intent: List device tier configs
    question: Which device tier configs exist for an app?
  - id: androidpublisher.applications.deviceTierConfigs.create
    intent: Create a device tier config
    question: How do I target different app content to specific devices?
  - id: androidpublisher.applications.tracks.releases.list
    intent: List releases on a track
    question: Which app releases are on a given track?
  - id: games.applications.played
    intent: Record that a player is playing
    question: How do I tell Google Play a player is currently playing my game?
  - id: games.applications.getEndPoint
    intent: Get a game service endpoint URL
    question: What URL does a game service endpoint type return?
  - id: games.applications.verify
    intent: Verify a game auth token
    question: Does this auth token belong to a specific game?
  phrasing_ops: 9
  slug: google-play-applications-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Apprecovery API from Google Play Developer — 4 operation(s) for apprecovery.
  name: Google Play Developer Apprecovery API
  phrasing_intents:
  - id: androidpublisher.apprecovery.cancel
    intent: Cancel an app recovery action
    question: How do I stop an app recovery that is already running?
  - id: androidpublisher.apprecovery.addTargeting
    intent: Add targeting to an app recovery
    question: Can I narrow the regions or Android SDKs a recovery applies to?
  - id: androidpublisher.apprecovery.list
    intent: List app recovery actions
    question: Which app recovery actions exist for my app version?
  - id: androidpublisher.apprecovery.create
    intent: Create an app recovery action
    question: How do I create a new app recovery action?
  - id: androidpublisher.apprecovery.deploy
    intent: Deploy an app recovery action
    question: How do I activate a draft app recovery for all users?
  phrasing_ops: 5
  slug: google-play-apprecovery-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Appsigning API from Google Play Developer — 2 operation(s) for appsigning.
  name: Google Play Developer Appsigning API
  phrasing_intents:
  - id: androidpublisher.appsigning.enrollApp
    intent: Enroll an app in Play App Signing with a KMS key
    question: How do I enroll an app in Play App Signing using a self-hosted Google Cloud KMS key?
  - id: androidpublisher.appsigning.rotateAppSigningKey
    intent: Rotate an app's signing key to a new KMS key
    question: How do I rotate an app's signing key to a new self-hosted KMS key?
  phrasing_ops: 2
  slug: google-play-appsigning-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Appstoreappsreview API from Google Play Developer — 6 operation(s) for appstoreappsreview.
  name: Google Play Developer Appstoreappsreview API
  phrasing_intents:
  - id: androidpublisher.appstoreappsreview.updateappstorehostedapppublishstatus
    intent: Change a hosted app's publish state
    question: How do I unpublish an app I host on a third-party store?
  - id: androidpublisher.appstoreappsreview.createappstorehostedapp
    intent: Create an app store hosted app
    question: How do I register a new app hosted on a third-party app store?
  - id: androidpublisher.appstoreappsreview.uploadapk
    intent: Upload an APK for a hosted app
    question: How do I upload an APK for an app hosted on a third-party store?
  - id: androidpublisher.appstoreappsreview.uploadappstoreapppolicydeclarationfile
    intent: Upload a hosted app's policy declaration
    question: How do I upload a privacy policy declaration for an app hosted on a third-party store?
  - id: androidpublisher.appstoreappsreview.uploadimage
    intent: Upload a hosted app's icon or screenshot
    question: How do I upload an icon or screenshot for an app hosted on a third-party store?
  - id: androidpublisher.appstoreappsreview.updateappstorehostedapp
    intent: Update an app store hosted app
    question: How do I update the details of an app I host on a third-party app store?
  phrasing_ops: 6
  slug: google-play-appstoreappsreview-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Appstorecatalog API from Google Play Developer — 2 operation(s) for appstorecatalog.
  name: Google Play Developer Appstorecatalog API
  phrasing_intents:
  - id: androidpublisher.appstorecatalog.recentupdateevents.list
    intent: List recent app update events
    question: What changes have been made to my app recently?
  - id: androidpublisher.appstorecatalog.recentappviews.get
    intent: Get metadata for a recently updated app
    question: What metadata is available for an app that was recently updated?
  phrasing_ops: 2
  slug: google-play-appstorecatalog-api
- baseURL: https://playintegrity.googleapis.com
  baseurl_source: declared
  description: The DeviceRecall API from Google Play Developer — 1 operation(s) for devicerecall.
  name: Google Play Developer Device Recall API
  phrasing_intents:
  - id: playintegrity.deviceRecall.write
    intent: Write device recall bits
    question: How do I set recall bits on a device from a Play Integrity token?
  phrasing_ops: 1
  slug: google-play-devicerecall-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Edits API from Google Play Developer — 18 operation(s) for edits.
  name: Google Play Developer Edits API
  phrasing_intents:
  - id: androidpublisher.edits.insert
    intent: Start an edit for an app
    question: How do I start a new edit for my Android app before uploading a bundle?
  - id: androidpublisher.edits.delete
    intent: Delete an app edit
    question: How do I discard an edit I started but no longer need?
  - id: androidpublisher.edits.get
    intent: Get an app edit
    question: What is the current state of an edit I started for my app?
  - id: androidpublisher.edits.validate
    intent: Validate an app edit
    question: How do I check that my edit is valid before committing it?
  - id: androidpublisher.edits.commit
    intent: Commit an app edit
    question: How do I commit an edit and make its changes live?
  - id: androidpublisher.edits.bundles.list
    intent: List bundles in an edit
    question: Which Android App Bundles are in my current edit?
  - id: androidpublisher.edits.bundles.upload
    intent: Upload a bundle to an edit
    question: How do I upload a new Android App Bundle to an edit?
  - id: androidpublisher.edits.deobfuscationfiles.upload
    intent: Upload a deobfuscation file to an APK
    question: How do I upload a proguard mapping file for an APK in an edit?
  phrasing_ops: 37
  slug: google-play-edits-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Events API from Google Play Developer — 2 operation(s) for events.
  name: Google Play Developer Events API
  phrasing_intents:
  - id: games.events.listDefinitions
    intent: List the event definitions in the game
    question: What event types are defined in my game?
  - id: games.events.record
    intent: Record events for the player
    question: How do I record that a player earned an event?
  - id: games.events.listByPlayer
    intent: List events the player has earned
    question: Which events has the signed-in player earned so far?
  phrasing_ops: 3
  slug: google-play-events-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Externaltransactions API from Google Play Developer — 3 operation(s) for externaltransactions.
  name: Google Play Developer Externaltransactions API
  phrasing_intents:
  - id: androidpublisher.externaltransactions.createexternaltransaction
    intent: Record an external transaction
    question: How do I record a purchase made outside the Google Play billing flow?
  - id: androidpublisher.externaltransactions.refundexternaltransaction
    intent: Refund an external transaction
    question: How do I refund a purchase made outside the Play billing flow?
  - id: androidpublisher.externaltransactions.getexternaltransaction
    intent: Get an external transaction
    question: What are the details of an external transaction I recorded?
  phrasing_ops: 3
  slug: google-play-externaltransactions-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The GameStats API from Google Play Developer — 1 operation(s) for gamestats.
  name: Google Play Developer Game Stats API
  phrasing_intents:
  - id: games.gameStats.batchRecordEvents
    intent: Record a batch of player game events
    question: How do I send several player events in one request?
  phrasing_ops: 1
  slug: google-play-gamestats-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Generatedapks API from Google Play Developer — 2 operation(s) for generatedapks.
  name: Google Play Developer Generatedapks API
  phrasing_intents:
  - id: androidpublisher.generatedapks.list
    intent: List generated APKs for a bundle
    question: Which generated APKs were built from my app bundle?
  - id: androidpublisher.generatedapks.download
    intent: Download a generated APK
    question: How do I download one signed APK generated from my bundle?
  phrasing_ops: 2
  slug: google-play-generatedapks-api
- baseURL: https://playintegrity.googleapis.com
  baseurl_source: declared
  description: The Google Play Integrity API V1 API API from Google Play Developer — 2 operation(s) for google play integrity api v1 api.
  name: Google Play Developer Google Play Integrity API V1 API
  phrasing_intents:
  - id: playintegrity.decodePcIntegrityToken
    intent: Decode a PC integrity token
    question: How do I decode a PC integrity token from a desktop app?
  - id: playintegrity.decodeIntegrityToken
    intent: Decode an integrity token
    question: How do I decode an integrity token from a mobile app?
  phrasing_ops: 2
  slug: google-play-google-play-integrity-api-v1-api-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Grants API from Google Play Developer — 2 operation(s) for grants.
  name: Google Play Developer Grants API
  phrasing_intents:
  - id: androidpublisher.grants.create
    intent: Grant a user access to an app
    question: How do I give a developer account user access to one of my apps in Google Play?
  - id: androidpublisher.grants.patch
    intent: Update a user's app-level permissions
    question: How do I change the permissions a user already has on an app?
  - id: androidpublisher.grants.delete
    intent: Revoke a user's access to an app
    question: Can I remove a user's access to one of my apps?
  phrasing_ops: 3
  slug: google-play-grants-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Inappproducts API from Google Play Developer — 5 operation(s) for inappproducts.
  name: Google Play Developer Inappproducts API
  phrasing_intents:
  - id: androidpublisher.inappproducts.batchUpdate
    intent: Update or insert many in-app products at once
    question: Can I create several in-app products in one request?
  - id: androidpublisher.inappproducts.delete
    intent: Delete an in-app product
    question: How do I remove an in-app product from my app?
  - id: androidpublisher.inappproducts.update
    intent: Update a managed in-app product
    question: How do I change the price or availability of an existing in-app product?
  - id: androidpublisher.inappproducts.get
    intent: Get an in-app product
    question: How do I look up one in-app product by SKU?
  - id: androidpublisher.inappproducts.patch
    intent: Patch a managed in-app product
    question: Can I change just one price on an existing in-app product?
  - id: androidpublisher.inappproducts.insert
    intent: Create a managed in-app product
    question: How do I add a new one-time in-app purchase to my app?
  - id: androidpublisher.inappproducts.list
    intent: List in-app products
    question: Which in-app products does my app have?
  - id: androidpublisher.inappproducts.batchDelete
    intent: Delete many in-app products at once
    question: Can I remove several in-app products in one request?
  phrasing_ops: 9
  slug: google-play-inappproducts-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Internalappsharingartifacts API from Google Play Developer — 2 operation(s) for internalappsharingartifacts.
  name: Google Play Developer Internalappsharingartifacts API
  phrasing_intents:
  - id: androidpublisher.internalappsharingartifacts.uploadbundle
    intent: Upload an app bundle to internal app sharing
    question: How do I share an Android app bundle with internal testers?
  - id: androidpublisher.internalappsharingartifacts.uploadapk
    intent: Upload an APK to internal app sharing
    question: How do I upload an APK for internal app sharing?
  phrasing_ops: 2
  slug: google-play-internalappsharingartifacts-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Leaderboards API from Google Play Developer — 2 operation(s) for leaderboards.
  name: Google Play Developer Leaderboards API
  phrasing_intents:
  - id: games.leaderboards.list
    intent: List leaderboards
    question: What leaderboards exist in my game?
  - id: games.leaderboards.get
    intent: Get a leaderboard
    question: How do I get the metadata for one leaderboard?
  phrasing_ops: 2
  slug: google-play-leaderboards-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Metagame API from Google Play Developer — 2 operation(s) for metagame.
  name: Google Play Developer Metagame API
  phrasing_intents:
  - id: games.metagame.listCategoriesByPlayer
    intent: List a player's metagame categories
    question: How do I see a player's metagame category scores?
  - id: games.metagame.getMetagameConfig
    intent: Get the metagame configuration
    question: What metagame configuration does my app use?
  phrasing_ops: 2
  slug: google-play-metagame-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Monetization API from Google Play Developer — 35 operation(s) for monetization.
  name: Google Play Developer Monetization API
  phrasing_intents:
  - id: androidpublisher.monetization.convertRegionPrices
    intent: Convert a price into local region prices
    question: What would my price be in each region using today's exchange rate?
  - id: androidpublisher.monetization.onetimeproducts.delete
    intent: Delete a one-time product
    question: How do I remove a one-time in-app product I no longer sell?
  - id: androidpublisher.monetization.onetimeproducts.get
    intent: Get a one-time product
    question: What is the price and purchase options of one of my one-time in-app products?
  - id: androidpublisher.monetization.onetimeproducts.patch
    intent: Create or update a one-time product
    question: How do I add a new one-time in-app product to my app?
  - id: androidpublisher.monetization.onetimeproducts.list
    intent: List one-time products
    question: Which one-time in-app products have I created for my app?
  - id: androidpublisher.monetization.onetimeproducts.batchUpdate
    intent: Create or update many one-time products
    question: Can I create or update several one-time products in a single request?
  - id: androidpublisher.monetization.onetimeproducts.batchDelete
    intent: Delete many one-time products
    question: How do I remove several one-time in-app products at once?
  - id: androidpublisher.monetization.onetimeproducts.batchGet
    intent: Get many one-time products
    question: Can I fetch several one-time products by their IDs in one call?
  phrasing_ops: 42
  slug: google-play-monetization-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Orders API from Google Play Developer — 4 operation(s) for orders.
  name: Google Play Developer Orders API
  phrasing_intents:
  - id: androidpublisher.orders.batchget
    intent: Get several orders at once
    question: How do I fetch details for a batch of in-app or subscription orders?
  - id: androidpublisher.orders.reviewrefund
    intent: Review a chargeback refund request
    question: How do I respond to a chargeback request for a refunded order?
  - id: androidpublisher.orders.get
    intent: Get one order's details
    question: How do I look up a single in-app or subscription order?
  - id: androidpublisher.orders.refund
    intent: Refund an order
    question: How do I refund a user's subscription or in-app purchase?
  phrasing_ops: 4
  slug: google-play-orders-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Players API from Google Play Developer — 4 operation(s) for players.
  name: Google Play Developer Players API
  phrasing_intents:
  - id: games.players.list
    intent: List a player's friends
    question: How do I get the list of friends for the signed-in player?
  - id: games.players.getScopedPlayerIds
    intent: Get scoped player identifiers
    question: How do I get the scoped player IDs for the signed-in user?
  - id: games.players.getMultipleApplicationPlayerIds
    intent: Get player IDs across several games
    question: How do I get my player ID in each of several games by the same developer?
  - id: games.players.get
    intent: Get a player's profile
    question: How do I look up a player's profile by ID?
  phrasing_ops: 4
  slug: google-play-players-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Purchases API from Google Play Developer — 12 operation(s) for purchases.
  name: Google Play Developer Purchases API
  phrasing_intents:
  - id: androidpublisher.purchases.products.acknowledge
    intent: Acknowledge an in-app purchase
    question: How do I acknowledge an in-app purchase so I can deliver the product?
  - id: androidpublisher.purchases.products.consume
    intent: Consume an in-app purchase
    question: How do I consume an in-app purchase so it can be bought again?
  - id: androidpublisher.purchases.products.get
    intent: Check an in-app purchase's status
    question: Has a given in-app purchase been consumed?
  - id: androidpublisher.purchases.voidedpurchases.list
    intent: List refunded or charged-back purchases
    question: Which in-app purchases were refunded or charged back?
  - id: androidpublisher.purchases.productsv2.getproductpurchasev2
    intent: Check an in-app purchase (v2)
    question: How do I check an in-app purchase with the v2 endpoint?
  - id: androidpublisher.purchases.subscriptions.acknowledge
    intent: Acknowledge a subscription purchase
    question: How do I acknowledge a subscription purchase so I can grant access?
  - id: androidpublisher.purchases.subscriptions.defer
    intent: Defer a subscription purchase (legacy)
    question: Can I defer a subscription purchase until a future date with the legacy endpoint?
  - id: androidpublisher.purchases.subscriptions.cancel
    intent: Cancel a subscription purchase (legacy)
    question: Can I cancel a subscription purchase with the legacy endpoint?
  phrasing_ops: 12
  slug: google-play-purchases-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Recall API from Google Play Developer — 6 operation(s) for recall.
  name: Google Play Developer Recall API
  phrasing_intents:
  - id: games.recall.resetPersona
    intent: Reset a persona's recall tokens
    question: How do I unlink every in-game account from a persona's recall?
  - id: games.recall.linkPersona
    intent: Link a persona to a player via recall
    question: How do I connect a Google Play Games player to an in-game account with recall?
  - id: games.recall.retrieveTokens
    intent: List a player's recall tokens
    question: Which in-game accounts is a player linked to via recall?
  - id: games.recall.unlinkPersona
    intent: Unlink a persona from a player via recall
    question: How do I unlink an in-game account from a player's recall?
  - id: games.recall.lastTokenFromAllDeveloperGames
    intent: Get the last recall token across all games
    question: What was the most recent recall token a player had across all my games?
  - id: games.recall.gamesPlayerTokens
    intent: List a player's recall tokens per game
    question: Which in-game account is a player linked to in each of my games?
  phrasing_ops: 6
  slug: google-play-recall-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Reviews API from Google Play Developer — 3 operation(s) for reviews.
  name: Google Play Developer Reviews API
  phrasing_intents:
  - id: androidpublisher.reviews.list
    intent: List an app's reviews
    question: What reviews have users left for my app?
  - id: androidpublisher.reviews.get
    intent: Get one app review
    question: What does a specific user review say about my app?
  - id: androidpublisher.reviews.reply
    intent: Reply to an app review
    question: How do I respond to a negative review from a user?
  phrasing_ops: 3
  slug: google-play-reviews-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Revisions API from Google Play Developer — 1 operation(s) for revisions.
  name: Google Play Developer Revisions API
  phrasing_intents:
  - id: games.revisions.check
    intent: Check whether the client SDK is out of date
    question: Is my client SDK out of date?
  phrasing_ops: 1
  slug: google-play-revisions-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Scores API from Google Play Developer — 5 operation(s) for scores.
  name: Google Play Developer Scores API
  phrasing_intents:
  - id: games.scores.listWindow
    intent: List scores around a player's score
    question: How do I see the scores on a leaderboard around my own?
  - id: games.scores.submit
    intent: Submit a single score to a leaderboard
    question: How do I post my score to a leaderboard?
  - id: games.scores.submitMultiple
    intent: Submit several scores to leaderboards
    question: Can I submit scores for multiple leaderboards in one request?
  - id: games.scores.get
    intent: Get a player's leaderboard scores
    question: Where does my score rank on a leaderboard?
  - id: games.scores.list
    intent: List a leaderboard's top scores
    question: How do I get the top scores on a leaderboard?
  phrasing_ops: 5
  slug: google-play-scores-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Snapshots API from Google Play Developer — 2 operation(s) for snapshots.
  name: Google Play Developer Snapshots API
  phrasing_intents:
  - id: games.snapshots.get
    intent: Get a snapshot's metadata
    question: How do I read the metadata of one saved game snapshot?
  - id: games.snapshots.list
    intent: List a player's saved game snapshots
    question: Which saved game snapshots has a player created in my game?
  phrasing_ops: 2
  slug: google-play-snapshots-api
- baseURL: https://games.googleapis.com
  baseurl_source: declared
  description: The Stats API from Google Play Developer — 1 operation(s) for stats.
  name: Google Play Developer Stats API
  phrasing_intents:
  - id: games.stats.get
    intent: Get engagement and spend stats
    question: How engaged are players in my game and how much have they spent?
  phrasing_ops: 1
  slug: google-play-stats-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Systemapks API from Google Play Developer — 3 operation(s) for systemapks.
  name: Google Play Developer Systemapks API
  phrasing_intents:
  - id: androidpublisher.systemapks.variants.get
    intent: Get a system APK variant
    question: How do I fetch one system APK variant I already created?
  - id: androidpublisher.systemapks.variants.list
    intent: List system APK variants
    question: Which system APK variants have I created for an app version?
  - id: androidpublisher.systemapks.variants.create
    intent: Create a system APK variant
    question: How do I generate a system APK from an uploaded app bundle?
  - id: androidpublisher.systemapks.variants.download
    intent: Download a system APK variant
    question: How do I download a system APK variant I already created?
  phrasing_ops: 4
  slug: google-play-systemapks-api
- baseURL: https://androidpublisher.googleapis.com
  baseurl_source: declared
  description: The Users API from Google Play Developer — 2 operation(s) for users.
  name: Google Play Developer Users API
  phrasing_intents:
  - id: androidpublisher.users.delete
    intent: Remove a user's access to a developer account
    question: How do I revoke a developer account user's access?
  - id: androidpublisher.users.patch
    intent: Change a user's access to a developer account
    question: How do I change the permissions a developer account user has?
  - id: androidpublisher.users.list
    intent: List users with access to a developer account
    question: Who has access to my Play developer account?
  - id: androidpublisher.users.create
    intent: Grant a user access to a developer account
    question: How do I add a new user to my developer account?
  phrasing_ops: 4
  slug: google-play-users-api
artifact_total: 46
collections:
- collection_type: open
  name: Google Play Developer Androidpublisher API
  slug: open-google-play-androidpublisher-api
- collection_type: open
  name: Google Play Developer API
  slug: open-openapi
common:
- group: other
  href: https://artifacts.apis.io/google-play/capabilities/google-play-capability-edges.yml
  title: Google Play Developer Business Capability Map
  type: CapabilityMap
  url: capabilities/google-play-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-play/rules/google-play-rules.yml
  title: ''
  type: Spectral
  url: rules/google-play-rules.yml
- group: design
  href: https://artifacts.apis.io/google-play/rules/google-play-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-play-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-play/json-ld/google-play-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-play-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-play/vocabulary/google-play-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-play-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-play/data-model/google-play-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-play-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-play/conventions/google-play-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-play-conventions.yml
- group: start
  href: https://artifacts.apis.io/google-play/sandbox/google-play-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-play-sandbox.yml
- group: design
  href: https://artifacts.apis.io/google-play/errors/google-play-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-play-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-play/conformance/google-play-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-play-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-play/llms/google-play-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-play-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-play/well-known/google-play-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-play-security.txt
- group: agent
  href: https://artifacts.apis.io/google-play/well-known/google-play-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-play-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-play/hosts/google-play-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-play-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-play/integrations/google-play-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-play-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-play/packages/google-play-packages.yml
  title: ''
  type: SDKs
  url: packages/google-play-packages.yml
- group: build
  href: https://artifacts.apis.io/google-play/packages/google-play-packages.yml
  title: ''
  type: Packages
  url: packages/google-play-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-1105075889:1794453672093101
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: operate
  href: https://artifacts.apis.io/google-play/rate-limits/google-play-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-play-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-play/finops/google-play-finops.yml
  title: ''
  type: FinOps
  url: finops/google-play-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-play/agentic-access/google-play-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-play-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-play/security/google-play-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-play-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-play/security/google-play-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-play-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-play/authentication/google-play-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-play-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-play/scopes/google-play-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-play-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/google
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/google-play
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/android-publisher
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/android-publisher/api-ref/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/android-publisher/getting_started
- group: design
  href: https://artifacts.apis.io/google-play/json-ld/json-ld.yml
  title: ''
  type: JSONLD
  url: json-ld/json-ld.yml
created: '2026-03-13'
description: The Google Play Developer API allows developers to perform publishing and app-management tasks for Android applications. It includes the Publishing API for uploading and distributing apps, and the Subscriptions and In-App Purchases API for managing in-app products, subscriptions, and purchase verification.
finops:
- has_sources: false
  method: generated
  name: Google Play Developer Finops
  primary_unit: request
  service_category: API
  slug: google-play-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-play.png
jsonld:
- class_count: 120
  name: Google Play Context
  property_count: 262
  slug: google-play-context
layout: provider
modified: '2026-05-19'
name: Google Play Developer
nav: Providers
network: true
overview: 'Google Play Developer publishes 34 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Accesstokens API, Accounts API, Achievement Definitions API, and 30 more. Tagged areas include Android, Application, Google Play, In-App Purchases, and Mobile.


  The Google Play Developer catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Play Developer''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, and 31 more developer resources.'
plans:
- name: Google Play Developer Plans Pricing
  plan_count: 0
  slug: google-play-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 7
  name: Google Play Developer Rate Limits
  slug: google-play-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Play Developer — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-play-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Google Play Developer API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: google-play-rules
scopes:
- name: Google Play Developer Scopes
  scope_count: 1
  slug: google-play-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.1
  coverage:
    artifact_dirs: 34
    catalog_earned: 74.2
    catalog_earned_first_party: 12.0
    catalog_gap: 40.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 62.8
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 54.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-play/google-play-2026-06-20T182225.png
security:
- kind: authentication
  name: Google Play Developer Authentication
  slug: google-play-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Play Developer Domain Security
  slug: google-play-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Play Developer Vulnerability Disclosure
  slug: google-play-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-play
tags:
- Android
- Application
- Google Play
- In-App Purchases
- Mobile
- Publishing
- Subscription
website: https://www.google.com/
---
