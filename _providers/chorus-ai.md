---
access_model:
  confidence: high
  label: Enterprise / Contact Sales
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - openapi
  - pricing-page
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Auth API from Chorus.ai — 1 operation(s) for auth.
  name: Chorus.ai Auth API
  phrasing_intents:
  - id: post-api-auth-signed_request
    intent: Get a signed request for HMAC authentication
    question: How do I get a signed request for HMAC authentication?
  phrasing_ops: 1
  slug: chorus-ai-auth-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Conversations API from Chorus.ai — 11 operation(s) for conversations.
  name: Chorus.ai Conversations API
  phrasing_intents:
  - id: get-api-v1-conversations-live
    intent: Get a live conversation
    question: How do I get the details of a meeting that is still in progress?
  - id: delete-api-v1-conversations-id
    intent: Delete a conversation record
    question: How do I delete a call recording or email conversation?
  - id: get-api-v1-conversations-id
    intent: Get a saved conversation
    question: How do I look up a saved call recording by its ID?
  - id: post-api-v1-conversations-id-actions-disconnect
    intent: Disconnect a live call
    question: How do I end a live call that is still connected?
  - id: get-api-v1-conversations-id-media
    intent: Download a conversation's audio or video
    question: How do I download the audio or video of a saved call?
  - id: post-api-v1-conversations:bulk
    intent: Bulk upload or delete conversations
    question: Can I upload many call recordings in one request?
  - id: post-conversations-export
    intent: Export call recordings by date range
    question: How do I get downloadable links to recordings from a date range?
  - id: post-api-v1-conversations:validate
    intent: Check if an upcoming meeting will be recorded
    question: Will an upcoming meeting be automatically recorded before I save it?
  phrasing_ops: 13
  slug: chorus-ai-conversations-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Emails API from Chorus.ai — 3 operation(s) for emails.
  name: Chorus.ai Emails API
  phrasing_intents:
  - id: delete-api-v1-email_threads-id
    intent: Delete all emails in a thread
    question: Can I clear out every email in a conversation thread?
  - id: get-api-v1-email_threads-id
    intent: Get an email thread
    question: Can I see the full thread of a conversation?
  - id: get-api-v1-emails
    intent: Search emails
    question: Can I find the emails sent to a particular person?
  - id: get-api-v1-emails-id
    intent: Get an email
    question: Can I fetch one email by its ID?
  phrasing_ops: 4
  slug: chorus-ai-emails-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Engagement filter API from Chorus.ai — 3 operation(s) for engagement filter.
  name: Chorus.ai Engagement filter API
  phrasing_intents:
  - id: get-api-v1-filters
    intent: List engagement filters
    question: What engagement filters have I saved?
  - id: post-api-v1-filters
    intent: Create an engagement filter
    question: How do I save a new filter for engagements?
  - id: post-api-v1-filters-actions-replace
    intent: Replace all engagement filters
    question: Can I overwrite every engagement filter at once?
  - id: delete-api-v1-filters-id
    intent: Delete an engagement filter
    question: How do I delete an engagement filter?
  - id: get-api-v1-filters-id
    intent: Get one engagement filter
    question: How do I view a single engagement filter?
  - id: put-api-v1-filters-id
    intent: Update an engagement filter
    question: How do I change an existing engagement filter?
  phrasing_ops: 6
  slug: chorus-ai-engagement-filter-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Event API from Chorus.ai — 1 operation(s) for event.
  name: Chorus.ai Event API
  phrasing_intents:
  - id: post-api-pagerduty-event
    intent: Send a PagerDuty event to Chorus
    question: How do I forward a PagerDuty alert to Chorus for tracking?
  phrasing_ops: 1
  slug: chorus-ai-event-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The External Moments API from Chorus.ai — 2 operation(s) for external moments.
  name: Chorus.ai External Moments API
  phrasing_intents:
  - id: get-api-v1-moments
    intent: List moments shared on a date
    question: Which moments were shared on a given day?
  - id: delete-api-v1-moments-id
    intent: Delete a moment
    question: How do I delete a moment?
  phrasing_ops: 2
  slug: chorus-ai-external-moments-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Integrations Calendar API from Chorus.ai — 4 operation(s) for integrations calendar.
  name: Chorus.ai Integrations Calendar API
  phrasing_intents:
  - id: get-api-v1-integrations-google_calendar-actions-connect
    intent: Connect Google Calendar
    question: How do I connect my Google Calendar to Chorus?
  - id: post-api-v1-integrations-google_calendar-actions-verify
    intent: Verify Google Calendar emails
    question: How do I verify the emails on my Google Calendar account?
  - id: get-api-v1-integrations-office365_calendar-actions-connect
    intent: Connect Office 365 Calendar
    question: How do I connect my Office 365 Calendar?
  - id: post-api-v1-integrations-office365_calendar-actions-verify
    intent: Verify Office 365 Calendar emails
    question: How do I verify the emails on my Office 365 Calendar account?
  phrasing_ops: 4
  slug: chorus-ai-integrations-calendar-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Integrations CRM API from Chorus.ai — 1 operation(s) for integrations crm.
  name: Chorus.ai Integrations CRM API
  phrasing_intents:
  - id: get-api-v1-integrations-unie-actions-connect
    intent: Connect a customer to Unie CRM
    question: How do I connect a customer to Unie CRM with OAuth?
  phrasing_ops: 1
  slug: chorus-ai-integrations-crm-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Integrations Email API from Chorus.ai — 4 operation(s) for integrations email.
  name: Chorus.ai Integrations Email API
  phrasing_intents:
  - id: get-api-v1-integrations-google_authms-actions-connect
    intent: Connect a Google account
    question: How do I connect my Google account through auth connectors?
  - id: get-api-v1-integrations-google_email-actions-connect
    intent: Connect a Google service account for email
    question: How do I connect a Google service account for email?
  - id: get-api-v1-integrations-office365_authms-actions-connect
    intent: Connect an Office 365 account
    question: How do I connect my Office 365 account?
  - id: get-api-v1-integrations-office365_email-actions-connect
    intent: Connect an Office 365 service account for email
    question: How do I connect an Office 365 service account for email?
  phrasing_ops: 4
  slug: chorus-ai-integrations-email-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Integrations Meet API from Chorus.ai — 6 operation(s) for integrations meet.
  name: Chorus.ai Integrations Meet API
  phrasing_intents:
  - id: get-api-v1-integrations-google_meet-actions-connect
    intent: Connect Google Meet service account
    question: How do I connect my Google Meet service account to Chorus?
  - id: get-api-v1-integrations-microsoft_teams-actions-connect
    intent: Connect Microsoft Teams messaging
    question: How do I connect Microsoft Teams messaging to Chorus?
  - id: get-api-v1-integrations-microsoft_teams_postcall-actions-connect
    intent: Connect Microsoft Teams post-call service account
    question: How do I connect the Microsoft Teams post-call service account?
  - id: get-api-v1-integrations-msteams_authms-actions-connect
    intent: Connect AuthMS for Microsoft Teams
    question: How do I connect AuthMS to Microsoft Teams?
  - id: get-api-v1-integrations-webex_authms-actions-connect
    intent: Connect AuthMS for Webex
    question: How do I connect AuthMS to Webex?
  - id: get-api-v1-integrations-zoom_authms-actions-connect
    intent: Connect AuthMS for Zoom
    question: How do I connect AuthMS to Zoom?
  phrasing_ops: 6
  slug: chorus-ai-integrations-meet-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Playlists API from Chorus.ai — 4 operation(s) for playlists.
  name: Chorus.ai Playlists API
  phrasing_intents:
  - id: get-api-v1-playlists
    intent: List playlists
    question: Which playlists do I have access to?
  - id: post-api-v1-playlists
    intent: Create a playlist
    question: How do I make a new playlist of my recordings?
  - id: delete-api-v1-playlists-id
    intent: Delete a playlist
    question: How do I delete a playlist?
  - id: get-api-v1-playlists-id
    intent: Get a playlist
    question: How do I view one playlist?
  - id: put-api-v1-playlists-id
    intent: Replace a playlist
    question: How do I fully replace a playlist's moments?
  - id: post-api-v1-smart_playlists
    intent: Create a smart playlist
    question: Can I create a smart playlist that auto-creates from my recordings?
  - id: put-api-v1-smart_playlists-id
    intent: Replace a smart playlist
    question: How do I fully replace a smart playlist?
  phrasing_ops: 7
  slug: chorus-ai-playlists-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Public External Moments API from Chorus.ai — 2 operation(s) for public external moments.
  name: Chorus.ai Public External Moments API
  phrasing_intents:
  - id: post-api-v1-moments
    intent: Create a new moment
    question: How do I add a new moment to Chorus?
  - id: put-api-v1-moments-id
    intent: Update a moment
    question: How do I edit an existing moment?
  phrasing_ops: 2
  slug: chorus-ai-public-external-moments-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Public Playlist Moments API from Chorus.ai — 2 operation(s) for public playlist moments.
  name: Chorus.ai Public Playlist Moments API
  phrasing_intents:
  - id: post-api-v1-playlists-moments
    intent: Add a moment to a playlist
    question: How do I add a new moment to a playlist?
  - id: patch-api-v1-playlists-moments-id
    intent: Update a playlist moment
    question: Can I change the title or description of a playlist moment?
  phrasing_ops: 2
  slug: chorus-ai-public-playlist-moments-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Reports API from Chorus.ai — 1 operation(s) for reports.
  name: Chorus.ai Reports API
  phrasing_intents:
  - id: post-api-v1-reports-id-actions-export
    intent: Export a report's data as CSV
    question: How do I download a report's data as a CSV file?
  phrasing_ops: 1
  slug: chorus-ai-reports-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Sales Qualifications API from Chorus.ai — 5 operation(s) for sales qualifications.
  name: Chorus.ai Sales Qualifications API
  phrasing_intents:
  - id: post-api-v1-sales-qualifications
    intent: Extract sales qualification data from a deal
    question: How do I turn a sales call transcript into structured qualification data?
  - id: post-api-v1-sales-qualifications-actions-writeback-crm
    intent: Write qualification data back to the CRM
    question: How do I push a deal's qualification score back into the CRM?
  - id: get-api-v1-sales-qualifications-recording_id
    intent: Get a deal's qualification data
    question: What qualification score was extracted from a call recording?
  - id: get-api-v1-sales_qualification_configuration
    intent: Get the sales qualification framework
    question: Which sales qualification framework is my tenant using?
  - id: put-api-v1-sales_qualification_configuration-framework_id
    intent: Update the sales qualification framework
    question: How do I change the fields in my sales qualification framework?
  phrasing_ops: 5
  slug: chorus-ai-sales-qualifications-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Saved Search API from Chorus.ai — 2 operation(s) for saved search.
  name: Chorus.ai Saved Search API
  phrasing_intents:
  - id: post-api-v1-saved_searches-default-actions-reset
    intent: Reset the user's default saved search
    question: How do I restore the default saved search to its original state?
  - id: post-api-v1-saved_searches-id-actions-set_default
    intent: Set a saved search as the user's default
    question: How do I make a saved search my default view?
  phrasing_ops: 2
  slug: chorus-ai-saved-search-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Scorecards API from Chorus.ai — 2 operation(s) for scorecards.
  name: Chorus.ai Scorecards API
  phrasing_intents:
  - id: get-api-v1-scorecards
    intent: List scorecards
    question: Which scorecards were completed against a given initiative?
  - id: post-api-v1-scorecards:export
    intent: Export scorecards to CSV
    question: How do I download all scorecards as a CSV file?
  phrasing_ops: 2
  slug: chorus-ai-scorecards-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Session management API from Chorus.ai — 3 operation(s) for session management.
  name: Chorus.ai Session management API
  phrasing_intents:
  - id: delete-api-v1-sessions-current
    intent: End the current session
    question: How do I log myself out of Chorus?
  - id: get-api-v1-sessions-current
    intent: Check the current session status
    question: Is there an active Chorus session right now?
  - id: post-api-v1-sessions-exchange
    intent: Exchange a JWT for a session cookie
    question: How do I turn a x-ziaccesstoken into a Chorus session cookie?
  - id: post-login
    intent: Log in to Chorus
    question: How do I log in to Chorus with my email and password?
  phrasing_ops: 4
  slug: chorus-ai-session-management-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Teams API from Chorus.ai — 2 operation(s) for teams.
  name: Chorus.ai Teams API
  phrasing_intents:
  - id: get-api-v1-teams
    intent: List teams
    question: Which teams exist in Chorus?
  - id: get-api-v1-teams-id
    intent: Get a team
    question: What are the details of one team?
  phrasing_ops: 2
  slug: chorus-ai-teams-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Users API from Chorus.ai — 5 operation(s) for users.
  name: Chorus.ai Users API
  phrasing_intents:
  - id: get-api-v1-users-me
    intent: Get my own user profile
    question: How do I see my own user details in Chorus?
  - id: post-api-v1-users-me-actions-deregister_token
    intent: Deregister a push notification token
    question: How do I stop push notifications going to a device I no longer use?
  - id: post-api-v1-users-me-actions-register_token
    intent: Register a mobile device for push notifications
    question: How do I start getting push notifications on a new phone?
  - id: get-api-v1-users-me-settings
    intent: Get my user settings
    question: What settings are saved for my user account?
  - id: put-api-v1-users-me-settings
    intent: Update my user settings
    question: How do I change my user settings?
  - id: get-v3-users
    intent: List all users
    question: Who are all the users in the system?
  phrasing_ops: 6
  slug: chorus-ai-users-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Video Conferences API from Chorus.ai — 2 operation(s) for video conferences.
  name: Chorus.ai Video Conferences API
  phrasing_intents:
  - id: post-api-v1-video_conferences
    intent: Create a video conference
    question: How do I start a new video conference?
  - id: delete-api-v1-video_conferences-go_link
    intent: Delete a video conference
    question: How do I delete a video conference?
  - id: patch-api-v1-video_conferences-go_link
    intent: Update a video conference
    question: Can I change the settings of an existing video conference?
  phrasing_ops: 3
  slug: chorus-ai-video-conferences-api
- baseURL: https://chorus.ai/api/v1
  baseurl_source: declared
  description: The Webhook API from Chorus.ai — 1 operation(s) for webhook.
  name: Chorus.ai Webhook API
  phrasing_intents:
  - id: delete-v3-webhook
    intent: Delete a webhook
    question: How do I stop Chorus from posting to a webhook URL?
  - id: get-v3-webhook
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: post-v3-webhook
    intent: Register a webhook
    question: How do I get Chorus to post a webhook when a conversation event happens?
  phrasing_ops: 3
  slug: chorus-ai-webhook-api
artifact_total: 36
asyncapis:
- description: ''
  name: Chorus Ai Webhooks
  slug: chorus-ai-webhooks
collections:
- collection_type: open
  name: Chorus API
  slug: open-chorus-ai
common:
- group: other
  title: ZoomInfo
  type: ParentCompany
  url: https://apis.io/providers/zoominfo/
- group: other
  href: https://artifacts.apis.io/chorus-ai/capabilities/chorus-ai-capability-edges.yml
  title: Chorus.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/chorus-ai-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/chorus-ai/authentication/chorus-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chorus-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chorus-ai/security/chorus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chorus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chorus.ai/
- group: commercial
  href: https://artifacts.apis.io/chorus-ai/plans/chorus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chorus-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chorus-ai/rate-limits/chorus-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chorus-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chorus-ai/finops/chorus-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/chorus-ai-finops.yml
- group: docs
  href: https://artifacts.apis.io/chorus-ai/openapi/_original/chorus-ai-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/chorus-ai-openapi.yml
- group: docs
  title: ''
  type: Documentation
  url: https://chorus.ai/api-docs/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.chorus.ai/
- group: build
  title: ''
  type: Postman
  url: https://api-docs.chorus.ai/
- group: design
  href: https://artifacts.apis.io/chorus-ai/conventions/chorus-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chorus-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/chorus-ai/errors/chorus-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chorus-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chorus-ai/data-model/chorus-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chorus-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/chorus-ai/conformance/chorus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chorus-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/chorus-ai/conformance/chorus-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/chorus-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/chorus-ai/lifecycle/chorus-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chorus-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zoominfo.com/
- group: design
  href: https://artifacts.apis.io/chorus-ai/asyncapi/chorus-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chorus-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/chorus-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/chorus-ai/llms/chorus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chorus-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/chorus-ai/overlays/chorus-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chorus-ai-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/chorus-ai/packages/chorus-ai-packages.yml
  title: ''
  type: Packages
  url: packages/chorus-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/chorus-ai/security/chorus-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/chorus-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chorus-ai/security/chorus-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chorus-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chorus-ai/security/chorus-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chorus-ai-trust-center.yml
- group: operate
  title: ''
  type: Support
  url: https://www.zoominfo.com/about/help-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoominfo.com/products/chorus/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoominfo.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoominfo.com/legal/privacy-policy
created: '2026-05-08'
description: Chorus.ai is a conversation intelligence platform, acquired by ZoomInfo in 2021 and sold as "Chorus by ZoomInfo", that records, transcribes and analyzes customer-facing calls, meetings and emails to surface deal insights and coach sales reps. It publishes a single public REST contract — the Chorus API, an OpenAPI 3.0.3 document with 81 operations served unauthenticated at https://chorus.ai/api/openapi.json — covering engagement search, recording upload and media retrieval, coaching moments and playlists, scorecards, AI sales-qualification analysis with CRM writeback, and webhook registration. The API is JSON:API shaped on its /api/v1 surface with an older flat /v3 surface alongside it. Notably, the chorus.ai marketing site has been retired to a redirect shell pointing at zoominfo.com, but the API and both of its documentation surfaces remain live on the original domain.
finops:
- has_sources: true
  method: derived
  name: Chorus.ai Finops
  primary_unit: ''
  service_category: ''
  slug: chorus-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chorus-ai.png
layout: provider
modified: '2026-09-16'
name: Chorus.ai
nav: Providers
network: true
overview: 'Chorus.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Auth API, Conversations API, Emails API, and 19 more. Tagged areas include Sales, Revenue Intelligence, Conversations, Analytics, and ZoomInfo.


  The Chorus.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Chorus.ai''s developer surface includes authentication, documentation, API reference, support, pricing, and 26 more developer resources.'
plans:
- name: Chorus.ai Plans Pricing
  plan_count: 0
  slug: chorus-ai-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Chorus.ai Rate Limits
  slug: chorus-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Chorus.ai API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 12
  slug: chorus-ai-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 47.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.54
  coverage:
    artifact_dirs: 30
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 70.2
    developer_ergonomics: 39.0
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 53.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/chorus-ai/chorus-ai-2026-08-17T082957.png
security:
- kind: authentication
  name: Chorus.ai Authentication
  slug: chorus-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Chorus.ai Domain Security
  slug: chorus-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Chorus.ai Vulnerability Disclosure
  slug: chorus-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Chorus.ai Trust Center
  slug: chorus-ai-trust-center
  summary_line: source, source_status, verified, quote, held, frameworks, explicitly_not_held
skill_count: 4
skills:
- name: chorus-ai-coaching-moments-playlists
  slug: chorus-ai-coaching-moments-playlists
  url: https://artifacts.apis.io/chorus-ai/skills/chorus-ai-coaching-moments-playlists.md
- name: chorus-ai-retrieve-conversations
  slug: chorus-ai-retrieve-conversations
  url: https://artifacts.apis.io/chorus-ai/skills/chorus-ai-retrieve-conversations.md
- name: chorus-ai-sales-qualification-crm-writeback
  slug: chorus-ai-sales-qualification-crm-writeback
  url: https://artifacts.apis.io/chorus-ai/skills/chorus-ai-sales-qualification-crm-writeback.md
- name: chorus-ai-upload-recording
  slug: chorus-ai-upload-recording
  url: https://artifacts.apis.io/chorus-ai/skills/chorus-ai-upload-recording.md
slug: chorus-ai
tags:
- Sales
- Revenue Intelligence
- Conversations
- Analytics
- ZoomInfo
- Conversation Intelligence
- Sales Enablement
- Call Recording
- Transcription
- Speech Analytics
- CRM
- Coaching
website: https://www.chorus.ai/
---
