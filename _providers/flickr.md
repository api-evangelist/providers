---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Flickr Agentic Access
  operation_count: 78
  slug: flickr-agentic-access
  summary_line: 78 operations · 8 acting
api_count: 2
apis:
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Recent activity on the calling user's photos and contacts
  name: Flickr Activity API
  phrasing_intents:
  - id: activityUserPhotos
    intent: Get recent activity on my photos
    question: What has been happening on my own photos recently?
  phrasing_ops: 1
  slug: flickr-activity-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: OAuth 1.0a token exchange
  name: Flickr Auth API
  phrasing_intents:
  - id: authOauthCheckToken
    intent: Check an OAuth token
    question: Which user and permissions does a given OAuth token belong to?
  phrasing_ops: 1
  slug: flickr-auth-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Configured blogs and posting to them
  name: Flickr Blogs API
  phrasing_intents:
  - id: blogsGetList
    intent: List configured blogging services
    question: Which blogging services have I configured on Flickr?
  phrasing_ops: 1
  slug: flickr-blogs-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Camera brand and model metadata
  name: Flickr Cameras API
  phrasing_intents:
  - id: camerasGetBrands
    intent: List camera brands
    question: Which camera brands are supported in the Flickr camera taxonomy?
  - id: camerasGetBrandModels
    intent: List camera models for a brand
    question: What camera models exist for a given brand?
  phrasing_ops: 2
  slug: flickr-cameras-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Hierarchical collections of photosets
  name: Flickr Collections API
  phrasing_intents:
  - id: collectionsGetTree
    intent: Get a user's collection tree
    question: How do I see all of a user's collections and sub-collections?
  phrasing_ops: 1
  slug: flickr-collections-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Flickr Commons institutions
  name: Flickr Commons API
  phrasing_intents:
  - id: commonsGetInstitutions
    intent: List institutions in Flickr Commons
    question: Which museums and archives participate in Flickr Commons?
  phrasing_ops: 1
  slug: flickr-commons-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Calling user's contacts and recent contact activity
  name: Flickr Contacts API
  phrasing_intents:
  - id: contactsGetList
    intent: List my Flickr contacts
    question: Who have I set as family contacts on Flickr?
  phrasing_ops: 1
  slug: flickr-contacts-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Photos a user has marked as favorites
  name: Flickr Favorites API
  phrasing_intents:
  - id: favoritesGetList
    intent: List my favorite photos
    question: Which photos have I marked as favorites?
  - id: favoritesAdd
    intent: Mark a photo as a favorite
    question: How do I mark a photo as a favorite?
  phrasing_ops: 2
  slug: flickr-favorites-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Curated, themed galleries of photos
  name: Flickr Galleries API
  phrasing_intents:
  - id: galleriesGetList
    intent: List a user's galleries
    question: Which galleries has a user created?
  - id: galleriesGetPhotos
    intent: List the photos in a gallery
    question: What photos are in a particular gallery?
  phrasing_ops: 2
  slug: flickr-galleries-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Group metadata, membership, and pool management
  name: Flickr Groups API
  phrasing_intents:
  - id: groupsGetInfo
    intent: Get information about a group
    question: What are the details of a Flickr group?
  - id: groupsSearch
    intent: Search Flickr groups by keyword
    question: Which Flickr groups exist about a given topic?
  - id: groupsPoolsGetPhotos
    intent: List photos in a group's pool
    question: What photos are in a group's pool?
  phrasing_ops: 3
  slug: flickr-groups-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Group discussion topics and replies
  name: Flickr Groups Discuss API
  phrasing_intents:
  - id: groupsDiscussTopicsGetList
    intent: List discussion topics in a group
    question: What discussion topics are being talked about in a Flickr group?
  - id: groupsDiscussRepliesGetList
    intent: List replies to a discussion topic
    question: How do I read the replies in a group discussion thread?
  phrasing_ops: 2
  slug: flickr-groups-discuss-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: The day's most interesting photos
  name: Flickr Interestingness API
  phrasing_intents:
  - id: interestingnessGetList
    intent: List the most interesting photos
    question: What were the most interesting photos on Flickr on a given day?
  phrasing_ops: 1
  slug: flickr-interestingness-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Namespace, predicate, and value lookups for machine tags
  name: Flickr Machine Tags API
  phrasing_intents:
  - id: machinetagsGetNamespaces
    intent: List machine tag namespaces
    question: Which machine tag namespaces exist on Flickr?
  phrasing_ops: 1
  slug: flickr-machine-tags-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: The Flickr Panda firehose of "interesting" photos
  name: Flickr Panda API
  phrasing_intents:
  - id: pandaGetList
    intent: List Panda firehose feeds
    question: Which Panda firehose feeds are available?
  - id: pandaGetPhotos
    intent: Get photos from a Panda feed
    question: How do I get the photos from a Panda firehose feed?
  phrasing_ops: 2
  slug: flickr-panda-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: People (users), their info, public photos, and groups
  name: Flickr People API
  phrasing_intents:
  - id: peopleGetInfo
    intent: Get information about a Flickr user
    question: What does Flickr know about a particular user?
  - id: peopleGetPhotos
    intent: List a user's photos
    question: What photos has a Flickr user uploaded to their photostream?
  - id: peopleFindByEmail
    intent: Find a Flickr user by email
    question: How do I find a Flickr user's account from their email address?
  phrasing_ops: 3
  slug: flickr-people-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Core photo metadata, search, comments, and lifecycle
  name: Flickr Photos API
  phrasing_intents:
  - id: photosSearch
    intent: Search public photos
    question: How do I find public photos matching a keyword or tag?
  - id: photosGetInfo
    intent: Get details for one photo
    question: Who uploaded a particular photo and when was it taken?
  - id: photosGetSizes
    intent: List sizes available for a photo
    question: What image sizes are available for a photo?
  - id: photosGetExif
    intent: Get EXIF data for a photo
    question: What EXIF, GPS or TIFF data is stored on a photo?
  - id: photosGetRecent
    intent: List recent public photos
    question: What are the most recently uploaded public photos?
  phrasing_ops: 5
  slug: flickr-photos-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Geotagging photos with latitude/longitude
  name: Flickr Photos Geo API
  phrasing_intents:
  - id: photosGeoSetLocation
    intent: Set a photo's location
    question: How do I set the latitude and longitude on a photo?
  phrasing_ops: 1
  slug: flickr-photos-geo-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: License catalog and per-photo license assignment
  name: Flickr Photos Licenses API
  phrasing_intents:
  - id: photosLicensesGetInfo
    intent: List available photo licenses
    question: Which Creative Commons licenses can I choose from for my photos?
  - id: photosLicensesSetLicense
    intent: Set a license on a photo
    question: How do I change the license on a photo?
  phrasing_ops: 2
  slug: flickr-photos-licenses-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Notes drawn on photos
  name: Flickr Photos Notes API
  phrasing_intents:
  - id: photosNotesAdd
    intent: Add a note to a photo
    question: How do I annotate a specific area of a photo with text?
  phrasing_ops: 1
  slug: flickr-photos-notes-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Rotate photos server-side
  name: Flickr Photos Transform API
  phrasing_intents:
  - id: photosTransformRotate
    intent: Rotate a photo
    question: How do I rotate a photo 90 degrees?
  phrasing_ops: 1
  slug: flickr-photos-transform-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Asynchronous upload status polling
  name: Flickr Photos Upload API
  phrasing_intents:
  - id: photosUploadCheckTickets
    intent: Check async upload tickets
    question: How do I check whether my asynchronous photo uploads have finished?
  - id: photosUpload
    intent: Upload a photo or video
    question: How do I upload a photo or video to Flickr?
  phrasing_ops: 2
  slug: flickr-photos-upload-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Photo albums (photosets)
  name: Flickr Photosets API
  phrasing_intents:
  - id: photosetsGetList
    intent: List a user's photosets
    question: Which photo albums does a Flickr user have?
  - id: photosetsGetPhotos
    intent: List the photos in a photoset
    question: What pictures are in a particular album?
  - id: photosetsCreate
    intent: Create a new photoset
    question: How do I create a new photo album?
  phrasing_ops: 3
  slug: flickr-photosets-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Place IDs, hierarchies, and resolution
  name: Flickr Places API
  phrasing_intents:
  - id: placesFind
    intent: Find a place by text query
    question: How do I find a place by name, like a city or landmark?
  - id: placesFindByLatLon
    intent: Find the place enclosing a latitude and longitude
    question: How do I turn a latitude and longitude into a place name?
  phrasing_ops: 2
  slug: flickr-places-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Calling user's posting preferences
  name: Flickr Prefs API
  phrasing_intents:
  - id: prefsGetPrivacy
    intent: Get the default privacy preference
    question: What default privacy level does the signed-in user have set?
  phrasing_ops: 1
  slug: flickr-prefs-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: User profile fields
  name: Flickr Profile API
  phrasing_intents:
  - id: profileGetProfile
    intent: Get a user's public profile
    question: What public profile fields are available for a Flickr user?
  phrasing_ops: 1
  slug: flickr-profile-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: The Public API from Flickr — 25 operation(s) for public.
  name: Flickr Public API
  phrasing_intents:
  - id: getFavoritesByPersonID
    intent: List a user's favorite photos
    question: Which photos has a Flickr user favorited?
  - id: getMediaByPersonID
    intent: List a user's photostream photos
    question: What photos has a user uploaded to their photostream?
  - id: getAlbumsByPersonID
    intent: List a user's photo albums
    question: What albums does a user have?
  - id: getFavoritesContextByID
    intent: Navigate favorites around a photo
    question: Which photos come before and after a given photo in a user's favorites?
  - id: getGroupByID
    intent: Get information about a group
    question: What are the details of a Flickr group?
  - id: getGroupPhotosByID
    intent: List photos in a group pool
    question: Which photos are in a group's photo pool?
  - id: getGroupDiscussionsByID
    intent: List discussion topics in a group
    question: What discussion topics exist in a group?
  - id: getGroupTopicRepliesByID
    intent: Get a reply to a group discussion topic
    question: What did someone reply in a group discussion topic?
  phrasing_ops: 25
  slug: flickr-public-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: PubSubHubbub push subscriptions
  name: Flickr Push API
  phrasing_intents:
  - id: pushGetTopics
    intent: List push subscription topics
    question: Which PubSubHubbub topics can I subscribe to for Flickr push notifications?
  phrasing_ops: 1
  slug: flickr-push-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Programmatic discovery of available API methods
  name: Flickr Reflection API
  phrasing_intents:
  - id: invokeFlickrMethod
    intent: Call any Flickr API method
    question: How do I call a Flickr method like photos.search through the reflection endpoint?
  - id: reflectionGetMethods
    intent: List all Flickr API methods
    question: Which Flickr API methods are available to my app?
  - id: reflectionGetMethodInfo
    intent: Get details of one Flickr method
    question: What arguments and errors does a specific Flickr method take?
  phrasing_ops: 3
  slug: flickr-reflection-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: View counts and referrers for photos/photosets/collections
  name: Flickr Stats API
  phrasing_intents:
  - id: statsGetPhotoStats
    intent: Get a photo's view count for a date
    question: How many views did a photo get on a specific day?
  phrasing_ops: 1
  slug: flickr-stats-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Tag clusters, hot lists, and tag-based lookups
  name: Flickr Tags API
  phrasing_intents:
  - id: tagsGetHotList
    intent: List currently hot tags
    question: What tags are trending right now?
  - id: tagsGetClusters
    intent: Get related tag clusters
    question: Which tags are related to a given tag?
  phrasing_ops: 2
  slug: flickr-tags-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Echo, login, and null test methods
  name: Flickr Test API
  phrasing_intents:
  - id: testEcho
    intent: Test API connectivity and authentication
    question: How do I check that my API key works?
  - id: testLogin
    intent: Check the authenticated user
    question: Who am I authenticated as?
  phrasing_ops: 2
  slug: flickr-test-api
- baseURL: https://api.flickr.com/services
  baseurl_source: declared
  description: Look up Flickr URLs by user, group, gallery
  name: Flickr URLs API
  phrasing_intents:
  - id: urlsLookupUser
    intent: Find a user's NSID from their URL
    question: How do I get a user's NSID from their Flickr profile URL?
  phrasing_ops: 1
  slug: flickr-urls-api
artifact_total: 312
collections:
- collection_type: postman
  name: Flickr Activity API
  slug: postman-flickr-activity-api
- collection_type: postman
  name: Flickr Activity Auth API
  slug: postman-flickr-auth-api
- collection_type: postman
  name: Flickr Activity Blogs API
  slug: postman-flickr-blogs-api
- collection_type: postman
  name: Flickr Activity Cameras API
  slug: postman-flickr-cameras-api
- collection_type: postman
  name: Flickr Activity Collections API
  slug: postman-flickr-collections-api
- collection_type: postman
  name: Flickr Activity Commons API
  slug: postman-flickr-commons-api
- collection_type: postman
  name: Flickr Activity Contacts API
  slug: postman-flickr-contacts-api
- collection_type: postman
  name: Flickr Activity Favorites API
  slug: postman-flickr-favorites-api
- collection_type: postman
  name: Flickr Activity Galleries API
  slug: postman-flickr-galleries-api
- collection_type: postman
  name: Flickr Activity Groups API
  slug: postman-flickr-groups-api
- collection_type: postman
  name: Flickr Activity Groups Discuss API
  slug: postman-flickr-groups-discuss-api
- collection_type: postman
  name: Flickr Activity Interestingness API
  slug: postman-flickr-interestingness-api
- collection_type: postman
  name: Flickr Activity Machine Tags API
  slug: postman-flickr-machine-tags-api
- collection_type: postman
  name: Flickr Activity Panda API
  slug: postman-flickr-panda-api
- collection_type: postman
  name: Flickr Activity People API
  slug: postman-flickr-people-api
- collection_type: postman
  name: Flickr Activity Photos API
  slug: postman-flickr-photos-api
- collection_type: postman
  name: Flickr Activity Photos Geo API
  slug: postman-flickr-photos-geo-api
- collection_type: postman
  name: Flickr Activity Photos Licenses API
  slug: postman-flickr-photos-licenses-api
- collection_type: postman
  name: Flickr Activity Photos Notes API
  slug: postman-flickr-photos-notes-api
- collection_type: postman
  name: Flickr Activity Photos Transform API
  slug: postman-flickr-photos-transform-api
- collection_type: postman
  name: Flickr Activity Photos Upload API
  slug: postman-flickr-photos-upload-api
- collection_type: postman
  name: Flickr Activity Photosets API
  slug: postman-flickr-photosets-api
- collection_type: postman
  name: Flickr Activity Places API
  slug: postman-flickr-places-api
- collection_type: postman
  name: Flickr Activity Prefs API
  slug: postman-flickr-prefs-api
- collection_type: postman
  name: Flickr Activity Profile API
  slug: postman-flickr-profile-api
- collection_type: postman
  name: Flickr Activity Public API
  slug: postman-flickr-public-api
- collection_type: postman
  name: Flickr Activity Push API
  slug: postman-flickr-push-api
- collection_type: postman
  name: Flickr Activity Reflection API
  slug: postman-flickr-reflection-api
- collection_type: postman
  name: Flickr Activity Stats API
  slug: postman-flickr-stats-api
- collection_type: postman
  name: Flickr Activity Tags API
  slug: postman-flickr-tags-api
- collection_type: postman
  name: Flickr Activity Test API
  slug: postman-flickr-test-api
- collection_type: postman
  name: Flickr Activity URLs API
  slug: postman-flickr-urls-api
- collection_type: open
  name: Flickr Activity API
  slug: open-flickr-activity-api
- collection_type: open
  name: Flickr Activity Auth API
  slug: open-flickr-auth-api
- collection_type: open
  name: Flickr Activity Blogs API
  slug: open-flickr-blogs-api
- collection_type: open
  name: Flickr Activity Cameras API
  slug: open-flickr-cameras-api
- collection_type: open
  name: Flickr Activity Collections API
  slug: open-flickr-collections-api
- collection_type: open
  name: Flickr Activity Commons API
  slug: open-flickr-commons-api
- collection_type: open
  name: Flickr Activity Contacts API
  slug: open-flickr-contacts-api
- collection_type: open
  name: Flickr Activity Favorites API
  slug: open-flickr-favorites-api
- collection_type: open
  name: Flickr Activity Galleries API
  slug: open-flickr-galleries-api
- collection_type: open
  name: Flickr Activity Groups API
  slug: open-flickr-groups-api
- collection_type: open
  name: Flickr Activity Groups Discuss API
  slug: open-flickr-groups-discuss-api
- collection_type: open
  name: Flickr Activity Interestingness API
  slug: open-flickr-interestingness-api
- collection_type: open
  name: Flickr Activity Machine Tags API
  slug: open-flickr-machine-tags-api
- collection_type: open
  name: Flickr Activity Panda API
  slug: open-flickr-panda-api
- collection_type: open
  name: Flickr Activity People API
  slug: open-flickr-people-api
- collection_type: open
  name: Flickr Activity Photos API
  slug: open-flickr-photos-api
- collection_type: open
  name: Flickr Activity Photos Geo API
  slug: open-flickr-photos-geo-api
- collection_type: open
  name: Flickr Activity Photos Licenses API
  slug: open-flickr-photos-licenses-api
- collection_type: open
  name: Flickr Activity Photos Notes API
  slug: open-flickr-photos-notes-api
- collection_type: open
  name: Flickr Activity Photos Transform API
  slug: open-flickr-photos-transform-api
- collection_type: open
  name: Flickr Activity Photos Upload API
  slug: open-flickr-photos-upload-api
- collection_type: open
  name: Flickr Activity Photosets API
  slug: open-flickr-photosets-api
- collection_type: open
  name: Flickr Activity Places API
  slug: open-flickr-places-api
- collection_type: open
  name: Flickr Activity Prefs API
  slug: open-flickr-prefs-api
- collection_type: open
  name: Flickr Activity Profile API
  slug: open-flickr-profile-api
- collection_type: open
  name: Flickr Activity Public API
  slug: open-flickr-public-api
- collection_type: open
  name: Flickr Activity Push API
  slug: open-flickr-push-api
- collection_type: open
  name: Flickr Activity Reflection API
  slug: open-flickr-reflection-api
- collection_type: open
  name: Flickr Activity Stats API
  slug: open-flickr-stats-api
- collection_type: open
  name: Flickr Activity Tags API
  slug: open-flickr-tags-api
- collection_type: open
  name: Flickr Activity Test API
  slug: open-flickr-test-api
- collection_type: open
  name: Flickr Activity URLs API
  slug: open-flickr-urls-api
- collection_type: open
  name: Flickr API
  slug: open-flickr
common:
- group: agent
  href: https://artifacts.apis.io/flickr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flickr/rules/flickr-rules.yml
  title: ''
  type: Spectral
  url: rules/flickr-rules.yml
- group: design
  href: https://artifacts.apis.io/flickr/rules/flickr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/flickr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/flickr/data-model/flickr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flickr-data-model.yml
- group: auth
  href: https://artifacts.apis.io/flickr/security/flickr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flickr-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/flickr/errors/flickr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flickr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flickr/conformance/flickr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flickr-conformance.yml
- group: other
  href: https://artifacts.apis.io/flickr/overlays/flickr-activity-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flickr-activity-api-phrasing-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/flickr/well-known/flickr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flickr-security.txt
- group: auth
  href: https://artifacts.apis.io/flickr/well-known/flickr-flickr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flickr-flickr-security.txt
- group: agent
  href: https://artifacts.apis.io/flickr/well-known/flickr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flickr-well-known.yml
- group: other
  href: https://artifacts.apis.io/flickr/hosts/flickr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flickr-hosts.yml
- group: build
  href: https://artifacts.apis.io/flickr/integrations/flickr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flickr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flickr/vendors/flickr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flickr-vendors.yml
- group: build
  href: https://artifacts.apis.io/flickr/packages/flickr-packages.yml
  title: ''
  type: Packages
  url: packages/flickr-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.flickr.com/signin
- group: other
  href: https://artifacts.apis.io/flickr/capabilities/flickr-capability-edges.yml
  title: Flickr Business Capability Map
  type: CapabilityMap
  url: capabilities/flickr-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/flickr/flickr-api-swagger/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/flickr/flickr-api-swagger/blob/master/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/flickr/overview
- group: agent
  href: https://artifacts.apis.io/flickr/agentic-access/flickr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flickr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flickr/security/flickr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flickr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flickr/security/flickr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flickr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flickr/authentication/flickr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flickr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flickr/scopes/flickr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flickr-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.flickr.com/
- group: start
  title: ''
  type: Portal
  url: https://www.flickr.com/services/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flickr.com/services/developer/
- group: start
  title: ''
  type: Signup
  url: https://www.flickr.com/services/apps/create/apply/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flickr.com/services/api/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flickr.com/help/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flickr.com/services/api/misc.api_keys.html
- group: company
  title: ''
  type: Blog
  url: https://blog.flickr.net/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.flickr.com/services/developer/changelog/
- group: operate
  title: ''
  type: FAQ
  url: https://flickrhelp.com/
- group: operate
  title: ''
  type: Support
  url: https://flickrhelp.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.flickr.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flickr
- group: build
  title: Flickr API Swagger
  type: GitHubRepository
  url: https://github.com/flickr/flickr-api-swagger
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: design
  href: https://artifacts.apis.io/flickr/rules/flickr-rules.yml
  title: ''
  type: SpectralRules
  url: rules/flickr-rules.yml
- group: design
  href: https://artifacts.apis.io/flickr/vocabulary/flickr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flickr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flickr/json-ld/flickr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flickr-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/flickr/plans/flickr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flickr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flickr/rate-limits/flickr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flickr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flickr/finops/flickr-finops.yml
  title: ''
  type: FinOps
  url: finops/flickr-finops.yml
- group: commercial
  href: https://artifacts.apis.io/flickr/terms/flickr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flickr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flickr/privacy/flickr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flickr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flickr/eligibility/flickr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flickr-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flickr/data-license/flickr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flickr-data-license.yml
created: '2026-05-28'
description: Flickr is the long-running photo, group, people, place, tag, gallery, photoset, and Commons platform now owned by SmugMug. Its REST-like API dispatches every operation through a single endpoint (https://api.flickr.com/services/rest?method=flickr.{namespace}.{method}), spanning ~250 methods across 30 namespaces — covering activity, auth, blogs, cameras, collections, commons, contacts, favorites, galleries, groups, group discussions, interestingness, machine tags, panda, people, photos (plus photos.geo / photos.licenses / photos.notes / photos.transform / photos.upload), photosets, places, prefs, profile, push, reflection, stats, tags, test, and URLs. Authentication is API key + OAuth 1.0a (HMAC-SHA1). Commercial use requires a permission-granted commercial key.
examples:
- key_count: 7
  name: Flickr Activity Item Example
  slug: flickr-activity-item-example
- key_count: 4
  name: Flickr Activity List Example
  slug: flickr-activity-list-example
- key_count: 4
  name: Flickr Blog Example
  slug: flickr-blog-example
- key_count: 1
  name: Flickr Blog List Example
  slug: flickr-blog-list-example
- key_count: 2
  name: Flickr Brand Example
  slug: flickr-brand-example
- key_count: 1
  name: Flickr Brand List Example
  slug: flickr-brand-list-example
- key_count: 3
  name: Flickr Camera Example
  slug: flickr-camera-example
- key_count: 1
  name: Flickr Camera List Example
  slug: flickr-camera-list-example
- key_count: 5
  name: Flickr Collection Example
  slug: flickr-collection-example
- key_count: 1
  name: Flickr Collection Tree Example
  slug: flickr-collection-tree-example
- key_count: 7
  name: Flickr Contact Example
  slug: flickr-contact-example
- key_count: 4
  name: Flickr Contact List Example
  slug: flickr-contact-list-example
- key_count: 0
  name: Flickr Echo Response Example
  slug: flickr-echo-response-example
- key_count: 5
  name: Flickr Exif Example
  slug: flickr-exif-example
- key_count: 1
  name: Flickr Exif List Example
  slug: flickr-exif-list-example
- key_count: 6
  name: Flickr Gallery Example
  slug: flickr-gallery-example
- key_count: 4
  name: Flickr Gallery List Example
  slug: flickr-gallery-list-example
- key_count: 6
  name: Flickr Group Example
  slug: flickr-group-example
- key_count: 4
  name: Flickr Group List Example
  slug: flickr-group-list-example
- key_count: 3
  name: Flickr Institution Example
  slug: flickr-institution-example
- key_count: 1
  name: Flickr Institution List Example
  slug: flickr-institution-list-example
- key_count: 3
  name: Flickr License Example
  slug: flickr-license-example
- key_count: 1
  name: Flickr License List Example
  slug: flickr-license-list-example
- key_count: 1
  name: Flickr Login Info Example
  slug: flickr-login-info-example
- key_count: 3
  name: Flickr Machine Tag Namespace Example
  slug: flickr-machine-tag-namespace-example
- key_count: 4
  name: Flickr Machine Tag Namespace List Example
  slug: flickr-machine-tag-namespace-list-example
- key_count: 3
  name: Flickr Method Info Example
  slug: flickr-method-info-example
- key_count: 1
  name: Flickr Method List Example
  slug: flickr-method-list-example
- key_count: 7
  name: Flickr Note Example
  slug: flickr-note-example
- key_count: 1
  name: Flickr Oauth Credentials Example
  slug: flickr-oauth-credentials-example
- key_count: 1
  name: Flickr Panda Example
  slug: flickr-panda-example
- key_count: 1
  name: Flickr Panda List Example
  slug: flickr-panda-list-example
- key_count: 7
  name: Flickr Person Example
  slug: flickr-person-example
- key_count: 13
  name: Flickr Photo Example
  slug: flickr-photo-example
- key_count: 5
  name: Flickr Photo List Example
  slug: flickr-photo-list-example
- key_count: 7
  name: Flickr Photoset Example
  slug: flickr-photoset-example
- key_count: 5
  name: Flickr Photoset List Example
  slug: flickr-photoset-list-example
- key_count: 7
  name: Flickr Place Example
  slug: flickr-place-example
- key_count: 1
  name: Flickr Place List Example
  slug: flickr-place-list-example
- key_count: 1
  name: Flickr Privacy Preference Example
  slug: flickr-privacy-preference-example
- key_count: 9
  name: Flickr Profile Example
  slug: flickr-profile-example
- key_count: 1
  name: Flickr Push Topic Example
  slug: flickr-push-topic-example
- key_count: 1
  name: Flickr Push Topic List Example
  slug: flickr-push-topic-list-example
- key_count: 6
  name: Flickr Size Example
  slug: flickr-size-example
- key_count: 4
  name: Flickr Size List Example
  slug: flickr-size-list-example
- key_count: 4
  name: Flickr Stat Example
  slug: flickr-stat-example
- key_count: 2
  name: Flickr Stat List Example
  slug: flickr-stat-list-example
- key_count: 3
  name: Flickr Tag Cluster List Example
  slug: flickr-tag-cluster-list-example
- key_count: 3
  name: Flickr Tag Example
  slug: flickr-tag-example
- key_count: 3
  name: Flickr Tag List Example
  slug: flickr-tag-list-example
- key_count: 4
  name: Flickr Ticket Example
  slug: flickr-ticket-example
- key_count: 1
  name: Flickr Ticket List Example
  slug: flickr-ticket-list-example
- key_count: 6
  name: Flickr Topic Example
  slug: flickr-topic-example
- key_count: 4
  name: Flickr Topic List Example
  slug: flickr-topic-list-example
- key_count: 4
  name: Flickr Topic Reply Example
  slug: flickr-topic-reply-example
- key_count: 4
  name: Flickr Topic Reply List Example
  slug: flickr-topic-reply-list-example
- key_count: 3
  name: Flickr Upload Response Example
  slug: flickr-upload-response-example
- key_count: 1
  name: Flickr User Url Lookup Example
  slug: flickr-user-url-lookup-example
features:
- description: Single endpoint with `method=flickr.{namespace}.{method}` selector covering 250+ methods across 30 namespaces.
  name: Method-Dispatched REST API
- description: Rich text/tag/geo/license/date/content-filter search across the public photo corpus.
  name: Photo Search
- description: HMAC-SHA1 three-legged OAuth flow for accessing user-owned content.
  name: OAuth 1.0a Authentication
- description: Multipart upload endpoint with synchronous or ticket-based asynchronous status polling.
  name: Sync + Async Photo Upload
- description: Push subscriptions for change-driven workloads instead of polling.
  name: PubSubHubbub Push
- description: flickr.reflection.getMethods and getMethodInfo for programmatic API discovery.
  name: Reflection
- description: Institutional partner program (museums, libraries, archives) with no-known-copyright photos.
  name: Flickr Commons
- description: Lat/lon attachment plus Places (WOEID) resolution.
  name: Geotagging
- description: Structured namespace.predicate=value tagging for machine-readable taxonomies.
  name: Machine Tags
- description: Per-day view/comment/favorite counts for owned content.
  name: Stats
finops:
- has_sources: true
  method: derived
  name: Flickr Finops
  primary_unit: ''
  service_category: ''
  slug: flickr-finops
  template: true
image: https://combine.swagger.io/flickr.png
integrations:
- description: Push subscription protocol used by `flickr.push.*` topics.
  name: PubSubHubbub
- description: Industry-standard delegated-authorization protocol used for all user-context calls.
  name: OAuth 1.0a
- description: Configured blog services available through `flickr.blogs.*` for cross-posting from Flickr.
  name: Blogger / WordPress
- description: Parent company; account ecosystem and import/export flows.
  name: SmugMug
- description: Historic Yahoo-account login path now superseded by direct Flickr accounts.
  name: Yahoo Login (legacy)
json_schemas:
- name: ActivityItem
  property_count: 7
  slug: flickr-activity-item
- name: ActivityList
  property_count: 4
  slug: flickr-activity-list
- name: Album
  property_count: 14
  slug: flickr-album
- name: BlogList
  property_count: 1
  slug: flickr-blog-list
- name: Blog
  property_count: 4
  slug: flickr-blog
- name: BrandList
  property_count: 1
  slug: flickr-brand-list
- name: Brand
  property_count: 2
  slug: flickr-brand
- name: CameraList
  property_count: 1
  slug: flickr-camera-list
- name: Camera
  property_count: 3
  slug: flickr-camera
- name: Collection
  property_count: 5
  slug: flickr-collection
- name: CollectionTree
  property_count: 1
  slug: flickr-collection-tree
- name: ContactList
  property_count: 4
  slug: flickr-contact-list
- name: Contact
  property_count: 7
  slug: flickr-contact
- name: EchoResponse
  property_count: 0
  slug: flickr-echo-response
- name: ExifList
  property_count: 1
  slug: flickr-exif-list
- name: Exif
  property_count: 5
  slug: flickr-exif
- name: GalleryList
  property_count: 4
  slug: flickr-gallery-list
- name: Gallery
  property_count: 6
  slug: flickr-gallery
- name: GroupList
  property_count: 4
  slug: flickr-group-list
- name: Group
  property_count: 6
  slug: flickr-group
- name: InstitutionList
  property_count: 1
  slug: flickr-institution-list
- name: Institution
  property_count: 3
  slug: flickr-institution
- name: LicenseList
  property_count: 1
  slug: flickr-license-list
- name: License
  property_count: 3
  slug: flickr-license
- name: LoginInfo
  property_count: 1
  slug: flickr-login-info
- name: MachineTagNamespaceList
  property_count: 4
  slug: flickr-machine-tag-namespace-list
- name: MachineTagNamespace
  property_count: 3
  slug: flickr-machine-tag-namespace
- name: MethodInfo
  property_count: 3
  slug: flickr-method-info
- name: MethodList
  property_count: 1
  slug: flickr-method-list
- name: MethodResponse
  property_count: 0
  slug: flickr-method-response
- name: Note
  property_count: 7
  slug: flickr-note
- name: OAuthCredentials
  property_count: 1
  slug: flickr-oauth-credentials
- name: PandaList
  property_count: 1
  slug: flickr-panda-list
- name: Panda
  property_count: 1
  slug: flickr-panda
- name: Person
  property_count: 7
  slug: flickr-person
- name: PhotoList
  property_count: 5
  slug: flickr-photo-list
- name: Photo
  property_count: 13
  slug: flickr-photo
- name: PhotosetList
  property_count: 5
  slug: flickr-photoset-list
- name: Photoset
  property_count: 7
  slug: flickr-photoset
- name: PlaceList
  property_count: 1
  slug: flickr-place-list
- name: Place
  property_count: 7
  slug: flickr-place
- name: PrivacyPreference
  property_count: 1
  slug: flickr-privacy-preference
- name: Profile
  property_count: 9
  slug: flickr-profile
- name: PushTopicList
  property_count: 1
  slug: flickr-push-topic-list
- name: PushTopic
  property_count: 1
  slug: flickr-push-topic
- name: SizeList
  property_count: 4
  slug: flickr-size-list
- name: Size
  property_count: 6
  slug: flickr-size
- name: StatList
  property_count: 2
  slug: flickr-stat-list
- name: Stat
  property_count: 4
  slug: flickr-stat
- name: SuccessResponse
  property_count: 1
  slug: flickr-success-response
- name: TagClusterList
  property_count: 3
  slug: flickr-tag-cluster-list
- name: TagList
  property_count: 3
  slug: flickr-tag-list
- name: Tag
  property_count: 3
  slug: flickr-tag
- name: TicketList
  property_count: 1
  slug: flickr-ticket-list
- name: Ticket
  property_count: 4
  slug: flickr-ticket
- name: TopicList
  property_count: 4
  slug: flickr-topic-list
- name: TopicReplyList
  property_count: 4
  slug: flickr-topic-reply-list
- name: TopicReply
  property_count: 4
  slug: flickr-topic-reply
- name: Topic
  property_count: 6
  slug: flickr-topic
- name: UploadResponse
  property_count: 3
  slug: flickr-upload-response
- name: UserUrlLookup
  property_count: 1
  slug: flickr-user-url-lookup
json_structures:
- name: Flickr Activity Item Structure
  property_count: 7
  slug: flickr-activity-item-structure
- name: Flickr Activity List Structure
  property_count: 4
  slug: flickr-activity-list-structure
- name: Flickr Blog List Structure
  property_count: 1
  slug: flickr-blog-list-structure
- name: Flickr Blog Structure
  property_count: 4
  slug: flickr-blog-structure
- name: Flickr Brand List Structure
  property_count: 1
  slug: flickr-brand-list-structure
- name: Flickr Brand Structure
  property_count: 2
  slug: flickr-brand-structure
- name: Flickr Camera List Structure
  property_count: 1
  slug: flickr-camera-list-structure
- name: Flickr Camera Structure
  property_count: 3
  slug: flickr-camera-structure
- name: Flickr Collection Structure
  property_count: 5
  slug: flickr-collection-structure
- name: Flickr Collection Tree Structure
  property_count: 1
  slug: flickr-collection-tree-structure
- name: Flickr Contact List Structure
  property_count: 4
  slug: flickr-contact-list-structure
- name: Flickr Contact Structure
  property_count: 7
  slug: flickr-contact-structure
- name: Flickr Echo Response Structure
  property_count: 0
  slug: flickr-echo-response-structure
- name: Flickr Exif List Structure
  property_count: 1
  slug: flickr-exif-list-structure
- name: Flickr Exif Structure
  property_count: 5
  slug: flickr-exif-structure
- name: Flickr Gallery List Structure
  property_count: 4
  slug: flickr-gallery-list-structure
- name: Flickr Gallery Structure
  property_count: 6
  slug: flickr-gallery-structure
- name: Flickr Group List Structure
  property_count: 4
  slug: flickr-group-list-structure
- name: Flickr Group Structure
  property_count: 6
  slug: flickr-group-structure
- name: Flickr Institution List Structure
  property_count: 1
  slug: flickr-institution-list-structure
- name: Flickr Institution Structure
  property_count: 3
  slug: flickr-institution-structure
- name: Flickr License List Structure
  property_count: 1
  slug: flickr-license-list-structure
- name: Flickr License Structure
  property_count: 3
  slug: flickr-license-structure
- name: Flickr Login Info Structure
  property_count: 1
  slug: flickr-login-info-structure
- name: Flickr Machine Tag Namespace List Structure
  property_count: 4
  slug: flickr-machine-tag-namespace-list-structure
- name: Flickr Machine Tag Namespace Structure
  property_count: 3
  slug: flickr-machine-tag-namespace-structure
- name: Flickr Method Info Structure
  property_count: 3
  slug: flickr-method-info-structure
- name: Flickr Method List Structure
  property_count: 1
  slug: flickr-method-list-structure
- name: Flickr Note Structure
  property_count: 7
  slug: flickr-note-structure
- name: Flickr Oauth Credentials Structure
  property_count: 1
  slug: flickr-oauth-credentials-structure
- name: Flickr Panda List Structure
  property_count: 1
  slug: flickr-panda-list-structure
- name: Flickr Panda Structure
  property_count: 1
  slug: flickr-panda-structure
- name: Flickr Person Structure
  property_count: 7
  slug: flickr-person-structure
- name: Flickr Photo List Structure
  property_count: 5
  slug: flickr-photo-list-structure
- name: Flickr Photo Structure
  property_count: 13
  slug: flickr-photo-structure
- name: Flickr Photoset List Structure
  property_count: 5
  slug: flickr-photoset-list-structure
- name: Flickr Photoset Structure
  property_count: 7
  slug: flickr-photoset-structure
- name: Flickr Place List Structure
  property_count: 1
  slug: flickr-place-list-structure
- name: Flickr Place Structure
  property_count: 7
  slug: flickr-place-structure
- name: Flickr Privacy Preference Structure
  property_count: 1
  slug: flickr-privacy-preference-structure
- name: Flickr Profile Structure
  property_count: 9
  slug: flickr-profile-structure
- name: Flickr Push Topic List Structure
  property_count: 1
  slug: flickr-push-topic-list-structure
- name: Flickr Push Topic Structure
  property_count: 1
  slug: flickr-push-topic-structure
- name: Flickr Size List Structure
  property_count: 4
  slug: flickr-size-list-structure
- name: Flickr Size Structure
  property_count: 6
  slug: flickr-size-structure
- name: Flickr Stat List Structure
  property_count: 2
  slug: flickr-stat-list-structure
- name: Flickr Stat Structure
  property_count: 4
  slug: flickr-stat-structure
- name: Flickr Tag Cluster List Structure
  property_count: 3
  slug: flickr-tag-cluster-list-structure
- name: Flickr Tag List Structure
  property_count: 3
  slug: flickr-tag-list-structure
- name: Flickr Tag Structure
  property_count: 3
  slug: flickr-tag-structure
- name: Flickr Ticket List Structure
  property_count: 1
  slug: flickr-ticket-list-structure
- name: Flickr Ticket Structure
  property_count: 4
  slug: flickr-ticket-structure
- name: Flickr Topic List Structure
  property_count: 4
  slug: flickr-topic-list-structure
- name: Flickr Topic Reply List Structure
  property_count: 4
  slug: flickr-topic-reply-list-structure
- name: Flickr Topic Reply Structure
  property_count: 4
  slug: flickr-topic-reply-structure
- name: Flickr Topic Structure
  property_count: 6
  slug: flickr-topic-structure
- name: Flickr Upload Response Structure
  property_count: 3
  slug: flickr-upload-response-structure
- name: Flickr User Url Lookup Structure
  property_count: 1
  slug: flickr-user-url-lookup-structure
jsonld:
- class_count: 58
  name: Flickr Context
  property_count: 137
  slug: flickr-context
layout: provider
modified: '2026-05-30'
name: Flickr
nav: Providers
network: true
overview: 'Flickr publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Activity API, Auth API, Blogs API, and 29 more. Tagged areas include Photography, Photos, Social Media, and Public APIs.


  The Flickr catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Flickr''s developer surface includes authentication, developer portal, getting-started guide, signup flow, pricing, engineering blog, changelog, and 43 more developer resources.'
plans:
- name: Flickr Plans Pricing
  plan_count: 0
  slug: flickr-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 4
  name: Flickr Rate Limits
  slug: flickr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Flickr — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: flickr-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Flickr API Rules
  rule_count: 35
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 21
  slug: flickr-rules
scopes:
- name: Flickr Scopes
  scope_count: 3
  slug: flickr-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: base
      contribution: -4.91
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.42
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 28.9
    developer_ergonomics: 75.0
    discoverability: 67.9
    operational_transparency: 50.0
  open_source:
    applies: true
    score: 0.0
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 32
      marker_coverage: 100.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flickr/flickr-2026-06-20T181308.png
security:
- kind: authentication
  name: Flickr Authentication
  slug: flickr-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Flickr Domain Security
  slug: flickr-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Flickr Vulnerability Disclosure
  slug: flickr-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: flickr-photos-licenses-assign
  slug: flickr-photos-licenses-assign
  url: https://artifacts.apis.io/flickr/skills/flickr-photos-licenses-assign.md
- name: flickr-photoset-management
  slug: flickr-photoset-management
  url: https://artifacts.apis.io/flickr/skills/flickr-photoset-management.md
slug: flickr
solutions:
- description: Free API key for personal/non-commercial apps; standard online sign-up.
  name: Non-Commercial API Key
- description: Permission-only commercial API key reviewed individually by Flickr.
  name: Commercial API Key
- description: Consumer-side paid Flickr account (out of scope for API pricing).
  name: Flickr Pro (consumer)
tags:
- Photography
- Photos
- Social Media
- Public APIs
use_cases:
- description: Build a third-party app that searches, displays, or remixes the public Flickr photo corpus.
  name: Photo-Powered App
- description: Bulk-upload pipeline pushing a user's photos into Flickr (or pulling them out).
  name: Photo Backup / Sync
- description: Editorial workflows that build galleries, photosets, and collections programmatically.
  name: Curator Tooling
- description: Group moderation, topic listing, and reply harvesting for community managers.
  name: Community Bot
- description: Access Flickr Commons institutional collections for research or aggregation.
  name: Cultural Heritage Research
- description: Map-based analytics over the geotagged photo corpus by place / WOEID.
  name: Geo-Photo Analytics
- description: Interestingness and Panda feeds plus tag clusters for content-discovery surfaces.
  name: Discovery / Recommendation
website: https://www.flickr.com/
---
