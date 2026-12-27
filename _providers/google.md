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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 139
  human_in_the_loop: 10
  name: Google Agentic Access
  operation_count: 221
  slug: google-agentic-access
  summary_line: 221 operations · 139 acting · 10 human-in-the-loop
api_count: 9
apis:
- description: Managed remote MCP server from Google Maps Platform (Maps Experience agent tools) exposing search_places, lookup_weather, compute_routes, resolve_names and resolve_maps_urls tools to AI agents; tools/
  name: Google Maps Grounding Lite MCP Server
  slug: google-maps-grounding-lite-mcp-server
- description: API Gateway enables you to provide secure access to your backend services through a well-defined REST API that is consistent across all of your services, regardless of the service implementation. Clie
  name: Google Cloud API Gateway
  slug: google-cloud-api-gateway
- description: Create real-world, real-time experiences with the latest Maps, Routes, and Places features from Google Maps Platform. Built by the Google team for developers everywhere.
  name: Google Maps API
  slug: google-maps-api
- description: The Google Places Aggregate API delivers aggregated insightssuch as the count or list of Place IDsfor places within a defined area, based on filters like type (e.g., restaurants), price level, user ra
  name: Google Aggregate Places API
  slug: google-aggregate-places-api
- description: The Google Places Insights API (now generally known as the Places Aggregate API) provides aggregated intelligencesuch as counts of matching places or lists of Place IDswithin a defined geographic area
  name: Google Places Insights API
  slug: google-places-insights-api
- description: The Google Street View Imagery API lets developers embed and display interactive 360-degree panoramic images from Google Street View in their applications, enabling users to virtually explore real-wor
  name: Google Street View Imagery API
  slug: google-street-view-imagery-api
- description: The Google Elevation API provides elevation data for specific locations on the Earth's surface, including height above sea level for points, paths, or sets of coordinates.
  name: Google Elevation API
  slug: google-elevation-api
- description: The Google Routes API calculates routes between locations, providing directions, distances, travel times, and additional data like traffic conditions, tolls, and alternative paths for various modes of
  name: Google Routes API
  slug: google-routes-api
- description: The Google Geocoding API converts addresses into geographic coordinates (latitude and longitude) and vice versa, enabling applications to map locations and perform location-based queries.
  name: Google Geocoding API
  slug: google-geocoding-api
- description: The Google Geolocation API determines a devices approximate location based on nearby cell towers, Wi-Fi nodes, or Bluetooth beacons, without requiring GPS.
  name: Google Geolocation API
  slug: google-geolocation-api
- description: The Google Address Validation API standardizes, validates, and enriches postal addresses by checking them against authoritative data sources, ensuring accuracy and deliverability for shipping, billing
  name: Google Address Validation API
  slug: google-address-validation-api
- description: The Google Time Zone API provides time zone information for a given location, including the standard time offset from UTC and daylight saving time details.
  name: Google Time Zone API
  slug: google-time-zone-api
- description: The Google Air Quality API allows applications to access real-time, historical, and forecasted air quality dataencompassing over 70 indices, pollutant details, health recommendations, and heatmap tile
  name: Google Air Quality API
  slug: google-air-quality-api
- description: The Google Pollen API provides localized pollen informationincluding daily forecasts, pollen levels by plant type (trees, weeds, grasses), and related health recommendationshelping applications inform
  name: Google Pollen API
  slug: google-pollen-api
- description: The Google Solar API delivers solar potential data for buildings, including rooftop geometry, shading, sunlight exposure, and energy production estimates, to support solar panel planning and deploymen
  name: Google Solar API
  slug: google-solar-api
- description: The Google Weather API delivers hyperlocal, real-time weather dataincluding current conditions, hourly and 10day forecasts, and the past 24 hours of historyfor any location worldwide, with information
  name: Google Weather API
  slug: google-weather-api
- description: The YouTube Data API lets you incorporate functions normally executed on the YouTube website into your own website or application, including searching for videos, retrieving standard feeds, and managi
  name: YouTube Data API
  slug: youtube-data-api
- description: The Google Analytics Data API provides programmatic methods to access report data in Google Analytics, enabling custom dashboards, automated reporting workflows, and integration with other business ap
  name: Google Analytics Data API
  slug: google-analytics-data-api
- description: The Google Ads API is the programmatic interface to Google Ads and is used for managing large or complex Google Ads accounts and campaigns efficiently.
  name: Google Ads API
  slug: google-ads-api
- description: The Custom Search JSON API lets you develop websites and applications to retrieve and display search results from Programmable Search Engine programmatically using RESTful requests to get web search o
  name: Google Custom Search JSON API
  slug: google-custom-search-json-api
- description: The Cloud Translation API uses Google neural machine translation technology to let you dynamically translate text through the API using a Google pre-trained or custom model, supporting over 100 langua
  name: Google Cloud Translation API
  slug: google-cloud-translation-api
- description: The Cloud Vision API allows developers to integrate vision detection features within applications, including image labeling, face and landmark detection, optical character recognition (OCR), and taggi
  name: Google Cloud Vision API
  slug: google-cloud-vision-api
- description: The Cloud Natural Language API provides natural language understanding technologies including sentiment analysis, entity analysis, entity sentiment analysis, content classification, and syntax analysi
  name: Google Cloud Natural Language API
  slug: google-cloud-natural-language-api
- description: The Cloud Speech-to-Text API enables developers to convert audio to text using powerful neural network models, supporting over 125 languages and variants with automatic speech recognition.
  name: Google Cloud Speech-to-Text API
  slug: google-cloud-speech-to-text-api
- description: The Cloud Text-to-Speech API converts text into natural-sounding speech using an API powered by Google AI technologies, with support for multiple languages, voices, and audio formats.
  name: Google Cloud Text-to-Speech API
  slug: google-cloud-text-to-speech-api
- description: BigQuery is a fully managed, petabyte-scale analytics data warehouse that lets you run analytics over vast amounts of data in near real time using SQL queries.
  name: Google Cloud BigQuery API
  slug: google-cloud-bigquery-api
- description: The Google Fonts Developer API provides programmatic access to the metadata for all font families served by Google Fonts, allowing applications to query for available font families, styles, and subset
  name: Google Fonts API
  slug: google-fonts-api
- description: The Google People API provides access to information about profiles and contacts, allowing applications to read and manage the authenticated user's contacts and profile data.
  name: Google People API
  slug: google-people-api
- description: The Blogger API enables client applications to view and update Blogger content, providing programmatic access to blog posts, comments, pages, and user information.
  name: Google Blogger API
  slug: google-blogger-api
- description: The Google Slides API lets you create and modify Google Slides presentations, enabling applications to build slide decks automatically from user and system-provided data.
  name: Google Slides API
  slug: google-slides-api
- description: The Google Tasks API lets you search, read, and update Google Tasks content and metadata using a RESTful interface, enabling programmatic management of task lists and individual tasks.
  name: Google Tasks API
  slug: google-tasks-api
- description: The Google Chat API enables developers to build Chat apps that bring services and resources into Google Chat, letting users get information and take action without leaving the conversation.
  name: Google Chat API
  slug: google-chat-api
- description: The Google Classroom API lets you manage courses, rosters, assignments, and grades programmatically, enabling integration with learning management systems and educational tools.
  name: Google Classroom API
  slug: google-classroom-api
- description: The Google Forms API is a RESTful interface that lets you create and modify forms and quizzes, retrieve form responses and quiz grades, set up answer keys with automatic feedback, and receive push not
  name: Google Forms API
  slug: google-forms-api
- description: The Google Meet REST API lets you create and manage meetings for Google Meet, retrieve meeting and participant information, and access meeting artifacts like recordings and transcripts.
  name: Google Meet REST API
  slug: google-meet-rest-api
- description: The Knowledge Graph Search API lets you find entities in the Google Knowledge Graph, providing access to information about people, places, and things that Google knows about.
  name: Google Knowledge Graph Search API
  slug: google-knowledge-graph-search-api
- description: The PageSpeed Insights API analyzes the performance of web pages and provides suggestions for improving page speed, accessibility, and SEO.
  name: Google PageSpeed Insights API
  slug: google-pagespeed-insights-api
- description: The Google Civic Information API lets developers build applications that display civic information, including elected officials, polling places, and election data for US addresses.
  name: Google Civic Information API
  slug: google-civic-information-api
- description: The Google Roads API provides snap-to-road functionality that maps GPS coordinates to road geometry, identifies nearest road segments, and returns speed limit data for road segments.
  name: Google Roads API
  slug: google-roads-api
- description: The Map Tiles API provides high-resolution Photorealistic 3D Tiles, 2D Tiles, and Street View Tiles for building immersive, customized map visualizations.
  name: Google Map Tiles API
  slug: google-map-tiles-api
- description: The Route Optimization API generates optimized route plans for single or multiple vehicles and their stops, assigning tasks and routes to a vehicle fleet while optimizing against supplied objectives a
  name: Google Route Optimization API
  slug: google-route-optimization-api
- description: The Google Play Developer API allows you to perform publishing and app-management tasks, including managing in-app purchases and subscriptions, retrieving reviews, and automating app publishing workfl
  name: Google Play Developer API
  slug: google-play-developer-api
- description: Firebase is a comprehensive app development platform that provides backend services, including real-time databases, authentication, cloud messaging, storage, and hosting for web and mobile application
  name: Firebase API
  slug: firebase-api
- description: The Google Picker API is a JavaScript API that allows users to select or upload Google Drive files through a familiar dialog, providing a browser-based file picker for Drive content.
  name: Google Picker API
  slug: google-picker-api
- description: The Google Keep API enables enterprise applications to programmatically manage and access Google Keep notes and lists on behalf of users within a Google Workspace domain.
  name: Google Keep API
  slug: google-keep-api
- description: The Google Vault API provides programmatic access to Vault functionality, enabling retention management, legal hold management, and data export for compliance and eDiscovery purposes.
  name: Google Vault API
  slug: google-vault-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to About
  name: Google About API
  phrasing_intents:
  - id: googleDriveAboutGet
    intent: Get user and Drive account info
    question: How much storage does my Drive account have?
  phrasing_ops: 1
  slug: google-about-api
- baseURL: https://driveactivity.googleapis.com
  baseurl_source: declared
  description: Operations related to Activity
  name: Google Activity API
  phrasing_intents:
  - id: googleDriveactivityActivityQuery
    intent: Query past Drive activity
    question: Who changed a file in my Drive last week?
  phrasing_ops: 1
  slug: google-activity-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Address
  name: Google Address API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdSettingsForwardingAddresses
    intent: Create a forwarding address
    question: How do I forward the mail of a Gmail user to another address?
  phrasing_ops: 1
  slug: google-address-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Addresses
  name: Google Addresses API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdSettingsForwardingAddressesByForwardingEmail
    intent: Get a forwarding address
    question: How do I look up one forwarding address on a user's Gmail account?
  - id: deleteGmailV1UsersByUserIdSettingsForwardingAddressesByForwardingEmail
    intent: Delete a forwarding address
    question: How do I stop forwarding mail by removing a forwarding address?
  - id: getGmailV1UsersByUserIdSettingsForwardingAddresses
    intent: List forwarding addresses
    question: Which forwarding addresses are set up on a Gmail account?
  phrasing_ops: 3
  slug: google-addresses-api
- baseURL: https://sheets.googleapis.com
  baseurl_source: declared
  description: Operations related to Append
  name: Google Append API
  phrasing_intents:
  - id: postV4SpreadsheetsBySpreadsheetIdValues{range}:append
    intent: Append rows to a spreadsheet range
    question: How do I add a row of data to the bottom of a table in a spreadsheet?
  phrasing_ops: 1
  slug: google-append-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: The Applications API from Google — 2 operation(s) for applications.
  name: Google Applications API
  phrasing_intents:
  - id: googleDriveAppsList
    intent: List installed third-party apps
    question: Which third-party apps have I installed on Drive?
  - id: googleDriveAppsGet
    intent: Get an installed app
    question: How do I look up one installed app by its ID?
  phrasing_ops: 2
  slug: google-applications-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Attachments
  name: Google Attachments API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdMessagesByMessageIdAttachmentsById
    intent: Download an attachment from a message
    question: How do I download a file that came in an email?
  phrasing_ops: 1
  slug: google-attachments-api
- baseURL: https://generativelanguage.googleapis.com/v1beta
  baseurl_source: declared
  description: Operations related to Audio Understanding
  name: Google Audio Understanding API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a large audio or video file
    question: How do I upload an audio file larger than 20MB for understanding?
  - id: countTokens
    intent: Count tokens in audio or video content
    question: How many tokens does an audio file contain?
  - id: generateContent
    intent: Generate text from audio or video
    question: Can I get a transcript of an audio file with Gemini?
  phrasing_ops: 3
  slug: google-audio-understanding-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Auto
  name: Google Auto API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdSettingsAutoForwarding
    intent: Get auto-forwarding settings
    question: Is mail being automatically forwarded from this account?
  - id: putGmailV1UsersByUserIdSettingsAutoForwarding
    intent: Update auto-forwarding settings
    question: How do I turn on mail forwarding for a user?
  phrasing_ops: 2
  slug: google-auto-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Batch
  name: Google Batch API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdMessagesBatchDelete
    intent: Delete many Gmail messages by ID
    question: How do I delete a batch of messages from a Gmail user's inbox by their IDs?
  - id: postGmailV1UsersByUserIdMessagesBatchModify
    intent: Apply label changes to many Gmail messages
    question: How do I mark several Gmail messages as read or unread in one request?
  - id: postV4SpreadsheetsBySpreadsheetIdValues:batchClear
    intent: Clear values in spreadsheet ranges
    question: How do I clear the values in several ranges of a spreadsheet without touching formatting?
  - id: postV4SpreadsheetsBySpreadsheetIdValues:batchClearByDataFilter
    intent: Clear cells matching data filters
    question: How do I clear cells that match certain data filters in a spreadsheet?
  - id: getV4SpreadsheetsBySpreadsheetIdValues:batchGet
    intent: Read values from several spreadsheet ranges
    question: How do I read the values from multiple ranges of a spreadsheet in one request?
  - id: postV4SpreadsheetsBySpreadsheetIdValues:batchUpdate
    intent: Write values into multiple spreadsheet ranges
    question: How do I write values into several cell ranges of a Google Sheet in a single call?
  - id: postV4Spreadsheets{spreadsheetId}:batchUpdate
    intent: Apply multiple spreadsheet updates
    question: How do I apply several updates to a spreadsheet in one request?
  phrasing_ops: 7
  slug: google-batch-api
- baseURL: https://www.googleapis.com/books/v1
  baseurl_source: declared
  description: The Bookshelves API from Google — 3 operation(s) for bookshelves.
  name: Google Bookshelves API
  phrasing_intents:
  - id: listBookshelves
    intent: List a user's bookshelves
    question: Which bookshelves has a user saved in Google Books?
  - id: getBookshelf
    intent: Get one bookshelf
    question: What is the title and description of a specific bookshelf?
  - id: listBookshelfVolumes
    intent: List books in a bookshelf
    question: Which books are in a particular bookshelf?
  phrasing_ops: 3
  slug: google-bookshelves-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: The Calendar ACL Rules API from Google — 1 operation(s) for calendar acl rules.
  name: Google Calendar ACL Rules API
  phrasing_intents:
  - id: googleGetaccesscontrolrule
    intent: Get a calendar access control rule
    question: How do I read one ACL rule on a calendar?
  - id: googleUpdateaccesscontrolrule
    intent: Replace a calendar access control rule
    question: How do I overwrite an existing ACL rule on a calendar?
  - id: googlePatchaccesscontrolrule
    intent: Change a calendar access control rule
    question: How do I change just the role of an existing ACL rule?
  - id: googleDeleteaccesscontrolrule
    intent: Delete a calendar access control rule
    question: How do I remove an ACL rule from a calendar?
  phrasing_ops: 4
  slug: google-calendar-acl-rules-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: The Calendar ACLs API from Google — 2 operation(s) for calendar acls.
  name: Google Calendar ACLs API
  phrasing_intents:
  - id: googleReturnaccesscontrolrules
    intent: List a calendar's access control rules
    question: Who has access to my calendar and with what role?
  - id: googleInsertaccesscontrolrule
    intent: Add an access control rule to a calendar
    question: How do I give someone edit access to a shared calendar?
  - id: googleWatchaccesscontrolrules
    intent: Watch a calendar's access control rules for changes
    question: Can I get notified when someone changes who has access to my calendar?
  phrasing_ops: 3
  slug: google-calendar-acls-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: Operations related to Calendarscalendaridevents
  name: Google Calendar Events API
  phrasing_intents:
  - id: googleGetevent
    intent: Get one event from a calendar
    question: How do I fetch a single event by its ID in Google Calendar?
  - id: googleUpdateevent
    intent: Replace an event's details
    question: How do I overwrite an event's start and end times?
  - id: googlePatchevent
    intent: Change selected fields of an event
    question: How do I change just the location of an event?
  - id: googleDeleteevent
    intent: Delete an event
    question: How do I remove an event from a calendar?
  - id: googleInsertevent
    intent: List instances of a recurring event
    question: How do I see all the occurrences of a recurring event?
  - id: googleMoveevent
    intent: Move an event to another calendar
    question: How do I change which calendar an event belongs to?
  - id: googleReturneventsfromcalendar
    intent: List events on a calendar
    question: How do I list all the events on a calendar?
  - id: googleCreateanevent
    intent: Create an event
    question: How do I create a new event on a calendar?
  phrasing_ops: 11
  slug: google-calendar-events-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: Operations related to Calendars
  name: Google Calendars API
  phrasing_intents:
  - id: googleGetcalendar
    intent: Get a calendar's metadata
    question: What are the details of a calendar, like its color and time zone?
  - id: googleUpdatecalendar
    intent: Replace a calendar's metadata
    question: How do I change a calendar's color or description in one full update?
  - id: googlePatchcalendar
    intent: Partially update a calendar's metadata
    question: Can I change just a calendar's color without resending all its metadata?
  - id: googleDeletecalendar
    intent: Delete a secondary calendar
    question: How do I delete a secondary calendar I no longer use?
  - id: googleClearcalendar
    intent: Clear all events from a primary calendar
    question: How do I wipe every event off my primary calendar?
  - id: googleCalendar
    intent: Create a secondary calendar
    question: How do I create a new secondary calendar?
  phrasing_ops: 6
  slug: google-calendars-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Changes
  name: Google Changes API
  phrasing_intents:
  - id: googleDriveChangesList
    intent: List changes to my Drive files
    question: What files have changed in my Drive since my last sync?
  - id: googleDriveChangesGetstartpagetoken
    intent: Get a start page token for changes
    question: How do I get a fresh page token to start watching Drive changes?
  - id: googleDriveChangesWatch
    intent: Subscribe to Drive change notifications
    question: How do I subscribe to real-time changes in my Drive?
  phrasing_ops: 3
  slug: google-changes-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: The Channels API from Google — 1 operation(s) for channels.
  name: Google Channels API
  phrasing_intents:
  - id: googleStopcalendarchannel
    intent: Stop a calendar channel
    question: How do I stop watching calendar resources through a channel?
  phrasing_ops: 1
  slug: google-channels-api
- baseURL: https://sheets.googleapis.com
  baseurl_source: declared
  description: Operations related to Clear
  name: Google Clear API
  phrasing_intents:
  - id: postV4SpreadsheetsBySpreadsheetIdValues{range}:clear
    intent: Clear values from a spreadsheet range
    question: How do I wipe the data out of a range in a spreadsheet but keep the formatting?
  phrasing_ops: 1
  slug: google-clear-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: Operations related to Default
  name: Google Colors API
  phrasing_intents:
  - id: googleGetcalendarcolors
    intent: Get calendar and event colors
    question: What colors can I use for my calendars and events?
  phrasing_ops: 1
  slug: google-colors-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Comments
  name: Google Comments API
  phrasing_intents:
  - id: googleDriveCommentsList
    intent: List comments on a file
    question: What comments have been posted on a document?
  - id: googleDriveCommentsCreate
    intent: Comment on a file
    question: How do I leave a comment on a Google Doc?
  - id: googleDriveCommentsGet
    intent: Get a comment on a file
    question: How do I read one comment on a file?
  - id: googleDriveCommentsUpdate
    intent: Edit a comment on a file
    question: How do I edit the text of an existing comment?
  - id: googleDriveCommentsDelete
    intent: Delete a comment on a file
    question: How do I remove a comment from a document?
  phrasing_ops: 5
  slug: google-comments-api
- baseURL: https://generativelanguage.googleapis.com/v1beta
  baseurl_source: declared
  description: Operations related to Content Generation
  name: Google Content Generation API
  phrasing_intents:
  - id: streamGenerateContent
    intent: Stream text generation from a model
    question: Can I stream text responses back from a model as they are generated?
  phrasing_ops: 1
  slug: google-content-generation-api
- baseURL: https://sheets.googleapis.com
  baseurl_source: declared
  description: Operations related to Copy
  name: Google Copy API
  phrasing_intents:
  - id: postV4SpreadsheetsBySpreadsheetIdSheets{sheetId}:copyTo
    intent: Copy a sheet to another spreadsheet
    question: How do I duplicate one sheet into a different spreadsheet?
  phrasing_ops: 1
  slug: google-copy-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Create
  name: Google Create API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdDrafts
    intent: Create a draft email
    question: How do I create a draft in Gmail that gets the DRAFT label?
  - id: postGmailV1UsersByUserIdLabels
    intent: Create a label
    question: How do I create a new label in Gmail?
  - id: postGmailV1UsersByUserIdSettingsSendAs
    intent: Create a send-as alias
    question: How do I add a custom from address to my Gmail account?
  - id: postGmailV1UsersByUserIdSettingsCseKeypairs
    intent: Upload a client-side encryption key
    question: How do I upload an S/MIME public key and private key for client-side encryption?
  - id: postGmailV1UsersByUserIdSettingsCseIdentities
    intent: Create a client-side encryption identity
    question: How do I create a client-side encryption identity authorized to send mail?
  - id: postGmailV1UsersByUserIdSettingsFilters
    intent: Create a filter
    question: How do I create a filter to automatically label or archive incoming mail?
  - id: postGmailV1UsersByUserIdSettingsDelegates
    intent: Add a delegate
    question: How do I let someone else send mail from my Gmail account?
  - id: postV4Spreadsheets
    intent: Create a spreadsheet
    question: How do I create a new spreadsheet with the Sheets API?
  phrasing_ops: 8
  slug: google-create-api
- baseURL: https://sheets.googleapis.com
  baseurl_source: declared
  description: Operations related to Data
  name: Google Data API
  phrasing_intents:
  - id: postV4SpreadsheetsBySpreadsheetIdValues:batchGetByDataFilter
    intent: Get values matching data filters
    question: How do I read only the cells in a spreadsheet that match certain filter criteria?
  - id: postV4SpreadsheetsBySpreadsheetIdValues:batchUpdateByDataFilter
    intent: Update cells matching data filters
    question: How do I overwrite cells in a spreadsheet that match a filter?
  - id: postV4Spreadsheets{spreadsheetId}:getByDataFilter
    intent: Get a spreadsheet filtered by data
    question: Can I load only the parts of a spreadsheet that match certain filter criteria?
  phrasing_ops: 3
  slug: google-data-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Delegates
  name: Google Delegates API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdSettingsDelegatesByDelegateEmail
    intent: Get a delegate on an account
    question: Is a particular delegate on a user's account verified?
  - id: deleteGmailV1UsersByUserIdSettingsDelegatesByDelegateEmail
    intent: Remove a delegate from an account
    question: How do I stop a delegate from accessing an account?
  - id: getGmailV1UsersByUserIdSettingsDelegates
    intent: List delegates on an account
    question: Who are the delegates on a user's account?
  phrasing_ops: 3
  slug: google-delegates-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Deletes
  name: Google Deletes API
  phrasing_intents:
  - id: deleteGmailV1UsersByUserIdDraftsById
    intent: Permanently delete a draft
    question: How do I permanently delete a draft without trashing it?
  - id: deleteGmailV1UsersByUserIdMessagesById
    intent: Permanently delete a message
    question: How do I permanently delete a message from a user's mailbox?
  - id: deleteGmailV1UsersByUserIdLabelsById
    intent: Permanently delete a label
    question: How do I permanently delete a label and remove it from every message?
  - id: deleteGmailV1UsersByUserIdThreadsById
    intent: Permanently delete a thread
    question: How do I permanently delete an entire email thread?
  - id: deleteGmailV1UsersByUserIdSettingsSendAsBySendAsEmailSmimeInfoById
    intent: Delete an S/MIME config for a send-as alias
    question: How do I delete the S/MIME certificate for a send-as alias?
  - id: deleteGmailV1UsersByUserIdSettingsSendAsBySendAsEmail
    intent: Delete a send-as alias
    question: How do I delete a send-as alias I no longer use?
  - id: deleteGmailV1UsersByUserIdSettingsCseIdentitiesByCseEmailAddress
    intent: Delete a client-side encryption identity
    question: How do I delete a CSE identity so it can't be used to send encrypted mail?
  - id: deleteGmailV1UsersByUserIdSettingsFiltersById
    intent: Permanently delete a filter
    question: How do I permanently delete a filter I no longer need?
  phrasing_ops: 8
  slug: google-deletes-api
- baseURL: https://sheets.googleapis.com
  baseurl_source: declared
  description: Operations related to Developer
  name: Google Developer API
  phrasing_intents:
  - id: getV4SpreadsheetsBySpreadsheetIdDeveloperMetadataByMetadataId
    intent: Get a developer metadata entry
    question: How do I read one developer metadata entry by its ID?
  - id: postV4SpreadsheetsBySpreadsheetIdDeveloperMetadata:search
    intent: Search developer metadata
    question: How do I find developer metadata matching a region or filter?
  phrasing_ops: 2
  slug: google-developer-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Disables
  name: Google Disables API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdSettingsCseKeypairs{keyPairId}:disable
    intent: Disable a client-side encryption key pair
    question: How do I stop a user from decrypting CSE messages with a key pair?
  phrasing_ops: 1
  slug: google-disables-api
- baseURL: https://docs.googleapis.com
  baseurl_source: declared
  description: Operations related to Documents
  name: Google Documents API
  phrasing_intents:
  - id: docs.documents.create
    intent: Create a blank document
    question: How do I create a blank Google Doc with a title?
  - id: docs.documents.get
    intent: Get a document's latest version
    question: How do I fetch the latest version of a Google Doc?
  - id: docs.documents.batchUpdate
    intent: Apply edits to a document
    question: How do I apply several edits to a document in one request?
  phrasing_ops: 3
  slug: google-documents-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Drafts
  name: Google Drafts API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdDraftsSend
    intent: Send an existing draft email
    question: How do I send a draft that's already saved in Gmail?
  - id: getGmailV1UsersByUserIdDraftsById
    intent: Get a draft
    question: Can I fetch the content of one draft?
  - id: putGmailV1UsersByUserIdDraftsById
    intent: Replace a draft's content
    question: How do I overwrite the text of a draft?
  - id: getGmailV1UsersByUserIdDrafts
    intent: List a user's drafts
    question: Which drafts have I saved but not sent?
  phrasing_ops: 4
  slug: google-drafts-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Drives
  name: Google Drives API
  phrasing_intents:
  - id: googleDriveDrivesList
    intent: List shared drives
    question: Which shared drives do I have access to?
  - id: googleDriveDrivesCreate
    intent: Create a shared drive
    question: How do I create a shared drive for my team?
  - id: googleDriveDrivesGet
    intent: Get a shared drive's metadata
    question: What are the details of a particular shared drive?
  - id: googleDriveDrivesUpdate
    intent: Update a shared drive's metadata
    question: How do I rename a shared drive?
  - id: googleDriveDrivesDelete
    intent: Delete a shared drive
    question: How do I permanently delete a shared drive?
  - id: googleDriveDrivesHide
    intent: Hide a shared drive from view
    question: How do I hide a shared drive from the default view?
  - id: googleDriveDrivesUnhide
    intent: Show a hidden shared drive again
    question: How do I bring a hidden shared drive back into view?
  phrasing_ops: 7
  slug: google-drives-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Enables
  name: Google Enables API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdSettingsCseKeypairs{keyPairId}:enable
    intent: Turn on a disabled CSE key pair
    question: How do I reactivate a client-side encryption key pair I turned off?
  phrasing_ops: 1
  slug: google-enables-api
- baseURL: https://generativelanguage.googleapis.com/v1beta
  baseurl_source: declared
  description: Operations related to File Api
  name: Google File Api
  phrasing_intents:
  - id: getFile
    intent: Get metadata for an uploaded file
    question: Has my uploaded file finished processing?
  phrasing_ops: 1
  slug: google-file-api-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Files
  name: Google Files API
  phrasing_intents:
  - id: googleDriveFilesList
    intent: List the user's files
    question: How do I list all the files in my Google Drive?
  - id: googleDriveFilesCreate
    intent: Create a new file
    question: How do I upload a new file to Google Drive?
  - id: googleDriveFilesGenerateids
    intent: Generate file IDs for new files
    question: Can I get a batch of new file IDs before creating files?
  - id: googleDriveFilesEmptytrash
    intent: Permanently empty the trash
    question: How do I permanently delete every file in my trash?
  - id: googleDriveFilesGet
    intent: Get a file's metadata or content
    question: How do I download the content of a file by its ID?
  - id: googleDriveFilesUpdate
    intent: Update a file's metadata or content
    question: How do I rename a file or change its description in Drive?
  - id: googleDriveFilesDelete
    intent: Permanently delete a file
    question: How do I permanently delete a file from my Drive without moving it to trash?
  - id: googleDriveFilesCopy
    intent: Copy a file
    question: How do I make a copy of a document?
  phrasing_ops: 12
  slug: google-files-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: The Free Busy API from Google — 1 operation(s) for free busy.
  name: Google Free Busy API
  phrasing_intents:
  - id: googleQueryfreebusy
    intent: Get free and busy time for calendars
    question: How do I find when a set of people are free or busy?
  phrasing_ops: 1
  slug: google-free-busy-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Get
  name: Google Get API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdProfile
    intent: Get a Gmail user's profile
    question: How many messages and threads does a user have in Gmail?
  - id: getGmailV1UsersByUserIdMessagesById
    intent: Get a Gmail message
    question: How do I read a single email by its ID?
  - id: getGmailV1UsersByUserIdLabelsById
    intent: Get a Gmail label
    question: How do I look up a Gmail label by its ID?
  - id: getGmailV1UsersByUserIdThreadsById
    intent: Get a Gmail thread
    question: How do I read the full conversation thread of a Gmail message?
  - id: getGmailV1UsersByUserIdSettingsImap
    intent: Get a user's IMAP settings
    question: How do I check whether IMAP is enabled on a Gmail account?
  - id: getGmailV1UsersByUserIdSettingsPop
    intent: Get a user's POP settings
    question: How do I check whether POP is enabled on a Gmail account?
  - id: getGmailV1UsersByUserIdSettingsVacation
    intent: Get a user's vacation responder
    question: How do I check whether a vacation auto-reply is on for a Gmail account?
  - id: getGmailV1UsersByUserIdSettingsLanguage
    intent: Get a user's language settings
    question: What language is a Gmail account set to?
  phrasing_ops: 16
  slug: google-get-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to History
  name: Google History API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdHistory
    intent: List changes to a mailbox
    question: How do I see every change made to a user's mailbox?
  phrasing_ops: 1
  slug: google-history-api
- baseURL: https://generativelanguage.googleapis.com/v1beta
  baseurl_source: declared
  description: Operations related to Image Generation
  name: Google Image Generation API
  phrasing_intents:
  - id: generateImage
    intent: Generate an image from text or image input
    question: How do I generate an image from a text prompt with Gemini?
  phrasing_ops: 1
  slug: google-image-generation-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Import
  name: Google Import API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdMessagesImport
    intent: Import an email into a user's mailbox
    question: How do I import an email into a user's mailbox as if it was delivered by SMTP?
  phrasing_ops: 1
  slug: google-import-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Info
  name: Google Info API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdSettingsSendAsBySendAsEmailSmimeInfo
    intent: List S/MIME configs for a send-as alias
    question: Which S/MIME certificates are configured for a send-as alias?
  - id: postGmailV1UsersByUserIdSettingsSendAsBySendAsEmailSmimeInfo
    intent: Upload an S/MIME config for a send-as alias
    question: How do I upload an S/MIME certificate for a send-as alias?
  phrasing_ops: 2
  slug: google-info-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Insert
  name: Google Insert API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdMessages
    intent: Insert a message into a mailbox
    question: How do I append an email to a user's mailbox without sending it?
  phrasing_ops: 1
  slug: google-insert-api
- baseURL: https://drivelabels.googleapis.com
  baseurl_source: declared
  description: Operations related to Labels
  name: Google Labels API
  phrasing_intents:
  - id: googleDrivelabelsLabelsList
    intent: List Drive labels
    question: What labels are defined in my Drive account?
  - id: googleDrivelabelsLabelsCreate
    intent: Create a Drive label
    question: How do I create a new label for Drive items?
  - id: googleDrivelabelsLabelsRevisionsPermissionsDelete
    intent: Revoke a label's permission
    question: How do I revoke a user's permission on a label?
  - id: googleDrivelabelsLabelsDelta
    intent: Apply draft changes to a label
    question: How do I apply a batch of update requests to a label's draft?
  - id: googleDrivelabelsLabelsDisable
    intent: Disable a published label
    question: How do I disable a label that's already published?
  - id: googleDrivelabelsLabelsEnable
    intent: Re-enable a disabled label
    question: How do I bring a disabled label back to its published state?
  - id: googleDrivelabelsLabelsPublish
    intent: Publish a label's draft changes
    question: How do I publish the draft changes to a label?
  - id: googleDrivelabelsLabelsUpdatelabelcopymode
    intent: Change how a label copies on Drive items
    question: How do I make a label's field values copy when a Drive item is copied?
  phrasing_ops: 17
  slug: google-labels-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Language
  name: Google Language API
  phrasing_intents:
  - id: putGmailV1UsersByUserIdSettingsLanguage
    intent: Set the Gmail display language
    question: How do I change the language Gmail shows to a user?
  phrasing_ops: 1
  slug: google-language-api
- baseURL: https://drivelabels.googleapis.com
  baseurl_source: declared
  description: Operations related to Limits
  name: Google Limits API
  phrasing_intents:
  - id: googleDrivelabelsLimitsGetlabel
    intent: Get Drive Label structure limits
    question: What is the maximum number of fields a Drive Label can have?
  phrasing_ops: 1
  slug: google-limits-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Lists
  name: Google Lists API
  phrasing_intents:
  - id: getGmailV1UsersByUserIdMessages
    intent: List a user's messages
    question: How do I list all the messages in a Gmail user's mailbox?
  - id: getGmailV1UsersByUserIdThreads
    intent: List a user's message threads
    question: How do I list the conversation threads in a Gmail user's mailbox?
  - id: getGmailV1UsersByUserIdSettingsCseKeypairs
    intent: List client-side encryption key pairs
    question: Which client-side encryption key pairs are set up for a user?
  - id: getGmailV1UsersByUserIdSettingsCseIdentities
    intent: List client-side encrypted identities
    question: What client-side encrypted identities does a user have?
  - id: getGmailV1UsersByUserIdSettingsFilters
    intent: List a user's message filters
    question: How do I list the filters a Gmail user has set up?
  phrasing_ops: 5
  slug: google-lists-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Messages
  name: Google Messages API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdMessagesByIdUntrash
    intent: Remove a message from the trash
    question: How do I restore an email from the trash?
  - id: postGmailV1UsersByUserIdMessagesByIdModify
    intent: Change labels on a message
    question: How do I move an email to a different label?
  - id: postGmailV1UsersByUserIdMessagesSend
    intent: Send an email
    question: How do I send an email through Gmail programmatically?
  phrasing_ops: 3
  slug: google-messages-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Modify
  name: Google Modify API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdThreadsByIdModify
    intent: Apply labels to a thread
    question: How do I mark a whole conversation with labels?
  phrasing_ops: 1
  slug: google-modify-api
- baseURL: https://www.googleapis.com/books/v1
  baseurl_source: declared
  description: The My Library API from Google — 7 operation(s) for my library.
  name: Google My Library API
  phrasing_intents:
  - id: listMyBookshelves
    intent: List my bookshelves
    question: Which bookshelves do I have in my Google Books library?
  - id: getMyBookshelf
    intent: Get a bookshelf
    question: What are the details of one of my bookshelves?
  - id: addVolumeToBookshelf
    intent: Add a book to a bookshelf
    question: How do I add a book to one of my shelves?
  - id: clearVolumesFromBookshelf
    intent: Empty a bookshelf
    question: Can I empty a bookshelf of all its books?
  - id: moveVolumeInBookshelf
    intent: Move a book within a shelf
    question: How do I reorder books on a shelf?
  - id: removeVolumeFromBookshelf
    intent: Remove a book from a bookshelf
    question: How do I take a book off a shelf?
  - id: listMyBookshelfVolumes
    intent: List the books on a bookshelf
    question: Which books are on a particular shelf?
  phrasing_ops: 7
  slug: google-my-library-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Notifications
  name: Google Notifications API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdStop
    intent: Stop Gmail push notifications for a user
    question: How do I stop push notifications for a user's mailbox?
  phrasing_ops: 1
  slug: google-notifications-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Obliterate
  name: Google Obliterate API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdSettingsCseKeypairs{keyPairId}:obliterate
    intent: Permanently delete a CSE key pair
    question: Can I permanently delete a client-side encryption key pair?
  phrasing_ops: 1
  slug: google-obliterate-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Patch
  name: Google Patch API
  phrasing_intents:
  - id: patchGmailV1UsersByUserIdSettingsSendAsBySendAsEmail
    intent: Update a send-as alias
    question: How do I change the reply address on a send-as alias?
  - id: patchGmailV1UsersByUserIdSettingsCseIdentitiesByEmailAddress
    intent: Rotate the key pair of a CSE identity
    question: How do I rotate the key pair on a client-side encryption identity?
  phrasing_ops: 2
  slug: google-patch-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Permissions
  name: Google Permissions API
  phrasing_intents:
  - id: googleDrivePermissionsList
    intent: List the permissions on a file or shared drive
    question: Who has access to a particular file in my Drive?
  - id: googleDrivePermissionsCreate
    intent: Share a file or shared drive with someone
    question: How do I share a file with a colleague by email?
  - id: googleDrivePermissionsGet
    intent: Get a permission on a file
    question: What role does a specific permission grant on a file?
  - id: googleDrivePermissionsUpdate
    intent: Change a permission on a file
    question: Can I change the role of an existing permission on a file?
  - id: googleDrivePermissionsDelete
    intent: Revoke a permission on a file
    question: How do I stop someone from accessing a file by removing their permission?
  phrasing_ops: 5
  slug: google-permissions-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Pop
  name: Google Pop API
  phrasing_intents:
  - id: putGmailV1UsersByUserIdSettingsPop
    intent: Update POP settings
    question: How do I turn POP on or off for a user's mailbox?
  phrasing_ops: 1
  slug: google-pop-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Replies
  name: Google Replies API
  phrasing_intents:
  - id: googleDriveRepliesList
    intent: List replies to a comment
    question: What replies have been posted on a comment in a file?
  - id: googleDriveRepliesCreate
    intent: Reply to a comment
    question: How do I reply to a comment on a file?
  - id: googleDriveRepliesGet
    intent: Get a comment reply
    question: What does a specific reply to a comment say?
  - id: googleDriveRepliesUpdate
    intent: Edit a comment reply
    question: How do I edit a reply I already posted to a comment?
  - id: googleDriveRepliesDelete
    intent: Delete a comment reply
    question: How do I delete a reply to a comment?
  phrasing_ops: 5
  slug: google-replies-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Revisions
  name: Google Revisions API
  phrasing_intents:
  - id: googleDriveRevisionsList
    intent: List a file's revisions
    question: What revisions exist for a file in Google Drive?
  - id: googleDriveRevisionsGet
    intent: Get a revision's metadata or content
    question: How do I fetch the content of one file revision?
  - id: googleDriveRevisionsUpdate
    intent: Update a file revision
    question: Can I change the keep-forever setting on a revision?
  - id: googleDriveRevisionsDelete
    intent: Permanently delete a file revision
    question: Can I delete an old version of a file?
  phrasing_ops: 4
  slug: google-revisions-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Send
  name: Google Send API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdSettingsSendAsBySendAsEmailVerify
    intent: Send a verification email to a send-as alias
    question: How do I get a verification email sent to a send-as alias address?
  - id: putGmailV1UsersByUserIdSettingsSendAsBySendAsEmail
    intent: Update a send-as alias
    question: How do I change the reply name or signature on a send-as address?
  phrasing_ops: 2
  slug: google-send-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Sets
  name: Google Sets API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdSettingsSendAsBySendAsEmailSmimeInfoByIdSetDefault
    intent: Set the default S/MIME config for a send-as alias
    question: How do I make a particular S/MIME certificate the default for a send-as alias?
  phrasing_ops: 1
  slug: google-sets-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Settings
  name: Google Settings API
  phrasing_intents:
  - id: putGmailV1UsersByUserIdSettingsVacation
    intent: Turn on or off the vacation responder
    question: How do I set up an auto-reply for when I'm on vacation?
  phrasing_ops: 1
  slug: google-settings-api
- baseURL: https://generativelanguage.googleapis.com/v1beta
  baseurl_source: declared
  description: Operations related to Speech Generation
  name: Google Speech Generation API
  phrasing_intents:
  - id: generateSpeech
    intent: Generate speech from text
    question: How do I turn a script into spoken audio with Gemini?
  phrasing_ops: 1
  slug: google-speech-generation-api
- baseURL: https://www.googleapis.com/drive/v3
  baseurl_source: declared
  description: Operations related to Teamdrives
  name: Google Team Drives API
  phrasing_intents:
  - id: googleDriveTeamdrivesList
    intent: List team drives (deprecated)
    question: Can I still list team drives with the deprecated teamdrives endpoint?
  - id: googleDriveTeamdrivesCreate
    intent: Create a team drive (deprecated)
    question: Can I still create a team drive with the deprecated teamdrives endpoint?
  - id: googleDriveTeamdrivesGet
    intent: Get a team drive (deprecated)
    question: Can I still fetch a team drive with the deprecated teamdrives endpoint?
  - id: googleDriveTeamdrivesUpdate
    intent: Update a team drive's name or background
    question: Can I rename a team drive?
  - id: googleDriveTeamdrivesDelete
    intent: Delete a team drive (deprecated)
    question: Can I still delete a team drive with the deprecated teamdrives endpoint?
  phrasing_ops: 5
  slug: google-team-drives-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Threads
  name: Google Threads API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdThreadsByIdTrash
    intent: Move a thread to the trash
    question: How do I move a Gmail thread to the trash?
  phrasing_ops: 1
  slug: google-threads-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Trash
  name: Google Trash API
  phrasing_intents:
  - id: postGmailV1UsersByUserIdMessagesByIdTrash
    intent: Move a message to the trash
    question: How do I move a single Gmail message to the trash?
  phrasing_ops: 1
  slug: google-trash-api
- baseURL: https://gmail.googleapis.com
  baseurl_source: declared
  description: Operations related to Update
  name: Google Update API
  phrasing_intents:
  - id: putGmailV1UsersByUserIdSettingsImap
    intent: Update IMAP settings for a Gmail user
    question: How do I turn IMAP on or off for a Gmail user?
  - id: putV4SpreadsheetsBySpreadsheetIdValuesByRange
    intent: Overwrite values in a spreadsheet range
    question: How do I overwrite the data in a cell range of a Google Sheet?
  phrasing_ops: 2
  slug: google-update-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: Operations related to Usersmecalendarlist
  name: Google User Calendars API
  phrasing_intents:
  - id: googleGetcalendarlist
    intent: Get one calendar from my list
    question: How do I look up a single calendar on my calendar list by its ID?
  - id: googleUpdatecalendarlist
    intent: Replace a calendar on my list
    question: Can I overwrite a calendar entry on my calendar list with a full update?
  - id: googlePatchcalendarlist
    intent: Patch a calendar on my list
    question: Can I change just the color of a calendar on my list?
  - id: googleRemovecalendaronlist
    intent: Remove a calendar from my list
    question: How do I take a calendar off my calendar list?
  - id: googleInsertcalendaronlist
    intent: Add an existing calendar to my list
    question: How do I add a calendar I already have to my calendar list?
  - id: googleListcalendars
    intent: List calendars on a user's list
    question: Which calendars are on a user's calendar list?
  - id: googleWatchcalendarlist
    intent: Watch my calendar list for changes
    question: Can I get notified when calendars are added or removed from my list?
  phrasing_ops: 7
  slug: google-user-calendars-api
- baseURL: https://www.googleapis.com/calendar/v3
  baseurl_source: declared
  description: Operations related to Usersmesettings
  name: Google User Settings API
  phrasing_intents:
  - id: googleListcalendarsettings
    intent: List all calendar user settings
    question: What calendar settings does the signed-in user have?
  - id: googleGetcalendarsettings
    intent: Get one calendar user setting
    question: How do I read a single calendar setting by name?
  - id: googleWatchcalendarsettings
    intent: Watch calendar settings for changes
    question: Can I get notified when a calendar setting changes?
  phrasing_ops: 3
  slug: google-user-settings-api
- baseURL: https://drivelabels.googleapis.com
  baseurl_source: declared
  description: Operations related to Users
  name: Google Users API
  phrasing_intents:
  - id: googleDrivelabelsUsersGetcapabilities
    intent: Get a user's capabilities
    question: What can a user do in Drive labels?
  - id: postGmailV1UsersByUserIdWatch
    intent: Watch a user's mailbox for changes
    question: How do I get push notifications when a user receives new mail?
  phrasing_ops: 2
  slug: google-users-api
- baseURL: https://www.googleapis.com/books/v1
  baseurl_source: declared
  description: The Volumes API from Google — 2 operation(s) for volumes.
  name: Google Volumes API
  phrasing_intents:
  - id: listVolumes
    intent: Search books by keyword
    question: How do I find books about a given topic?
  - id: getVolume
    intent: Get a book's details
    question: How do I look up one book by its ID?
  phrasing_ops: 2
  slug: google-volumes-api
artifact_total: 441
asyncapis:
- description: ''
  name: Google Webhooks
  slug: google-webhooks
collections:
- collection_type: open
  name: Google Books API
  slug: open-books-api
- collection_type: open
  name: Google Books About API
  slug: open-google-about-api
- collection_type: open
  name: Google Books About Activity API
  slug: open-google-activity-api
- collection_type: open
  name: Google Books About Address API
  slug: open-google-address-api
- collection_type: open
  name: Google Books About Addresses API
  slug: open-google-addresses-api
- collection_type: open
  name: Google Books About Append API
  slug: open-google-append-api
- collection_type: open
  name: Google Books About Applications API
  slug: open-google-applications-api
- collection_type: open
  name: Google Books About Attachments API
  slug: open-google-attachments-api
- collection_type: open
  name: Google Books About Audio Understanding API
  slug: open-google-audio-understanding-api
- collection_type: open
  name: Google Books About Auto API
  slug: open-google-auto-api
- collection_type: open
  name: Google Books About Batch API
  slug: open-google-batch-api
- collection_type: open
  name: Google Books About Bookshelves API
  slug: open-google-bookshelves-api
- collection_type: open
  name: Google Books About Calendar ACL Rules API
  slug: open-google-calendar-acl-rules-api
- collection_type: open
  name: Google Books About Calendar ACLs API
  slug: open-google-calendar-acls-api
- collection_type: open
  name: Google Calendar API
  slug: open-google-calendar-api
- collection_type: open
  name: Google Books About Calendar Events API
  slug: open-google-calendar-events-api
- collection_type: open
  name: Google Books About Calendars API
  slug: open-google-calendars-api
- collection_type: open
  name: Google Books About Changes API
  slug: open-google-changes-api
- collection_type: open
  name: Google Books About Channels API
  slug: open-google-channels-api
- collection_type: open
  name: Google Books About Clear API
  slug: open-google-clear-api
- collection_type: open
  name: Google Books About Colors API
  slug: open-google-colors-api
- collection_type: open
  name: Google Books About Comments API
  slug: open-google-comments-api
- collection_type: open
  name: Google Books About Content Generation API
  slug: open-google-content-generation-api
- collection_type: open
  name: Google Books About Copy API
  slug: open-google-copy-api
- collection_type: open
  name: Google Books About Create API
  slug: open-google-create-api
- collection_type: open
  name: Google Books About Data API
  slug: open-google-data-api
- collection_type: open
  name: Google Books About Delegates API
  slug: open-google-delegates-api
- collection_type: open
  name: Google Books About Deletes API
  slug: open-google-deletes-api
- collection_type: open
  name: Google Books About Developer API
  slug: open-google-developer-api
- collection_type: open
  name: Google Books About Disables API
  slug: open-google-disables-api
- collection_type: open
  name: Google Docs API
  slug: open-google-docs-api
- collection_type: open
  name: Google Books About Document Understanding API
  slug: open-google-document-understanding-api
- collection_type: open
  name: Google Books About Documents API
  slug: open-google-documents-api
- collection_type: open
  name: Google Books About Drafts API
  slug: open-google-drafts-api
- collection_type: open
  name: Google Drive Activity API
  slug: open-google-drive-activity-api
- collection_type: open
  name: Google Drive API
  slug: open-google-drive-api
- collection_type: open
  name: Google Drive Labels API
  slug: open-google-drive-labels-api
- collection_type: open
  name: Google Books About Drives API
  slug: open-google-drives-api
- collection_type: open
  name: Google Books About Enables API
  slug: open-google-enables-api
- collection_type: open
  name: Google Books About File Api API
  slug: open-google-file-api-api
- collection_type: open
  name: Google Books About Files API
  slug: open-google-files-api
- collection_type: open
  name: Google Books About Filter API
  slug: open-google-filter-api
- collection_type: open
  name: Google Books About Free Busy API
  slug: open-google-free-busy-api
- collection_type: open
  name: Google Gemini API
  slug: open-google-gemini-api
- collection_type: open
  name: Google Books About Get API
  slug: open-google-get-api
- collection_type: open
  name: Google Gmail API
  slug: open-google-gmail-api
- collection_type: open
  name: Google Books About History API
  slug: open-google-history-api
- collection_type: open
  name: Google Books About Image Generation API
  slug: open-google-image-generation-api
- collection_type: open
  name: Google Books About Import API
  slug: open-google-import-api
- collection_type: open
  name: Google Books About Info API
  slug: open-google-info-api
- collection_type: open
  name: Google Books About Insert API
  slug: open-google-insert-api
- collection_type: open
  name: Google Books About Labels API
  slug: open-google-labels-api
- collection_type: open
  name: Google Books About Language API
  slug: open-google-language-api
- collection_type: open
  name: Google Books About Limits API
  slug: open-google-limits-api
- collection_type: open
  name: Google Books About Lists API
  slug: open-google-lists-api
- collection_type: open
  name: Google Books About Messages API
  slug: open-google-messages-api
- collection_type: open
  name: Google Books About Modify API
  slug: open-google-modify-api
- collection_type: open
  name: Google Books About My Library API
  slug: open-google-my-library-api
- collection_type: open
  name: Google Books About Notifications API
  slug: open-google-notifications-api
- collection_type: open
  name: Google Books About Obliterate API
  slug: open-google-obliterate-api
- collection_type: open
  name: Google Books About Patch API
  slug: open-google-patch-api
- collection_type: open
  name: Google Books About Permissions API
  slug: open-google-permissions-api
- collection_type: open
  name: Google Books About Pop API
  slug: open-google-pop-api
- collection_type: open
  name: Google Books About Profile API
  slug: open-google-profile-api
- collection_type: open
  name: Google Books About Replies API
  slug: open-google-replies-api
- collection_type: open
  name: Google Books About Revisions API
  slug: open-google-revisions-api
- collection_type: open
  name: Google Books About Search API
  slug: open-google-search-api
- collection_type: open
  name: Google Books About Send API
  slug: open-google-send-api
- collection_type: open
  name: Google Books About Sets API
  slug: open-google-sets-api
- collection_type: open
  name: Google Books About Setting API
  slug: open-google-setting-api
- collection_type: open
  name: Google Books About Settings API
  slug: open-google-settings-api
- collection_type: open
  name: Google Books About Sheet API
  slug: open-google-sheet-api
- collection_type: open
  name: Google Sheets API
  slug: open-google-sheets-api
- collection_type: open
  name: Google Books About Speech Generation API
  slug: open-google-speech-generation-api
- collection_type: open
  name: Google Books About Stop API
  slug: open-google-stop-api
- collection_type: open
  name: Google Books About Streaming API
  slug: open-google-streaming-api
- collection_type: open
  name: Google Books About Team Drives API
  slug: open-google-team-drives-api
- collection_type: open
  name: Google Books About Threads API
  slug: open-google-threads-api
- collection_type: open
  name: Google Books About Trash API
  slug: open-google-trash-api
- collection_type: open
  name: Google Books About Update API
  slug: open-google-update-api
- collection_type: open
  name: Google Books About User Calendars API
  slug: open-google-user-calendars-api
- collection_type: open
  name: Google Books About User Settings API
  slug: open-google-user-settings-api
- collection_type: open
  name: Google Books About Users API
  slug: open-google-users-api
- collection_type: open
  name: Google Books About Vacation API
  slug: open-google-vacation-api
- collection_type: open
  name: Google Books About Values API
  slug: open-google-values-api
- collection_type: open
  name: Google Books About Verify API
  slug: open-google-verify-api
- collection_type: open
  name: Google Books About Video Understanding API
  slug: open-google-video-understanding-api
- collection_type: open
  name: Google Books About Volumes API
  slug: open-google-volumes-api
- collection_type: open
  name: Google Books About Watch API
  slug: open-google-watch-api
common:
- group: other
  href: https://artifacts.apis.io/google/overlays/google-colors-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-colors-api-certification-overlay.yaml
- group: build
  href: https://artifacts.apis.io/google/mcp/google-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/google-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/google/well-known/google-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-www-security.txt
- group: build
  href: https://artifacts.apis.io/google/cli/google-cli.yml
  title: ''
  type: CLI
  url: cli/google-cli.yml
- group: design
  href: https://artifacts.apis.io/google/conventions/google-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-conventions.yml
- group: design
  href: https://artifacts.apis.io/google/conventions/google-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/deprecation
- group: design
  href: https://artifacts.apis.io/google/lifecycle/google-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/google/llms/google-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-llms.txt
- group: agent
  href: https://artifacts.apis.io/google/mcp/google-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-mcp.yml
- group: build
  href: https://artifacts.apis.io/google/integrations/google-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google/finops/google-finops.yml
  title: ''
  type: FinOps
  url: finops/google-finops.yml
- group: operate
  href: https://artifacts.apis.io/google/rate-limits/google-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/google/rules/google-rules.yml
  title: ''
  type: Spectral
  url: rules/google-rules.yml
- group: design
  href: https://artifacts.apis.io/google/json-ld/google-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-context.jsonld
- group: design
  href: https://artifacts.apis.io/google/vocabulary/google-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/google/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google/asyncapi/google-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/google-webhooks.yml
- group: design
  href: https://artifacts.apis.io/google/data-model/google-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google/changelog/google-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-changelog.yml
- group: design
  href: https://artifacts.apis.io/google/errors/google-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google/conformance/google-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google/well-known/google-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-well-known.yml
- group: other
  href: https://artifacts.apis.io/google/hosts/google-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-hosts.yml
- group: build
  href: https://artifacts.apis.io/google/packages/google-packages.yml
  title: ''
  type: SDKs
  url: packages/google-packages.yml
- group: build
  href: https://artifacts.apis.io/google/packages/google-packages.yml
  title: ''
  type: Packages
  url: packages/google-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1762011723:1791052452199182
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/pubsub/pricing
- group: commercial
  href: https://artifacts.apis.io/google/plans/google-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google/capabilities/google-capability-edges.yml
  title: Google Business Capability Map
  type: CapabilityMap
  url: capabilities/google-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/google/agentic-access/google-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google/security/google-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google/security/google-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google/authentication/google-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google/scopes/google-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-scopes.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/
- group: other
  title: ''
  type: Google Cloud
  url: https://cloud.google.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.google.com/
- group: company
  title: ''
  type: Blog
  url: https://developers.googleblog.com/en/
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/apis/dashboard?project=api-project-111046942866
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/googledevelopers/
- group: other
  title: ''
  type: Events
  url: https://developers.google.com/events
- group: operate
  title: ''
  type: Community
  url: https://developers.google.com/community
- group: commercial
  title: Privacy Policy  Privacy & Terms  Google
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: start
  title: Google for Developers - from AI and Cloud to Mobile and Web
  type: Portal
  url: https://developers.google.com/
- group: operate
  title: Discord
  type: Discord
  url: https://discord.com/invite/google-dev-community
- group: learn
  title: Videos
  type: Videos
  url: https://www.youtube.com/channel/UC_x5XG1OV2P6uZZ5FSM9Ttw
- group: other
  title: APIs & Services  APIs & Services  API Evangelist  Google Cloud console
  type: Explorer
  url: https://console.cloud.google.com/apis/dashboard?pli=1&inv=1&invt=Ab3RcQ&project=api-project-111046942866
- group: commercial
  title: Google Developers Site Terms of Service \_|\_ Google for Developers
  type: TermsOfService
  url: https://developers.google.com/terms/site-terms
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.anthropic.com/pricing#api
- group: commercial
  title: Plans
  type: Plans
  url: https://gemini.google/subscriptions/
- group: other
  title: Tiers
  type: Tiers
  url: https://docs.anthropic.com/en/api/service-tiers
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://ai.google.dev/gemini-api/docs/rate-limits#current-rate-limits
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: other
  title: ''
  type: X
  url: https://x.com/googledevs
- group: operate
  title: ''
  type: Forums
  url: https://discuss.google.dev/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/google
- group: start
  title: ''
  type: Signup
  url: https://console.cloud.google.com/
- group: docs
  title: Google Cloud MCP servers
  type: Documentation
  url: https://docs.cloud.google.com/mcp/overview
- group: docs
  title: gcloud CLI
  type: Documentation
  url: https://cloud.google.com/sdk/gcloud
- group: other
  title: ''
  type: APIExplorer
  url: https://developers.google.com/apis-explorer
- group: other
  title: ''
  type: ProductDirectory
  url: https://developers.google.com/products
- group: other
  title: ''
  type: DataPolicy
  url: https://developers.google.com/terms/api-services-user-data-policy
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google/terms/google-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google/privacy/google-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/google/data-license/google-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/elephant-goldfish-model
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/rust-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/lightflow
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/skills_lint.dart
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/agents-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/mantis
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/agentmesh
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/esmeralda
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/agents-cli-extensions
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/aetherux
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/langextract
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/ax
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/three-live
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/google/xrblocks
created: '2023-11-08'
description: Google is the parent of the Google API estate, publishing public APIs across Google Cloud (compute, data, AI and the Apigee API platform), Google Workspace (Gmail, Drive, Docs, Calendar, Meet), Maps, YouTube, Ads, Analytics, Firebase and Android. Its APIs are documented at developers.google.com and described machine-readably through the Google APIs Discovery Service.
features:
- 'Google (Cloud + Ads + Workspace + Maps + YouTube): hundreds of services across Cloud + Ads + Productivity'
- 'Detailed pricing: see https://cloud.google.com/pricing'
- 'Service: Compute Engine'
- 'Service: Cloud Storage'
- 'Service: Cloud SQL'
- 'Service: Spanner'
- 'Service: Firestore'
- 'Service: BigQuery'
- 'Service: Bigtable'
- 'Service: Cloud Functions (Gen 2)'
- 'Service: Cloud Run'
- 'Service: GKE (Kubernetes)'
- 'Service: Cloud Load Balancing'
- 'Service: Cloud CDN'
- 'Service: Cloud DNS'
- 'Service: VPC'
- 'Service: IAM'
- 'Service: Cloud KMS'
- 'Service: Secret Manager'
- 'Service: Cloud Monitoring'
- 'Service: Cloud Logging'
- 'Service: Cloud Trace'
- 'Service: Vertex AI / Gemini API'
- 'Service: Cloud Translation'
- 'Service: Speech-to-Text'
- 'Service: Text-to-Speech'
- 'Service: Vision AI'
- 'Service: Natural Language AI'
- 'Service: Document AI'
- 'Service: Maps Platform'
- 'Service: Apigee (API management)'
- 'Service: Pub/Sub'
- 'Service: Dataflow'
- 'Service: Dataproc'
- 'Service: Composer (Airflow)'
- 'Service: Looker (BI)'
- 'Service: Cloud Build'
- 'Service: Artifact Registry'
- 'Service: Google Ads API'
- 'Service: Google Search Console API'
- 'Service: Google Analytics 4 API'
- 'Service: YouTube Data API'
- 'Service: YouTube Live Streaming API'
- 'Service: Google Workspace API'
- 'Service: Google Drive API'
- 'Service: Google Calendar API'
- 'Service: Gmail API'
- 'Service: Google Maps Platform'
finops:
- has_sources: true
  method: derived
  name: Google Finops
  primary_unit: tib
  service_category: ''
  slug: google-finops
  template: false
image: https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png
json_schemas:
- name: About
  property_count: 13
  slug: google-about
- name: AppList
  property_count: 4
  slug: google-app-list
- name: App
  property_count: 24
  slug: google-app
- name: BatchUpdateDocumentRequest
  property_count: 2
  slug: google-batch-update-document-request
- name: BatchUpdateDocumentResponse
  property_count: 3
  slug: google-batch-update-document-response
- name: Bookshelf
  property_count: 10
  slug: google-bookshelf
- name: BookshelvesResponse
  property_count: 2
  slug: google-bookshelves-response
- name: CalendarsAclGetResponse
  property_count: 5
  slug: google-calendars-acl-get-response
- name: CalendarsAclGetResponse1
  property_count: 5
  slug: google-calendars-acl-get-response1
- name: CalendarsAclPatchRequest
  property_count: 0
  slug: google-calendars-acl-patch-request
- name: CalendarsAclPatchResponse
  property_count: 5
  slug: google-calendars-acl-patch-response
- name: CalendarsAclPostRequest
  property_count: 0
  slug: google-calendars-acl-post-request
- name: CalendarsAclPostResponse
  property_count: 5
  slug: google-calendars-acl-post-response
- name: CalendarsAclPutRequest
  property_count: 0
  slug: google-calendars-acl-put-request
- name: CalendarsAclPutResponse
  property_count: 5
  slug: google-calendars-acl-put-response
- name: CalendarsAclWatchPostRequest
  property_count: 0
  slug: google-calendars-acl-watch-post-request
- name: CalendarsAclWatchPostResponse
  property_count: 10
  slug: google-calendars-acl-watch-post-response
- name: CalendarsEventsImportPostRequest
  property_count: 0
  slug: google-calendars-events-import-post-request
- name: CalendarsEventsPatchRequest
  property_count: 0
  slug: google-calendars-events-patch-request
- name: CalendarsEventsPostRequest
  property_count: 0
  slug: google-calendars-events-post-request
- name: CalendarsEventsPutRequest
  property_count: 0
  slug: google-calendars-events-put-request
- name: CalendarsEventsWatchPostRequest
  property_count: 0
  slug: google-calendars-events-watch-post-request
- name: CalendarsEventsWatchPostResponse
  property_count: 10
  slug: google-calendars-events-watch-post-response
- name: CalendarsGetResponse
  property_count: 8
  slug: google-calendars-get-response
- name: CalendarsPatchRequest
  property_count: 0
  slug: google-calendars-patch-request
- name: CalendarsPatchResponse
  property_count: 8
  slug: google-calendars-patch-response
- name: CalendarsPostRequest
  property_count: 0
  slug: google-calendars-post-request
- name: CalendarsPostResponse
  property_count: 8
  slug: google-calendars-post-response
- name: CalendarsPutRequest
  property_count: 0
  slug: google-calendars-put-request
- name: ChangeList
  property_count: 4
  slug: google-change-list
- name: Channel
  property_count: 10
  slug: google-channel
- name: ChannelsStopPostRequest
  property_count: 0
  slug: google-channels-stop-post-request
- name: ColorsGetResponse
  property_count: 4
  slug: google-colors-get-response
- name: Comment
  property_count: 12
  slug: google-comment
- name: CountTokensResponse
  property_count: 2
  slug: google-count-tokens-response
- name: Document
  property_count: 16
  slug: google-document
- name: DriveList
  property_count: 3
  slug: google-drive-list
- name: Drive
  property_count: 12
  slug: google-drive
- name: FileList
  property_count: 4
  slug: google-file-list
- name: File
  property_count: 62
  slug: google-file
- name: FileUploadResponse
  property_count: 1
  slug: google-file-upload-response
- name: FilesPostRequest
  property_count: 1
  slug: google-files-post-request
- name: FreeBusyPostRequest
  property_count: 0
  slug: google-free-busy-post-request
- name: FreeBusyPostResponse
  property_count: 5
  slug: google-free-busy-post-response
- name: GenerateContentRequest
  property_count: 3
  slug: google-generate-content-request
- name: GenerateContentResponse
  property_count: 3
  slug: google-generate-content-response
- name: GeneratedIds
  property_count: 3
  slug: google-generated-ids
- name: GmailUsersDraftsGetResponse
  property_count: 2
  slug: google-gmail-users-drafts-get-response
- name: GmailUsersDraftsGetResponse1
  property_count: 3
  slug: google-gmail-users-drafts-get-response1
- name: GmailUsersDraftsPutRequest
  property_count: 0
  slug: google-gmail-users-drafts-put-request
- name: GmailUsersDraftsPutResponse
  property_count: 2
  slug: google-gmail-users-drafts-put-response
- name: GmailUsersHistoryGetResponse
  property_count: 3
  slug: google-gmail-users-history-get-response
- name: GmailUsersLabelsGetResponse1
  property_count: 10
  slug: google-gmail-users-labels-get-response1
- name: GmailUsersLabelsPostResponse
  property_count: 10
  slug: google-gmail-users-labels-post-response
- name: GmailUsersMessagesGetResponse
  property_count: 3
  slug: google-gmail-users-messages-get-response
- name: GmailUsersMessagesPostRequest
  property_count: 0
  slug: google-gmail-users-messages-post-request
- name: GmailUsersThreadsGetResponse
  property_count: 4
  slug: google-gmail-users-threads-get-response
- name: GmailUsersThreadsGetResponse1
  property_count: 3
  slug: google-gmail-users-threads-get-response1
- name: GmailUsersWatchPostRequest
  property_count: 0
  slug: google-gmail-users-watch-post-request
- name: GmailUsersWatchPostResponse
  property_count: 2
  slug: google-gmail-users-watch-post-response
- name: GoogleAppsDriveLabelsV2DeltaUpdateLabelRequest
  property_count: 5
  slug: google-google-apps-drive-labels-v2-delta-update-label-request
- name: GoogleAppsDriveLabelsV2DisableLabelRequest
  property_count: 5
  slug: google-google-apps-drive-labels-v2-disable-label-request
- name: GoogleAppsDriveLabelsV2LabelLimits
  property_count: 7
  slug: google-google-apps-drive-labels-v2-label-limits
- name: GoogleAppsDriveLabelsV2LabelPermission
  property_count: 6
  slug: google-google-apps-drive-labels-v2-label-permission
- name: GoogleAppsDriveLabelsV2Label
  property_count: 22
  slug: google-google-apps-drive-labels-v2-label
- name: GoogleAppsDriveLabelsV2PublishLabelRequest
  property_count: 3
  slug: google-google-apps-drive-labels-v2-publish-label-request
- name: GoogleAppsDriveLabelsV2UpdateLabelCopyModeRequest
  property_count: 4
  slug: google-google-apps-drive-labels-v2-update-label-copy-mode-request
- name: GoogleAppsDriveLabelsV2UserCapabilities
  property_count: 5
  slug: google-google-apps-drive-labels-v2-user-capabilities
- name: ImageGenerationRequest
  property_count: 2
  slug: google-image-generation-request
- name: ImageGenerationResponse
  property_count: 3
  slug: google-image-generation-response
- name: LabelList
  property_count: 3
  slug: google-label-list
- name: MeSettingsWatchPostRequest
  property_count: 0
  slug: google-me-settings-watch-post-request
- name: MeSettingsWatchPostResponse
  property_count: 10
  slug: google-me-settings-watch-post-response
- name: ModelsPostRequest
  property_count: 1
  slug: google-models-post-request
- name: ModelsPostResponse
  property_count: 0
  slug: google-models-post-response
- name: ModifyLabelsRequest
  property_count: 2
  slug: google-modify-labels-request
- name: PermissionList
  property_count: 3
  slug: google-permission-list
- name: Permission
  property_count: 15
  slug: google-permission
- name: QueryDriveActivityRequest
  property_count: 6
  slug: google-query-drive-activity-request
- name: QueryDriveActivityResponse
  property_count: 2
  slug: google-query-drive-activity-response
- name: ReplyList
  property_count: 3
  slug: google-reply-list
- name: Reply
  property_count: 9
  slug: google-reply
- name: RevisionList
  property_count: 3
  slug: google-revision-list
- name: Revision
  property_count: 14
  slug: google-revision
- name: SettingsCseIdentitiesGetResponse
  property_count: 2
  slug: google-settings-cse-identities-get-response
- name: SettingsCseIdentitiesPatchRequest
  property_count: 0
  slug: google-settings-cse-identities-patch-request
- name: SettingsCseIdentitiesPatchResponse
  property_count: 3
  slug: google-settings-cse-identities-patch-response
- name: SettingsCseKeypairsGetResponse
  property_count: 7
  slug: google-settings-cse-keypairs-get-response
- name: SettingsCseKeypairsGetResponse1
  property_count: 2
  slug: google-settings-cse-keypairs-get-response1
- name: SettingsCseKeypairsPostRequest
  property_count: 0
  slug: google-settings-cse-keypairs-post-request
- name: SettingsCseKeypairsPostRequest1
  property_count: 0
  slug: google-settings-cse-keypairs-post-request1
- name: SettingsCseKeypairsPostRequest2
  property_count: 0
  slug: google-settings-cse-keypairs-post-request2
- name: SettingsCseKeypairsPostRequest3
  property_count: 0
  slug: google-settings-cse-keypairs-post-request3
- name: SettingsCseKeypairsPostResponse
  property_count: 7
  slug: google-settings-cse-keypairs-post-response
- name: SettingsCseKeypairsPostResponse1
  property_count: 7
  slug: google-settings-cse-keypairs-post-response1
- name: SettingsCseKeypairsPostResponse2
  property_count: 7
  slug: google-settings-cse-keypairs-post-response2
- name: SettingsSendAsSmimeInfoGetResponse1
  property_count: 1
  slug: google-settings-send-as-smime-info-get-response1
- name: SettingsSendAsSmimeInfoPostRequest
  property_count: 0
  slug: google-settings-send-as-smime-info-post-request
- name: SettingsSendAsSmimeInfoPostResponse
  property_count: 7
  slug: google-settings-send-as-smime-info-post-response
- name: SpeechGenerationRequest
  property_count: 2
  slug: google-speech-generation-request
- name: SpeechGenerationResponse
  property_count: 2
  slug: google-speech-generation-response
- name: SpreadsheetsDeveloperMetadataGetResponse
  property_count: 5
  slug: google-spreadsheets-developer-metadata-get-response
- name: SpreadsheetsDeveloperMetadatasearchPostRequest
  property_count: 0
  slug: google-spreadsheets-developer-metadatasearch-post-request
- name: SpreadsheetsDeveloperMetadatasearchPostResponse
  property_count: 1
  slug: google-spreadsheets-developer-metadatasearch-post-response
- name: SpreadsheetsGetResponse
  property_count: 8
  slug: google-spreadsheets-get-response
- name: SpreadsheetsPostRequest
  property_count: 0
  slug: google-spreadsheets-post-request
- name: SpreadsheetsPostRequest1
  property_count: 0
  slug: google-spreadsheets-post-request1
- name: SpreadsheetsPostRequest2
  property_count: 0
  slug: google-spreadsheets-post-request2
- name: SpreadsheetsPostResponse
  property_count: 8
  slug: google-spreadsheets-post-response
- name: SpreadsheetsPostResponse1
  property_count: 3
  slug: google-spreadsheets-post-response1
- name: SpreadsheetsPostResponse2
  property_count: 8
  slug: google-spreadsheets-post-response2
- name: SpreadsheetsSheetsPostRequest
  property_count: 0
  slug: google-spreadsheets-sheets-post-request
- name: SpreadsheetsSheetsPostResponse
  property_count: 10
  slug: google-spreadsheets-sheets-post-response
- name: SpreadsheetsValuesPostRequest
  property_count: 0
  slug: google-spreadsheets-values-post-request
- name: SpreadsheetsValuesPostRequest1
  property_count: 0
  slug: google-spreadsheets-values-post-request1
- name: SpreadsheetsValuesPostResponse
  property_count: 0
  slug: google-spreadsheets-values-post-response
- name: SpreadsheetsValuesPostResponse1
  property_count: 2
  slug: google-spreadsheets-values-post-response1
- name: SpreadsheetsValuesPutRequest
  property_count: 0
  slug: google-spreadsheets-values-put-request
- name: SpreadsheetsValuesPutResponse
  property_count: 0
  slug: google-spreadsheets-values-put-response
- name: SpreadsheetsValuesbatchClearByDataFilterPostRequest
  property_count: 0
  slug: google-spreadsheets-valuesbatch-clear-by-data-filter-post-request
- name: SpreadsheetsValuesbatchClearByDataFilterPostResponse
  property_count: 2
  slug: google-spreadsheets-valuesbatch-clear-by-data-filter-post-response
- name: SpreadsheetsValuesbatchClearPostResponse
  property_count: 2
  slug: google-spreadsheets-valuesbatch-clear-post-response
- name: SpreadsheetsValuesbatchGetByDataFilterPostRequest
  property_count: 0
  slug: google-spreadsheets-valuesbatch-get-by-data-filter-post-request
- name: SpreadsheetsValuesbatchGetByDataFilterPostResponse
  property_count: 0
  slug: google-spreadsheets-valuesbatch-get-by-data-filter-post-response
- name: SpreadsheetsValuesbatchUpdateByDataFilterPostRequest
  property_count: 0
  slug: google-spreadsheets-valuesbatch-update-by-data-filter-post-request
- name: SpreadsheetsValuesbatchUpdateByDataFilterPostResponse
  property_count: 0
  slug: google-spreadsheets-valuesbatch-update-by-data-filter-post-response
- name: StartPageToken
  property_count: 2
  slug: google-start-page-token
- name: TeamDriveList
  property_count: 3
  slug: google-team-drive-list
- name: TeamDrive
  property_count: 11
  slug: google-team-drive
- name: UsersCalendarListGetResponse
  property_count: 5
  slug: google-users-calendar-list-get-response
- name: UsersDraftsSendPostRequest
  property_count: 0
  slug: google-users-drafts-send-post-request
- name: UsersDraftsSendPostResponse
  property_count: 9
  slug: google-users-drafts-send-post-response
- name: UsersMeCalendarListPatchRequest
  property_count: 0
  slug: google-users-me-calendar-list-patch-request
- name: UsersMeCalendarListPatchResponse
  property_count: 19
  slug: google-users-me-calendar-list-patch-response
- name: UsersMeCalendarListPostRequest
  property_count: 0
  slug: google-users-me-calendar-list-post-request
- name: UsersMeCalendarListPostResponse
  property_count: 19
  slug: google-users-me-calendar-list-post-response
- name: UsersMeCalendarListPutRequest
  property_count: 0
  slug: google-users-me-calendar-list-put-request
- name: UsersMeSettingsGetResponse
  property_count: 5
  slug: google-users-me-settings-get-response
- name: UsersMessagesAttachmentsGetResponse
  property_count: 3
  slug: google-users-messages-attachments-get-response
- name: UsersMessagesBatchModifyPostRequest
  property_count: 0
  slug: google-users-messages-batch-modify-post-request
- name: UsersMessagesImportPostRequest
  property_count: 0
  slug: google-users-messages-import-post-request
- name: UsersMessagesImportPostResponse
  property_count: 9
  slug: google-users-messages-import-post-response
- name: UsersMessagesModifyPostRequest
  property_count: 0
  slug: google-users-messages-modify-post-request
- name: UsersMessagesModifyPostResponse
  property_count: 9
  slug: google-users-messages-modify-post-response
- name: UsersMessagesSendPostRequest
  property_count: 0
  slug: google-users-messages-send-post-request
- name: UsersMessagesSendPostResponse
  property_count: 9
  slug: google-users-messages-send-post-response
- name: UsersMessagesTrashPostResponse
  property_count: 9
  slug: google-users-messages-trash-post-response
- name: UsersMessagesUntrashPostResponse
  property_count: 9
  slug: google-users-messages-untrash-post-response
- name: UsersSettingsAutoForwardingGetResponse
  property_count: 3
  slug: google-users-settings-auto-forwarding-get-response
- name: UsersSettingsAutoForwardingPutRequest
  property_count: 0
  slug: google-users-settings-auto-forwarding-put-request
- name: UsersSettingsAutoForwardingPutResponse
  property_count: 3
  slug: google-users-settings-auto-forwarding-put-response
- name: UsersSettingsDelegatesGetResponse
  property_count: 2
  slug: google-users-settings-delegates-get-response
- name: UsersSettingsDelegatesGetResponse1
  property_count: 1
  slug: google-users-settings-delegates-get-response1
- name: UsersSettingsFiltersGetResponse1
  property_count: 1
  slug: google-users-settings-filters-get-response1
- name: UsersSettingsFiltersPostRequest
  property_count: 0
  slug: google-users-settings-filters-post-request
- name: UsersSettingsForwardingAddressesGetResponse
  property_count: 2
  slug: google-users-settings-forwarding-addresses-get-response
- name: UsersSettingsForwardingAddressesGetResponse1
  property_count: 1
  slug: google-users-settings-forwarding-addresses-get-response1
- name: UsersSettingsForwardingAddressesPostRequest
  property_count: 0
  slug: google-users-settings-forwarding-addresses-post-request
- name: UsersSettingsForwardingAddressesPostResponse
  property_count: 2
  slug: google-users-settings-forwarding-addresses-post-response
- name: UsersSettingsImapPutRequest
  property_count: 0
  slug: google-users-settings-imap-put-request
- name: UsersSettingsImapPutResponse
  property_count: 4
  slug: google-users-settings-imap-put-response
- name: UsersSettingsLanguagePutRequest
  property_count: 0
  slug: google-users-settings-language-put-request
- name: UsersSettingsLanguagePutResponse
  property_count: 1
  slug: google-users-settings-language-put-response
- name: UsersSettingsPopPutRequest
  property_count: 0
  slug: google-users-settings-pop-put-request
- name: UsersSettingsPopPutResponse
  property_count: 2
  slug: google-users-settings-pop-put-response
- name: UsersSettingsSendAsGetResponse
  property_count: 9
  slug: google-users-settings-send-as-get-response
- name: UsersSettingsSendAsGetResponse1
  property_count: 1
  slug: google-users-settings-send-as-get-response1
- name: UsersSettingsSendAsPatchRequest
  property_count: 0
  slug: google-users-settings-send-as-patch-request
- name: UsersSettingsSendAsPatchResponse
  property_count: 9
  slug: google-users-settings-send-as-patch-response
- name: UsersSettingsSendAsPutRequest
  property_count: 0
  slug: google-users-settings-send-as-put-request
- name: UsersSettingsSendAsPutResponse
  property_count: 9
  slug: google-users-settings-send-as-put-response
- name: UsersSettingsVacationPutRequest
  property_count: 0
  slug: google-users-settings-vacation-put-request
- name: UsersSettingsVacationPutResponse
  property_count: 8
  slug: google-users-settings-vacation-put-response
- name: UsersThreadsModifyPostRequest
  property_count: 0
  slug: google-users-threads-modify-post-request
- name: UsersThreadsModifyPostResponse
  property_count: 4
  slug: google-users-threads-modify-post-response
- name: UsersThreadsTrashPostResponse
  property_count: 4
  slug: google-users-threads-trash-post-response
- name: Volume
  property_count: 9
  slug: google-volume
- name: VolumesResponse
  property_count: 3
  slug: google-volumes-response
jsonld:
- class_count: 120
  name: Google Context
  property_count: 259
  slug: google-context
layout: provider
mcp_servers:
- description: Google publishes managed remote MCP servers. Google Cloud documents remote MCP servers (supporting MCP version 2026-07-28) at docs.cloud.google.com/mcp/overview; Google Maps Platform documents the Map
  name: Google MCP servers
  slug: google-mcp-servers
modified: '2026-09-16'
name: Google
nav: Providers
network: true
overview: 'Google publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 113 APIs, including About API, Activity API, Address API, and 110 more. Tagged areas include Advertising, Cloud, Developers, Google, and Platform.


  The Google catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Google''s developer surface includes CLI, changelog, documentation, pricing, authentication, engineering blog, developer console, and 79 more developer resources.'
plans:
- name: Google Plans Pricing
  plan_count: 10
  slug: google-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 2
  name: Google Rate Limits
  slug: google-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Google API Rules
  rule_count: 70
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 16
  slug: google-rules
scopes:
- name: Google Scopes
  scope_count: 18
  slug: google-scopes
  summary_line: 18 scopes · implicit/authorizationCode
score:
  band: exemplar
  composite: 70.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.58
  coverage:
    artifact_dirs: 46
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 80.8
    discoverability: 63.3
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 70.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 67
    mcp: first-party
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
    score: 11.1
screenshot: https://apis.io/screenshots/google/google-2026-06-20T182002.png
security:
- kind: authentication
  name: Google Authentication
  slug: google-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Google Domain Security
  slug: google-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Vulnerability Disclosure
  slug: google-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: google-data-get-and-update-sheet-by-data-filter
  slug: google-data-get-and-update-sheet-by-data-filter
  url: https://artifacts.apis.io/google/skills/google-data-get-and-update-sheet-by-data-filter.md
slug: google
tags:
- Advertising
- Cloud
- Developers
- Google
- Platform
- Search
- T1
- Agentic Commerce
- Universal Commerce Protocol
- AP2
- A2A
website: https://www.google.com/
---
