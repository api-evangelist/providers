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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 196
  human_in_the_loop: 0
  name: Haekka Agentic Access
  operation_count: 346
  slug: haekka-agentic-access
  summary_line: 346 operations · 196 acting
api_count: 1
apis:
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  conformant_ops: 1
  description: Company employees enrolled in Haekka.
  name: Haekka Employees API
  phrasing_intents:
  - id: api_employees_channel_engagement_results_list
    intent: List channel engagement results for a quiz
    question: How did employees engage with a Slack channel quiz?
  - id: api_employees_email_invitation_list
    intent: List pending employee email invitations
    question: Which employees have been invited by email but not accepted?
  - id: api_employees_email_invitation_create
    intent: Invite an employee by email
    question: How do I invite a new employee to the app by email?
  - id: api_employees_email_invitation_read
    intent: Get an employee email invitation
    question: Has a particular employee invitation been sent yet?
  - id: api_employees_email_invitation_update
    intent: Replace an employee email invitation
    question: How do I resend an employee invitation with a new email address?
  - id: api_employees_email_invitation_partial_update
    intent: Change an employee email invitation
    question: Can I resend the invite to another email address?
  - id: api_employees_email_invitation_delete
    intent: Revoke an employee email invitation
    question: Can I cancel an invitation sent to a new employee?
  - id: api_employees_employee_lesson_lesson_attempt_read
    intent: Get an employee's lesson attempt
    question: What did an employee score on a lesson?
  phrasing_ops: 77
  slug: haekka-employees-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The analytics API from Haekka — 1 operation(s) for analytics.
  name: Haekka Analytics API
  phrasing_intents:
  - id: analytics_cleardot_list
    intent: Get the cleardot pixel for a campaign
    question: How do I get the cleardot pixel URL for a campaign?
  phrasing_ops: 1
  slug: haekka-analytics-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Answers API from Haekka — 4 operation(s) for answers.
  name: Haekka Answers API
  phrasing_intents:
  - id: api_answers_quiz_delete
    intent: Delete a quiz answer
    question: How do I remove a quiz question answer?
  - id: api_answers_delete
    intent: Delete an answer
    question: How do I delete an answer I added?
  - id: api_answers_assessment_delete
    intent: Remove an assessment answer
    question: Can I delete an answer a student gave to an assessment?
  - id: api_answers_next_lesson_read
    intent: Get the next lesson for an employee
    question: What is the next lesson for an employee after this one?
  phrasing_ops: 4
  slug: haekka-answers-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Assessments API from Haekka — 4 operation(s) for assessments.
  name: Haekka Assessments API
  phrasing_intents:
  - id: api_assessments_list
    intent: List company assessments
    question: Which assessments are available for my company?
  - id: api_assessments_create
    intent: Create a company assessment
    question: How do I create a new assessment for a company?
  - id: api_assessments_company_list
    intent: List hiring assessments
    question: What hiring assessments are set up?
  - id: api_assessments_company_create
    intent: Assign an assessment to a company
    question: How do I assign an existing assessment to a company?
  - id: api_assessments_company_read
    intent: Get an assessment assigned to a company
    question: What questions and passing grade does a company's assigned assessment have?
  - id: api_assessments_company_update
    intent: Update a company's assigned assessment
    question: How do I change an assessment's passing grade for a company?
  - id: api_assessments_company_partial_update
    intent: Change a company assessment
    question: Can I change just the passing grade of an assessment assigned to a company?
  - id: api_assessments_company_delete
    intent: Delete a company's assigned assessment
    question: How do I remove an assessment that was assigned to a company?
  phrasing_ops: 12
  slug: haekka-assessments-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The authenticate_with_slack API from Haekka — 1 operation(s) for authenticate_with_slack.
  name: Haekka Authenticate With Slack API
  phrasing_intents:
  - id: authenticate_with_slack_list
    intent: List Slack authentication sessions
    question: Which Slack sessions have been authenticated?
  phrasing_ops: 1
  slug: haekka-authenticate-with-slack-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Companies API from Haekka — 68 operation(s) for companies.
  name: Haekka Companies API
  phrasing_intents:
  - id: api_companies_installations_create
    intent: Install the bot for a team
    question: How do I install the bot for a team and get its webhook URL?
  - id: api_companies_installations_check_read
    intent: Check whether a team has the bot installed
    question: Has the bot been installed for a team yet?
  - id: api_companies_installations_read
    intent: Get a team's bot installation
    question: What bot token and webhook URL does a team have?
  - id: api_companies_sync_check_read
    intent: Check whether a company sync is ready
    question: Is the company sync ready to start?
  - id: api_companies_sync_create
    intent: Start a company sync
    question: How do I kick off a company sync?
  - id: api_companies_subscription-url_list
    intent: Get a company's subscription URL
    question: Where is a company's subscription URL?
  - id: api_companies_employee_top_list
    intent: List top employees in a company
    question: Who are the top employees in my company?
  - id: api_companies_employees_curriculums_read
    intent: Get a company's employee training progress
    question: How far along are my employees in a training?
  phrasing_ops: 96
  slug: haekka-companies-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Curriculums API from Haekka — 9 operation(s) for curriculums.
  name: Haekka Curriculums API
  phrasing_intents:
  - id: api_curriculums_list
    intent: List training curriculums
    question: Which training curriculums are available?
  - id: api_curriculums_create
    intent: Create a training curriculum
    question: How do I create a new training curriculum?
  - id: api_curriculums_authors_list
    intent: List curriculum authors
    question: Who are the authors of the training curriculums?
  - id: api_curriculums_tags_list
    intent: List curriculum tags
    question: What tags are used on training curriculums?
  - id: api_curriculums_types_list
    intent: List curriculum types
    question: What types of training curriculums exist?
  - id: api_curriculums_content_list
    intent: List the content of a curriculum
    question: What lessons and assessments make up a training curriculum?
  - id: api_curriculums_read
    intent: Get a training curriculum
    question: How do I view one training curriculum?
  - id: api_curriculums_update
    intent: Replace a training curriculum
    question: How do I overwrite a whole training curriculum?
  phrasing_ops: 21
  slug: haekka-curriculums-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Evdtevents API from Haekka — 1 operation(s) for evdtevents.
  name: Haekka Evdtevents API
  phrasing_intents:
  - id: api_evdtevents_list
    intent: List event data events
    question: Which events have been recorded in event data?
  phrasing_ops: 1
  slug: haekka-evdtevents-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The feature_flags API from Haekka — 1 operation(s) for feature_flags.
  name: Haekka Feature Flags API
  phrasing_intents:
  - id: feature_flags_list
    intent: List feature flags
    question: Which feature flags are available in Haekka?
  phrasing_ops: 1
  slug: haekka-feature-flags-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The file API from Haekka — 1 operation(s) for file.
  name: Haekka File API
  phrasing_intents:
  - id: file_read
    intent: Read a file
    question: How do I read the contents of a file?
  phrasing_ops: 1
  slug: haekka-file-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Get Employees In Stream API from Haekka — 1 operation(s) for get employees in stream.
  name: Haekka Get Employees In Stream API
  phrasing_intents:
  - id: api_get_employees_in_stream_create
    intent: Start a stream of employees
    question: How do I get a continuous stream of employees?
  phrasing_ops: 1
  slug: haekka-get-employees-in-stream-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Get Trainings API from Haekka — 1 operation(s) for get trainings.
  name: Haekka Get Trainings API
  phrasing_intents:
  - id: api_get_trainings_create
    intent: Get training data for a model
    question: How do I fetch training data for a model?
  phrasing_ops: 1
  slug: haekka-get-trainings-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  conformant_ops: 0
  description: The google_login API from Haekka — 1 operation(s) for google_login.
  name: Haekka Google Login API
  phrasing_intents:
  - id: google_login_list
    intent: List Google login sessions
    question: Which Google login sessions have been recorded?
  phrasing_ops: 1
  slug: haekka-google-login-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The html_to_pdf API from Haekka — 1 operation(s) for html_to_pdf.
  name: Haekka Html To PDF API
  phrasing_intents:
  - id: html_to_pdf_list
    intent: List HTML to PDF jobs
    question: Which HTML to PDF jobs have I submitted?
  phrasing_ops: 1
  slug: haekka-html-to-pdf-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Integrations API from Haekka — 15 operation(s) for integrations.
  name: Haekka Integrations API
  phrasing_intents:
  - id: api_integrations_list
    intent: List all external app integrations
    question: Which external apps are connected to Haekka?
  - id: api_integrations_docebo_courses_list
    intent: List Docebo courses for an integration
    question: What Docebo courses are available through an integration?
  - id: api_integrations_google_groups_list
    intent: List Google Groups for an integration
    question: Which Google Groups are set up for an integration?
  - id: api_integrations_merge_company_employee_get_link_token_list
    intent: Get link tokens for a Merge employee
    question: How do I get a link token for a Merge-connected employee?
  - id: api_integrations_merge_company_get_merge_groups_list
    intent: List Merge groups for a company
    question: What Merge groups exist for a company?
  - id: api_integrations_merge_company_remove_merge_integration_create
    intent: Remove a Merge integration from a company
    question: How do I disconnect a Merge integration from a company?
  - id: api_integrations_merge_company_store_access_token_create
    intent: Store an access token for a Merge integration
    question: How do I store an access token for a Merge-connected company?
  - id: api_integrations_oauth_callback_list
    intent: List OAuth callback URLs for an integration
    question: What OAuth callback URLs are registered for an integration?
  phrasing_ops: 20
  slug: haekka-integrations-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Internal Event Logger API from Haekka — 1 operation(s) for internal event logger.
  name: Haekka Internal Event Logger API
  phrasing_intents:
  - id: api_internal-event-logger_create
    intent: Log an internal event
    question: How do I log an internal event for debugging?
  phrasing_ops: 1
  slug: haekka-internal-event-logger-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Lessons API from Haekka — 7 operation(s) for lessons.
  name: Haekka Lessons API
  phrasing_intents:
  - id: api_lessons_list
    intent: List lessons
    question: What lessons are in my curriculum?
  - id: api_lessons_create
    intent: Create a lesson
    question: How do I add a new lesson to a curriculum?
  - id: api_lessons_lesson_image_upload_create
    intent: Upload a lesson image
    question: How do I upload an image for a lesson?
  - id: api_lessons_update_lesson_image_create
    intent: Update a lesson's image
    question: How do I replace the image on an existing lesson?
  - id: api_lessons_wistia_refresh_token_list
    intent: List Wistia refresh tokens
    question: Which Wistia refresh tokens are configured for my lessons?
  - id: api_lessons_wistia_update_video_upload_list
    intent: List Wistia video upload updates
    question: What video upload updates are pending for my lessons?
  - id: api_lessons_wistia_update_video_upload_create
    intent: Create a Wistia video upload update
    question: How do I queue a Wistia video upload for a lesson?
  - id: api_lessons_wistia_update_video_upload_delete
    intent: Delete a Wistia video upload update
    question: How do I cancel a pending Wistia video upload for a lesson?
  phrasing_ops: 14
  slug: haekka-lessons-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Notifications API from Haekka — 1 operation(s) for notifications.
  name: Haekka Notifications API
  phrasing_intents:
  - id: api_notifications_snooze_reminder_create
    intent: Snooze a notification reminder
    question: How do I snooze a reminder that keeps nagging me?
  phrasing_ops: 1
  slug: haekka-notifications-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  conformant_ops: 0
  description: The Payment API from Haekka — 13 operation(s) for payment.
  name: Haekka Payment API
  phrasing_intents:
  - id: api_payment_cancel_create
    intent: Cancel a customer's subscription
    question: How do I cancel a customer's subscription?
  - id: api_payment_change-card_create
    intent: Add or update a customer's card
    question: How do I save a new card for a customer?
  - id: api_payment_change-plan_create
    intent: Change a customer's subscription plan
    question: How do I upgrade a customer to a higher plan?
  - id: api_payment_charges_list
    intent: List a customer's charges
    question: What charges has a customer been billed?
  - id: api_payment_create-session_create
    intent: Start a payment session (legacy)
    question: How do I start a payment session with the older create-session endpoint?
  - id: api_payment_current-user_read
    intent: View the current user's payment details
    question: What payment details does the signed-in user have?
  - id: api_payment_events_list
    intent: List a customer's payment events
    question: What payment events has a customer had?
  - id: api_payment_invoices_list
    intent: List a customer's invoices
    question: What invoices has a customer received?
  phrasing_ops: 14
  slug: haekka-payment-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Phishing API from Haekka — 5 operation(s) for phishing.
  name: Haekka Phishing API
  phrasing_intents:
  - id: api_phishing_categories_list
    intent: List phishing categories
    question: What phishing categories are available for testing?
  - id: api_phishing_imap_list
    intent: List phishing IMAP accounts
    question: Which IMAP accounts are set up for phishing testing?
  - id: api_phishing_imap_update
    intent: Update a phishing IMAP account
    question: How do I change the email or password of a phishing IMAP account?
  - id: api_phishing_imap_test_binding_list
    intent: List phishing IMAP test bindings
    question: Which test bindings exist for phishing IMAP accounts?
  - id: api_phishing_imap_test_configuration_create
    intent: Test an IMAP configuration for phishing
    question: Can I test an IMAP configuration used for phishing?
  - id: api_phishing_templates_list
    intent: List phishing email templates
    question: What phishing email templates are available?
  phrasing_ops: 6
  slug: haekka-phishing-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  conformant_ops: 0
  description: The Public API from Haekka — 12 operation(s) for public.
  name: Haekka Public API
  phrasing_intents:
  - id: EmployeeTrainingList
    intent: List employee training assignments
    question: Which employees have been assigned a given training?
  - id: EmployeeTrainingRetrieve
    intent: Get one employee training assignment
    question: What date was a specific employee assigned a training?
  - id: api_public_employee_trainings_update
    intent: Replace an employee training assignment
    question: Can I overwrite an employee training assignment with new details?
  - id: EmployeeTrainingUpdate
    intent: Update an employee training's completion status
    question: Can I mark an employee training as completed without resending everything?
  - id: EmployeeList
    intent: List employees
    question: Who are the employees in my company?
  - id: EmployeeRetrieve
    intent: Get an employee
    question: What details are stored for one employee?
  - id: api_public_phishing_extension_create
    intent: Extend a phishing training for an employee
    question: Can I give an employee more phishing training time?
  - id: api_public_phishing_extension_delete
    intent: Remove a phishing training extension
    question: Can I take away a phishing extension from an employee?
  phrasing_ops: 15
  slug: haekka-public-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Questions API from Haekka — 3 operation(s) for questions.
  name: Haekka Questions API
  phrasing_intents:
  - id: api_questions_quiz_read
    intent: Read the quiz question
    question: What does the quiz question currently say?
  - id: api_questions_quiz_update
    intent: Replace the quiz question
    question: How do I overwrite a quiz question with new answers and a video?
  - id: api_questions_quiz_partial_update
    intent: Update fields on the quiz question
    question: Can I change just the answers or the image IDs on a quiz question?
  - id: api_questions_quiz_delete
    intent: Delete the quiz question
    question: How do I delete the quiz question?
  - id: deleteApiQuestionsQuizById
    intent: Delete a quiz question by ID
    question: How do I delete a quiz question using its ID?
  - id: api_questions_assessment_delete
    intent: Delete a quiz assessment
    question: How do I delete the assessment attached to a quiz question?
  phrasing_ops: 6
  slug: haekka-questions-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Quizzes API from Haekka — 12 operation(s) for quizzes.
  name: Haekka Quizzes API
  phrasing_intents:
  - id: api_quizzes_list
    intent: List company quizzes
    question: Which company quizzes are set up for engagement?
  - id: api_quizzes_create
    intent: Create a quiz
    question: How do I create a quiz for my company?
  - id: api_quizzes_company_list
    intent: List company quiz engagements
    question: Which company quiz engagements exist?
  - id: api_quizzes_company_create
    intent: Create a company quiz engagement
    question: How do I start a recurring quiz for a company?
  - id: api_quizzes_company_read
    intent: Get a company quiz engagement
    question: What are the settings of one company quiz engagement?
  - id: api_quizzes_company_update
    intent: Replace a company quiz engagement
    question: How do I fully replace a company quiz engagement's settings?
  - id: api_quizzes_company_partial_update
    intent: Update a company quiz engagement
    question: How do I change just the welcome message of a company quiz engagement?
  - id: api_quizzes_company_delete
    intent: Delete a company quiz engagement
    question: How do I delete a company quiz engagement?
  phrasing_ops: 20
  slug: haekka-quizzes-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Roles API from Haekka — 2 operation(s) for roles.
  name: Haekka Roles API
  phrasing_intents:
  - id: api_roles_list
    intent: List global roles
    question: Which roles are defined globally across the company?
  - id: api_roles_create
    intent: Create a global role
    question: How do I define a new role that applies company-wide?
  - id: api_roles_global_read
    intent: Get a global role
    question: What title and technical flag does a global role have?
  - id: api_roles_global_update
    intent: Replace a global role
    question: How do I overwrite a global role's title and technical flag?
  - id: api_roles_global_partial_update
    intent: Change a global role
    question: Can I change just the title of a global role?
  - id: api_roles_global_delete
    intent: Delete a global role
    question: How do I remove a global role?
  phrasing_ops: 6
  slug: haekka-roles-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The signin_with_slack API from Haekka — 1 operation(s) for signin_with_slack.
  name: Haekka Signin With Slack API
  phrasing_intents:
  - id: signin_with_slack_list
    intent: List sign-in with Slack links
    question: Which Slack sign-in links have been created for my account?
  phrasing_ops: 1
  slug: haekka-signin-with-slack-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Slack API from Haekka — 2 operation(s) for slack.
  name: Haekka Slack API
  phrasing_intents:
  - id: api_slack_api_create
    intent: Create a Slack API token
    question: How do I generate a new Slack API token for my app?
  - id: slack_events_create
    intent: Send a test event to a Slack app
    question: Can I post a test event to my Slack app's event endpoint?
  phrasing_ops: 2
  slug: haekka-slack-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Streams API from Haekka — 6 operation(s) for streams.
  name: Haekka Streams API
  phrasing_intents:
  - id: api_streams_list
    intent: List company streams
    question: Which company streams are set up for internal communication?
  - id: api_streams_create
    intent: Create a company stream
    question: How do I create a new internal company stream?
  - id: api_streams_categories_list
    intent: List company stream categories
    question: What categories are company streams grouped into?
  - id: api_streams_categories_create
    intent: Create a company stream category
    question: How do I add a new category for company streams?
  - id: api_streams_posts_list
    intent: List company stream posts
    question: What posts have been published to company streams?
  - id: api_streams_posts_create
    intent: Publish a post to a company stream
    question: How do I publish a video post to a company stream?
  - id: api_streams_posts_read
    intent: Get a company stream post
    question: How do I read one post from a company stream?
  - id: api_streams_posts_update
    intent: Replace a company stream post
    question: How do I overwrite a stream post in full?
  phrasing_ops: 15
  slug: haekka-streams-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Temporary Data API from Haekka — 1 operation(s) for temporary data.
  name: Haekka Temporary Data API
  phrasing_intents:
  - id: api_temporary_data_read
    intent: Read a temporary data snippet
    question: How do I fetch a temporary data snippet by its ID?
  phrasing_ops: 1
  slug: haekka-temporary-data-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The Vanta API from Haekka — 4 operation(s) for vanta.
  name: Haekka Vanta API
  phrasing_intents:
  - id: api_vanta_oauth_callback_list
    intent: List Vanta OAuth callback URLs
    question: Which callback URLs are registered for Vanta OAuth?
  - id: api_vanta_oauth_url_read
    intent: Get the Vanta OAuth URL for a company
    question: What URL should I send a company's user to for Vanta OAuth?
  - id: api_vanta_sync_create
    intent: Start a Vanta sync for a company
    question: How do I kick off a Vanta sync for a company?
  - id: api_vanta_uninstall_create
    intent: Uninstall Vanta from a company
    question: How do I uninstall Vanta from a company?
  phrasing_ops: 4
  slug: haekka-vanta-api
- baseURL: https://app.haekka.com/api/public
  baseurl_source: declared
  description: The wistia_web_hook API from Haekka — 1 operation(s) for wistia_web_hook.
  name: Haekka Wistia Web Hook API
  phrasing_intents:
  - id: wistia_web_hook_create
    intent: Create a Wistia web hook
    question: How do I get Wistia to send video events to my server?
  phrasing_ops: 1
  slug: haekka-wistia-web-hook-api
arazzos:
- description: List trainings and active employees, then assign a training and confirm the assignment.
  name: Assign a Haekka training to employees
  slug: haekka-assign-training
- description: Read an employee-training record and update its completion state, then confirm.
  name: Sync a Haekka employee-training completion
  slug: haekka-sync-completion
artifact_total: 102
asyncapis:
- description: ''
  name: Haekka Webhooks
  slug: haekka-webhooks
collections:
- collection_type: open
  name: Haekka Public Employee Trainings API
  slug: open-haekka-employee-trainings-api
- collection_type: open
  name: Haekka Public Employee Trainings Employees API
  slug: open-haekka-employees-api
- collection_type: open
  name: Haekka Public Employee Trainings API
  slug: open-haekka-trainings-api
common:
- group: commercial
  href: https://artifacts.apis.io/haekka/finops/haekka-finops.yml
  title: ''
  type: FinOps
  url: finops/haekka-finops.yml
- group: design
  href: https://artifacts.apis.io/haekka/rules/haekka-rules.yml
  title: ''
  type: Spectral
  url: rules/haekka-rules.yml
- group: design
  href: https://artifacts.apis.io/haekka/json-ld/haekka-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/haekka-context.jsonld
- group: design
  href: https://artifacts.apis.io/haekka/vocabulary/haekka-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/haekka-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/haekka/asyncapi/haekka-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/haekka-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.haekka.com/security
- group: other
  href: https://artifacts.apis.io/haekka/hosts/haekka-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/haekka-hosts.yml
- group: build
  href: https://artifacts.apis.io/haekka/integrations/haekka-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/haekka-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/haekka/vendors/haekka-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/haekka-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/haekka/plans/haekka-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/haekka-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/haekka/mcp/haekka-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/haekka-mcp.yml
- group: other
  href: https://artifacts.apis.io/haekka/overlays/haekka-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/haekka-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://haekka.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.haekka.com/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://www.haekka.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://www.haekka.com/documentation/haekka-public-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://www.haekka.com/documentation/installing-and-using-haekka
- group: operate
  title: ''
  type: Support
  url: https://www.haekka.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.haekka.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.haekka.com/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.haekka.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.haekka.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.haekka.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/haekka
- group: operate
  title: ''
  type: StatusPage
  url: https://status.haekka.com/
- group: auth
  title: ''
  type: Security
  url: https://www.haekka.com/security
- group: agent
  href: https://artifacts.apis.io/haekka/llms/haekka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/haekka-llms.txt
- group: operate
  href: https://artifacts.apis.io/haekka/changelog/haekka-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/haekka-changelog.yml
- group: design
  href: https://artifacts.apis.io/haekka/lifecycle/haekka-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/haekka-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/haekka/conventions/haekka-conventions.yml
  title: ''
  type: Conventions
  url: conventions/haekka-conventions.yml
- group: design
  href: https://artifacts.apis.io/haekka/conformance/haekka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/haekka-conformance.yml
- group: design
  href: https://artifacts.apis.io/haekka/errors/haekka-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/haekka-problem-types.yml
- group: design
  href: https://artifacts.apis.io/haekka/data-model/haekka-data-model.yml
  title: ''
  type: DataModel
  url: data-model/haekka-data-model.yml
- group: agent
  href: https://artifacts.apis.io/haekka/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/haekka/authentication/haekka-authentication.yml
  title: ''
  type: Authentication
  url: authentication/haekka-authentication.yml
- group: agent
  href: https://artifacts.apis.io/haekka/agentic-access/haekka-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/haekka-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/haekka/security/haekka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haekka-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/haekka/security/haekka-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/haekka-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/haekka/security/haekka-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/haekka-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/haekka/terms/haekka-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/haekka-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/haekka/privacy/haekka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/haekka-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/haekka/eligibility/haekka-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/haekka-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/haekka/ai-preferences/haekka-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/haekka-ai-preferences.yml
created: '2026-07-17'
description: Haekka is a Slack-native microlearning and security-awareness training platform that delivers short, timely training inside Slack to improve knowledge, compliance, and team performance. Core products include Training, Streams (auto-drip microlearning), Workflows (event-triggered training assignment), Pulse Engagements (surveys, quizzes, announcements), and a Phishing simulator with a Gmail Chrome extension. Haekka's catalog maps to SOC 2, HIPAA, GDPR, and PCI training requirements and integrates with Slack, Google Workspace, and HRIS/LMS/IAM systems. Its Public REST API exposes employees, trainings, and employee-training completion records plus training assignment, secured with a bearer API key generated in account settings.
finops:
- has_sources: true
  method: derived
  name: Haekka Finops
  primary_unit: employee
  service_category: ''
  slug: haekka-finops
  template: false
image: https://cdn.prod.website-files.com/63614de03f02a69460a3de25/63614e1362ff9e6729e56195_HKA--logo-color-white.svg
json_schemas:
- name: Assessment
  property_count: 6
  slug: haekka-assessment
- name: AssessmentSerializerWrite
  property_count: 6
  slug: haekka-assessment-serializer-write
- name: Charge
  property_count: 18
  slug: haekka-charge
- name: CompanyWeeklyQuiz
  property_count: 18
  slug: haekka-company-weekly-quiz
- name: CompanyWeeklyQuizWrite
  property_count: 20
  slug: haekka-company-weekly-quiz-write
- name: CurrentCustomer
  property_count: 12
  slug: haekka-current-customer
- name: CurriculumContent
  property_count: 2
  slug: haekka-curriculum-content
- name: Curriculum
  property_count: 19
  slug: haekka-curriculum
- name: CurriculumTag
  property_count: 4
  slug: haekka-curriculum-tag
- name: CurriculumTypeWithoutTitles
  property_count: 2
  slug: haekka-curriculum-type-without-titles
- name: DoceboCourseList
  property_count: 6
  slug: haekka-docebo-course-list
- name: EmployeeHomeTraining
  property_count: 14
  slug: haekka-employee-home-training
- name: EmployeeLessonAttempt
  property_count: 12
  slug: haekka-employee-lesson-attempt
- name: EmployeeLesson
  property_count: 7
  slug: haekka-employee-lesson
- name: EmployeeLogin
  property_count: 19
  slug: haekka-employee-login
- name: Employee
  property_count: 16
  slug: haekka-employee
- name: EmployeeTrainingAssessmentQuestionAttempt
  property_count: 11
  slug: haekka-employee-training-assessment-question-attempt
- name: EmployeeTrainingsWithoutLessons
  property_count: 20
  slug: haekka-employee-trainings-without-lessons
- name: EngagementSchedules
  property_count: 7
  slug: haekka-engagement-schedules
- name: EVDTEvent
  property_count: 9
  slug: haekka-evdtevent
- name: Event
  property_count: 11
  slug: haekka-event
- name: ExternalAppPolymorphic
  property_count: 0
  slug: haekka-external-app-polymorphic
- name: ExternalAppWebhookConfigResponse
  property_count: 2
  slug: haekka-external-app-webhook-config-response
- name: GlobalCurriculum
  property_count: 15
  slug: haekka-global-curriculum
- name: GoogleGroupsList
  property_count: 2
  slug: haekka-google-groups-list
- name: Invoice
  property_count: 18
  slug: haekka-invoice
- name: Lesson
  property_count: 18
  slug: haekka-lesson
- name: LessonWrite
  property_count: 14
  slug: haekka-lesson-write
- name: ListTranignsSerializers
  property_count: 12
  slug: haekka-list-tranigns-serializers
- name: PhishingCampaignAction
  property_count: 7
  slug: haekka-phishing-campaign-action
- name: PhishingForwardedNotificationEmailToIMAPCredentialsMapping
  property_count: 4
  slug: haekka-phishing-forwarded-notification-email-to-imapcredentials-mapping
- name: PhishingTemplateCategory
  property_count: 2
  slug: haekka-phishing-template-category
- name: PhishingTemplate
  property_count: 9
  slug: haekka-phishing-template
- name: PublicEmployeeList
  property_count: 3
  slug: haekka-public-employee-list
- name: PublicEmployee
  property_count: 3
  slug: haekka-public-employee
- name: PublicEmployeeTraining
  property_count: 11
  slug: haekka-public-employee-training
- name: PublicTrainingAssign
  property_count: 3
  slug: haekka-public-training-assign
- name: PublicTraining
  property_count: 9
  slug: haekka-public-training
- name: question_quiz_question_serializer
  property_count: 11
  slug: haekka-question-quiz-question-serializer
- name: QuizQuestionWrite
  property_count: 14
  slug: haekka-quiz-question-write
- name: Role
  property_count: 4
  slug: haekka-role
- name: SeismicContentList
  property_count: 1
  slug: haekka-seismic-content-list
- name: SlackInstallation
  property_count: 14
  slug: haekka-slack-installation
- name: StreamPostCategory
  property_count: 2
  slug: haekka-stream-post-category
- name: StreamPost
  property_count: 18
  slug: haekka-stream-post
- name: StreamPostWrite
  property_count: 13
  slug: haekka-stream-post-write
- name: Stream
  property_count: 6
  slug: haekka-stream
- name: TrainingCompanyAssessment
  property_count: 13
  slug: haekka-training-company-assessment
- name: TrainingCompanyAssessmentWrite
  property_count: 13
  slug: haekka-training-company-assessment-write
- name: Training
  property_count: 28
  slug: haekka-training
- name: TrainingSerializerCompany
  property_count: 28
  slug: haekka-training-serializer-company
- name: TrainingStats
  property_count: 10
  slug: haekka-training-stats
- name: WeeklyQuiz
  property_count: 9
  slug: haekka-weekly-quiz
- name: WeeklyQuizWrite
  property_count: 10
  slug: haekka-weekly-quiz-write
jsonld:
- class_count: 120
  name: Haekka Context
  property_count: 395
  slug: haekka-context
layout: provider
modified: '2026-07-19'
name: Haekka
nav: Providers
network: true
overview: 'Haekka publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Employees API, Analytics API, Answers API, and 27 more. Tagged areas include Company, Security Awareness Training, Compliance Training, Microlearning, and Slack.


  The Haekka catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Haekka''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 36 more developer resources.'
plans:
- name: Haekka Plans Pricing
  plan_count: 8
  slug: haekka-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Haekka API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 6
  slug: haekka-rules
score:
  band: exemplar
  composite: 68.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.8
  coverage:
    artifact_dirs: 43
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.3
  facets:
    access_clarity: 93.6
    contract_governance: 35.6
    contract_quality: 68.5
    developer_ergonomics: 62.1
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 30
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/haekka/haekka-2026-07-25T220528.png
security:
- kind: authentication
  name: Haekka Authentication
  slug: haekka-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Haekka Domain Security
  slug: haekka-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Haekka Vulnerability Disclosure
  slug: haekka-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Haekka Trust Center
  slug: haekka-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: assign-a-training-to-employees
  slug: haekka-assign-training
  url: https://artifacts.apis.io/haekka/skills/haekka-assign-training.md
- name: getting-started
  slug: haekka-getting-started
  url: https://artifacts.apis.io/haekka/skills/haekka-getting-started.md
- name: sync-employee-training-completion
  slug: haekka-sync-training-completion
  url: https://artifacts.apis.io/haekka/skills/haekka-sync-training-completion.md
slug: haekka
tags:
- Company
- Security Awareness Training
- Compliance Training
- Microlearning
- Slack
- Phishing Simulation
- Employee Training
- HIPAA
- SOC 2
website: https://haekka.com/
---
