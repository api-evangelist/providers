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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Amazon Transcribe Agentic Access
  operation_count: 44
  slug: amazon-transcribe-agentic-access
  summary_line: 44 operations · 26 acting
api_count: 10
apis:
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcription Jobs API from Amazon Transcribe — 4 operation(s) for transcription jobs.
  name: Amazon Transcribe Transcription Jobs API
  phrasing_intents:
  - id: DeleteTranscriptionJob
    intent: Delete a transcription job
    question: How do I delete a finished transcription job?
  - id: GetTranscriptionJob
    intent: Get a transcription job
    question: Has my transcription job finished?
  - id: ListTranscriptionJobs
    intent: List transcription jobs
    question: Which of my transcription jobs failed?
  - id: StartTranscriptionJob
    intent: Transcribe an audio file
    question: How do I start a transcription of an audio file?
  phrasing_ops: 4
  slug: amazon-transcribe-transcription-jobs-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Vocabularies API from Amazon Transcribe — 1 operation(s) for vocabularies.
  name: Amazon Transcribe Vocabularies API
  phrasing_intents:
  - id: CreateVocabulary
    intent: Create a custom vocabulary
    question: How do I add custom words to Transcribe so it recognizes them?
  - id: DeleteVocabulary
    intent: Delete a custom vocabulary
    question: How do I remove a custom vocabulary I no longer need?
  - id: GetVocabulary
    intent: Get a custom vocabulary
    question: What state is my custom vocabulary in?
  - id: ListVocabularies
    intent: List custom vocabularies
    question: Which custom vocabularies do I have?
  - id: UpdateVocabulary
    intent: Replace a custom vocabulary's terms
    question: How do I replace the terms in an existing vocabulary?
  phrasing_ops: 5
  slug: amazon-transcribe-vocabularies-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Call Analytics Category API from Amazon Transcribe — 5 operation(s) for transcribe call analytics category.
  name: Amazon Transcribe Transcribe Call Analytics Category API
  phrasing_intents:
  - id: CreateCallAnalyticsCategory
    intent: Create a Call Analytics category
    question: How do I create a category of keywords to label in call analytics?
  - id: DeleteCallAnalyticsCategory
    intent: Delete a Call Analytics category
    question: How do I remove a category I no longer use for call analytics?
  - id: GetCallAnalyticsCategory
    intent: Get a Call Analytics category
    question: What rules are in a particular Call Analytics category?
  - id: ListCallAnalyticsCategories
    intent: List Call Analytics categories
    question: Which categories have I defined for call analytics?
  - id: UpdateCallAnalyticsCategory
    intent: Replace a Call Analytics category's rules
    question: How do I change the keywords in a category that's already in use?
  phrasing_ops: 5
  slug: amazon-transcribe-call-analytics-category-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Call Analytics Job API from Amazon Transcribe — 4 operation(s) for transcribe call analytics job.
  name: Amazon Transcribe Transcribe Call Analytics Job API
  phrasing_intents:
  - id: DeleteCallAnalyticsJob
    intent: Delete a Call Analytics job
    question: How do I delete a Call Analytics job I no longer need?
  - id: GetCallAnalyticsJob
    intent: Get a Call Analytics job
    question: Has my Call Analytics job finished, and where is the transcript?
  - id: ListCallAnalyticsJobs
    intent: List Call Analytics jobs
    question: Which Call Analytics jobs have I run?
  - id: StartCallAnalyticsJob
    intent: Analyze call center audio with Call Analytics
    question: How do I get speaker sentiment and call summarization from a call?
  phrasing_ops: 4
  slug: amazon-transcribe-call-analytics-job-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Language Model API from Amazon Transcribe — 5 operation(s) for transcribe language model.
  name: Amazon Transcribe Transcribe Language Model API
  phrasing_intents:
  - id: CreateLanguageModel
    intent: Create a custom language model
    question: How do I train a custom language model for a specific language?
  - id: DeleteLanguageModel
    intent: Delete a custom language model
    question: How do I delete a custom language model I no longer use?
  - id: DescribeLanguageModel
    intent: Describe a custom language model
    question: Has the base model my custom language model was built on been updated?
  - id: ListLanguageModels
    intent: List custom language models
    question: Which custom language models have I created?
  - id: UpdateLanguageModel
    intent: Change a custom language model's encryption
    question: How do I change the KMS key used to encrypt my custom language model artifacts?
  phrasing_ops: 5
  slug: amazon-transcribe-language-model-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Medical Scribe Job API from Amazon Transcribe — 4 operation(s) for transcribe medical scribe job.
  name: Amazon Transcribe Transcribe Medical Scribe Job API
  phrasing_intents:
  - id: DeleteMedicalScribeJob
    intent: Delete a medical scribe job
    question: How do I delete a medical scribe job I no longer need?
  - id: GetMedicalScribeJob
    intent: Get a medical scribe job
    question: Has my medical scribe job finished, and where are the results?
  - id: ListMedicalScribeJobs
    intent: List medical scribe jobs
    question: Which medical scribe jobs have I run?
  - id: StartMedicalScribeJob
    intent: Start a medical scribe job
    question: How do I generate clinical notes from a patient-clinician recording?
  phrasing_ops: 4
  slug: amazon-transcribe-medical-scribe-job-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Medical Transcription Job API from Amazon Transcribe — 4 operation(s) for transcribe medical transcription job.
  name: Amazon Transcribe Transcribe Medical Transcription Job API
  phrasing_intents:
  - id: DeleteMedicalTranscriptionJob
    intent: Delete a medical transcription job
    question: How do I delete a medical dictation transcription job?
  - id: GetMedicalTranscriptionJob
    intent: Get a medical transcription job
    question: Has my medical dictation transcription finished?
  - id: ListMedicalTranscriptionJobs
    intent: List medical transcription jobs
    question: Which medical dictation jobs have I started?
  - id: StartMedicalTranscriptionJob
    intent: Transcribe a medical dictation or conversation
    question: How do I transcribe a doctor's dictation?
  phrasing_ops: 4
  slug: amazon-transcribe-medical-transcription-job-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Medical Vocabulary API from Amazon Transcribe — 5 operation(s) for transcribe medical vocabulary.
  name: Amazon Transcribe Transcribe Medical Vocabulary API
  phrasing_intents:
  - id: CreateMedicalVocabulary
    intent: Create a custom medical vocabulary
    question: How do I add a custom vocabulary of medical terms for speech transcription?
  - id: DeleteMedicalVocabulary
    intent: Delete a custom medical vocabulary
    question: How do I remove a custom medical vocabulary?
  - id: GetMedicalVocabulary
    intent: Get a custom medical vocabulary
    question: Is my custom medical vocabulary ready to use?
  - id: ListMedicalVocabularies
    intent: List custom medical vocabularies
    question: Which custom medical vocabularies do I have?
  - id: UpdateMedicalVocabulary
    intent: Replace a custom medical vocabulary
    question: How do I replace the terms in an existing medical vocabulary?
  phrasing_ops: 5
  slug: amazon-transcribe-medical-vocabulary-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Operations API from Amazon Transcribe — 3 operation(s) for transcribe operations.
  name: Amazon Transcribe Transcribe Operations API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Transcribe resource
    question: Which tags are attached to my transcription job or vocabulary?
  - id: TagResource
    intent: Add tags to a Transcribe resource
    question: How do I tag a transcription job with a department and owner?
  - id: UntagResource
    intent: Remove tags from a Transcribe resource
    question: How do I remove a tag from a transcription job?
  - id: GetMedicalScribeStream
    intent: Get a HealthScribe streaming session
    question: What is the status of my HealthScribe streaming session?
  - id: StartMedicalScribeStream
    intent: Start a HealthScribe streaming session
    question: How do I stream audio to HealthScribe for real-time clinical documentation?
  - id: StartCallAnalyticsStreamTranscription
    intent: Stream audio for call analytics transcription
    question: How do I stream live call audio to Call Analytics for real-time transcription?
  - id: StartMedicalStreamTranscription
    intent: Stream audio for medical transcription
    question: How do I stream a medical dictation or conversation to Transcribe Medical?
  - id: StartStreamTranscription
    intent: Transcribe streaming audio
    question: How do I transcribe live audio over a WebSocket or HTTP/2 stream?
  phrasing_ops: 8
  slug: amazon-transcribe-operations-api
- baseURL: https://transcribe.amazonaws.com
  baseurl_source: declared
  description: The Transcribe Vocabulary Filter API from Amazon Transcribe — 5 operation(s) for transcribe vocabulary filter.
  name: Amazon Transcribe Transcribe Vocabulary Filter API
  phrasing_intents:
  - id: CreateVocabularyFilter
    intent: Create a profanity filter
    question: How do I block profanity from appearing in my Transcribe transcripts?
  - id: DeleteVocabularyFilter
    intent: Delete a custom vocabulary filter
    question: How do I remove a custom vocabulary filter I no longer want?
  - id: GetVocabularyFilter
    intent: Get a custom vocabulary filter
    question: What words are in a custom vocabulary filter?
  - id: ListVocabularyFilters
    intent: List custom vocabulary filters
    question: Which custom vocabulary filters have I created?
  - id: UpdateVocabularyFilter
    intent: Update a custom vocabulary filter
    question: How do I replace the words in a custom vocabulary filter?
  phrasing_ops: 5
  slug: amazon-transcribe-vocabulary-filter-api
artifact_total: 85
collections:
- collection_type: postman
  name: Amazon Transcribe Transcription Jobs API
  slug: postman-amazon-transcribe-transcription-jobs-api
- collection_type: postman
  name: Amazon Transcribe Transcription Jobs Vocabularies API
  slug: postman-amazon-transcribe-vocabularies-api
- collection_type: open
  name: Amazon Transcribe Transcription Jobs API
  slug: open-amazon-transcribe-transcription-jobs-api
- collection_type: open
  name: Amazon Transcribe Transcription Jobs Vocabularies API
  slug: open-amazon-transcribe-vocabularies-api
- collection_type: open
  name: Amazon Transcribe API
  slug: open-amazon-transcribe
common:
- group: design
  href: https://artifacts.apis.io/amazon-transcribe/rules/amazon-transcribe-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transcribe-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transcribe/rules/amazon-transcribe-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transcribe-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transcribe/rules/amazon-transcribe-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-transcribe-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-transcribe/vocabulary/amazon-transcribe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-transcribe-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-transcribe/data-model/amazon-transcribe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-transcribe-data-model.yml
- group: operate
  href: https://artifacts.apis.io/amazon-transcribe/changelog/amazon-transcribe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-transcribe-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-transcribe/errors/amazon-transcribe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-transcribe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-transcribe/conformance/amazon-transcribe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-transcribe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-transcribe/llms/amazon-transcribe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-transcribe-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-transcribe/well-known/amazon-transcribe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-transcribe-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-transcribe/well-known/amazon-transcribe-repost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-transcribe-repost-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-transcribe/well-known/amazon-transcribe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-transcribe-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-transcribe/hosts/amazon-transcribe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-transcribe-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-transcribe/integrations/amazon-transcribe-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-transcribe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-transcribe/vendors/amazon-transcribe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-transcribe-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-transcribe/packages/amazon-transcribe-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-transcribe-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: operate
  title: ''
  type: ChangeLog
  url: https://aws.amazon.com/about-aws/whats-new/2023/11/amazon-transcribe-over-100-languages/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: other
  href: https://artifacts.apis.io/amazon-transcribe/capabilities/amazon-transcribe-capability-edges.yml
  title: Amazon Transcribe Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-transcribe-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-transcribe/plans/amazon-transcribe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-transcribe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-transcribe/rate-limits/amazon-transcribe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-transcribe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-transcribe/finops/amazon-transcribe-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-transcribe-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-transcribe/overview
- group: agent
  href: https://artifacts.apis.io/amazon-transcribe/agentic-access/amazon-transcribe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-transcribe-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transcribe/security/amazon-transcribe-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-transcribe-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transcribe/security/amazon-transcribe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-transcribe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transcribe/security/amazon-transcribe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-transcribe-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-transcribe/authentication/amazon-transcribe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-transcribe-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/transcribe/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/transcribe/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/transcribe/
- group: start
  title: ''
  type: Signup
  url: https://signin.aws.amazon.com/signup?request_type=register
- group: start
  title: ''
  type: Login
  url: https://aws.amazon.com/console/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: Knowledge Center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-transcribe
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/partners/
- group: commercial
  href: https://artifacts.apis.io/amazon-transcribe/terms/amazon-transcribe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-transcribe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-transcribe/compliance/amazon-transcribe-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-transcribe-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-transcribe/eligibility/amazon-transcribe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-transcribe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-transcribe/ai-preferences/amazon-transcribe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-transcribe-ai-preferences.yml
created: '2024-01-15'
description: Amazon Transcribe is a speech-to-text service that uses machine learning models to convert audio to text, supporting real-time streaming and batch transcription with automatic speech recognition (ASR).
examples:
- key_count: 2
  name: Amazon Transcribe Example
  slug: amazon-transcribe-example
features:
- description: Automate operational tasks with Amazon Transcribe.
  name: Automation
- description: Programmatic access to Amazon Transcribe resources.
  name: API Access
finops:
- has_sources: true
  method: derived
  name: Amazon Transcribe Finops
  primary_unit: minute
  service_category: ''
  slug: amazon-transcribe-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
json_schemas:
- name: CreateCallAnalyticsCategoryRequest
  property_count: 4
  slug: amazon-transcribe-create-call-analytics-category-request
- name: CreateLanguageModelRequest
  property_count: 6
  slug: amazon-transcribe-create-language-model-request
- name: CreateLanguageModelResponse
  property_count: 5
  slug: amazon-transcribe-create-language-model-response
- name: CreateMedicalVocabularyRequest
  property_count: 4
  slug: amazon-transcribe-create-medical-vocabulary-request
- name: CreateMedicalVocabularyResponse
  property_count: 5
  slug: amazon-transcribe-create-medical-vocabulary-response
- name: CreateVocabularyFilterRequest
  property_count: 7
  slug: amazon-transcribe-create-vocabulary-filter-request
- name: CreateVocabularyFilterResponse
  property_count: 3
  slug: amazon-transcribe-create-vocabulary-filter-response
- name: DeleteCallAnalyticsCategoryRequest
  property_count: 1
  slug: amazon-transcribe-delete-call-analytics-category-request
- name: DeleteCallAnalyticsJobRequest
  property_count: 1
  slug: amazon-transcribe-delete-call-analytics-job-request
- name: DeleteMedicalScribeJobRequest
  property_count: 1
  slug: amazon-transcribe-delete-medical-scribe-job-request
- name: DeleteMedicalTranscriptionJobRequest
  property_count: 1
  slug: amazon-transcribe-delete-medical-transcription-job-request
- name: GetCallAnalyticsCategoryRequest
  property_count: 1
  slug: amazon-transcribe-get-call-analytics-category-request
- name: GetCallAnalyticsJobRequest
  property_count: 1
  slug: amazon-transcribe-get-call-analytics-job-request
- name: GetCallAnalyticsJobResponse
  property_count: 1
  slug: amazon-transcribe-get-call-analytics-job-response
- name: GetMedicalScribeJobRequest
  property_count: 1
  slug: amazon-transcribe-get-medical-scribe-job-request
- name: GetMedicalScribeJobResponse
  property_count: 1
  slug: amazon-transcribe-get-medical-scribe-job-response
- name: GetMedicalTranscriptionJobRequest
  property_count: 1
  slug: amazon-transcribe-get-medical-transcription-job-request
- name: GetMedicalTranscriptionJobResponse
  property_count: 1
  slug: amazon-transcribe-get-medical-transcription-job-response
- name: GetMedicalVocabularyResponse
  property_count: 6
  slug: amazon-transcribe-get-medical-vocabulary-response
- name: GetVocabularyFilterResponse
  property_count: 6
  slug: amazon-transcribe-get-vocabulary-filter-response
- name: Amazon Transcribe Transcription Job
  property_count: 13
  slug: amazon-transcribe-job
- name: ListCallAnalyticsCategoriesRequest
  property_count: 2
  slug: amazon-transcribe-list-call-analytics-categories-request
- name: ListCallAnalyticsCategoriesResponse
  property_count: 2
  slug: amazon-transcribe-list-call-analytics-categories-response
- name: ListCallAnalyticsJobsRequest
  property_count: 4
  slug: amazon-transcribe-list-call-analytics-jobs-request
- name: ListCallAnalyticsJobsResponse
  property_count: 3
  slug: amazon-transcribe-list-call-analytics-jobs-response
- name: ListLanguageModelsRequest
  property_count: 4
  slug: amazon-transcribe-list-language-models-request
- name: ListLanguageModelsResponse
  property_count: 2
  slug: amazon-transcribe-list-language-models-response
- name: ListMedicalScribeJobsRequest
  property_count: 4
  slug: amazon-transcribe-list-medical-scribe-jobs-request
- name: ListMedicalScribeJobsResponse
  property_count: 3
  slug: amazon-transcribe-list-medical-scribe-jobs-response
- name: ListMedicalTranscriptionJobsRequest
  property_count: 4
  slug: amazon-transcribe-list-medical-transcription-jobs-request
- name: ListMedicalTranscriptionJobsResponse
  property_count: 3
  slug: amazon-transcribe-list-medical-transcription-jobs-response
- name: ListMedicalVocabulariesRequest
  property_count: 4
  slug: amazon-transcribe-list-medical-vocabularies-request
- name: ListVocabularyFiltersRequest
  property_count: 3
  slug: amazon-transcribe-list-vocabulary-filters-request
- name: StartCallAnalyticsJobRequest
  property_count: 8
  slug: amazon-transcribe-start-call-analytics-job-request
- name: StartCallAnalyticsStreamTranscriptionRequest
  property_count: 19
  slug: amazon-transcribe-start-call-analytics-stream-transcription-request
- name: StartCallAnalyticsStreamTranscriptionResponse
  property_count: 20
  slug: amazon-transcribe-start-call-analytics-stream-transcription-response
- name: StartMedicalScribeJobRequest
  property_count: 10
  slug: amazon-transcribe-start-medical-scribe-job-request
- name: StartMedicalStreamTranscriptionRequest
  property_count: 12
  slug: amazon-transcribe-start-medical-stream-transcription-request
- name: StartMedicalStreamTranscriptionResponse
  property_count: 13
  slug: amazon-transcribe-start-medical-stream-transcription-response
- name: StartMedicalTranscriptionJobRequest
  property_count: 14
  slug: amazon-transcribe-start-medical-transcription-job-request
- name: StartStreamTranscriptionRequest
  property_count: 25
  slug: amazon-transcribe-start-stream-transcription-request
- name: StartStreamTranscriptionResponse
  property_count: 26
  slug: amazon-transcribe-start-stream-transcription-response
- name: Tag
  property_count: 2
  slug: amazon-transcribe-tag
- name: TranscriptionJob
  property_count: 8
  slug: amazon-transcribe-transcription-job
- name: UpdateCallAnalyticsCategoryRequest
  property_count: 3
  slug: amazon-transcribe-update-call-analytics-category-request
- name: UpdateLanguageModelRequest
  property_count: 3
  slug: amazon-transcribe-update-language-model-request
- name: UpdateLanguageModelResponse
  property_count: 3
  slug: amazon-transcribe-update-language-model-response
- name: UpdateMedicalVocabularyRequest
  property_count: 3
  slug: amazon-transcribe-update-medical-vocabulary-request
- name: UpdateMedicalVocabularyResponse
  property_count: 4
  slug: amazon-transcribe-update-medical-vocabulary-response
- name: UpdateVocabularyFilterRequest
  property_count: 5
  slug: amazon-transcribe-update-vocabulary-filter-request
- name: UpdateVocabularyFilterResponse
  property_count: 3
  slug: amazon-transcribe-update-vocabulary-filter-response
json_structures:
- name: Amazon Transcribe Job Structure
  property_count: 0
  slug: amazon-transcribe-job-structure
- name: Amazon Transcribe Tag Structure
  property_count: 0
  slug: amazon-transcribe-tag-structure
- name: Amazon Transcribe Transcription Job Structure
  property_count: 0
  slug: amazon-transcribe-transcription-job-structure
jsonld:
- class_count: 7
  name: Amazon Transcribe Context
  property_count: 5
  slug: amazon-transcribe-context
layout: provider
modified: '2026-05-19'
name: Amazon Transcribe
nav: Providers
network: true
overview: 'Amazon Transcribe is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Transcription Jobs API, Vocabularies API, Transcribe Call Analytics Category API, and 7 more. Tagged areas include Audio Processing, Amazon Web Services, Machine Learning, Speech Recognition, and Speech-to-Text.


  The Amazon Transcribe catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Transcribe''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 45 more developer resources.'
plans:
- name: Amazon Transcribe Plans Pricing
  plan_count: 6
  slug: amazon-transcribe-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 93
  name: Amazon Transcribe Rate Limits
  slug: amazon-transcribe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Transcribe — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-transcribe-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Transcribe API Rules
  rule_count: 66
  severity_counts:
    error: 61
    hint: 0
    info: 3
    warn: 2
  slug: amazon-transcribe-rules
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Amazon Transcribe API Rules
  rule_count: 13
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 9
  slug: amazon-transcribe-spectral-rules
score:
  band: exemplar
  composite: 77.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.7
  coverage:
    artifact_dirs: 44
    catalog_earned: 93.0
    catalog_earned_first_party: 24.0
    catalog_gap: 22.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 79.3
    developer_ergonomics: 70.9
    discoverability: 91.1
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-transcribe/amazon-transcribe-2026-06-20T171840.png
security:
- kind: authentication
  name: Amazon Transcribe Authentication
  slug: amazon-transcribe-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Transcribe Domain Security
  slug: amazon-transcribe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Transcribe Vulnerability Disclosure
  slug: amazon-transcribe-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Transcribe Trust Center
  slug: amazon-transcribe-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-transcribe
tags:
- Audio Processing
- Amazon Web Services
- Machine Learning
- Speech Recognition
- Speech-to-Text
- Transcription
use_cases:
- description: Use Amazon Transcribe to manage and automate cloud operations.
  name: Cloud Operations
website: https://aws.amazon.com/transcribe/
---
