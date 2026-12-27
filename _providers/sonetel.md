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
    error_semantics: verified
    event_surface_described: false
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: Sonetel Agentic Access
  operation_count: 116
  slug: sonetel-agentic-access
  summary_line: 116 operations · 58 acting
api_count: 20
apis:
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Account API from Sonetel — 11 operation(s) for account.
  name: Sonetel Account API
  phrasing_intents:
  - id: get-voiceapps-account
    intent: List the voice apps in an account
    question: Which interactive voice response apps are set up in my account?
  - id: create-voiceapp-account
    intent: Create a voice app
    question: How do I create a new IVR app for my account?
  - id: get-account-voiceappid
    intent: Get a voice app
    question: What are the settings of one specific voice app?
  - id: update-account-voiceappid
    intent: Update a voice app
    question: How do I change the menu of an existing voice app?
  - id: delete-account-voiceappid
    intent: Delete a voice app
    question: How do I permanently remove an IVR app?
  - id: post-user
    intent: Create a custom prompt
    question: How do I add a custom welcome message to a voice app?
  - id: get-user
    intent: List prompts linked to a voice app
    question: Which welcome and goodbye prompts are attached to a voice app?
  - id: get-voiceapp-prompt-id
    intent: Get a prompt by ID
    question: What are the details of one specific prompt in a voice app?
  phrasing_ops: 26
  slug: sonetel-account-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Ai Integration API from Sonetel — 4 operation(s) for ai integration.
  name: Sonetel Ai Integration API
  phrasing_intents:
  - id: get-ai-integration-customer_faq-faq_template
    intent: Download the FAQ upload template
    question: Where do I get the template to upload my FAQs?
  - id: get-faq
    intent: List uploaded FAQs
    question: What FAQs have I uploaded to AI?
  - id: post-faq
    intent: Upload FAQs from a file
    question: How do I upload my FAQs so AI suggests answers?
  - id: delete-faq
    intent: Delete all uploaded FAQs
    question: How do I clear all my FAQs from AI?
  - id: get-customer_faq-csv
    intent: Download FAQs as CSV
    question: Can I export my FAQs as a CSV?
  - id: get-suggested-answers
    intent: Get an AI suggested answer to a question
    question: Can AI suggest an answer to a customer's question?
  phrasing_ops: 6
  slug: sonetel-ai-integration-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Ai Service API from Sonetel — 8 operation(s) for ai service.
  name: Sonetel Ai Service API
  phrasing_intents:
  - id: post-ai-service-business-description
    intent: Write or rewrite a business description
    question: Can the AI write a business description from my website URL?
  - id: post-ai-service-blog-title-list
    intent: Generate blog titles from a business description
    question: Can the AI generate blog titles from my business description?
  - id: post-ai-service-blog
    intent: Write a blog article
    question: Can the AI write a full blog article from a title?
  - id: post-ai-service-meeting-minutes
    intent: Write meeting minutes from a recording
    question: Can the AI turn a meeting recording into minutes?
  - id: post-ai-service-vm-summary
    intent: Summarize a voicemail
    question: Can the AI summarize a voicemail audio file?
  - id: post-ai-service-call-summary
    intent: Summarize a phone call
    question: Can the AI summarize a phone call?
  - id: get-ai-service-status
    intent: Check an AI service instance
    question: Is my AI service instance running?
  - id: get-ai-service
    intent: List AI service instances
    question: Which AI service instances do I have?
  phrasing_ops: 8
  slug: sonetel-ai-service-api
- baseURL: https://api.sonetel.com
  baseurl_source: contract
  description: The App View Settings API from Sonetel — 1 operation(s) for app view settings.
  name: Sonetel App View Settings API
  phrasing_intents:
  - id: get-app-view-settings
    intent: Get app view settings
    question: What app view settings are configured for my app?
  phrasing_ops: 1
  slug: sonetel-app-view-settings-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Business API from Sonetel — 2 operation(s) for business.
  name: Sonetel Business API
  phrasing_intents:
  - id: get-business
    intent: List business profiles
    question: Which business profiles exist in my account?
  - id: post-business
    intent: Create a business profile
    question: How do I add a new business profile to my account?
  - id: put-business-id
    intent: Update a business profile
    question: How do I change the name of an existing business?
  - id: get-ai-business-business-business-id
    intent: Get a business profile
    question: What are the details of one business profile?
  - id: delete-business-id
    intent: Delete a business profile
    question: How do I delete a business profile from my account?
  phrasing_ops: 5
  slug: sonetel-business-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Call Recording API from Sonetel — 4 operation(s) for call recording.
  name: Sonetel Call Recording API
  phrasing_intents:
  - id: get-recording-recordingId
    intent: Get a call recording
    question: How do I retrieve the audio file of a recorded call?
  - id: delete-call-recording-recording-id
    intent: Delete a call recording
    question: Can I permanently delete a recorded call I don't need?
  - id: get-call-recording
    intent: List call recordings
    question: Which call recordings exist in my account?
  - id: delete-call-recording
    intent: Delete many call recordings
    question: Can I bulk delete call recordings?
  - id: get-call-recording-recording-id-summarize
    intent: Summarize a call recording
    question: Can Sonetel AI summarize a call recording?
  - id: get-call-recording-summarize
    intent: Summarize many call recordings
    question: Can I summarize all call recordings in my account at once?
  phrasing_ops: 6
  slug: sonetel-call-recording-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  conformant_ops: 0
  description: The Country API from Sonetel — 1 operation(s) for country.
  name: Sonetel Country API
  phrasing_intents:
  - id: get-country
    intent: List countries with phone number support
    question: Which countries support mobile phone numbers?
  phrasing_ops: 1
  slug: sonetel-country-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Filemgr API from Sonetel — 6 operation(s) for filemgr.
  name: Sonetel Filemgr API
  phrasing_intents:
  - id: post-filemgr-upload
    intent: Upload a file under 10MB
    question: How do I upload a small file, under 10MB, to the file manager?
  - id: post-filemgr-upload-url
    intent: Get URLs for large file uploads
    question: How do I upload a file larger than 10MB?
  - id: post-filemgr-upload-url-complete
    intent: Complete a multi-part file upload
    question: How do I finish a multi-part upload after uploading the parts?
  - id: get-filemgr-file_id
    intent: Download a file's content
    question: How do I download the actual content of a file?
  - id: delete-filemgr-file-file_id
    intent: Delete a file
    question: How do I delete a file from the file manager?
  - id: get-filemgr-file-file_id-meta-data
    intent: Get a file's metadata
    question: What name, type and size does a file have?
  - id: put-filemgr-file-file_id-meta-data
    intent: Update a file's metadata
    question: How do I change the description or visibility of an existing file?
  - id: get-filemgr-file
    intent: List files
    question: Which files do I have stored in the file manager?
  phrasing_ops: 8
  slug: sonetel-filemgr-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  conformant_ops: 0
  description: The Globaldata API from Sonetel — 3 operation(s) for globaldata.
  name: Sonetel Globaldata API
  phrasing_intents:
  - id: get-globaldata-timezone
    intent: List timezones
    question: Which timezone IDs can I set for a user's location?
  - id: get-globaldata-voiceprompts
    intent: List pre-recorded voices
    question: Which pre-recorded voices are available for voice apps?
  - id: get-globaldata-language
    intent: List language codes
    question: Which language codes can I set for my account?
  phrasing_ops: 3
  slug: sonetel-globaldata-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Internal API from Sonetel — 2 operation(s) for internal.
  name: Sonetel Internal API
  phrasing_intents:
  - id: post-internal-filemgr-upload-url
    intent: Create an upload URL for files
    question: How do I get a URL to upload a file into the file manager?
  - id: post-internal-filemgr-file
    intent: Add a file to the file manager
    question: How do I register a file stored in my own storage with the file manager?
  phrasing_ops: 2
  slug: sonetel-internal-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Make Calls API from Sonetel — 1 operation(s) for make calls.
  name: Sonetel Make Calls API
  phrasing_intents:
  - id: post-make-calls-call-call-back
    intent: Start a callback call between two numbers
    question: How do I make a callback call between two phone numbers?
  phrasing_ops: 1
  slug: sonetel-make-calls-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Numberstocksummary API from Sonetel — 2 operation(s) for numberstocksummary.
  name: Sonetel Numberstocksummary API
  phrasing_intents:
  - id: get-stock
    intent: Count phone numbers available by country
    question: How many phone numbers are still in stock for a country?
  - id: get-numberstocksummary-country-availablephonenumber
    intent: List available phone numbers for a country
    question: Which phone numbers are available to buy in a country?
  phrasing_ops: 2
  slug: sonetel-numberstocksummary-api
- baseURL: https://api.sonetel.com/SonetelAuth/beta
  baseurl_source: declared
  description: The Oauth API from Sonetel — 1 operation(s) for oauth.
  name: Sonetel OAuth API
  phrasing_intents:
  - id: create-JWT-token
    intent: Get an API access token
    question: How do I get a bearer token to call the Sonetel API?
  phrasing_ops: 1
  slug: sonetel-oauth-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Prompt API from Sonetel — 5 operation(s) for prompt.
  name: Sonetel Prompt API
  phrasing_intents:
  - id: upload-message
    intent: Add a voice message to a prompt
    question: How do I upload a voice recording to a prompt?
  - id: get-prompt
    intent: List prompts
    question: Which prompts have I created?
  - id: post-prompt
    intent: Create a prompt
    question: How do I create a prompt for an AI service?
  - id: get-prompt-id
    intent: Get a prompt
    question: What text does a prompt contain?
  - id: delete-prompt-prompt_id
    intent: Delete a prompt and all its versions
    question: How do I delete a prompt?
  - id: put-prompt-prompt_id
    intent: Update a prompt's description
    question: Can I change the description of a prompt?
  - id: get-prompt-prompt_id-version
    intent: List a prompt's versions
    question: What versions exist for a prompt?
  - id: post-prompt-prompt_id-version
    intent: Create a prompt version
    question: How do I add a new version to a prompt?
  phrasing_ops: 11
  slug: sonetel-prompt-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Textmgr API from Sonetel — 19 operation(s) for textmgr.
  name: Sonetel Textmgr API
  phrasing_intents:
  - id: get-textmgr-text
    intent: List AI-generated texts
    question: Which AI-generated texts exist for a user or business?
  - id: post-textmgr-text
    intent: Create an AI-generated text
    question: How do I create a new text object for AI processing?
  - id: delete-textmgr-text
    intent: Delete many texts at once
    question: Can I delete all texts of a type for an account in one call?
  - id: get-textmgr-text-text-id
    intent: Get an AI text by ID
    question: How do I fetch a single AI-generated text by its ID?
  - id: put-ai-textman-text-text-id
    intent: Update a text's metadata
    question: Can I change which user or business a text is associated with?
  - id: delete-ai-textmgr-text-text-id
    intent: Delete a text and all its versions
    question: Does deleting a text also remove every version of it?
  - id: post-textmgr-text-text-id-version
    intent: Create a new version of a text
    question: How do I add a new version to an existing text?
  - id: put-textmgr-text-text-id-version-version-id
    intent: Update a text version internally
    question: Can an internal app update a text version's status or error?
  phrasing_ops: 27
  slug: sonetel-textmgr-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Transcription API from Sonetel — 2 operation(s) for transcription.
  name: Sonetel Transcription API
  phrasing_intents:
  - id: transcribeFile
    intent: Transcribe an audio or video file asynchronously
    question: How do I send an audio file for transcription without waiting for the result?
  - id: get-transcription-transcribe_async-req_id
    intent: Check a transcription request's status
    question: Has my asynchronous transcription finished yet?
  phrasing_ops: 2
  slug: sonetel-transcription-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Tts API from Sonetel — 2 operation(s) for tts.
  name: Sonetel Tts API
  phrasing_intents:
  - id: post-prompt-convert
    intent: Convert text to a voice message
    question: How do I turn a welcome message into a voice clip for my IVR?
  - id: get-tts-prompt-voice
    intent: List available TTS voices
    question: Which voices and languages can I use for text-to-speech?
  phrasing_ops: 2
  slug: sonetel-tts-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The Usage API from Sonetel — 2 operation(s) for usage.
  name: Sonetel Usage API
  phrasing_intents:
  - id: get-usagerecord
    intent: Get usage records as JSON
    question: How do I see my call usage charges for a period?
  - id: get-usagerecord-download
    intent: Download usage records as CSV
    question: How do I download my usage records to a CSV file?
  phrasing_ops: 2
  slug: sonetel-usage-api
- baseURL: https://public-api.sonetel.com
  baseurl_source: contract
  description: The User API from Sonetel — 1 operation(s) for user.
  name: Sonetel User API
  phrasing_intents:
  - id: get-user-userid-ai-settings
    intent: Get a user's data management settings
    question: Which data categories are stored for a user's data management settings?
  - id: put-user-userid-ai-settings
    intent: Update a user's data management settings
    question: Which data management settings of a user can I update?
  phrasing_ops: 2
  slug: sonetel-user-api
artifact_total: 55
common:
- group: other
  href: https://artifacts.apis.io/sonetel/capabilities/sonetel-capability-edges.yml
  title: Sonetel Business Capability Map
  type: CapabilityMap
  url: capabilities/sonetel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sonetel/agentic-access/sonetel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sonetel-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sonetel/plans/sonetel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonetel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sonetel/rules/sonetel-sonetel-api-docs-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sonetel-sonetel-api-docs-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sonetel/rules/sonetel-rules.yml
  title: ''
  type: Spectral
  url: rules/sonetel-rules.yml
- group: design
  href: https://artifacts.apis.io/sonetel/json-ld/sonetel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sonetel-context.jsonld
- group: design
  href: https://artifacts.apis.io/sonetel/vocabulary/sonetel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sonetel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sonetel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sonetel/data-model/sonetel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sonetel-data-model.yml
- group: design
  href: https://artifacts.apis.io/sonetel/conventions/sonetel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sonetel-conventions.yml
- group: start
  href: https://artifacts.apis.io/sonetel/sandbox/sonetel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sonetel-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sonetel/lifecycle/sonetel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sonetel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sonetel/errors/sonetel-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonetel-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sonetel/errors/sonetel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonetel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sonetel/conformance/sonetel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonetel-conformance.yml
- group: other
  href: https://artifacts.apis.io/sonetel/overlays/sonetel-account-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sonetel-account-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sonetel/llms/sonetel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonetel-llms.txt
- group: other
  href: https://artifacts.apis.io/sonetel/hosts/sonetel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sonetel-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonetel/vendors/sonetel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sonetel-vendors.yml
- group: build
  href: https://artifacts.apis.io/sonetel/packages/sonetel-packages.yml
  title: ''
  type: SDKs
  url: packages/sonetel-packages.yml
- group: build
  href: https://artifacts.apis.io/sonetel/packages/sonetel-packages.yml
  title: ''
  type: Packages
  url: packages/sonetel-packages.yml
- group: auth
  href: https://artifacts.apis.io/sonetel/scopes/sonetel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sonetel-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sonetel/authentication/sonetel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonetel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sonetel/security/sonetel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonetel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sonetel.com/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/Sonetel/sonetel-api-docs/blob/fb88f324a5a3acaae635bc61020de53e634de9c0/reference/.spectral.yaml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sonetel.com/
- group: start
  title: ''
  type: Login
  url: https://portal.sonetel.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://sonetel.com/en/get-started/
- group: operate
  title: ''
  type: Support
  url: https://sonetel.com/en/help/
- group: company
  title: ''
  type: Blog
  url: https://sonetel.com/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sonetel
- group: commercial
  title: ''
  type: Pricing
  url: https://sonetel.com/en/prices/
- group: start
  title: ''
  type: SignUp
  url: https://sonetel.com/en/sign-up/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sonetel.com/en/help/help-topics/terms-conditions/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sonetel.com/en/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonetel.com/
- group: other
  title: ''
  type: Leadership
  url: https://sonetel.com/en/investor-relations/leadership/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonetel
- group: commercial
  href: https://artifacts.apis.io/sonetel/terms/sonetel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonetel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonetel/privacy/sonetel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonetel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sonetel/eligibility/sonetel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonetel-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sonetel/ai-preferences/sonetel-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sonetel-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sonetel/data-license/sonetel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sonetel-data-license.yml
created: '2026-10-09'
description: Sonetel provides business phone numbers and communication services for entrepreneurs and small businesses, offering local phone numbers in 78 countries that ring in the Sonetel app for iPhone and Android or forward to any phone worldwide, with SMS on some number types, call recording, AI call summaries, call scoring and suggested follow-up emails. Sonetel publishes a developer API documented at docs.sonetel.com (Stoplight-hosted), with its API docs source maintained in the Sonetel GitHub organization.
finops:
- has_sources: true
  method: derived
  name: Sonetel Finops
  primary_unit: subscription
  service_category: ''
  slug: sonetel-finops
  template: false
image: https://sonetel.com/images/help/home-page-featured-image.png
json_schemas:
- name: Account-context
  property_count: 3
  slug: sonetel-account-context
- name: AccountDataMgrCallRecSettings
  property_count: 2
  slug: sonetel-account-data-mgr-call-rec-settings
- name: Account-GET
  property_count: 3
  slug: sonetel-account-get
- name: Account-PUT
  property_count: 4
  slug: sonetel-account-put
- name: Call-recording-list
  property_count: 3
  slug: sonetel-call-recording-list
- name: Call-recording
  property_count: 3
  slug: sonetel-call-recording
- name: Create-Prompt
  property_count: 1
  slug: sonetel-create-prompt
- name: File-input
  property_count: 0
  slug: sonetel-file-input
- name: file
  property_count: 0
  slug: sonetel-file
- name: FileWithID
  property_count: 22
  slug: sonetel-file-with-id
- name: List my phone number subscriptions
  property_count: 4
  slug: sonetel-list-phnum-subscriptions
- name: requested_by
  property_count: 5
  slug: sonetel-requested-by
- name: Phone number subscription
  property_count: 3
  slug: sonetel-single-phone-number-subscription
- name: User-Call-Settings
  property_count: 2
  slug: sonetel-user-call-settings
- name: User-GET
  property_count: 3
  slug: sonetel-user-get
- name: User-Update
  property_count: 11
  slug: sonetel-user-update
- name: view_settings
  property_count: 3
  slug: sonetel-view-settings
- name: Voiceapp
  property_count: 13
  slug: sonetel-voiceapp
- name: write_to
  property_count: 0
  slug: sonetel-write-to
jsonld:
- class_count: 57
  name: Sonetel Context
  property_count: 160
  slug: sonetel-context
layout: provider
modified: '2026-10-09'
name: Sonetel
nav: Providers
network: true
overview: 'Sonetel publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Ai Integration API, Ai Service API, and 16 more. Tagged areas include Company, Telephony, Phone Numbers, VoIP, and Communications.


  The Sonetel catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sonetel''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, engineering blog, pricing, and 37 more developer resources.'
plans:
- name: Sonetel Plans Pricing
  plan_count: 3
  slug: sonetel-plans-pricing
- name: Sonetel Price Estimates
  plan_count: 0
  slug: sonetel-price-estimates
random_paper: 2
rate_limits:
- limit_count: 0
  name: Sonetel Rate Limits
  slug: sonetel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Sonetel API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 3
  slug: sonetel-rules
- authorship: provider
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Sonetel — sonetel api docs rules
  rule_count: 11
  severity_counts:
    error: 6
    hint: 0
    info: 0
    warn: 0
    warning: 5
  slug: sonetel-sonetel-api-docs-spectral-rules
scopes:
- name: Sonetel Scopes
  scope_count: 2
  slug: sonetel-scopes
  summary_line: 2 scopes · password
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.4
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.92
  coverage:
    artifact_dirs: 42
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 69.5
    developer_ergonomics: 55.2
    discoverability: 80.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sonetel/sonetel-2026-10-11T130115.png
security:
- kind: authentication
  name: Sonetel Authentication
  slug: sonetel-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sonetel Domain Security
  slug: sonetel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: sonetel-buy-a-phone-number
  slug: sonetel-buy-a-phone-number
  url: https://artifacts.apis.io/sonetel/skills/sonetel-buy-a-phone-number.md
- name: sonetel-create-an-ivr-voice-app
  slug: sonetel-create-an-ivr-voice-app
  url: https://artifacts.apis.io/sonetel/skills/sonetel-create-an-ivr-voice-app.md
- name: sonetel-get-an-access-token
  slug: sonetel-get-an-access-token
  url: https://artifacts.apis.io/sonetel/skills/sonetel-get-an-access-token.md
- name: sonetel-make-a-callback-call
  slug: sonetel-make-a-callback-call
  url: https://artifacts.apis.io/sonetel/skills/sonetel-make-a-callback-call.md
- name: sonetel-manage-call-recordings
  slug: sonetel-manage-call-recordings
  url: https://artifacts.apis.io/sonetel/skills/sonetel-manage-call-recordings.md
- name: sonetel-transcribe-an-audio-file
  slug: sonetel-transcribe-an-audio-file
  url: https://artifacts.apis.io/sonetel/skills/sonetel-transcribe-an-audio-file.md
slug: sonetel
tags:
- Company
- Telephony
- Phone Numbers
- VoIP
- Communications
- SMS
- Call Recording
- Small Business
website: https://sonetel.com/
---
