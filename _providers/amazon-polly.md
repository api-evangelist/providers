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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: verified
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
  score: 31.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Amazon Polly Agentic Access
  operation_count: 10
  slug: amazon-polly-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 5
apis:
- baseURL: https://polly.amazonaws.com
  baseurl_source: declared
  description: The Lexicons API from Amazon Polly — 2 operation(s) for lexicons.
  name: Amazon Polly Lexicons API
  phrasing_intents:
  - id: DeleteLexicon
    intent: Delete a pronunciation lexicon
    question: Can I remove a custom pronunciation lexicon?
  - id: GetLexicon
    intent: Get a pronunciation lexicon
    question: What does a stored pronunciation lexicon contain?
  - id: PutLexicon
    intent: Store a pronunciation lexicon
    question: How do I add a custom pronunciation for a word?
  - id: ListLexicons
    intent: List pronunciation lexicons
    question: Which custom pronunciation lexicons exist in my region?
  phrasing_ops: 4
  slug: amazon-polly-lexicons-api
- baseURL: https://polly.amazonaws.com
  baseurl_source: declared
  description: The Speech API from Amazon Polly — 1 operation(s) for speech.
  name: Amazon Polly Speech API
  phrasing_intents:
  - id: SynthesizeSpeech
    intent: Convert text to speech
    question: How do I turn plain text into spoken audio with Polly?
  phrasing_ops: 1
  slug: amazon-polly-speech-api
- baseURL: https://polly.amazonaws.com
  baseurl_source: declared
  description: The Voices API from Amazon Polly — 1 operation(s) for voices.
  name: Amazon Polly Voices API
  phrasing_intents:
  - id: DescribeVoices
    intent: List the voices available for speech synthesis
    question: Which voices can I use to turn text into speech with Amazon Polly?
  phrasing_ops: 1
  slug: amazon-polly-voices-api
- baseURL: https://polly.amazonaws.com
  baseurl_source: declared
  description: The Polly Operations API from Amazon Polly — 1 operation(s) for polly operations.
  name: Amazon Polly Polly Operations API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List the tags on a lexicon
    question: What tags are attached to my Polly lexicon?
  - id: StartSpeechSynthesisStream
    intent: Stream synthesized speech over HTTP/2
    question: Can I stream synthesized speech over HTTP/2 instead of getting a file?
  - id: TagResource
    intent: Add tags to a lexicon
    question: How do I tag a lexicon with metadata?
  - id: UntagResource
    intent: Remove tags from a lexicon
    question: Can I remove tags from a lexicon?
  phrasing_ops: 4
  slug: amazon-polly-operations-api
- baseURL: https://polly.amazonaws.com
  baseurl_source: declared
  description: The Synthesis Tasks API from Amazon Polly — 2 operation(s) for synthesis tasks.
  name: Amazon Polly Synthesis Tasks API
  phrasing_intents:
  - id: GetSpeechSynthesisTask
    intent: Check a speech synthesis task
    question: Has my speech synthesis task finished?
  - id: ListSpeechSynthesisTasks
    intent: List speech synthesis tasks
    question: Which speech tasks have I started?
  - id: StartSpeechSynthesisTask
    intent: Start a speech synthesis task
    question: How do I turn text into speech and save the audio to S3?
  phrasing_ops: 3
  slug: amazon-polly-synthesis-tasks-api
arazzos:
- description: Store a lexicon, start an async synthesis task applying it, then poll to completion.
  name: Amazon Polly Store Lexicon, Start Async Task, and Poll
  slug: amazon-polly-lexicon-async-task-poll-workflow
- description: Store a lexicon, list lexicons, read it back, and delete it.
  name: Amazon Polly Lexicon Lifecycle
  slug: amazon-polly-lexicon-lifecycle-workflow
- description: List synthesis tasks filtered by status, then fetch full detail on the first.
  name: Amazon Polly List Synthesis Tasks and Inspect One
  slug: amazon-polly-list-synthesis-tasks-inspect-workflow
- description: Discover a voice for a language, then start an async synthesis task with it.
  name: Amazon Polly Select Voice and Start Synthesis Task
  slug: amazon-polly-list-voices-start-synthesis-task-workflow
- description: Pick an available voice for a language and synthesize speech with it.
  name: Amazon Polly List Voices and Synthesize Speech
  slug: amazon-polly-list-voices-synthesize-speech-workflow
- description: Page through the full DescribeVoices catalog using the NextToken cursor.
  name: Amazon Polly Paginate the Voice Catalog
  slug: amazon-polly-paginate-voices-workflow
- description: Store a pronunciation lexicon, confirm it, then synthesize speech applying it.
  name: Amazon Polly Store Lexicon and Synthesize With It
  slug: amazon-polly-put-lexicon-synthesize-workflow
- description: Overwrite an existing lexicon, confirm the change, then re-synthesize speech with it.
  name: Amazon Polly Replace Lexicon and Re-synthesize
  slug: amazon-polly-replace-lexicon-resynthesize-workflow
- description: Start an async speech synthesis task, then poll it until it completes.
  name: Amazon Polly Start Synthesis Task and Poll to Completion
  slug: amazon-polly-start-synthesis-task-poll-workflow
artifact_total: 135
collections:
- collection_type: postman
  name: Amazon Polly Lexicons API
  slug: postman-amazon-polly-lexicons-api
- collection_type: postman
  name: Amazon Polly
  slug: postman-amazon-polly-openapi-original
- collection_type: postman
  name: Amazon Polly Lexicons Speech API
  slug: postman-amazon-polly-speech-api
- collection_type: postman
  name: Amazon Polly Lexicons Speech Synthesis API
  slug: postman-amazon-polly-speech-synthesis-api
- collection_type: postman
  name: Amazon Polly Lexicons SynthesisTasks API
  slug: postman-amazon-polly-synthesistasks-api
- collection_type: postman
  name: Amazon Polly Lexicons Voices API
  slug: postman-amazon-polly-voices-api
- collection_type: postman
  name: Amazon Polly API
  slug: postman-amazon-polly
- collection_type: open
  name: Amazon Polly Lexicons API
  slug: open-amazon-polly-lexicons-api
- collection_type: open
  name: Amazon Polly Lexicons Speech API
  slug: open-amazon-polly-speech-api
- collection_type: open
  name: Amazon Polly Lexicons Speech Synthesis API
  slug: open-amazon-polly-speech-synthesis-api
- collection_type: open
  name: Amazon Polly Lexicons SynthesisTasks API
  slug: open-amazon-polly-synthesistasks-api
- collection_type: open
  name: Amazon Polly Lexicons Voices API
  slug: open-amazon-polly-voices-api
- collection_type: open
  name: Amazon Polly API
  slug: open-amazon-polly
common:
- group: design
  href: https://artifacts.apis.io/amazon-polly/rules/amazon-polly-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-polly-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/rules/amazon-polly-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-polly-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/rules/amazon-polly-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-polly-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/vocabulary/amazon-polly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-polly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/data-model/amazon-polly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-polly-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/conventions/amazon-polly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-polly-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/errors/amazon-polly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-polly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/conformance/amazon-polly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-polly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-polly/llms/amazon-polly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-polly-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-polly/well-known/amazon-polly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-polly-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-polly/well-known/amazon-polly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-polly-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-polly/hosts/amazon-polly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-polly-hosts.yml
- group: build
  href: https://artifacts.apis.io/amazon-polly/integrations/amazon-polly-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-polly-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-polly/vendors/amazon-polly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-polly-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-polly/packages/amazon-polly-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-polly-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://signin.aws.amazon.com/signup?request_type=builderId
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home/?nc2=h_si&src=header-signin
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-polly/security/amazon-polly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-polly-trust-center.yml
- group: other
  href: https://artifacts.apis.io/amazon-polly/capabilities/amazon-polly-capability-edges.yml
  title: Amazon Polly Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-polly-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/amazon-polly/rate-limits/amazon-polly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-polly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-polly/finops/amazon-polly-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-polly-finops.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-polly/plans/amazon-polly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-polly-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/polly/
- group: agent
  href: https://artifacts.apis.io/amazon-polly/agentic-access/amazon-polly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-polly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-polly/security/amazon-polly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-polly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-polly/security/amazon-polly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-polly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-polly/authentication/amazon-polly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-polly-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-polly/overview
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-lexicon-async-task-poll-workflow.yml
  title: Amazon Polly Store Lexicon, Start Async Task, and Poll
  type: Arazzo
  url: arazzo/amazon-polly-lexicon-async-task-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-lexicon-lifecycle-workflow.yml
  title: Amazon Polly Lexicon Lifecycle
  type: Arazzo
  url: arazzo/amazon-polly-lexicon-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-list-synthesis-tasks-inspect-workflow.yml
  title: Amazon Polly List Synthesis Tasks and Inspect One
  type: Arazzo
  url: arazzo/amazon-polly-list-synthesis-tasks-inspect-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-list-voices-start-synthesis-task-workflow.yml
  title: Amazon Polly Select Voice and Start Synthesis Task
  type: Arazzo
  url: arazzo/amazon-polly-list-voices-start-synthesis-task-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-list-voices-synthesize-speech-workflow.yml
  title: Amazon Polly List Voices and Synthesize Speech
  type: Arazzo
  url: arazzo/amazon-polly-list-voices-synthesize-speech-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-paginate-voices-workflow.yml
  title: Amazon Polly Paginate the Voice Catalog
  type: Arazzo
  url: arazzo/amazon-polly-paginate-voices-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-put-lexicon-synthesize-workflow.yml
  title: Amazon Polly Store Lexicon and Synthesize With It
  type: Arazzo
  url: arazzo/amazon-polly-put-lexicon-synthesize-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-replace-lexicon-resynthesize-workflow.yml
  title: Amazon Polly Replace Lexicon and Re-synthesize
  type: Arazzo
  url: arazzo/amazon-polly-replace-lexicon-resynthesize-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/arazzo/amazon-polly-start-synthesis-task-poll-workflow.yml
  title: Amazon Polly Start Synthesis Task and Poll to Completion
  type: Arazzo
  url: arazzo/amazon-polly-start-synthesis-task-poll-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://console.aws.amazon.com/polly/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/machine-learning/category/artificial-intelligence/amazon-polly/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: build
  title: ''
  type: CLI
  url: https://docs.aws.amazon.com/cli/latest/reference/polly/
- group: build
  title: ''
  type: SDKs
  url: https://aws.amazon.com/tools/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aws.amazon.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/polly/
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/polly/pricing/
- group: start
  title: ''
  type: GettingStarted
  url: https://aws.amazon.com/polly/getting-started/
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/polly/faqs/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-polly
- group: build
  title: ''
  type: CodeExamples
  url: https://docs.aws.amazon.com/code-library/latest/ug/polly_code_examples.html
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-polly/rules/amazon-polly-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-polly-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-polly/vocabulary/amazon-polly-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-polly-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-ld/amazon-polly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-polly-context.jsonld
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-describe-voices-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-describe-voices-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-engine-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-engine-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-gender-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-gender-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-get-lexicon-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-get-lexicon-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-get-speech-synthesis-task-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-get-speech-synthesis-task-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-language-code-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-language-code-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-lexicon-attributes-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-lexicon-attributes-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-lexicon-description-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-lexicon-description-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-lexicon-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-lexicon-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-list-lexicons-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-list-lexicons-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-list-speech-synthesis-tasks-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-list-speech-synthesis-tasks-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-output-format-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-output-format-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-put-lexicon-input-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-put-lexicon-input-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-speech-mark-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-speech-mark-type-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-start-speech-synthesis-task-input-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-start-speech-synthesis-task-input-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-start-speech-synthesis-task-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-start-speech-synthesis-task-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-synthesis-task-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-synthesis-task-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-synthesize-speech-input-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-synthesize-speech-input-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-synthesize-speech-output-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-synthesize-speech-output-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-task-status-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-task-status-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-text-type-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-text-type-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-voice-id-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-voice-id-schema.json
- group: docs
  href: https://artifacts.apis.io/amazon-polly/json-schema/amazon-polly-voice-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/amazon-polly-voice-schema.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-describe-voices-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-describe-voices-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-engine-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-engine-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-gender-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-gender-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-get-lexicon-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-get-lexicon-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-get-speech-synthesis-task-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-get-speech-synthesis-task-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-language-code-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-language-code-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-lexicon-attributes-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-lexicon-attributes-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-lexicon-description-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-lexicon-description-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-lexicon-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-lexicon-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-list-lexicons-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-list-lexicons-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-list-speech-synthesis-tasks-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-list-speech-synthesis-tasks-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-output-format-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-output-format-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-put-lexicon-input-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-put-lexicon-input-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-speech-mark-type-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-speech-mark-type-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-start-speech-synthesis-task-input-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-start-speech-synthesis-task-input-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-start-speech-synthesis-task-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-start-speech-synthesis-task-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-synthesis-task-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-synthesis-task-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-synthesize-speech-input-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-synthesize-speech-input-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-synthesize-speech-output-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-synthesize-speech-output-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-task-status-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-task-status-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-text-type-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-text-type-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-voice-id-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-voice-id-structure.json
- group: design
  href: https://artifacts.apis.io/amazon-polly/json-structure/amazon-polly-voice-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/amazon-polly-voice-structure.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-describe-voices-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-describe-voices-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-get-lexicon-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-get-lexicon-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-get-speech-synthesis-task-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-get-speech-synthesis-task-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-lexicon-attributes-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-lexicon-attributes-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-lexicon-description-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-lexicon-description-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-lexicon-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-lexicon-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-list-lexicons-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-list-lexicons-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-list-speech-synthesis-tasks-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-list-speech-synthesis-tasks-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-put-lexicon-input-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-put-lexicon-input-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-start-speech-synthesis-task-input-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-start-speech-synthesis-task-input-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-start-speech-synthesis-task-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-start-speech-synthesis-task-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-synthesis-task-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-synthesis-task-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-synthesize-speech-input-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-synthesize-speech-input-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-synthesize-speech-output-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-synthesize-speech-output-example.json
- group: build
  href: https://artifacts.apis.io/amazon-polly/examples/amazon-polly-voice-example.json
  title: ''
  type: Examples
  url: examples/amazon-polly-voice-example.json
- group: commercial
  href: https://artifacts.apis.io/amazon-polly/terms/amazon-polly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-polly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-polly/privacy/amazon-polly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-polly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-polly/compliance/amazon-polly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-polly-compliance.yml
created: '2024-01-15'
description: Amazon Polly is a cloud service that converts text into lifelike speech, enabling you to create applications that talk and build entirely new categories of speech-enabled products. Polly supports multiple voices, languages, and audio output formats including neural and generative engines for natural-sounding speech.
examples:
- key_count: 2
  name: Amazon Polly Describe Voices Output Example
  slug: amazon-polly-describe-voices-output-example
- key_count: 9
  name: Amazon Polly Example
  slug: amazon-polly-example
- key_count: 2
  name: Amazon Polly Get Lexicon Output Example
  slug: amazon-polly-get-lexicon-output-example
- key_count: 1
  name: Amazon Polly Get Speech Synthesis Task Output Example
  slug: amazon-polly-get-speech-synthesis-task-output-example
- key_count: 6
  name: Amazon Polly Lexicon Attributes Example
  slug: amazon-polly-lexicon-attributes-example
- key_count: 2
  name: Amazon Polly Lexicon Description Example
  slug: amazon-polly-lexicon-description-example
- key_count: 2
  name: Amazon Polly Lexicon Example
  slug: amazon-polly-lexicon-example
- key_count: 2
  name: Amazon Polly List Lexicons Output Example
  slug: amazon-polly-list-lexicons-output-example
- key_count: 2
  name: Amazon Polly List Speech Synthesis Tasks Output Example
  slug: amazon-polly-list-speech-synthesis-tasks-output-example
- key_count: 1
  name: Amazon Polly Put Lexicon Input Example
  slug: amazon-polly-put-lexicon-input-example
- key_count: 12
  name: Amazon Polly Start Speech Synthesis Task Input Example
  slug: amazon-polly-start-speech-synthesis-task-input-example
- key_count: 1
  name: Amazon Polly Start Speech Synthesis Task Output Example
  slug: amazon-polly-start-speech-synthesis-task-output-example
- key_count: 15
  name: Amazon Polly Synthesis Task Example
  slug: amazon-polly-synthesis-task-example
- key_count: 9
  name: Amazon Polly Synthesize Speech Input Example
  slug: amazon-polly-synthesize-speech-input-example
- key_count: 1
  name: Amazon Polly Synthesize Speech Output Example
  slug: amazon-polly-synthesize-speech-output-example
- key_count: 7
  name: Amazon Polly Voice Example
  slug: amazon-polly-voice-example
features:
- description: Produce natural-sounding speech using neural network-based text-to-speech technology.
  name: Neural Text-to-Speech
- description: New generative engine delivers the highest quality, most human-like speech synthesis.
  name: Generative Engine
- description: Choose from 60+ voices across 30+ languages including male, female, and child voices.
  name: Multiple Voices and Languages
- description: Use Speech Synthesis Markup Language (SSML) to control pronunciation, volume, pitch, and speech rate.
  name: SSML Support
- description: Create custom pronunciation lexicons to control how specific words and phrases are spoken.
  name: Custom Lexicons
- description: Generate speech marks metadata to synchronize spoken text with animations or visual highlights.
  name: Speech Marks
- description: Process large text bodies asynchronously with S3 output for long-form content.
  name: Asynchronous Synthesis Tasks
- description: Output audio in MP3, OGG, PCM, and JSON (speech marks) formats.
  name: Multiple Audio Formats
finops:
- has_sources: true
  method: derived
  name: Amazon Polly Finops
  primary_unit: 1 million characters
  service_category: ''
  slug: amazon-polly-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Store synthesized speech output from asynchronous synthesis tasks in S3 buckets.
  name: Amazon S3
- description: Combine Polly speech synthesis with Lex conversational AI for voice chatbots.
  name: Amazon Lex
- description: Trigger speech synthesis from Lambda functions for event-driven voice applications.
  name: AWS Lambda
- description: Pair Polly text-to-speech with Transcribe speech-to-text for round-trip voice applications.
  name: Amazon Transcribe
- description: Power Amazon Connect contact center voice responses with Polly neural speech.
  name: Amazon Connect
json_schemas:
- name: DeleteLexiconInput
  property_count: 1
  slug: amazon-polly-delete-lexicon-input
- name: DescribeVoicesInput
  property_count: 4
  slug: amazon-polly-describe-voices-input
- name: DescribeVoicesOutput
  property_count: 2
  slug: amazon-polly-describe-voices-output
- name: Engine
  property_count: 0
  slug: amazon-polly-engine
- name: Gender
  property_count: 0
  slug: amazon-polly-gender
- name: GetLexiconInput
  property_count: 1
  slug: amazon-polly-get-lexicon-input
- name: GetLexiconOutput
  property_count: 2
  slug: amazon-polly-get-lexicon-output
- name: GetSpeechSynthesisTaskInput
  property_count: 1
  slug: amazon-polly-get-speech-synthesis-task-input
- name: GetSpeechSynthesisTaskOutput
  property_count: 1
  slug: amazon-polly-get-speech-synthesis-task-output
- name: LanguageCode
  property_count: 0
  slug: amazon-polly-language-code
- name: LexiconAttributes
  property_count: 6
  slug: amazon-polly-lexicon-attributes
- name: LexiconDescription
  property_count: 2
  slug: amazon-polly-lexicon-description
- name: Lexicon
  property_count: 2
  slug: amazon-polly-lexicon
- name: ListLexiconsInput
  property_count: 1
  slug: amazon-polly-list-lexicons-input
- name: ListLexiconsOutput
  property_count: 2
  slug: amazon-polly-list-lexicons-output
- name: ListSpeechSynthesisTasksInput
  property_count: 3
  slug: amazon-polly-list-speech-synthesis-tasks-input
- name: ListSpeechSynthesisTasksOutput
  property_count: 2
  slug: amazon-polly-list-speech-synthesis-tasks-output
- name: ListTagsForResourceInput
  property_count: 1
  slug: amazon-polly-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-polly-list-tags-for-resource-output
- name: OutputFormat
  property_count: 0
  slug: amazon-polly-output-format
- name: PutLexiconInput
  property_count: 1
  slug: amazon-polly-put-lexicon-input
- name: Amazon Polly Speech Synthesis Definition
  property_count: 9
  slug: amazon-polly
- name: SpeechMarkType
  property_count: 0
  slug: amazon-polly-speech-mark-type
- name: StartSpeechSynthesisStreamInput
  property_count: 7
  slug: amazon-polly-start-speech-synthesis-stream-input
- name: StartSpeechSynthesisStreamOutput
  property_count: 1
  slug: amazon-polly-start-speech-synthesis-stream-output
- name: StartSpeechSynthesisTaskInput
  property_count: 12
  slug: amazon-polly-start-speech-synthesis-task-input
- name: StartSpeechSynthesisTaskOutput
  property_count: 1
  slug: amazon-polly-start-speech-synthesis-task-output
- name: SynthesisTask
  property_count: 15
  slug: amazon-polly-synthesis-task
- name: SynthesizeSpeechInput
  property_count: 9
  slug: amazon-polly-synthesize-speech-input
- name: SynthesizeSpeechOutput
  property_count: 1
  slug: amazon-polly-synthesize-speech-output
- name: TagResourceInput
  property_count: 2
  slug: amazon-polly-tag-resource-input
- name: TaskStatus
  property_count: 0
  slug: amazon-polly-task-status
- name: TextType
  property_count: 0
  slug: amazon-polly-text-type
- name: UntagResourceInput
  property_count: 2
  slug: amazon-polly-untag-resource-input
- name: VoiceId
  property_count: 0
  slug: amazon-polly-voice-id
- name: Voice
  property_count: 7
  slug: amazon-polly-voice
json_structures:
- name: Amazon Polly Describe Voices Output Structure
  property_count: 2
  slug: amazon-polly-describe-voices-output-structure
- name: Amazon Polly Engine Structure
  property_count: 0
  slug: amazon-polly-engine-structure
- name: Amazon Polly Gender Structure
  property_count: 0
  slug: amazon-polly-gender-structure
- name: Amazon Polly Get Lexicon Output Structure
  property_count: 2
  slug: amazon-polly-get-lexicon-output-structure
- name: Amazon Polly Get Speech Synthesis Task Output Structure
  property_count: 1
  slug: amazon-polly-get-speech-synthesis-task-output-structure
- name: Amazon Polly Language Code Structure
  property_count: 0
  slug: amazon-polly-language-code-structure
- name: Amazon Polly Lexicon Attributes Structure
  property_count: 6
  slug: amazon-polly-lexicon-attributes-structure
- name: Amazon Polly Lexicon Description Structure
  property_count: 2
  slug: amazon-polly-lexicon-description-structure
- name: Amazon Polly Lexicon Structure
  property_count: 2
  slug: amazon-polly-lexicon-structure
- name: Amazon Polly List Lexicons Output Structure
  property_count: 2
  slug: amazon-polly-list-lexicons-output-structure
- name: Amazon Polly List Speech Synthesis Tasks Output Structure
  property_count: 2
  slug: amazon-polly-list-speech-synthesis-tasks-output-structure
- name: Amazon Polly Output Format Structure
  property_count: 0
  slug: amazon-polly-output-format-structure
- name: Amazon Polly Put Lexicon Input Structure
  property_count: 1
  slug: amazon-polly-put-lexicon-input-structure
- name: Amazon Polly Speech Mark Type Structure
  property_count: 0
  slug: amazon-polly-speech-mark-type-structure
- name: Amazon Polly Start Speech Synthesis Task Input Structure
  property_count: 12
  slug: amazon-polly-start-speech-synthesis-task-input-structure
- name: Amazon Polly Start Speech Synthesis Task Output Structure
  property_count: 1
  slug: amazon-polly-start-speech-synthesis-task-output-structure
- name: Amazon Polly Structure
  property_count: 9
  slug: amazon-polly-structure
- name: Amazon Polly Synthesis Task Structure
  property_count: 15
  slug: amazon-polly-synthesis-task-structure
- name: Amazon Polly Synthesize Speech Input Structure
  property_count: 9
  slug: amazon-polly-synthesize-speech-input-structure
- name: Amazon Polly Synthesize Speech Output Structure
  property_count: 1
  slug: amazon-polly-synthesize-speech-output-structure
- name: Amazon Polly Task Status Structure
  property_count: 0
  slug: amazon-polly-task-status-structure
- name: Amazon Polly Text Type Structure
  property_count: 0
  slug: amazon-polly-text-type-structure
- name: Amazon Polly Voice Id Structure
  property_count: 0
  slug: amazon-polly-voice-id-structure
- name: Amazon Polly Voice Structure
  property_count: 7
  slug: amazon-polly-voice-structure
jsonld:
- class_count: 16
  name: Amazon Polly Context
  property_count: 36
  slug: amazon-polly-context
layout: provider
modified: '2026-09-16'
name: Amazon Polly
nav: Providers
network: true
overview: 'Amazon Polly is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Lexicons API, Speech API, Voices API, and 2 more. Tagged areas include Artificial Intelligence, Amazon Web Services, Machine Learning, Speech Synthesis, and Text-to-Speech.


  The Amazon Polly catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Polly''s developer surface includes signup flow, sandbox, authentication, developer portal, engineering blog, support, CLI, and 119 more developer resources.'
plans:
- name: Amazon Polly Plans Pricing
  plan_count: 6
  slug: amazon-polly-plans-pricing
- name: Amazon Polly Price Estimates
  plan_count: 0
  slug: amazon-polly-price-estimates
random_paper: 11
rate_limits:
- limit_count: 5
  name: Amazon Polly Rate Limits
  slug: amazon-polly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Polly — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: amazon-polly-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon Polly API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: amazon-polly-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Amazon Polly API Rules
  rule_count: 26
  severity_counts:
    error: 12
    hint: 0
    info: 3
    warn: 11
  slug: amazon-polly-spectral-rules
score:
  band: exemplar
  composite: 76.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 73.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.41
  coverage:
    artifact_dirs: 43
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 85.6
    developer_ergonomics: 80.2
    discoverability: 91.1
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/amazon-polly/amazon-polly-2026-06-20T171758.png
security:
- kind: authentication
  name: Amazon Polly Authentication
  slug: amazon-polly-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Polly Domain Security
  slug: amazon-polly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Polly Vulnerability Disclosure
  slug: amazon-polly-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Polly Trust Center
  slug: amazon-polly-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-polly
tags:
- Artificial Intelligence
- Amazon Web Services
- Machine Learning
- Speech Synthesis
- Text-to-Speech
- Voice
- SSML
- Neural Engine
- Generative AI
use_cases:
- description: Build conversational interfaces that speak responses to users.
  name: Voice Assistants
- description: Add text-to-speech reading to applications for visually impaired users.
  name: Accessibility Features
- description: Convert written articles and content into audio podcasts automatically.
  name: Podcast and Audio Content
- description: Add spoken narration to educational courses and training materials.
  name: E-Learning Narration
- description: Create interactive voice response systems with natural-sounding speech.
  name: Call Center IVR
- description: Provide native-speaker pronunciation examples for language education.
  name: Language Learning Apps
website: https://aws.amazon.com/polly/
---
