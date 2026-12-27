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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 2
  name: Withings Agentic Access
  operation_count: 62
  slug: withings-agentic-access
  summary_line: 62 operations · 61 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Withings Mobile SDK allows developers to integrate Withings health data directly into iOS and Android mobile applications. The SDK handles device pairing, data synchronization, and health metric c
  name: Withings Mobile SDK
  slug: withings-mobile-sdk
- description: The Withings Advanced Research API provides access to detailed and granular health biomarker data for academic and clinical research purposes, including full biomarker packs with extended data sets be
  name: Withings Advanced Research API
  slug: withings-advanced-research-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: These webservices allows you to get user's answers from surveys
  name: Withings Answers API
  phrasing_intents:
  - id: answersv2-get
    intent: Get survey answers for a user
    question: How do I pull survey answers a user gave over a date range?
  phrasing_ops: 1
  slug: withings-answers-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: The device API from Withings — 3 operation(s) for device.
  name: Withings Device API
  phrasing_intents:
  - id: devicev2-disablefeature
    intent: Disable a feature on a device
    question: How do I turn off a feature on a partner device?
  - id: devicev2-enablefeature
    intent: Enable or disable a device feature
    question: How do I turn on a sensor feature on a device?
  - id: devicev2-endpartnerprogram
    intent: End a partner program on a device
    question: How do I end a partner program on a device?
  phrasing_ops: 3
  slug: withings-device-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: The following services are part of the Logistics APIs. Refer to [this section](/developer-guide/v3/integration-guide/dropship-only/logistics-api/overview-create-order) for more information. The Logist
  name: Withings Dropshipment API
  phrasing_intents:
  - id: dropshipmentv2-createorder
    intent: Ship devices to a customer without creating a user
    question: How do I ship a device to a customer without creating a user account for them?
  - id: dropshipmentv2-createuserorder
    intent: Ship devices to a customer and create a user account
    question: How do I ship a device to a customer and create a user account for them at the same time?
  - id: dropshipmentv2-delete
    intent: Cancel a dropshipment order
    question: Can I cancel a dropshipment order that hasn't shipped yet?
  - id: dropshipmentv2-getorderstatus
    intent: Get dropshipment order status (deprecated)
    question: What is the status of my dropshipment order?
  - id: dropshipmentv2-update
    intent: Update a dropshipment order
    question: Can I change the shipping address on a dropshipment order?
  phrasing_ops: 5
  slug: withings-dropshipment-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: Returns ECG (EKG) signal points in micro-volt (μV). You can use the [Heart - List](#operation/heartv2-list) service to get the list of ECG records and their corresponding ```signalid``` and then use [
  name: Withings Heart API
  phrasing_intents:
  - id: heartv2-get
    intent: Get the ECG signal points
    question: How do I get the microvolt ECG signal points for a heart recording?
  - id: heartv2-list
    intent: List ECG recordings and Afib classification
    question: Which ECG recordings did I take in a given period?
  phrasing_ops: 2
  slug: withings-heart-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: The following services gives access to several types of Health Data collected by a user. The data are only available once a synchronization occured between the device and Withings servers (which might
  name: Withings Measure API
  phrasing_intents:
  - id: measure-getmeas
    intent: Get a user's stored measures
    question: How do I pull stored weight, fat mass and fat ratio readings for a user?
  - id: measurev2-confirmuser
    intent: Confirm a user's measure
    question: How do I mark a user's measure as confirmed?
  - id: measurev2-getactivity
    intent: Get daily aggregated activity data
    question: How do I get a user's daily step, distance and elevation totals?
  - id: measurev2-getintradayactivity
    intent: Get high-frequency activity data
    question: How do I get a user's steps and calories captured at high frequency?
  - id: measurev2-getworkouts
    intent: Get workout summaries
    question: How do I get summaries of a user's workouts?
  phrasing_ops: 5
  slug: withings-measure-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: These services will allow you to be notified when new data is collected by Withings devices, or when specific events happen. Learn more about our notification services in [the dedicated section](/deve
  name: Withings Notify API
  phrasing_intents:
  - id: notify-get
    intent: Get a user's notification subscription
    question: Which callback URL is my app subscribed to for notifications?
  - id: notify-list
    intent: List my notification configurations
    question: Which notifications have I configured for my devices?
  - id: notify-revoke
    intent: Revoke all notifications for a user
    question: How do I stop all notifications for a user?
  - id: notify-subscribe
    intent: Subscribe a callback URL to notifications
    question: How do I start receiving notifications when new data is collected?
  - id: notify-update
    intent: Update a notification subscription
    question: How do I change the callback URL of an existing subscription?
  phrasing_ops: 5
  slug: withings-notify-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: These webservices allows you to to manage Health Nudges. Read the [Health Nudges Integration Guide](/developer-guide/v3/integration-guide/health-nudges/health-nudge-overview) for more information.
  name: Withings Nudge API
  phrasing_intents:
  - id: nudgev2-create
    intent: Create a nudge screen
    question: How do I show a reminder screen on a Withings device?
  - id: nudgev2-delete
    intent: Delete a nudge screen
    question: How do I remove a nudge screen from a device?
  - id: nudgev2-get
    intent: Get a nudge screen
    question: What text and icon does a specific nudge screen show?
  - id: nudgev2-list
    intent: List nudge screens
    question: Which nudge screens are on my device?
  - id: nudgev2-update
    intent: Update a nudge screen
    question: How do I change the text of an existing nudge screen?
  phrasing_ops: 5
  slug: withings-nudge-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: These webservices allows you to to manage Health Nudges Campaign. Read the [Health Nudges Integration Guide](/developer-guide/v3/integration-guide/health-nudges/health-nudge-overview) for more informa
  name: Withings Nudgecampaign API
  phrasing_intents:
  - id: nudgecampaignv2-addusers
    intent: Add users to a nudge campaign
    question: How do I add users to an existing nudge campaign?
  - id: nudgecampaignv2-create
    intent: Create a nudge campaign
    question: How do I create a nudge campaign that shows a nudge screen?
  - id: nudgecampaignv2-delete
    intent: Delete a nudge campaign
    question: How do I delete a nudge campaign?
  - id: nudgecampaignv2-get
    intent: Get a nudge campaign
    question: What nudge screen and dates does a nudge campaign use?
  - id: nudgecampaignv2-list
    intent: List nudge campaigns
    question: Which nudge campaigns have I created?
  - id: nudgecampaignv2-listusers
    intent: List users in a nudge campaign
    question: Who is enrolled in a nudge campaign?
  - id: nudgecampaignv2-removeusers
    intent: Remove users from a nudge campaign
    question: How do I take users out of a nudge campaign?
  - id: nudgecampaignv2-update
    intent: Update a nudge campaign
    question: How do I change the nudge screen or end date of a campaign?
  phrasing_ops: 8
  slug: withings-nudgecampaign-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: The following services are part of the Logistics APIs. Refer to [this section](/developer-guide/v3/integration-guide/dropship-only/logistics-api/overview-create-order) for more information.
  name: Withings Order API
  phrasing_intents:
  - id: orderv2-getdetail
    intent: Get details of bulk or dropshipment orders
    question: How do I get the details of bulk shipment orders?
  phrasing_ops: 1
  slug: withings-order-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: The following services are part of the Logistics APIs. Refer to [this section](/developer-guide/v3/integration-guide/dropship-only/logistics-api/overview-create-order) for more information.
  name: Withings Signature API
  phrasing_intents:
  - id: signaturev2-getnonce
    intent: Get a nonce for signed requests
    question: How do I get a nonce for signing my partner API requests?
  phrasing_ops: 1
  slug: withings-signature-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: Returns data related to user sleep activities, wether they are captured by an Activity Tracker or a Sleep Monitor. The data are only available once a synchronization occured between the device and Wit
  name: Withings Sleep API
  phrasing_intents:
  - id: sleepv2-get
    intent: Get high-frequency sleep data
    question: Can I get heart rate and breathing rate during sleep for a date range?
  - id: sleepv2-getsummary
    intent: Get sleep activity summaries
    question: Can I get a summary of sleep activity for a date range?
  phrasing_ops: 2
  slug: withings-sleep-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: First the [Stetho - List](#operation/stethov2-list) API should be called to fetch the stetho signalIds which should be fetched individually using the [Stetho - Get](#operation/stethov2-get) API.
  name: Withings Stetho API
  phrasing_intents:
  - id: stethov2-get
    intent: Get a stetho signal
    question: How do I fetch the waveform for one stetho signal?
  - id: stethov2-list
    intent: List stetho signals
    question: Which stetho signals do I have?
  phrasing_ops: 2
  slug: withings-stetho-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: These webservices allows you to to manage user's surveys
  name: Withings Survey API
  phrasing_intents:
  - id: surveyv2-activate
    intent: Activate a survey for users
    question: How do I turn on a survey for a set of users?
  - id: surveyv2-deactivate
    intent: Deactivate a survey for users
    question: How do I stop a survey for a group of users?
  - id: surveyv2-get
    intent: Get a survey's details
    question: What are the details of a survey?
  - id: surveyv2-list
    intent: List surveys
    question: Which surveys exist?
  - id: surveyv2-listusers
    intent: List users on a survey
    question: Who has been invited to a survey?
  phrasing_ops: 5
  slug: withings-survey-api
- baseURL: https://wbsapi.withings.net
  baseurl_source: declared
  description: The user API from Withings — 7 operation(s) for user.
  name: Withings User API
  phrasing_intents:
  - id: userv2-activate
    intent: Create a Withings user and activate devices
    question: How do I create a Withings user and activate their devices with a cellular plan?
  - id: userv2-addtorpm
    intent: Add an existing user to RPM as a patient
    question: How do I add an existing user to the Remote Patient Monitoring platform as a patient?
  - id: userv2-get
    intent: Get a user's profile
    question: What are the details of a user with a given email address?
  - id: userv2-getdevice
    intent: List the user's linked devices
    question: Which smart scales and trackers are linked to my account?
  - id: userv2-getgoals
    intent: Get the user's activity and sleep goals
    question: What are my current step and sleep goals?
  - id: userv2-link
    intent: Link devices to a user's account
    question: How do I link a new device to a user's account?
  - id: userv2-unlink
    intent: Unlink a device from a user
    question: How do I unlink a device from a user's account?
  phrasing_ops: 7
  slug: withings-user-api
- baseURL: https://developer.withings.com
  baseurl_source: declared
  description: <br>The Withings API uses OAuth 2.0, an industry-standard protocol for authorization.<br> OAuth 2.0 enables your application to access user-specific data with a secure and seamless way without requiri
  name: Withings Oauth2 API
  phrasing_intents:
  - id: oauth2-authorize
    intent: Get an OAuth2 authorization URL
    question: How do I send a user to Withings to grant my app access?
  - id: oauth2-getaccesstoken
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into an access token?
  - id: oauth2-recoverauthorizationcode
    intent: Recover an authorization code for a user
    question: Can I get a new authorization code if a user's refresh token stopped working?
  - id: oauth2-listusers
    intent: List users who authorized my app
    question: Which users have authorized my application to access their data?
  - id: oauth2-revoke
    intent: Revoke a user's access to my app
    question: How do I stop my app from accessing a user's data?
  - id: oauth2-getdemoaccess
    intent: Get access to a demo account
    question: Can I get a demo account with dummy data for testing?
  - id: oauth2-createclient
    intent: Create an OAuth2 application
    question: How do I create a new OAuth2 application through the API?
  phrasing_ops: 7
  slug: withings-oauth2-api
- baseURL: https://wbsapi.withings.net/
  baseurl_source: declared
  description: Raw Data webservices are part of the Advanced research API that allows to collect high frequency PPG and accelerometer data (around 25Hz). These APIs are compatible only with the Withings ScanWatch. I
  name: Withings Raw Data API
  phrasing_intents:
  - id: rawdatav2-activate
    intent: Start raw data capture on a device
    question: How do I start collecting accelerometer or optical sensor data from a ScanWatch?
  - id: rawdatav2-deactivate
    intent: Stop raw data capture on a device
    question: How do I stop raw data collection on a device?
  - id: rawdatav2-get
    intent: Fetch captured raw data
    question: How do I download accelerometer or optical sensor data a device captured?
  phrasing_ops: 3
  slug: withings-raw-data-api
artifact_total: 58
asyncapis:
- description: ''
  name: Withings Webhooks
  slug: withings-webhooks
collections:
- collection_type: open
  name: Withings developer documentation answers API
  slug: open-withings-answers-api
- collection_type: open
  name: Withings developer documentation answers device API
  slug: open-withings-device-api
- collection_type: open
  name: Withings developer documentation answers dropshipment API
  slug: open-withings-dropshipment-api
- collection_type: open
  name: Withings developer documentation answers heart API
  slug: open-withings-heart-api
- collection_type: open
  name: Withings developer documentation answers measure API
  slug: open-withings-measure-api
- collection_type: open
  name: Withings developer documentation answers notify API
  slug: open-withings-notify-api
- collection_type: open
  name: Withings developer documentation answers nudge API
  slug: open-withings-nudge-api
- collection_type: open
  name: Withings developer documentation answers nudgecampaign API
  slug: open-withings-nudgecampaign-api
- collection_type: open
  name: Withings developer documentation answers oauth2 API
  slug: open-withings-oauth2-api
- collection_type: open
  name: Withings developer documentation answers order API
  slug: open-withings-order-api
- collection_type: open
  name: Withings developer documentation answers rawdata API
  slug: open-withings-rawdata-api
- collection_type: open
  name: Withings developer documentation answers signature API
  slug: open-withings-signature-api
- collection_type: open
  name: Withings developer documentation answers sleep API
  slug: open-withings-sleep-api
- collection_type: open
  name: Withings developer documentation answers stetho API
  slug: open-withings-stetho-api
- collection_type: open
  name: Withings developer documentation answers survey API
  slug: open-withings-survey-api
- collection_type: open
  name: Withings developer documentation answers user API
  slug: open-withings-user-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withings.com/en-us/policies/legal-notice
- group: operate
  title: ''
  type: Support
  url: https://support.withings.com/hc/fr
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withings.com/en-us/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.withings.com/en-us/pages/press
- group: agent
  href: https://artifacts.apis.io/withings/llms/withings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withings-llms.txt
- group: agent
  href: https://artifacts.apis.io/withings/well-known/withings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withings-well-known.yml
- group: design
  href: https://artifacts.apis.io/withings/rules/withings-rules.yml
  title: ''
  type: Spectral
  url: rules/withings-rules.yml
- group: design
  href: https://artifacts.apis.io/withings/rules/withings-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/withings-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/withings/json-ld/withings-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withings-context.jsonld
- group: agent
  href: https://artifacts.apis.io/withings/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/withings/asyncapi/withings-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/withings-webhooks.yml
- group: design
  href: https://artifacts.apis.io/withings/data-model/withings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withings-data-model.yml
- group: operate
  href: https://artifacts.apis.io/withings/changelog/withings-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/withings-changelog.yml
- group: auth
  href: https://artifacts.apis.io/withings/authentication/withings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/withings-authentication.yml
- group: design
  href: https://artifacts.apis.io/withings/conformance/withings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withings-conformance.yml
- group: other
  href: https://artifacts.apis.io/withings/overlays/withings-answers-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/withings-answers-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/withings/hosts/withings-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withings-hosts.yml
- group: build
  href: https://artifacts.apis.io/withings/integrations/withings-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/withings-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/withings/vendors/withings-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withings-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.withings.com/sdk/v2/tree/getting-started/authorization
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withings
- group: company
  title: ''
  type: Blog
  url: https://www.withings.com/en-us/blogs/withings-blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.withings.com/en-us/blogs/withings-blog.atom
- group: other
  href: https://artifacts.apis.io/withings/capabilities/withings-capability-edges.yml
  title: Withings Business Capability Map
  type: CapabilityMap
  url: capabilities/withings-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/withings/agentic-access/withings-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/withings-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/withings/security/withings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.withings.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.withings.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.withings.com/api-reference/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.withings.com/developer-guide/v3/integration-guide/public-health-data-api/get-access/oauth-web-flow/
- group: design
  title: ''
  type: Webhooks
  url: https://developer.withings.com/developer-guide/v3/data-api/notifications/notification-overview/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withings.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withings
- group: other
  title: ''
  type: X
  url: https://x.com/withings
- group: company
  title: ''
  type: Blog
  url: https://www.withings.com/blog/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/withings/withings-health-solutions/documentation/hx5ar4t/withings-public-api-integration
- group: commercial
  href: https://artifacts.apis.io/withings/plans/withings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withings-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/withings/finops/withings-finops.yml
  title: ''
  type: FinOps
  url: finops/withings-finops.yml
- group: design
  href: https://artifacts.apis.io/withings/vocabulary/withings-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withings-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/withings/json-ld/withings-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/withings-context.jsonld
coverage:
  checked: '2026-12-12'
  detail: Developer site provides only HTML documentation and no OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://developer.withings.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: Withings is a connected health device platform providing a REST API for accessing data from smart scales, blood pressure monitors, sleep trackers, thermometers, and fitness watches. The API uses OAuth2 for authentication and provides access to a wide range of health biomarkers including body composition, cardiovascular data, sleep metrics, activity tracking, and clinical-grade measurements. Partners and developers can integrate Withings health data into their applications for remote patient monitoring, wellness platforms, and research applications.
examples:
- key_count: 3
  name: Withings Activity Example
  slug: withings-activity-example
- key_count: 3
  name: Withings Measure Example
  slug: withings-measure-example
- key_count: 3
  name: Withings Oauth2 Token Example
  slug: withings-oauth2-token-example
- key_count: 3
  name: Withings Sleep Summary Example
  slug: withings-sleep-summary-example
finops:
- has_sources: false
  method: generated
  name: Withings Finops
  primary_unit: ''
  service_category: ''
  slug: withings-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/withings.png
json_schemas:
- name: Activity Object
  property_count: 25
  slug: withings-activity-object
- name: Heart Measurement Object
  property_count: 8
  slug: withings-heart-measurement-object
- name: Measure Object
  property_count: 6
  slug: withings-measure-object
- name: Measuregrp Object
  property_count: 12
  slug: withings-measuregrp-object
- name: Notify Object
  property_count: 3
  slug: withings-notify-object
- name: rawdata_get_rawdata_object
  property_count: 8
  slug: withings-rawdata-get-rawdata-object
- name: Sleep Summary Object
  property_count: 12
  slug: withings-sleep-summary-object
- name: User Device Object
  property_count: 14
  slug: withings-user-device-object
- name: Workout Object
  property_count: 11
  slug: withings-workout-object
jsonld:
- class_count: 0
  name: Withings Context
  property_count: 65
  slug: withings-context
layout: provider
modified: '2026-10-06'
name: Withings
nav: Providers
network: true
overview: 'Withings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Answers API, Device API, Dropshipment API, and 15 more. Tagged areas include Health, Wearables, Connected Devices, Body Composition, and Sleep Tracking.


  The Withings catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Withings'' developer surface includes support, changelog, authentication, getting-started guide, engineering blog, documentation, API reference, and 33 more developer resources.'
plans:
- name: Withings Plans Pricing
  plan_count: 2
  slug: withings-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Withings Rate Limits
  slug: withings-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Withings — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: withings-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Withings API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 5
  slug: withings-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 48.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.39
  coverage:
    artifact_dirs: 36
    catalog_earned: 65.0
    catalog_earned_first_party: 0.0
    catalog_gap: 50.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 45.5
    contract_quality: 67.7
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/withings/withings-2026-06-20T201529.png
security:
- kind: authentication
  name: Withings Authentication
  slug: withings-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Withings Domain Security
  slug: withings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: withings-link-and-get-user
  slug: withings-link-and-get-user
  url: https://artifacts.apis.io/withings/skills/withings-link-and-get-user.md
slug: withings
tags:
- Health
- Wearables
- Connected Devices
- Body Composition
- Sleep Tracking
- Blood Pressure
- Activity Tracking
- Remote Patient Monitoring
- OAuth
- Webhook
- Wellness
- Authentication
website: https://www.withings.com/
---
