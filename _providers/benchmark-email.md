---
access_model:
  confidence: high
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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 146
  human_in_the_loop: 3
  name: Benchmark Email Agentic Access
  operation_count: 336
  slug: benchmark-email-agentic-access
  summary_line: 336 operations · 146 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Create and manage A/B split tests
  name: Benchmark Email ABTest Creation API
  phrasing_intents:
  - id: post__absplit
    intent: Create a new A/B test
    question: How do I set up a new A/B test on my email subject line?
  - id: get__absplit__id
    intent: Get an AB split test
    question: What type and status does an AB test have?
  - id: patch__absplit__id
    intent: Update an existing A/B test
    question: How do I rename an A/B test I already created in Benchmark Email?
  phrasing_ops: 3
  slug: benchmark-email-abtest-creation-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage account settings and configurations
  name: Benchmark Email Account Settings API
  phrasing_intents:
  - id: patch__client_setting
    intent: Update my account's company settings
    question: How do I change the language my Benchmark Email account uses?
  - id: patch__client_password
    intent: Change my account password
    question: How do I change my Benchmark Email password?
  - id: patch__client_email_resetlink
    intent: Send a primary email reset link
    question: How do I get a reset link to change my primary email address?
  - id: get__client_confirmedemail_all
    intent: List all confirmed emails
    question: What emails have been confirmed on my account?
  - id: post__client_confirmedemail_email
    intent: Send an email verification to a new address
    question: Can I send a confirmation email to an address I want to verify?
  - id: get__client_confirmedemail
    intent: List confirmed emails on my account
    question: Which emails are confirmed on my account?
  - id: get__client_email_reset
    intent: Get the email before a reset
    question: What was my primary email address before I started a reset?
  - id: patch__client_email_reset
    intent: Finish changing my primary account email
    question: Can I complete my primary email change with the GUID from the reset link?
  phrasing_ops: 16
  slug: benchmark-email-account-settings-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Add and import contacts to lists
  name: Benchmark Email Add Contacts API
  phrasing_intents:
  - id: post__contact__listid__contactdetails
    intent: Add a contact to a list
    question: How do I add a new subscriber to a Benchmark Email list?
  - id: patch__contact__listid__contactdetails__contactid
    intent: Update a contact in a list
    question: How do I update an existing subscriber's details in a list?
  - id: post__contact__listid__contactdetails_csv_upload
    intent: Save unverified emails from a CSV upload
    question: How do I save email addresses that haven't been verified yet?
  - id: patch__contact__listid__mapping
    intent: Change the field mapping of a list
    question: How do I remap the fields in an uploaded list file?
  - id: patch__contact__listid__compilation
    intent: Change how a list is compiled
    question: How do I change the compilation details of a list?
  - id: get__contact__listid__mapping__filename
    intent: Get a list's field mapping
    question: Which column in my uploaded file maps to each field in a list?
  - id: post__contact__listid__contactdetails_csv
    intent: Import verified contacts to a list
    question: How do I add a batch of verified emails to a contact list?
  - id: post__contact__listid__contactdetails_csv_verified
    intent: Import contact details as verified
    question: Can I upload contacts from a CSV file with verified status?
  phrasing_ops: 9
  slug: benchmark-email-add-contacts-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage linked agency accounts
  name: Benchmark Email Agency Account API
  phrasing_intents:
  - id: post__client_linkaccount
    intent: Link an existing account to my agency
    question: How do I link an existing Benchmark Email account to my agency account?
  - id: get__client_linkaccount
    intent: List linked client accounts
    question: Which client accounts are linked to my account?
  - id: delete__client_linkaccount__id
    intent: Unlink a client account
    question: How do I unlink a client account?
  - id: patch__client_linkaccount__id
    intent: Update a linked client account
    question: Can I change the login on a linked client account?
  - id: get__client_linkaccount__id
    intent: Get a linked client account
    question: What login and details does a linked client account have?
  phrasing_ops: 5
  slug: benchmark-email-agency-account-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage email archive and archive pages
  name: Benchmark Email Archive API
  phrasing_intents:
  - id: get__archive
    intent: List archived emails
    question: Which archived emails are in my Benchmark Email account?
  - id: post__archive
    intent: Add an email to the archive
    question: How do I put a sent campaign into the archived page?
  - id: patch__archive
    intent: Customize the archive homepage
    question: Can I change the title and logo on the archive home page?
  - id: delete__archive__id
    intent: Delete an email from the archive
    question: How do I remove an archived email?
  - id: get__archive_domain
    intent: Get archive page details
    question: What is the archive URL and share link for my archive?
  - id: post__archive_adddomain
    intent: Add or update an archive domain
    question: How do I set up a custom domain for my archived emails?
  - id: get__archive__mode
    intent: Get archive button HTML
    question: How do I get the HTML for an archive button?
  - id: get__archive_image__mode
    intent: Get an archive button image
    question: How do I get the image for an archive button?
  phrasing_ops: 15
  slug: benchmark-email-archive-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Create and manage automation workflows
  name: Benchmark Email Automation Creation API
  phrasing_intents:
  - id: patch__automation__automationid
    intent: Update an automation
    question: Can I rename or change an automation?
  - id: get__automation__automationid
    intent: Get an automation
    question: What are the details of a specific automation?
  - id: get__automation__automationid__emails__automationdetailid
    intent: Get an automation email
    question: What are the details of one email in an automation?
  - id: patch__automation__automationid__emails__automationdetailid
    intent: Update an automation email
    question: Can I edit the subject or content of an email inside an automation?
  - id: post__automation
    intent: Create an automation
    question: How do I create a new automation?
  - id: post__automation__automationid__emails__automationdetailid__content
    intent: Add content to an automation email
    question: How do I add text or HTML to an email in an automation?
  - id: patch__automation__automationid__emails__automationdetailid__content
    intent: Edit an automation email's content
    question: Can I edit the text of an email inside an automation?
  - id: post__automation__automationid__emails
    intent: Add an email to an automation
    question: How do I add a new email to an automation?
  phrasing_ops: 8
  slug: benchmark-email-automation-creation-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Configure and search contacts
  name: Benchmark Email Contact Configurations & Searches API
  phrasing_intents:
  - id: get__contact__listid__contactdetails
    intent: Search a contact list for a matching contact
    question: How do I find a contact in a list by email or field value?
  - id: get__contact_contactdetails
    intent: Look up a contact across all lists
    question: Which lists does a particular email address belong to?
  - id: get__contact__listid__contactdetails__contactid
    intent: Get one contact's details in a list
    question: What are the field values for a specific contact in a list?
  - id: delete__contact_contactdetails_all
    intent: Remove contacts from every list
    question: How do I remove a customer from all my email lists at once?
  phrasing_ops: 4
  slug: benchmark-email-contact-configurations-searches-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Contact reporting and metrics
  name: Benchmark Email Contact Reports & Metrics API
  phrasing_intents:
  - id: get__contact_activecount
    intent: Count active contacts
    question: How many of my contacts are still active?
  - id: get__contact__contactemail__contactreporthistory
    intent: Get a contact's engagement history
    question: How has a specific contact engaged with my emails?
  - id: get__contact__emailid__contactreporthistory
    intent: Get a contact's engagement history by ID
    question: Can I look up a contact's engagement history by their contact ID?
  - id: get__contact_uniquecount
    intent: Count unique contacts
    question: How many unique contacts do I have?
  phrasing_ops: 4
  slug: benchmark-email-contact-reports-metrics-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Email template and layout management
  name: Benchmark Email Editor API
  phrasing_intents:
  - id: get__emails_layout
    intent: List email editor layouts
    question: What email layouts are available for my editor?
  - id: get__emails_templatecategory
    intent: List email template categories
    question: What categories are my email templates grouped into?
  - id: get__emails_templatecategory__categoryid
    intent: Get an email template category
    question: What templates belong to a particular template category?
  - id: get__emails_template__templateid
    intent: Get an email template
    question: How do I fetch a single email template by its ID?
  - id: get__emails_badges
    intent: List email badges
    question: Which badges can I apply to emails?
  - id: get__emails_scheme
    intent: Get the email editor color scheme
    question: Can I read the current email editor color scheme?
  - id: patch__emails_scheme
    intent: Add or update the email editor color scheme
    question: How do I change the color scheme users see when editing emails?
  - id: delete__emails_scheme__id
    intent: Delete an email editor scheme
    question: How do I remove an email editor scheme?
  phrasing_ops: 11
  slug: benchmark-email-email-editor-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Email Email Rss Creation
  name: Benchmark Email Rss Creation API
  phrasing_intents:
  - id: get__emails__id
    intent: Get an email's details
    question: What are the details of a specific email?
  - id: patch__emails__id
    intent: Update an email
    question: How do I edit the subject or body of an email?
  - id: get__emails__id__absplit
    intent: Get an email's AB split results
    question: How did my A/B split test perform?
  - id: post__emails
    intent: Create an email
    question: How do I create a new email?
  - id: get__emails__id__recipientcount
    intent: Count recipients of an email
    question: How many recipients does an email have?
  - id: post__emails__id__schedule
    intent: Schedule an email to send
    question: Can I schedule a regular email campaign to go out at a later date?
  - id: post__emails__id__rssschedule
    intent: Schedule an RSS email
    question: Can I schedule an RSS-driven email so it goes out automatically?
  - id: post__emails__id__test
    intent: Send a test of an email
    question: Can I send myself a test copy of an email before it goes live?
  phrasing_ops: 10
  slug: benchmark-email-email-email-rss-creation-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Engagement analytics and list building
  name: Benchmark Email Engagement API
  phrasing_intents:
  - id: get__engagement_campaignlist
    intent: List engagement campaigns
    question: Which campaigns have been sent out in my engagement account?
  - id: get__engagement_urllist
    intent: List URLs clicked in engagement emails
    question: Which links in my engagement emails were clicked by recipients?
  - id: get__engagement_clickurlcontactcount
    intent: Count contacts who clicked each URL
    question: How many contacts clicked each link in a campaign?
  - id: get__engagement_clickcontactcount
    intent: Count contacts who clicked an email
    question: How many recipients opened a particular email?
  - id: post__engagement_createlist
    intent: Create a new engagement list
    question: How do I set up a new engagement list in Benchmark Email?
  - id: get__engagement_noncontactcount
    intent: Count contacts who didn't open an email
    question: How many recipients never opened a campaign email?
  - id: get__engagement_opencontactcount
    intent: Count contacts who opened an email
    question: How many contacts opened the emails in a given list?
  phrasing_ops: 7
  slug: benchmark-email-engagement-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: General operations
  name: Benchmark Email General API
  phrasing_intents:
  - id: get__client_notification
    intent: Get the client notification
    question: What notification does the client receive?
  - id: get__client_responsive
    intent: Check if the client is responsive
    question: Is my client responsive?
  - id: patch__client_responsive
    intent: Turn responsive email on or off
    question: How do I make my emails responsive for every device?
  - id: get__client_ratingrange
    intent: Get the client's rating range
    question: What is the client's rating range?
  - id: get__client_archive_domain
    intent: Get the archive domain name
    question: What is the archive domain name?
  - id: get__client_community_domain
    intent: Get the community domain name
    question: What is the community domain name?
  - id: get__client_dmarc
    intent: Get the client's DMARC record
    question: What does the client's DMARC record look like?
  - id: get__client_listuploadterms
    intent: Get the list upload terms
    question: What are the terms for uploading a contact list?
  phrasing_ops: 56
  slug: benchmark-email-general-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Help desk and support tickets
  name: Benchmark Email Help API
  phrasing_intents:
  - id: get__help
    intent: Search the help center
    question: How do I find help articles on the Benchmark Email help center?
  - id: post__help
    intent: Email feedback to Benchmark Email support
    question: How do I email a feedback message to the Benchmark Email support team through the API?
  - id: post__help_ticket
    intent: Open a support ticket
    question: How do I generate a support ticket?
  phrasing_ops: 3
  slug: benchmark-email-help-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage image gallery
  name: Benchmark Email Image Gallery API
  phrasing_intents:
  - id: get__images_summary
    intent: Get the image account summary
    question: How much image storage space do I have left?
  - id: get__images
    intent: List uploaded images
    question: What images have I uploaded to Benchmark Email?
  - id: post__images
    intent: Upload an image
    question: How do I upload a logo or banner image?
  - id: get__images__imageid
    intent: Get an uploaded image's details
    question: What are the details of a specific uploaded image?
  - id: delete__images__imageid
    intent: Delete an uploaded image
    question: How do I remove an image I no longer need?
  - id: patch__images__imageid
    intent: Update an uploaded image
    question: Can I replace the URL of an existing image?
  - id: post__images__imageid__copy
    intent: Copy an image to a sub-account
    question: How do I share a logo I uploaded with a sub-account?
  - id: get__images_giphy_images_list
    intent: List Giphy images
    question: What Giphy images are available to insert into emails?
  phrasing_ops: 9
  slug: benchmark-email-image-gallery-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Test emails in inbox preview
  name: Benchmark Email Inbox Checker API
  phrasing_intents:
  - id: get__inbox
    intent: List inbox tests
    question: How many inbox tests have I used?
  - id: post__inbox
    intent: Start a new inbox placement test
    question: How do I start an inbox test for one of my emails?
  - id: delete__inbox__id
    intent: Delete an inbox test
    question: How do I delete an inbox test?
  - id: get__inbox__id
    intent: Get an inbox test result
    question: What was the result of a specific inbox test?
  - id: get__inbox_tests
    intent: Get inbox test totals
    question: How many inbox tests do I have left?
  phrasing_ops: 5
  slug: benchmark-email-inbox-checker-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Configure and search contact lists
  name: Benchmark Email List Configurations & Searches API
  phrasing_intents:
  - id: post__contact
    intent: Create a contact list
    question: How do I create a new contact list?
  - id: get__contact
    intent: List contact lists
    question: How do I get a list of my contact lists?
  - id: get__contact__listid
    intent: Get a contact list
    question: How do I view one contact list?
  - id: delete__contact__listid
    intent: Delete a contact list
    question: How do I delete a contact list?
  - id: get__contact__listid__fields
    intent: List a contact list's fields
    question: What fields are in a contact list?
  - id: get__contact__listids__all
    intent: Get a list's fields and types
    question: How do I see a contact list with its field types?
  - id: get__contact_deletelistcheck__listids
    intent: Check contacts before deleting a list
    question: How do I check how many contacts are in a list before deleting it?
  phrasing_ops: 7
  slug: benchmark-email-list-configurations-searches-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: List reporting and metrics
  name: Benchmark Email List Reporting or  Metrics API
  phrasing_intents:
  - id: get__contact__listid__contactsummary
    intent: Get a contact list's summary
    question: How many contacts are on a list and how many are inactive?
  - id: get__contact__listid__cleancount
    intent: Get a contact list's clean count
    question: How many contacts on a list are clean?
  - id: get__contact__id__download
    intent: Download a contact list
    question: Can I download all contacts from a list?
  - id: get__contact_count__listids___segmentids
    intent: Count contacts across lists and segments
    question: How many contacts are in a set of lists and segments combined?
  - id: get__contact_trashcount
    intent: Count contacts in the trash
    question: How many contacts are in the trash?
  - id: get__contact_exporttolist
    intent: Export contacts for engagement reporting
    question: Can I export contacts for a specific engagement report?
  - id: get__contact_contactimportstatus
    intent: Check a contact import status
    question: Has my contact import finished?
  - id: get__contact__listid__audithistory
    intent: Get the audit history of a contact list
    question: Who added or removed contacts on my list over time?
  phrasing_ops: 9
  slug: benchmark-email-list-reporting-or-metrics-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Partner commission and referral management
  name: Benchmark Email Partner API
  phrasing_intents:
  - id: get__partner_commissionlist
    intent: List partner commission earnings
    question: How much have I earned as a partner so far?
  - id: get__partner_referralslist
    intent: List my partner referrals
    question: Who has signed up as a partner through my link?
  - id: get__partner_referralslevel1list
    intent: List my first-level referrals
    question: Which of my referrals are in level 1?
  - id: get__partner_webpageadsdetail
    intent: Get partner web page ad details
    question: What ad details are shown on my partner web page?
  - id: get__partner_commissionlevel1list
    intent: List my first-level commission earnings
    question: How much have my level 1 referrals earned me?
  - id: get__partner_commissionlevel2list
    intent: List my second-level commission earnings
    question: How much have my second-level referrals earned me?
  - id: get__partner_profile
    intent: Get my partner profile
    question: What are my partner profile details?
  - id: patch__partner_profile
    intent: Update my partner profile
    question: Can I update my partner profile details?
  phrasing_ops: 8
  slug: benchmark-email-partner-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Create and manage polls
  name: Benchmark Email Poll Creation API
  phrasing_intents:
  - id: post__poll
    intent: Create a new poll
    question: How do I create a new poll in Benchmark Email?
  - id: get__poll__pollid
    intent: Get a poll
    question: What question and status does a poll have?
  - id: patch__poll__pollid
    intent: Update an existing poll
    question: Can I change the question of a poll I already created?
  phrasing_ops: 3
  slug: benchmark-email-poll-creation-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Campaign reporting and analytics
  name: Benchmark Email Reports API
  phrasing_intents:
  - id: get_api_reports_dashboard
    intent: Get a dashboard snapshot of email stats
    question: How has my email engagement trended over the past 30 days?
  - id: get_api_reports_email_overall
    intent: Get overall email campaign stats
    question: What are the overall open, click and bounce rates for my campaigns?
  - id: get_api_reports_email_overall_histogram
    intent: Get an email event type histogram
    question: How are my email campaigns performing by event type over a period?
  - id: get_api_reports_email_by_id
    intent: Get a campaign email report
    question: How do I see the full report for one email campaign?
  - id: get_api_reports_email_by_id_engagement
    intent: Get a campaign's engagement report
    question: How engaged are recipients with a particular email campaign?
  - id: post__emails__id___rtype__report_download
    intent: Request a campaign report download
    question: Can I request a campaign report download with a JSON body?
  - id: get__emails__id___rtype__report_download
    intent: Download a campaign report by type
    question: Can I download a campaign's click or bounce report as a file?
  - id: get__emails__id__report_unsubscribes
    intent: Get unsubscribe counts for a campaign
    question: How many recipients unsubscribed from a campaign?
  phrasing_ops: 46
  slug: benchmark-email-reports-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Authentication and security operations
  name: Benchmark Email Security API
  phrasing_intents:
  - id: get__client_setting
    intent: Get my account security settings
    question: What PIN and security settings does my Benchmark Email account have?
  - id: post__client_pin
    intent: Change my account security PIN
    question: How do I change my security PIN by entering the current one?
  - id: patch__client_pin
    intent: Save a new security PIN
    question: How do I save a new security PIN on my account?
  - id: post__client_pin_disable
    intent: Disable the account security PIN
    question: How do I turn off the security PIN on my account?
  - id: post__client_pin_email
    intent: Email my security PIN
    question: How do I get my forgotten security PIN sent to my email?
  phrasing_ops: 5
  slug: benchmark-email-security-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage contact segments
  name: Benchmark Email Segments API
  phrasing_intents:
  - id: post__contact__listid__segments
    intent: Create a segment from contact IDs
    question: How do I build a segment from a list of contact IDs?
  - id: get__contact_segments
    intent: List contact segments
    question: What contact segments are defined in my Benchmark Email account?
  - id: delete__contact_segments__segmentid
    intent: Delete a contact segment
    question: How do I delete a contact segment?
  - id: get__contact_segments__segmentid
    intent: Get a contact segment
    question: What are the details of one contact segment?
  - id: patch__contact_segments__segmentid
    intent: Update a contact segment
    question: How do I rename or change a segment's definition?
  - id: get__contact_segments__segmentid__segmentdetails
    intent: List contacts in a segment
    question: Who are the contacts inside a segment?
  - id: get__contact_segments_name__listid
    intent: Get an auto-generated segment name
    question: What name will a new segment get if I auto-generate it?
  - id: delete__contact_segments__segmentid__criteria
    intent: Remove a segment's criteria
    question: How do I clear the conditions on a segment?
  phrasing_ops: 11
  slug: benchmark-email-segments-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage signup forms
  name: Benchmark Email Signup Form API
  phrasing_intents:
  - id: get__signupform
    intent: List signup forms
    question: Which signup forms exist in my account?
  - id: post__signupform
    intent: Create a signup form
    question: How do I set up a new signup form for collecting email signups?
  - id: get__signupform_template
    intent: List signup form templates
    question: What classic signup form templates are available?
  - id: post__signupform__id__copy
    intent: Copy a signup form
    question: Can I duplicate an existing signup form under a new name?
  - id: get__signupform__id
    intent: Get a signup form's details
    question: What are the settings of a particular signup form?
  - id: patch__signupform__id
    intent: Update a signup form
    question: How do I change the settings of an existing signup form?
  - id: delete__signupform__id
    intent: Delete a signup form
    question: How do I delete a signup form?
  - id: get__signupform__id__link
    intent: Get a signup form's link
    question: Where is the public link to a signup form?
  phrasing_ops: 14
  slug: benchmark-email-signup-form-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage sub-accounts and their settings
  name: Benchmark Email Sub-Account API
  phrasing_intents:
  - id: get__client_subaccount
    intent: List sub-accounts
    question: Which sub-accounts exist under my main account?
  - id: post__client_subaccount
    intent: Create a sub-account
    question: How do I create a new sub-account?
  - id: get__client_subaccount_history
    intent: List sub-account history
    question: What has happened to my sub-accounts over time?
  - id: get__client_subaccount__id
    intent: Get a sub-account
    question: What are the details of one sub-account?
  - id: patch__client_subaccount__id
    intent: Update a sub-account
    question: How do I rename or change a sub-account?
  - id: get__client_plan
    intent: Get plan limits
    question: What plan limits apply to my account?
  - id: get__client_profiledetails
    intent: Get profile details
    question: What profile details are stored for my account?
  - id: patch__client_subaccount__id__status
    intent: Activate or deactivate a sub-account
    question: Can I turn off a sub-account through the API?
  phrasing_ops: 12
  slug: benchmark-email-sub-account-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Survey
  name: Benchmark Email Survey API
  phrasing_intents:
  - id: post__survey
    intent: Create a survey
    question: How do I create a survey?
  - id: post__survey__id__copytemplate
    intent: Use a survey template
    question: How do I start a survey from a template?
  phrasing_ops: 2
  slug: benchmark-email-survey-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Create and manage surveys
  name: Benchmark Email Survey Creation API
  phrasing_intents:
  - id: get__survey__id
    intent: Get a survey's details
    question: How do I see the details of a survey?
  - id: patch__survey__id
    intent: Update a survey's details
    question: Can I change a survey's title or settings?
  - id: get__survey_templatelist
    intent: List survey templates
    question: What survey templates are available?
  - id: delete__survey__id__question__questionid
    intent: Delete a survey question
    question: How do I remove a question from a survey?
  - id: patch__survey__id__question__questionid
    intent: Update a survey question
    question: Can I edit an existing question on a survey?
  - id: patch__survey__id__questionsort
    intent: Reorder the questions in a survey
    question: How do I change the order of questions in a survey?
  - id: post__survey__id__question
    intent: Add a question to a survey
    question: How do I add a new question to a survey?
  phrasing_ops: 7
  slug: benchmark-email-survey-creation-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Third-party signup form integrations
  name: Benchmark Email Third Party Signup Forms API
  phrasing_intents:
  - id: get__client_integrations_signupform_magento
    intent: Get a Magento signup form
    question: What does Benchmark Email return for a Magento signup form?
  - id: get__client_integrations_signupform_tumbler
    intent: Get a Tumbler signup form
    question: How do I fetch a Tumbler signup form?
  - id: get__client_integrations_signupform_unbounce
    intent: Get an Unbounce signup form
    question: What does Benchmark Email return for an Unbounce signup form?
  phrasing_ops: 3
  slug: benchmark-email-third-party-signup-forms-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage video gallery
  name: Benchmark Email Video Gallery API
  phrasing_intents:
  - id: get__video
    intent: List videos in the video gallery
    question: Which videos are in my video gallery?
  - id: post__video
    intent: Upload a video to the video gallery
    question: How do I upload a video to my Benchmark Email video gallery?
  - id: delete__video__videoid
    intent: Delete videos from the gallery
    question: How do I remove a video from the video gallery?
  - id: get__video__videoid
    intent: Get a video's details
    question: What are the details of a specific video?
  - id: post__video__videoid__copy
    intent: Share a video
    question: How do I share a video with others?
  phrasing_ops: 5
  slug: benchmark-email-video-gallery-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Manage webhooks for event notifications
  name: Benchmark Email Webhooks API
  phrasing_intents:
  - id: patch__contact__listid__webhooks__id
    intent: Update a contact list webhook
    question: How do I change the URL an existing contact list webhook posts to?
  - id: delete__contact__listid__webhooks__id
    intent: Delete a list webhook
    question: How do I remove a webhook from a contact list?
  - id: post__contact__listid__webhooks
    intent: Create a contact list webhook
    question: How do I get contact list events posted to my own endpoint?
  - id: get__contact__listid__webhooks
    intent: List a list's webhooks
    question: Which webhooks are set up on a contact list?
  phrasing_ops: 4
  slug: benchmark-email-webhooks-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Contact related endpoints
  name: Benchmark Email Contact API
  phrasing_intents:
  - id: get_api_contact
    intent: List all contacts
    question: How do I get every contact in my Benchmark Email account?
  - id: post_api_contact
    intent: Create a contact
    question: How do I add a new contact to my account?
  - id: get_api_contact_events
    intent: List account-wide contact events
    question: What contact events have happened across my whole account recently?
  - id: post_api_contact_export
    intent: Export all contacts
    question: How do I export every contact in my account to a file?
  - id: post_api_contact_search
    intent: Search contacts
    question: How do I find contacts matching a name or email?
  - id: delete_api_contact_by_contactId
    intent: Delete a contact
    question: How do I permanently remove a contact?
  - id: get_api_contact_by_contactId
    intent: Get one contact
    question: How do I look up a single contact by id?
  - id: patch_api_contact_by_contactId
    intent: Partially update a contact
    question: How do I change just a contact's email address?
  phrasing_ops: 10
  slug: benchmark-email-contact-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Contact structure related endpoints
  name: Benchmark Email Contact Structure API
  phrasing_intents:
  - id: get_api_contact_structure
    intent: List contact structures
    question: What contact structures are defined in my account?
  - id: post_api_contact_structure
    intent: Create a contact structure
    question: How do I add a new contact field structure?
  - id: get_api_contact_structure_by_contactStructureId
    intent: Get a contact structure
    question: What fields does a particular contact structure define?
  - id: put_api_contact_structure_by_contactStructureId
    intent: Update a contact structure
    question: How do I change the fields in an existing contact structure?
  phrasing_ops: 4
  slug: benchmark-email-contact-structure-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Email campaign related endpoints
  name: Benchmark Email Campaign API
  phrasing_intents:
  - id: get_api_email_campaign
    intent: List email campaigns
    question: Which email campaigns have I created?
  - id: post_api_email_campaign
    intent: Create an email campaign
    question: How do I create a new email campaign?
  - id: delete_api_email_campaign_by_campaignId
    intent: Delete an email campaign
    question: How do I delete an email campaign?
  - id: get_api_email_campaign_by_campaignId
    intent: Get an email campaign
    question: What are the details of a specific email campaign?
  - id: patch_api_email_campaign_by_campaignId
    intent: Update an email campaign
    question: Can I edit an existing email campaign?
  - id: post_api_email_campaign_by_campaignId_duplicate
    intent: Duplicate an email campaign
    question: How do I make a copy of an existing email campaign?
  phrasing_ops: 6
  slug: benchmark-email-email-campaign-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Email domain related endpoints
  name: Benchmark Email Domain API
  phrasing_intents:
  - id: get_api_email_domain
    intent: List sending domains
    question: Which domains am I sending email from?
  - id: get_api_email_domain_grey_label
    intent: Get the grey label domain
    question: What grey label domain does my account use?
  - id: get_api_email_domain_by_domainId
    intent: Get a sending domain
    question: How do I look up one sending domain by id?
  phrasing_ops: 3
  slug: benchmark-email-email-domain-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: Email template related endpoints
  name: Benchmark Email Template API
  phrasing_intents:
  - id: get_api_email_template
    intent: List email templates
    question: What email templates are available in a given language?
  - id: getEmailTemplateCategories
    intent: List email template categories
    question: What categories exist for email templates?
  - id: get_api_email_template_by_id
    intent: Get an email template
    question: How do I fetch one email template by its ID?
  phrasing_ops: 3
  slug: benchmark-email-email-template-api
- baseURL: https://clientapi.benchmarkemail.com
  baseurl_source: declared
  description: List related endpoints
  name: Benchmark Email Lists API
  phrasing_intents:
  - id: delete_api_contact_structure_by_contactStructureId_lists
    intent: Delete several lists from a contact structure
    question: Can I delete multiple lists from a contact structure at once?
  - id: get_api_contact_structure_by_contactStructureId_lists
    intent: List lists in a contact structure
    question: Which lists exist in a contact structure?
  - id: post_api_contact_structure_by_contactStructureId_lists
    intent: Create a list in a contact structure
    question: How do I create a new list in a contact structure?
  - id: get_api_contact_structure_by_contactStructureId_lists_all
    intent: List all lists in a contact structure
    question: What are all the lists in a contact structure?
  - id: post_api_contact_structure_by_contactStructureId_lists_merge
    intent: Merge lists into a new list
    question: How do I combine several lists into one new list?
  - id: delete_api_contact_structure_by_contactStructureId_lists_by_listId
    intent: Delete a list from a contact structure
    question: How do I delete one list from a contact structure?
  - id: get_api_contact_structure_by_contactStructureId_lists_by_listId
    intent: Get a list in a contact structure
    question: How do I look up one list by id?
  - id: patch_api_contact_structure_by_contactStructureId_lists_by_listId
    intent: Update a list in a contact structure
    question: How do I rename or edit a list?
  phrasing_ops: 9
  slug: benchmark-email-lists-api
artifact_total: 92
asyncapis:
- description: ''
  name: Benchmark Email Events
  slug: benchmark-email-events
collections:
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation API
  slug: open-benchmark-email-abtest-creation-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Account Settings API
  slug: open-benchmark-email-account-settings-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Add Contacts API
  slug: open-benchmark-email-add-contacts-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Agency Account API
  slug: open-benchmark-email-agency-account-api
- collection_type: open
  name: Benchmark Email API
  slug: open-benchmark-email-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Archive API
  slug: open-benchmark-email-archive-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Automation Creation API
  slug: open-benchmark-email-automation-creation-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Contact Configurations & Searches API
  slug: open-benchmark-email-contact-configurations-searches-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Contact Reports & Metrics API
  slug: open-benchmark-email-contact-reports-metrics-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Email Editor API
  slug: open-benchmark-email-email-editor-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Email  Email Rss Creation API
  slug: open-benchmark-email-email-email-rss-creation-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Engagement API
  slug: open-benchmark-email-engagement-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation General API
  slug: open-benchmark-email-general-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Help API
  slug: open-benchmark-email-help-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Image Gallery API
  slug: open-benchmark-email-image-gallery-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Inbox Checker API
  slug: open-benchmark-email-inbox-checker-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation List Configurations & Searches API
  slug: open-benchmark-email-list-configurations-searches-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation List Reporting or  Metrics API
  slug: open-benchmark-email-list-reporting-or-metrics-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Partner API
  slug: open-benchmark-email-partner-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Poll Creation API
  slug: open-benchmark-email-poll-creation-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Reports API
  slug: open-benchmark-email-reports-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Security API
  slug: open-benchmark-email-security-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Segments API
  slug: open-benchmark-email-segments-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Signup Form API
  slug: open-benchmark-email-signup-form-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Sub-Account API
  slug: open-benchmark-email-sub-account-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Survey API
  slug: open-benchmark-email-survey-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Survey Creation API
  slug: open-benchmark-email-survey-creation-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Third Party Signup Forms API
  slug: open-benchmark-email-third-party-signup-forms-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Video Gallery API
  slug: open-benchmark-email-video-gallery-api
- collection_type: open
  name: Benchmark Email RESTful API v3.0 ABTest Creation Webhooks API
  slug: open-benchmark-email-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/benchmark-email/capabilities/benchmark-email-capability-edges.yml
  title: Benchmark Email Business Capability Map
  type: CapabilityMap
  url: capabilities/benchmark-email-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/benchmark-email/overlays/benchmark-email-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/benchmark-email-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/benchmark-email/mcp/benchmark-email-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/benchmark-email-mcp.yml
- group: agent
  href: https://artifacts.apis.io/benchmark-email/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/BenchmarkEmail/RESTful-API-v3/issues
- group: agent
  href: https://artifacts.apis.io/benchmark-email/agentic-access/benchmark-email-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/benchmark-email-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/benchmark-email/security/benchmark-email-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benchmark-email-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/benchmark-email/authentication/benchmark-email-authentication.yml
  title: ''
  type: Authentication
  url: authentication/benchmark-email-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.benchmarkemail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.benchmarkemail.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/BenchmarkEmail
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/benchmark-email/
- group: company
  title: ''
  type: Blog
  url: https://www.benchmarkemail.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.benchmarkemail.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.benchmarkemail.com/status/
- group: other
  title: ''
  type: X
  url: https://twitter.com/benchmarkemail
- group: commercial
  href: https://artifacts.apis.io/benchmark-email/plans/benchmark-email-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/benchmark-email-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/benchmark-email/rate-limits/benchmark-email-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/benchmark-email-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/benchmark-email/finops/benchmark-email-finops.yml
  title: ''
  type: FinOps
  url: finops/benchmark-email-finops.yml
- group: build
  href: https://artifacts.apis.io/benchmark-email/packages/benchmark-email-packages.yml
  title: ''
  type: Packages
  url: packages/benchmark-email-packages.yml
- group: build
  href: https://artifacts.apis.io/benchmark-email/packages/benchmark-email-packages.yml
  title: ''
  type: SDKs
  url: packages/benchmark-email-packages.yml
- group: agent
  href: https://artifacts.apis.io/benchmark-email/well-known/benchmark-email-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benchmark-email-well-known.yml
- group: design
  href: https://artifacts.apis.io/benchmark-email/lifecycle/benchmark-email-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/benchmark-email-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/benchmark-email/conformance/benchmark-email-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benchmark-email-conformance.yml
- group: auth
  href: https://artifacts.apis.io/benchmark-email/conformance/benchmark-email-conformance.yml
  title: ''
  type: Compliance
  url: conformance/benchmark-email-conformance.yml
- group: design
  href: https://artifacts.apis.io/benchmark-email/asyncapi/benchmark-email-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/benchmark-email-events.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.benchmarkemail.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.benchmarkemail.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.benchmarkemail.io/introduction
- group: operate
  title: ''
  type: HelpCenter
  url: https://benchmarkemail.helpscoutdocs.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.benchmarkemail.io/register
- group: start
  title: ''
  type: Login
  url: https://ui.benchmarkemail.com/Integrate
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benchmarkemail.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benchmarkemail.com/privacy-policy/
- group: build
  title: ''
  type: Postman
  url: https://developer.benchmarkemail.com/
- group: commercial
  href: https://artifacts.apis.io/benchmark-email/terms/benchmark-email-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benchmark-email-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benchmark-email/privacy/benchmark-email-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benchmark-email-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benchmark-email/eligibility/benchmark-email-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benchmark-email-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/benchmark-email/ai-preferences/benchmark-email-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/benchmark-email-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/benchmark-email/data-license/benchmark-email-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/benchmark-email-data-license.yml
created: '2026-06-13'
description: Benchmark Email is an email marketing platform for small businesses, run by Benchmark Internet Group, with two live REST API generations. The current Benchmark Email API on the benchmarkemail.io platform covers contacts, contact structures and custom fields, lists, campaigns, templates, sending domains and reports across 40 operations, authenticated with a scoped X-API-Key against a per-account regional base URL. The classic RESTful API v3.0 on clientapi.benchmarkemail.com remains live and documented with 296 operations covering automations, surveys, polls, sub-accounts, galleries and push webhooks. Benchmark publishes an OpenAPI, two llms.txt files, an A2A Agent Card, an Agent Skill and a live documentation MCP endpoint, but ships no maintained SDK, no sandbox, no changelog and no deprecation policy.
examples:
- key_count: 4
  name: Add Contact
  slug: add-contact
- key_count: 4
  name: Create Contact List
  slug: create-contact-list
- key_count: 4
  name: Create Webhook
  slug: create-webhook
- key_count: 4
  name: Get Campaign Report
  slug: get-campaign-report
- key_count: 4
  name: Send Campaign
  slug: send-campaign
finops:
- has_sources: true
  method: derived
  name: Benchmark Email Finops
  primary_unit: account
  service_category: ''
  slug: benchmark-email-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/benchmark-email.png
json_schemas:
- name: CampaignReport
  property_count: 12
  slug: campaign-report
- name: ContactList
  property_count: 8
  slug: contact-list
- name: Contact
  property_count: 8
  slug: contact
- name: EmailCampaign
  property_count: 12
  slug: email-campaign
- name: Webhook
  property_count: 6
  slug: webhook
jsonld:
- class_count: 17
  name: Benchmark Email Context
  property_count: 35
  slug: benchmark-email-context
layout: provider
mcp_servers:
- description: Benchmark Email ships a live, anonymous, remote MCP server at https://developers.benchmarkemail.io/mcp. A tools/list call over Streamable HTTP returned three tools verbatim (saved to mcp/benchmark-ema
  name: Benchmark Email Documentation MCP Server
  slug: benchmark-email-documentation-mcp-server
modified: '2026-09-16'
name: Benchmark Email
nav: Providers
network: true
overview: 'Benchmark Email publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including ABTest Creation API, Account Settings API, Add Contacts API, and 32 more. Tagged areas include Email Marketing, Campaigns, Contacts, Automation, and Transactional Email.


  The Benchmark Email catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Benchmark Email''s developer surface includes authentication, documentation, engineering blog, pricing, API reference, getting-started guide, signup flow, and 33 more developer resources.'
plans:
- name: Benchmark Email Plans Pricing
  plan_count: 4
  slug: benchmark-email-plans-pricing
- name: Benchmark Email Price Estimates
  plan_count: 0
  slug: benchmark-email-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Benchmark Email Rate Limits
  slug: benchmark-email-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Benchmark Email — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: benchmark-email-jsonschema-spectral-rules
scopes:
- name: Benchmark Email Scopes
  scope_count: 6
  slug: benchmark-email-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.22
  coverage:
    artifact_dirs: 47
    catalog_earned: 66.3
    catalog_earned_first_party: 12.0
    catalog_gap: 48.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 14.4
    contract_quality: 68.2
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 17.1
      total: 35
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/benchmark-email/benchmark-email-2026-06-20T173133.png
security:
- kind: authentication
  name: Benchmark Email Authentication
  slug: benchmark-email-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Benchmark Email Domain Security
  slug: benchmark-email-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Benchmarkinternetgroup
  slug: benchmark-email-benchmarkinternetgroup
  url: https://artifacts.apis.io/benchmark-email/skills/benchmark-email-benchmarkinternetgroup.md
- name: benchmark-email-create-campaign
  slug: benchmark-email-create-campaign
  url: https://artifacts.apis.io/benchmark-email/skills/benchmark-email-create-campaign.md
- name: benchmark-email-pull-reports
  slug: benchmark-email-pull-reports
  url: https://artifacts.apis.io/benchmark-email/skills/benchmark-email-pull-reports.md
- name: benchmark-email-search-and-segment
  slug: benchmark-email-search-and-segment
  url: https://artifacts.apis.io/benchmark-email/skills/benchmark-email-search-and-segment.md
- name: benchmark-email-sync-contacts
  slug: benchmark-email-sync-contacts
  url: https://artifacts.apis.io/benchmark-email/skills/benchmark-email-sync-contacts.md
slug: benchmark-email
tags:
- Email Marketing
- Campaigns
- Contacts
- Automation
- Transactional Email
- Marketing
- List
- Segmentation
- Reporting
- Deliverability
- Sending Domains
- Email Templates
- Webhook
- A2A
website: https://www.benchmarkemail.com/
---
