---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: Buttondown Agentic Access
  operation_count: 133
  slug: buttondown-agentic-access
  summary_line: 133 operations · 71 acting
api_count: 1
apis:
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Accounts API from Buttondown — 1 operation(s) covering the authenticated account and its plan/feature state.
  name: Buttondown Accounts API
  phrasing_intents:
  - id: get_account
    intent: Get my Buttondown account
    question: Which Buttondown account does my API key belong to?
  phrasing_ops: 1
  slug: buttondown-accounts-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Advertising Units API from Buttondown — 6 operation(s) covering newsletter sponsorship inventory — advertising units and the slots sold against them.
  name: Buttondown Advertising Units API
  phrasing_intents:
  - id: list_advertising_units
    intent: List advertising units
    question: What advertising units are available for sponsors?
  - id: create_advertising_unit
    intent: Create an advertising unit
    question: How do I create a new ad unit for sponsors?
  - id: update_advertising_unit
    intent: Update an advertising unit's dates
    question: How do I change the dates of an existing ad unit?
  - id: delete_advertising_unit
    intent: Delete an advertising unit
    question: Can I remove an ad unit I no longer want?
  - id: list_advertising_slots
    intent: List advertising slots
    question: Which slots are taken by sponsors?
  - id: update_advertising_slot
    intent: Approve, reject or update sponsor ad content
    question: How do I approve a sponsor's ad content?
  phrasing_ops: 6
  slug: buttondown-advertising-units-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The API Requests API from Buttondown — 2 operation(s) covering the account's own API request log, including retained response bodies for idempotent requests.
  name: Buttondown API Requests API
  phrasing_intents:
  - id: retrieve_api_request
    intent: Look up one API request
    question: How do I see the details of a single API request?
  - id: list_api_requests
    intent: List API requests
    question: Which API requests did my app make last month?
  phrasing_ops: 2
  slug: buttondown-api-requests-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Attachments API from Buttondown — 4 operation(s) covering files attached to emails and inbox replies.
  name: Buttondown Attachments API
  phrasing_intents:
  - id: create_attachment
    intent: Upload a newsletter attachment
    question: How do I attach a file to a newsletter?
  - id: list_attachments
    intent: List newsletter attachments
    question: Which files have I uploaded as attachments to my newsletters?
  - id: retrieve_attachment
    intent: Get a newsletter attachment
    question: How do I download an attachment I uploaded?
  - id: delete_attachment
    intent: Delete a newsletter attachment
    question: How do I remove an attachment from my newsletters?
  phrasing_ops: 4
  slug: buttondown-attachments-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Automations API from Buttondown — 7 operation(s) covering triggered and scheduled email sequences, their actions, timing and analytics.
  name: Buttondown Automations API
  phrasing_intents:
  - id: list_automations
    intent: List my email automations
    question: What automations have I set up to send emails?
  - id: create_automation
    intent: Create an email automation
    question: How do I send a welcome email to new subscribers automatically?
  - id: retrieve_automation
    intent: Get an automation
    question: What trigger and actions does a specific automation have?
  - id: update_automation
    intent: Update an automation
    question: Can I pause an automation without deleting it?
  - id: delete_automation
    intent: Delete an automation
    question: How do I remove an automation I no longer use?
  - id: invoke_automation
    intent: Run an automation manually
    question: Can I trigger an automation on demand instead of waiting for its trigger?
  - id: retrieve_automation_analytics
    intent: Get an automation's analytics
    question: How many subscribers has an automation reached?
  phrasing_ops: 7
  slug: buttondown-automations-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Books API from Buttondown — 5 operation(s) covering the Bookshop.org book catalog embedded in newsletters.
  name: Buttondown Books API
  phrasing_intents:
  - id: create_book
    intent: Add a book to the archive
    question: How do I add a new book to my newsletter archive?
  - id: list_books
    intent: List books in the archive
    question: Which books have I added to my newsletter archive?
  - id: retrieve_book
    intent: Get a book from the archive
    question: What are the details of one book in my archive?
  - id: update_book
    intent: Edit a book in the archive
    question: Can I change the description of a book already in my archive?
  - id: delete_book
    intent: Remove a book from the archive
    question: How do I take a book off my newsletter archive?
  phrasing_ops: 5
  slug: buttondown-books-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Bulk Actions API from Buttondown — 2 operation(s) covering asynchronous mass operations over existing records.
  name: Buttondown Bulk Actions API
  phrasing_intents:
  - id: create_bulk_action
    intent: Start a bulk action
    question: How do I send a newsletter to a large list of subscribers in one go?
  - id: retrieve_bulk_action
    intent: Check a bulk action's status
    question: Has my bulk action finished yet?
  phrasing_ops: 2
  slug: buttondown-bulk-actions-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Comments API from Buttondown — 5 operation(s) covering subscriber comments on emails, and their moderation state.
  name: Buttondown Comments API
  phrasing_intents:
  - id: create_comment
    intent: Post a comment or reply
    question: How do I comment on a newsletter email?
  - id: list_comments
    intent: List comments on emails
    question: How do I see all comments on a newsletter email?
  - id: retrieve_comment
    intent: Get a comment
    question: How do I read one comment by its ID?
  - id: update_comment
    intent: Approve or mark a comment as spam
    question: How do I approve a comment so it shows up on the newsletter?
  - id: delete_comment
    intent: Delete a comment
    question: How do I delete a comment I posted?
  phrasing_ops: 5
  slug: buttondown-comments-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Coupons API from Buttondown — 1 operation(s) covering Stripe coupons available to a paid newsletter.
  name: Buttondown Coupons API
  phrasing_intents:
  - id: list_coupons
    intent: List Stripe coupons
    question: Which Stripe coupons are set up for my newsletter?
  phrasing_ops: 1
  slug: buttondown-coupons-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Emails API from Buttondown — 11 operation(s) covering drafting, scheduling, publishing, rendering and analyzing newsletter emails.
  name: Buttondown Emails API
  phrasing_intents:
  - id: create_email
    intent: Create a newsletter email
    question: How do I write and save a new newsletter email?
  - id: list_emails
    intent: List newsletter emails
    question: Which emails have I sent to subscribers?
  - id: update_email
    intent: Update a newsletter email
    question: Can I change the subject of an email after saving it?
  - id: retrieve_email
    intent: Get a newsletter email
    question: What's the subject and body of a specific email?
  - id: delete_email
    intent: Delete a newsletter email
    question: Can I delete an email I sent by mistake?
  - id: retrieve_email_history
    intent: See an email's edit history
    question: Who changed an email and when?
  - id: retrieve_email_history_by_id
    intent: Get one version of an email's body
    question: Can I fetch a specific earlier version of an email's body?
  - id: retrieve_email_analytics
    intent: Get an email's analytics
    question: How many people opened and clicked my email?
  phrasing_ops: 11
  slug: buttondown-emails-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Events API from Buttondown — 2 operation(s) covering the unified event store that also powers webhooks.
  name: Buttondown Events API
  phrasing_intents:
  - id: list_events
    intent: List email events
    question: What happened when a subscriber opened or clicked an email?
  - id: get_event
    intent: Get a single email event
    question: Can I look up one email event by ID?
  phrasing_ops: 2
  slug: buttondown-events-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Exports API from Buttondown — 3 operation(s) covering data exports of subscribers, emails and events.
  name: Buttondown Exports API
  phrasing_intents:
  - id: create_export
    intent: Export selected data collections
    question: How do I export my subscribers and emails to a CSV?
  - id: list_exports
    intent: List data exports
    question: What data exports have been run on my Buttondown account?
  - id: retrieve_export
    intent: Get a data export
    question: Has my export finished, and where are the files?
  phrasing_ops: 3
  slug: buttondown-exports-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The External Feeds API from Buttondown — 7 operation(s) covering RSS-to-email feeds, their polling cadence and the items they produce.
  name: Buttondown External Feeds API
  phrasing_intents:
  - id: create_external_feed
    intent: Connect an RSS feed to my newsletter
    question: How do I turn my blog RSS feed into newsletter emails?
  - id: list_external_feed
    intent: List external feeds
    question: Which RSS feeds are connected to my newsletter?
  - id: update_external_feed
    intent: Update an external feed
    question: Can I change the subject line of emails from an external feed?
  - id: delete_external_feed
    intent: Delete an external feed
    question: How do I stop a connected RSS feed from sending emails?
  - id: retrieve_external_feed
    intent: Get an external feed
    question: What URL and cadence does a particular external feed use?
  - id: poll_items
    intent: Poll an external feed for new items
    question: How do I force an external feed to check for new posts now?
  - id: retrieve_items
    intent: List items from an external feed
    question: What posts has an external feed pulled so far?
  phrasing_ops: 7
  slug: buttondown-external-feeds-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Forms API from Buttondown — 5 operation(s) covering hosted and embeddable subscription forms.
  name: Buttondown Forms API
  phrasing_intents:
  - id: create_form
    intent: Create a signup form
    question: How do I create a new signup form?
  - id: list_forms
    intent: List signup forms
    question: Which signup forms do I have?
  - id: retrieve_form
    intent: Get a signup form
    question: What title and slug does a particular form have?
  - id: update_form
    intent: Update a signup form
    question: Can I change the success message on an existing form?
  - id: delete_form
    intent: Delete a signup form
    question: How do I delete a signup form?
  phrasing_ops: 5
  slug: buttondown-forms-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Images API from Buttondown — 4 operation(s) covering images hosted for use in emails and archives.
  name: Buttondown Images API
  phrasing_intents:
  - id: create_image
    intent: Upload an image
    question: How do I upload an image for my newsletter?
  - id: list_images
    intent: List uploaded images
    question: Which images have I uploaded to Buttondown?
  - id: update_image
    intent: Update an image's metadata
    question: Can I change the metadata on an image I already uploaded?
  - id: delete_image
    intent: Delete an uploaded image
    question: How do I remove an image I uploaded?
  phrasing_ops: 4
  slug: buttondown-images-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Imports API from Buttondown — 5 operation(s) covering bulk subscriber imports — the supported path for adding subscribers at volume.
  name: Buttondown Imports API
  phrasing_intents:
  - id: list_imports
    intent: List data imports
    question: Which imports have I run to bring data into Buttondown?
  - id: create_import
    intent: Import a file into Buttondown
    question: How do I upload a CSV file to import into Buttondown?
  - id: retrieve_import
    intent: Get a data import
    question: What status is a particular import in?
  - id: update_import
    intent: Update a data import
    question: How do I relabel an import?
  - id: delete_import
    intent: Delete a data import
    question: How do I delete an import I no longer need?
  phrasing_ops: 5
  slug: buttondown-imports-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Newsletters API from Buttondown — 7 operation(s) covering newsletter settings, branding, locale, and custom sending/hosting domain verification.
  name: Buttondown Newsletters API
  phrasing_intents:
  - id: list_newsletters
    intent: List my newsletters
    question: Which newsletters do I have set up in Buttondown?
  - id: create_newsletter
    intent: Create a newsletter
    question: How do I create a new newsletter with a custom domain and theme?
  - id: retrieve_newsletter
    intent: Get a newsletter's settings
    question: What are the settings of one of my newsletters?
  - id: update_newsletter
    intent: Update a newsletter's settings
    question: How do I change the theme or colors of an existing newsletter?
  - id: delete_newsletter
    intent: Delete a newsletter
    question: How do I delete a newsletter I no longer need?
  - id: retrieve_sending_domain
    intent: Check a newsletter's sending domain DNS
    question: Are the DNS records for my newsletter's custom sending domain verified?
  - id: retrieve_hosting_domain
    intent: Check a newsletter's custom domain verification
    question: Is my custom domain verified for this newsletter?
  phrasing_ops: 7
  slug: buttondown-newsletters-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Notes API from Buttondown — 3 operation(s) covering internal notes attached to subscribers and team members.
  name: Buttondown Notes API
  phrasing_intents:
  - id: create_note_endpoint
    intent: Add a note to an object
    question: How do I jot a note on a subscriber or email?
  - id: list_notes
    intent: List notes on objects
    question: Which notes have been written on a particular email or subscriber?
  - id: delete_note_endpoint
    intent: Delete a note
    question: How do I remove a note I wrote?
  phrasing_ops: 3
  slug: buttondown-notes-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Ping API from Buttondown — 1 operation(s) covering a connectivity and credential health check.
  name: Buttondown Ping API
  phrasing_intents:
  - id: ping
    intent: Check API reachability and credentials
    question: Is the Buttondown API up and reachable?
  phrasing_ops: 1
  slug: buttondown-ping-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Prices API from Buttondown — 3 operation(s) covering paid-subscription pricing and products.
  name: Buttondown Prices API
  phrasing_intents:
  - id: list_prices
    intent: List subscription prices
    question: Which subscription prices are available for my newsletters?
  - id: create_price
    intent: Create a subscription price
    question: How do I add a new price tier for my newsletter?
  - id: delete_price
    intent: Archive a subscription price
    question: How do I stop new subscribers from signing up to a price tier?
  phrasing_ops: 3
  slug: buttondown-prices-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Public API from Buttondown — 1 operation(s) covering the unauthenticated public archive search.
  name: Buttondown Public API
  phrasing_intents:
  - id: list_public_emails
    intent: List a newsletter's public emails
    question: Can I search a newsletter's public emails by keyword?
  phrasing_ops: 1
  slug: buttondown-public-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Segments API from Buttondown — 5 operation(s) covering saved, reusable audiences built from tag and metadata filters.
  name: Buttondown Segments API
  phrasing_intents:
  - id: create_segment
    intent: Create a subscriber segment
    question: How do I create a segment of subscribers who match certain filters?
  - id: list_segments
    intent: List subscriber segments
    question: Which subscriber segments have I defined?
  - id: retrieve_segment
    intent: Get a subscriber segment
    question: What filters define a particular segment?
  - id: update_segment
    intent: Update a subscriber segment
    question: Can I change the filters of an existing segment?
  - id: delete_segment
    intent: Delete a subscriber segment
    question: How do I delete a segment I no longer use?
  phrasing_ops: 5
  slug: buttondown-segments-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Snippets API from Buttondown — 5 operation(s) covering reusable content snippets referenced from emails.
  name: Buttondown Snippets API
  phrasing_intents:
  - id: create_snippet
    intent: Create an email snippet
    question: How do I save a reusable footer for my newsletters?
  - id: list_snippets
    intent: List email snippets
    question: What snippets have I saved for my newsletter?
  - id: retrieve_snippet
    intent: Get one email snippet
    question: What content is in a particular snippet?
  - id: update_snippet
    intent: Update an email snippet
    question: Can I change the content of an existing snippet?
  - id: delete_snippet
    intent: Delete an email snippet
    question: How do I remove a snippet I no longer use?
  phrasing_ops: 5
  slug: buttondown-snippets-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Subscribers API from Buttondown — 12 operation(s) covering subscriber lifecycle — creation, updates, tags, referrals, automations and Stripe subscriptions.
  name: Buttondown Subscribers API
  phrasing_intents:
  - id: create_subscriber
    intent: Add a subscriber
    question: How do I add a new subscriber to my newsletter?
  - id: list_subscribers
    intent: List subscribers
    question: Who are my subscribers?
  - id: retrieve_subscriber
    intent: Get a subscriber
    question: What are the details of one subscriber?
  - id: delete_subscriber
    intent: Delete a subscriber
    question: How do I remove a subscriber?
  - id: update_subscriber
    intent: Update a subscriber's properties
    question: How do I change a subscriber's tags or notes?
  - id: send_reminder
    intent: Send a confirmation reminder
    question: How do I remind an unactivated subscriber to confirm their email?
  - id: send_magic_link_to_subscriber
    intent: Send a magic link
    question: How do I send a magic link to a subscriber?
  - id: send_email_to
    intent: Send an email to a subscriber
    question: How do I send a specific email to one subscriber?
  phrasing_ops: 12
  slug: buttondown-subscribers-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Survey Responses API from Buttondown — 3 operation(s) covering responses collected from newsletter surveys.
  name: Buttondown Survey Responses API
  phrasing_intents:
  - id: retrieve_survey_responses
    intent: List survey responses
    question: How do I see all survey responses from a particular subscriber?
  - id: create_survey_response
    intent: Submit a survey response
    question: How do I record a subscriber's answer to a survey?
  - id: update_survey_response
    intent: Edit a survey response's text
    question: Can a subscriber edit their own survey response text?
  phrasing_ops: 3
  slug: buttondown-survey-responses-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Surveys API from Buttondown — 5 operation(s) covering surveys embedded in emails and on the archive.
  name: Buttondown Surveys API
  phrasing_intents:
  - id: create_survey
    intent: Create a survey
    question: How do I ask my subscribers a question with several answer choices?
  - id: list_surveys
    intent: List surveys
    question: Which surveys have I created?
  - id: retrieve_survey
    intent: Get a survey
    question: What answers and cadence does a particular survey have?
  - id: update_survey
    intent: Update a survey
    question: How do I change the answers on an existing survey?
  - id: delete_survey
    intent: Delete a survey
    question: How do I delete a survey I no longer need?
  phrasing_ops: 5
  slug: buttondown-surveys-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Tags API from Buttondown — 6 operation(s) covering subscriber tags and their analytics.
  name: Buttondown Tags API
  phrasing_intents:
  - id: create_tag
    intent: Create a newsletter tag
    question: How do I add a new tag to my newsletter with a color?
  - id: list_tags
    intent: List newsletter tags
    question: What tags are set up on my Buttondown newsletter?
  - id: retrieve_tag
    intent: Get a newsletter tag
    question: What color and description does a particular tag have?
  - id: update_tag
    intent: Update a newsletter tag
    question: Can I change the color of an existing tag?
  - id: delete_tag
    intent: Delete a newsletter tag
    question: How do I remove a tag I no longer use?
  - id: retrieve_tag_analytics
    intent: Get analytics for a tag
    question: How many subscribers have a given tag?
  phrasing_ops: 6
  slug: buttondown-tags-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Users API from Buttondown — 5 operation(s) covering team members on the account and their permissions.
  name: Buttondown Users API
  phrasing_intents:
  - id: create_user
    intent: Invite a new user to the newsletter
    question: How do I invite a new person to my newsletter?
  - id: list_users
    intent: List newsletter users
    question: Who are the users on my newsletter?
  - id: retrieve_user
    intent: Get a newsletter user
    question: What permissions does a specific user have?
  - id: delete_user
    intent: Delete a newsletter user
    question: How do I remove someone from my newsletter?
  - id: update_user
    intent: Change a user's permissions
    question: Can I change the permissions of an existing user?
  phrasing_ops: 5
  slug: buttondown-users-api
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Webhooks API from Buttondown — 7 operation(s) covering webhook registration, delivery attempts, and test fires.
  name: Buttondown Webhooks API
  phrasing_intents:
  - id: create_webhook
    intent: Create a webhook
    question: How do I get my server notified when someone subscribes to my newsletter?
  - id: list_webhooks
    intent: List webhooks
    question: Which webhooks are set up to receive my Buttondown events?
  - id: retrieve_webhook
    intent: Get a webhook
    question: What URL and event types does a particular webhook use?
  - id: update_webhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: retrieve_webhook_attempts
    intent: List a webhook's delivery attempts
    question: Did my webhook successfully deliver a test event?
  - id: test_webhook
    intent: Send a test event to a webhook
    question: How do I check that my webhook URL is working?
  phrasing_ops: 7
  slug: buttondown-webhooks-api
- description: The Buttondown hosted newsletter platform provides a markdown-based composition experience, subscriber management, delivery infrastructure, analytics, monetization via paid subscriptions, team collabo
  name: Buttondown Newsletter Platform
  slug: newsletter-platform
- baseURL: https://api.buttondown.com/v1
  baseurl_source: declared
  description: The Buttondown API API from Buttondown — 0 operation(s) for buttondown api.
  name: Buttondown Buttondown API
  slug: buttondown-buttondown-api-api
artifact_total: 77
asyncapis:
- description: ''
  name: Buttondown Webhooks
  slug: buttondown-webhooks
collections:
- collection_type: open
  name: Buttondown Accounts API
  slug: open-buttondown-accounts-api
- collection_type: open
  name: Buttondown Advertising Units API
  slug: open-buttondown-advertising-units-api
- collection_type: open
  name: Buttondown API Requests API
  slug: open-buttondown-api-requests-api
- collection_type: open
  name: Buttondown Attachments API
  slug: open-buttondown-attachments-api
- collection_type: open
  name: Buttondown Automations API
  slug: open-buttondown-automations-api
- collection_type: open
  name: Buttondown Books API
  slug: open-buttondown-books-api
- collection_type: open
  name: Buttondown Bulk Actions API
  slug: open-buttondown-bulk-actions-api
- collection_type: open
  name: Buttondown Comments API
  slug: open-buttondown-comments-api
- collection_type: open
  name: Buttondown Coupons API
  slug: open-buttondown-coupons-api
- collection_type: open
  name: Buttondown Emails API
  slug: open-buttondown-emails-api
- collection_type: open
  name: Buttondown Events API
  slug: open-buttondown-events-api
- collection_type: open
  name: Buttondown Exports API
  slug: open-buttondown-exports-api
- collection_type: open
  name: Buttondown External Feeds API
  slug: open-buttondown-external-feeds-api
- collection_type: open
  name: Buttondown Forms API
  slug: open-buttondown-forms-api
- collection_type: open
  name: Buttondown Images API
  slug: open-buttondown-images-api
- collection_type: open
  name: Buttondown Imports API
  slug: open-buttondown-imports-api
- collection_type: open
  name: Buttondown Newsletters API
  slug: open-buttondown-newsletters-api
- collection_type: open
  name: Buttondown Notes API
  slug: open-buttondown-notes-api
- collection_type: open
  name: Buttondown Ping API
  slug: open-buttondown-ping-api
- collection_type: open
  name: Buttondown Prices API
  slug: open-buttondown-prices-api
- collection_type: open
  name: Buttondown public API
  slug: open-buttondown-public-api
- collection_type: open
  name: Buttondown Segments API
  slug: open-buttondown-segments-api
- collection_type: open
  name: Buttondown Snippets API
  slug: open-buttondown-snippets-api
- collection_type: open
  name: Buttondown Subscribers API
  slug: open-buttondown-subscribers-api
- collection_type: open
  name: Buttondown Survey Responses API
  slug: open-buttondown-survey-responses-api
- collection_type: open
  name: Buttondown Surveys API
  slug: open-buttondown-surveys-api
- collection_type: open
  name: Buttondown Tags API
  slug: open-buttondown-tags-api
- collection_type: open
  name: Buttondown Users API
  slug: open-buttondown-users-api
- collection_type: open
  name: Buttondown Webhooks API
  slug: open-buttondown-webhooks-api
- collection_type: open
  name: Buttondown API
  slug: open-buttondown
common:
- group: other
  href: https://artifacts.apis.io/buttondown/capabilities/buttondown-capability-edges.yml
  title: Buttondown Business Capability Map
  type: CapabilityMap
  url: capabilities/buttondown-capability-edges.yml
- group: docs
  href: https://artifacts.apis.io/buttondown/openapi/_original/buttondown-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/buttondown-openapi.json
- group: agent
  href: https://artifacts.apis.io/buttondown/agentic-access/buttondown-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buttondown-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/buttondown/authentication/buttondown-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buttondown-authentication.yml
- group: auth
  title: ''
  type: API Keys
  url: https://buttondown.com/keys
- group: design
  href: https://artifacts.apis.io/buttondown/conventions/buttondown-conventions.yml
  title: ''
  type: Conventions
  url: conventions/buttondown-conventions.yml
- group: design
  href: https://artifacts.apis.io/buttondown/conventions/buttondown-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/buttondown-conventions.yml
- group: design
  href: https://artifacts.apis.io/buttondown/errors/buttondown-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/buttondown-error-codes.yml
- group: design
  href: https://artifacts.apis.io/buttondown/errors/buttondown-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/buttondown-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/buttondown/rate-limits/buttondown-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buttondown-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buttondown/plans/buttondown-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buttondown-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/buttondown/finops/buttondown-finops.yml
  title: ''
  type: FinOps
  url: finops/buttondown-finops.yml
- group: design
  href: https://artifacts.apis.io/buttondown/data-model/buttondown-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buttondown-data-model.yml
- group: design
  href: https://artifacts.apis.io/buttondown/conformance/buttondown-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buttondown-conformance.yml
- group: design
  href: https://artifacts.apis.io/buttondown/lifecycle/buttondown-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/buttondown-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.buttondown.com/api-versioning
- group: design
  title: ''
  type: Versioning
  url: https://docs.buttondown.com/api-versioning
- group: operate
  title: ''
  type: StatusPage
  url: https://status.buttondown.com
- group: operate
  href: https://artifacts.apis.io/buttondown/changelog/buttondown-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/buttondown-changelog.yml
- group: build
  href: https://artifacts.apis.io/buttondown/packages/buttondown-packages.yml
  title: ''
  type: Packages
  url: packages/buttondown-packages.yml
- group: build
  href: https://artifacts.apis.io/buttondown/cli/buttondown-cli.yml
  title: ''
  type: CLI
  url: cli/buttondown-cli.yml
- group: start
  href: https://artifacts.apis.io/buttondown/sandbox/buttondown-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/buttondown-sandbox.yml
- group: build
  href: https://artifacts.apis.io/buttondown/examples/buttondown-fixtures.json
  title: ''
  type: Examples
  url: examples/buttondown-fixtures.json
- group: design
  href: https://artifacts.apis.io/buttondown/asyncapi/buttondown-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/buttondown-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/buttondown/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/buttondown/well-known/buttondown-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buttondown-well-known.yml
- group: auth
  href: https://artifacts.apis.io/buttondown/well-known/buttondown-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buttondown-security.txt
- group: auth
  href: https://artifacts.apis.io/buttondown/security/buttondown-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/buttondown-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://buttondown.com/blog/security
- group: auth
  href: https://artifacts.apis.io/buttondown/security/buttondown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buttondown-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/buttondown/llms/buttondown-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/buttondown-llms.txt
- group: company
  title: ''
  type: Website
  url: https://buttondown.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.buttondown.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.buttondown.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.buttondown.com/api-introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.buttondown.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://buttondown.com/support
- group: company
  title: ''
  type: Blog
  url: https://buttondown.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buttondown
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/buttondown/openapi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/buttondown
- group: commercial
  title: ''
  type: Pricing
  url: https://buttondown.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://buttondown.com/register
- group: start
  title: ''
  type: Login
  url: https://buttondown.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buttondown.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buttondown.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/buttondown/terms/buttondown-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buttondown-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buttondown/privacy/buttondown-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buttondown-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/buttondown/deprecation/buttondown-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/buttondown-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/buttondown/eligibility/buttondown-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buttondown-eligibility.yml
created: '2026-04-23'
description: Buttondown is an independent, bootstrapped email newsletter platform for writers, creators and developers, offering a Markdown and rich-text editor, subscriber management with tags, segments and metadata, automations, RSS-to-email, surveys, comments, paid subscriptions via Stripe with no revenue share, custom sending and hosting domains, and hosted archives. Its public REST API covers 133 operations across 29 resource areas — subscribers, emails, tags, segments, automations, webhooks, imports, exports, surveys, forms, images, snippets, prices and more — described by a live OpenAPI 3.1 document, backed by an 82-event webhook catalog, a date-based version train, idempotency keys, and a first-party CLI for syncing newsletter content to a local folder.
examples:
- key_count: 48
  name: Buttondown Enums
  slug: buttondown-enums
- key_count: 51
  name: Buttondown Fixtures
  slug: buttondown-fixtures
finops:
- has_sources: true
  method: derived
  name: Buttondown Finops
  primary_unit: add-on
  service_category: ''
  slug: buttondown-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buttondown.png
layout: provider
modified: '2026-09-16'
name: Buttondown
nav: Providers
network: true
overview: 'Buttondown publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Accounts API, Advertising Units API, API Requests API, and 28 more. Tagged areas include Analytics, Automation, Email, Markdown, and Newsletters.


  The Buttondown catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Buttondown''s developer surface includes authentication, changelog, CLI, sandbox, code examples, documentation, API reference, and 43 more developer resources.'
plans:
- name: Buttondown Plans Pricing
  plan_count: 13
  slug: buttondown-plans-pricing
- name: Buttondown Price Estimates
  plan_count: 0
  slug: buttondown-price-estimates
random_paper: 28
rate_limits:
- limit_count: 3
  name: Buttondown Rate Limits
  slug: buttondown-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Buttondown API Rules
  rule_count: 69
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 8
  slug: buttondown-rules
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.09
  coverage:
    artifact_dirs: 41
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 72.7
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 95.2
  previous_composite: 71.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.7
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buttondown/buttondown-2026-06-20T173820.png
security:
- kind: authentication
  name: Buttondown Authentication
  slug: buttondown-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Buttondown Domain Security
  slug: buttondown-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Buttondown Vulnerability Disclosure
  slug: buttondown-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: buttondown-bulk-import-subscribers
  slug: buttondown-bulk-import-subscribers
  url: https://artifacts.apis.io/buttondown/skills/buttondown-bulk-import-subscribers.md
- name: buttondown-consume-webhooks
  slug: buttondown-consume-webhooks
  url: https://artifacts.apis.io/buttondown/skills/buttondown-consume-webhooks.md
- name: buttondown-draft-and-publish-email
  slug: buttondown-draft-and-publish-email
  url: https://artifacts.apis.io/buttondown/skills/buttondown-draft-and-publish-email.md
- name: buttondown-subscribe-and-tag
  slug: buttondown-subscribe-and-tag
  url: https://artifacts.apis.io/buttondown/skills/buttondown-subscribe-and-tag.md
slug: buttondown
tags:
- Analytics
- Automation
- Email
- Markdown
- Newsletters
- Paid Subscriptions
- Software-as-a-Service
- Subscribers
- Webhook
- Segmentation
- Developer Tools
- Marketing
website: https://buttondown.com/
---
