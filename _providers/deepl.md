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
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: DeepL Agentic Access
  operation_count: 63
  slug: deepl-agentic-access
  summary_line: 63 operations · 33 acting
api_count: 3
apis:
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: The DeepL Voice API provides real-time speech transcription and translation. A POST to /v3/voice/realtime issues an ephemeral token and WebSocket streaming URL; clients then open a WSS channel to stre
  name: DeepL Voice API
  phrasing_intents:
  - id: requestVoiceSession
    intent: Start a real-time voice translation session
    question: How do I start a live voice translation session?
  - id: reconnectVoiceSession
    intent: Reconnect to a real-time voice session
    question: How do I reconnect to a voice session I already started?
  phrasing_ops: 2
  slug: deepl-voice-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: Endpoints for organization administrators to manage API keys and retrieve usage analytics.
  name: DeepL Admin API
  phrasing_intents:
  - id: adminGetAnalytics
    intent: Get organization usage statistics
    question: How many characters has my organization used this month?
  - id: adminGetCustomTagAnalytics
    intent: Get usage statistics by custom tag
    question: How much has each custom tag been used?
  - id: adminCreateDeveloperKey
    intent: Create a developer key
    question: How do I create a new developer key for a team member?
  - id: adminGetDeveloperKeys
    intent: List all developer keys
    question: Which developer keys exist in my organization?
  - id: adminDeactivateDeveloperKey
    intent: Deactivate a developer key
    question: How do I permanently disable a leaked developer key?
  - id: adminRenameDeveloperKey
    intent: Rename a developer key
    question: Can I relabel a developer key for better bookkeeping?
  - id: adminSetDeveloperKeyUsageLimits
    intent: Set usage limits on a developer key
    question: How do I cap how many characters a developer key can use?
  phrasing_ops: 7
  slug: deepl-adminapi-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: The `correct` endpoint fixes spelling and grammar errors without broader rephrasing. Use it when you want a minimal-change correction pass rather than the broader rewriting performed by `rephrase`.
  name: DeepL Correct Text API
  phrasing_intents:
  - id: correctText
    intent: Correct spelling and grammar errors in text
    question: How do I fix spelling and grammar mistakes in a sentence?
  phrasing_ops: 1
  slug: deepl-correcttext-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  conformant_ops: 1
  description: Please note that this is the spec for the (old) v2 glossary endpoint. We recommend users switch to the newer v3 glossary endpoints, which support editability and multilinguality. The *glossary* functi
  name: DeepL Manage Glossaries API
  phrasing_intents:
  - id: listGlossaryLanguages
    intent: List languages supported by glossaries
    question: Which source and target language pairs can I use for glossaries?
  - id: createGlossary
    intent: Create a glossary
    question: How do I create a glossary for a single language pair?
  - id: listGlossaries
    intent: List my glossaries
    question: What glossaries have I created?
  - id: getGlossary
    intent: Get a glossary's details
    question: What language pair and name does a glossary have?
  - id: deleteGlossary
    intent: Delete a glossary
    question: How do I delete a glossary I no longer need?
  - id: getGlossaryEntries
    intent: List a glossary's entries
    question: What terms are in a glossary?
  phrasing_ops: 6
  slug: deepl-manageglossaries-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The *glossary* functions allow you to create, inspect, edit and delete glossaries. Glossaries created with the glossary function can be used in translate requests by specifying the `glossary_id` param
  name: DeepL Manage Multilingual Glossaries API
  phrasing_intents:
  - id: createMultilingualGlossary
    intent: Create a multilingual glossary
    question: How do I create a glossary with my own preferred translations?
  - id: listMultilingualGlossaries
    intent: List multilingual glossaries
    question: Which multilingual glossaries have I created?
  - id: getMultilingualGlossary
    intent: Get a multilingual glossary
    question: What dictionaries are in a particular glossary?
  - id: patchMultilingualGlossary
    intent: Edit a multilingual glossary
    question: Can I rename a multilingual glossary?
  - id: deleteMultilingualGlossary
    intent: Delete a multilingual glossary
    question: How do I delete a multilingual glossary I no longer need?
  - id: getMultilingualGlossaryEntries
    intent: List a glossary's entries
    question: What translation entries are in a glossary for one language pair?
  - id: deleteDictionary
    intent: Delete one glossary dictionary
    question: How do I remove just the English-to-German dictionary from a glossary?
  - id: replaceDictionary
    intent: Replace a glossary dictionary's entries
    question: How do I overwrite all entries in a glossary dictionary?
  phrasing_ops: 8
  slug: deepl-managemultilingualglossaries-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  conformant_ops: 0
  description: 'The *Spoken Terms* functions allow you to create, inspect, edit and delete Spoken Terms collections. Spoken Terms improve speech recognition in the Voice API: they ensure specific words and phrases, s'
  name: DeepL Manage Spoken Terms API
  phrasing_intents:
  - id: createSpokenTerms
    intent: Create a Spoken Terms collection
    question: How do I create a new Spoken Terms collection for a language?
  - id: listSpokenTerms
    intent: List Spoken Terms collections
    question: Which Spoken Terms collections exist for my account?
  - id: getSpokenTerms
    intent: Get a Spoken Terms collection
    question: What metadata does a Spoken Terms collection have?
  - id: patchSpokenTerms
    intent: Rename or merge a Spoken Terms collection
    question: Can I rename a Spoken Terms collection?
  - id: deleteSpokenTerms
    intent: Delete a Spoken Terms collection
    question: How do I delete a Spoken Terms collection?
  - id: getSpokenTermsEntries
    intent: Get the terms in a language
    question: What terms are in a Spoken Terms collection for one language?
  - id: putSpokenTermsList
    intent: Replace a term list for a language
    question: How do I overwrite the terms for one language in a collection?
  - id: deleteSpokenTermsList
    intent: Delete a term list from a collection
    question: How do I remove the terms for one language from a collection?
  phrasing_ops: 8
  slug: deepl-managespokenterms-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  conformant_ops: 4
  description: Information about API usage and value ranges
  name: DeepL Meta Information API
  phrasing_intents:
  - id: getUsage
    intent: Check character and minute usage
    question: How many characters and minutes have I used this billing period?
  - id: getLanguagesV2
    intent: List deprecated supported languages
    question: Which languages does the older v2 endpoint list?
  - id: getLanguageResources
    intent: List API resources and their language features
    question: Which features require source or target language support?
  - id: getLanguages
    intent: List languages for an API resource
    question: Which languages can I translate text into with the v3 API?
  phrasing_ops: 4
  slug: deepl-metainformation-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: '**Beta.** Retrieve a quality evaluation report for a document DeepL has translated. Reports are requested with `enable_quality_evaluation` on `POST /v2/document` and polled here. A report lists per-se'
  name: DeepL Quality Evaluation API
  phrasing_intents:
  - id: pollQualityEvaluation
    intent: Check a quality evaluation job
    question: Has my quality evaluation finished?
  phrasing_ops: 1
  slug: deepl-qualityevaluation-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: The `rephrase` endpoint is used to make corrections and adjustments to texts based on style or tone.
  name: DeepL Rephrase Text API
  phrasing_intents:
  - id: rephraseText
    intent: Rewrite text to improve fluency and tone
    question: How do I make my writing sound more natural or fluent?
  phrasing_ops: 1
  slug: deepl-rephrasetext-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Style Rules API from DeepL — 5 operation(s) for style rules.
  name: DeepL Style Rules API
  phrasing_intents:
  - id: getStyleRuleLists
    intent: List style rule lists
    question: Which custom style rule lists do I have in my account?
  - id: createStyleRuleList
    intent: Create a style rule list
    question: How do I create a custom style rule list for a language?
  - id: getStyleRuleList
    intent: Get a style rule list
    question: What rules and custom instructions are in a style rule list?
  - id: updateStyleRuleList
    intent: Rename a style rule list
    question: Can I rename a style rule list without touching its rules?
  - id: deleteStyleRuleList
    intent: Delete a style rule list
    question: How do I delete a style rule list I no longer use?
  - id: updateStyleRuleConfiguredRules
    intent: Replace a style list's rules
    question: How do I replace all the configured rules on a style list?
  - id: createCustomInstruction
    intent: Add a custom instruction to a style list
    question: How do I add a custom style preference a predefined rule doesn't cover?
  - id: getCustomInstruction
    intent: Get a custom instruction
    question: What does one custom instruction on a style list say?
  phrasing_ops: 10
  slug: deepl-style-rules-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: 'The document translation API allows you to translate whole documents and supports the following file types and extensions: * `docx` - Microsoft Word Document * `pptx` - Microsoft PowerPoint Document *'
  name: DeepL Translate Documents API
  phrasing_intents:
  - id: translateDocument
    intent: Upload and translate a document
    question: How do I translate a Word or PDF document into another language?
  - id: getDocumentStatus
    intent: Check a document translation's status
    question: Has my uploaded document finished translating yet?
  - id: downloadDocument
    intent: Download a translated document
    question: How do I download the translated document once it's ready?
  phrasing_ops: 3
  slug: deepl-translatedocuments-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: The text-translation API currently consists of a single endpoint, `translate`, which is described below.
  name: DeepL Translate Text API
  phrasing_intents:
  - id: translateText
    intent: Translate text into another language
    question: How do I translate a sentence from English into French?
  phrasing_ops: 1
  slug: deepl-translatetext-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  conformant_ops: 0
  description: 'The translation memory endpoints allow you to manage your account''s translation memories, used to store and reuse previously created translations. You can list and retrieve translation memories, page '
  name: DeepL Translation Memories API
  phrasing_intents:
  - id: listTranslationMemories
    intent: List my translation memories
    question: Which translation memories do I have in my account?
  - id: createTranslationMemoryImport
    intent: Import a TMX file as a translation memory
    question: How do I import a TMX file to create a translation memory?
  - id: getTranslationMemoryJob
    intent: Check a translation memory import or export job
    question: Has my translation memory import finished processing?
  - id: getTranslationMemory
    intent: Get a translation memory
    question: What languages and segment count does a translation memory have?
  - id: deleteTranslationMemory
    intent: Delete a translation memory
    question: Can I permanently delete a translation memory and its segments?
  - id: getTranslationMemorySegments
    intent: List segments in a translation memory
    question: What source and target segments are stored in a translation memory?
  - id: createTranslationMemoryExport
    intent: Export a translation memory as a TMX file
    question: How do I export a translation memory as a TMX file?
  phrasing_ops: 7
  slug: deepl-translationmemories-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: 'The Voice API provides real-time voice transcription and translation services. Use a two-step flow: first request a streaming URL via REST, then establish a WebSocket connection for streaming audio an'
  name: DeepL Voice API
  phrasing_intents:
  - id: getVoiceStreamingUrl
    intent: Start a real-time voice session
    question: How do I start a real-time voice session for transcription and translation?
  - id: requestReconnection
    intent: Reconnect to a dropped voice session
    question: How do I reconnect to a voice session after the WebSocket dropped?
  phrasing_ops: 2
  slug: deepl-voiceapi-api
- baseURL: https://api.deepl.com/v3
  baseurl_source: declared
  description: '**Alpha.** Async voice translation jobs. This API may change without notice.'
  name: DeepL Voice Translate Job API
  phrasing_intents:
  - id: createVoiceTranslateJob
    intent: Start a voice translation job
    question: How do I translate an audio file into another language asynchronously?
  - id: getVoiceTranslateJobStatus
    intent: Check a voice translation job's status
    question: Has my voice translation job finished yet?
  phrasing_ops: 2
  slug: deepl-voicetranslatejob-api
- baseURL: https://api.deepl.com
  baseurl_source: declared
  description: The style profile endpoints allow you to create, inspect, edit and delete style profiles. A style profile bundles glossaries, style rule lists and translation memories under one ID. Pass its `style_pr
  name: DeepL Manage Style Profiles API
  slug: deepl-managestyleprofiles-api
- baseURL: https://api.deepl.com
  baseurl_source: declared
  conformant_ops: 0
  description: 'The example document endpoints allow you to manage your account''s example documents. An example document is a document written in the language you translate into. Translations that reference it adapt '
  name: DeepL Example Documents API
  slug: deepl-exampledocuments-api
artifact_total: 67
asyncapis:
- description: WebSocket streaming API for real-time voice transcription and translation. After obtaining a streaming URL and token via the REST API (POST /v3/voice/realtime), establish a WebSocket connection to str
  name: DeepL Voice API - WebSocket Streaming
  slug: deepl-voice-api-asyncapi
collections:
- collection_type: postman
  name: DeepL Translation Documents API
  slug: postman-deepl-documents-api
- collection_type: postman
  name: DeepL Translation Documents Glossaries API
  slug: postman-deepl-glossaries-api
- collection_type: postman
  name: DeepL Translation Documents Languages API
  slug: postman-deepl-languages-api
- collection_type: postman
  name: DeepL Translation Documents Translate API
  slug: postman-deepl-translate-api
- collection_type: postman
  name: DeepL Translation Documents Usage API
  slug: postman-deepl-usage-api
- collection_type: postman
  name: DeepL Translation Documents Voice API
  slug: postman-deepl-voice-api
- collection_type: postman
  name: DeepL Translation Documents Write API
  slug: postman-deepl-write-api
- collection_type: open
  name: DeepL Translation Documents API
  slug: open-deepl-documents-api
- collection_type: open
  name: DeepL Translation Documents Glossaries API
  slug: open-deepl-glossaries-api
- collection_type: open
  name: DeepL Translation Documents Languages API
  slug: open-deepl-languages-api
- collection_type: open
  name: DeepL Translation Documents Translate API
  slug: open-deepl-translate-api
- collection_type: open
  name: DeepL Translation API
  slug: open-deepl-translation-api
- collection_type: open
  name: DeepL Translation Documents Usage API
  slug: open-deepl-usage-api
- collection_type: open
  name: DeepL Translation Documents Voice API
  slug: open-deepl-voice-api
- collection_type: open
  name: DeepL Translation Documents Write API
  slug: open-deepl-write-api
common:
- group: design
  href: https://artifacts.apis.io/deepl/conventions/deepl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deepl-conventions.yml
- group: operate
  href: https://artifacts.apis.io/deepl/lifecycle/deepl-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/deepl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deepl/lifecycle/deepl-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deepl-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/deepl/rules/deepl-translation-api-rules.yml
  title: ''
  type: Spectral
  url: rules/deepl-translation-api-rules.yml
- group: design
  href: https://artifacts.apis.io/deepl/rules/deepl-rules.yml
  title: ''
  type: Spectral
  url: rules/deepl-rules.yml
- group: design
  href: https://artifacts.apis.io/deepl/rules/deepl-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/deepl-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/deepl/rules/deepl-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/deepl-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/deepl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/deepl/data-model/deepl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deepl-data-model.yml
- group: build
  href: https://artifacts.apis.io/deepl/cli/deepl-cli.yml
  title: ''
  type: CLI
  url: cli/deepl-cli.yml
- group: operate
  href: https://artifacts.apis.io/deepl/changelog/deepl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/deepl-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://deepl.safebase.us/
- group: auth
  title: ''
  type: Security
  url: https://dee.pl/vuln-policy
- group: design
  href: https://artifacts.apis.io/deepl/errors/deepl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deepl/conformance/deepl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepl-conformance.yml
- group: other
  href: https://artifacts.apis.io/deepl/overlays/deepl-adminapi-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deepl-adminapi-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/deepl/llms/deepl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepl-llms.txt
- group: other
  href: https://artifacts.apis.io/deepl/a2a/deepl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/deepl-a2a.yml
- group: agent
  href: https://artifacts.apis.io/deepl/mcp/deepl-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deepl-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deepl/well-known/deepl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deepl-security.txt
- group: auth
  href: https://artifacts.apis.io/deepl/well-known/deepl-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deepl-app-security.txt
- group: agent
  href: https://artifacts.apis.io/deepl/well-known/deepl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepl-well-known.yml
- group: other
  href: https://artifacts.apis.io/deepl/hosts/deepl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepl-hosts.yml
- group: build
  href: https://artifacts.apis.io/deepl/integrations/deepl-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/deepl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deepl/vendors/deepl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepl-vendors.yml
- group: build
  href: https://artifacts.apis.io/deepl/packages/deepl-packages.yml
  title: ''
  type: Packages
  url: packages/deepl-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.deepl.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://www.deepl.com/en/signup?cta=checkout&is_api=true&productId=api-developer
- group: company
  title: ''
  type: Newsroom
  url: https://www.deepl.com/en/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DeepL
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.deepl.com/docs/getting-started/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developers.deepl.com/api-reference/translate/request-translation
- group: company
  title: ''
  type: Website
  url: https://www.deepl.com/
- group: other
  href: https://artifacts.apis.io/deepl/capabilities/deepl-capability-edges.yml
  title: DeepL Business Capability Map
  type: CapabilityMap
  url: capabilities/deepl-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/deepl/plans/deepl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deepl/rate-limits/deepl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deepl/finops/deepl-finops.yml
  title: ''
  type: FinOps
  url: finops/deepl-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/deepl/overview
- group: agent
  href: https://artifacts.apis.io/deepl/agentic-access/deepl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/deepl-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/deepl/security/deepl-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deepl-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/deepl/security/deepl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deepl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deepl/security/deepl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepl-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/deepl/authentication/deepl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepl-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deepl
- group: company
  title: ''
  type: Website
  url: https://www.deepl.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.deepl.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.deepl.com/docs
- group: auth
  title: ''
  type: Authentication
  url: https://developers.deepl.com/docs/getting-started/auth
- group: commercial
  title: ''
  type: Pricing
  url: https://www.deepl.com/pro
- group: build
  title: ''
  type: SDKs
  url: https://github.com/DeepLcom/deepl-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/DeepLcom/deepl-node
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deepl.com/pro-license
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deepl.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.deepl.com/en/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.deepl.com/en/privacy
- group: design
  href: https://artifacts.apis.io/deepl/json-ld/deepl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deepl-context.jsonld
- group: design
  href: https://artifacts.apis.io/deepl/vocabulary/deepl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deepl-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.deepl.com/en/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.deepl.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.deepl.com/en/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/deepl/terms/deepl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepl/privacy/deepl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deepl/compliance/deepl-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deepl-compliance.yml
- group: other
  href: https://artifacts.apis.io/deepl/eligibility/deepl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepl/ai-preferences/deepl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepl/data-license/deepl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepl-data-license.yml
- group: start
  href: https://artifacts.apis.io/deepl/well-known/deepl-api-onboarding.json
  title: API Onboarding Descriptor (derived from a recorded agent onboarding, 2026-12-19)
  type: APIOnboarding
  url: well-known/deepl-api-onboarding.json
- group: auth
  title: Operation Certification (live-call conformance, 5 operations, 2026-12-19)
  type: Certification
  url: https://artifacts.apis.io/deepl/certification/status.yml
- group: design
  href: https://artifacts.apis.io/deepl/json-ld/deepl-agent-onboarding-howto.jsonld
  title: 'HowTo: translate a document with an AI agent and DeepL'
  type: JSONLD
  url: json-ld/deepl-agent-onboarding-howto.jsonld
- group: design
  href: https://artifacts.apis.io/deepl/json-ld/deepl-agent-onboarding-faq.jsonld
  title: 'FAQ: agent onboarding with DeepL'
  type: JSONLD
  url: json-ld/deepl-agent-onboarding-faq.jsonld
created: '2024-11-07'
description: DeepL is an AI-powered translation service that delivers high-quality machine translation between dozens of languages, with support for context-aware translation, document translation, glossaries, and rephrasing/improvement via DeepL Write. The DeepL API is offered in Pro and Free tiers and exposes endpoints for text translation, document translation, glossaries, language metadata, usage, and write/rephrase.
finops:
- has_sources: true
  method: derived
  name: DeepL Finops
  primary_unit: user/month
  service_category: ''
  slug: deepl-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deepl.png
json_schemas:
- name: ConfiguredRules
  property_count: 7
  slug: deepl-configured-rules
- name: ExampleDocumentJob
  property_count: 8
  slug: deepl-example-document-job
- name: ExampleDocument
  property_count: 4
  slug: deepl-example-document
- name: DeepL Glossary
  property_count: 7
  slug: deepl-glossary
- name: StyleProfile
  property_count: 10
  slug: deepl-style-profile
- name: TranslationMemoryJob
  property_count: 8
  slug: deepl-translation-memory-job
- name: DeepL Translation
  property_count: 1
  slug: deepl-translation
- name: UsageResponse
  property_count: 17
  slug: deepl-usage-response
- name: VoiceSession
  property_count: 3
  slug: deepl-voice-session
- name: VoiceSourceMediaContentType
  property_count: 0
  slug: deepl-voice-source-media-content-type
- name: VoiceTargetMediaContentType
  property_count: 0
  slug: deepl-voice-target-media-content-type
jsonld:
- class_count: 0
  name: Deepl Agent Onboarding Faq Context
  property_count: 0
  slug: deepl-agent-onboarding-faq
- class_count: 0
  name: Deepl Agent Onboarding Howto Context
  property_count: 0
  slug: deepl-agent-onboarding-howto
- class_count: 3
  name: Deepl Context
  property_count: 9
  slug: deepl-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.deepl.com over HTTP; 3 tools listed.
  name: DeepL MCP Server
  slug: deepl
modified: '2026-05-30'
name: DeepL
nav: Providers
network: true
overview: 'DeepL publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Voice API, Admin API, Correct Text API, and 14 more. Tagged areas include Artificial Intelligence, Deep Learning, Glossary, Localization, and Machine Learning.


  The DeepL catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 4 Spectral governance rulesets.


  DeepL''s developer surface includes CLI, changelog, support, signup flow, getting-started guide, API reference, authentication, and 63 more developer resources.'
plans:
- name: DeepL Plans Pricing
  plan_count: 6
  slug: deepl-plans-pricing
- name: DeepL Price Estimates
  plan_count: 0
  slug: deepl-price-estimates
random_paper: 2
rate_limits:
- limit_count: 5
  name: DeepL Rate Limits
  slug: deepl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: DeepL — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: deepl-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DeepL — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: deepl-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 117
  extends:
  - spectral:oas
  name: DeepL API Rules
  rule_count: 76
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 23
  slug: deepl-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: DeepL — translation api rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: deepl-translation-api-rules
score:
  band: exemplar
  composite: 76.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.89
      facet: regulatory
      mean: 15.1
      score: 41.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 71.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.13
  coverage:
    artifact_dirs: 51
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 75.0
    discoverability: 91.7
    operational_transparency: 42.9
  previous_composite: 76.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 82.4
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/deepl/deepl-2026-06-20T175808.png
security:
- kind: authentication
  name: DeepL Authentication
  slug: deepl-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DeepL Domain Security
  slug: deepl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DeepL Vulnerability Disclosure
  slug: deepl-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: DeepL Trust Center
  slug: deepl-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
skill_count: 3
skills:
- name: deepl-translate-documents
  slug: deepl-translate-documents
  url: https://artifacts.apis.io/deepl/skills/deepl-translate-documents.md
- name: translate-text
  slug: deepl-translate-text
  url: https://artifacts.apis.io/deepl/skills/deepl-translate-text.md
- name: deepl-voiceapi-stream-reconnect
  slug: deepl-voiceapi-stream-reconnect
  url: https://artifacts.apis.io/deepl/skills/deepl-voiceapi-stream-reconnect.md
slug: deepl
tags:
- Artificial Intelligence
- Deep Learning
- Glossary
- Localization
- Machine Learning
- Machine Translation
- Translation
- Real-Time
use_cases:
- description: Upload Word, PowerPoint, PDF, HTML or text files and download them translated, layout preserved.
  name: Translate documents with formatting intact
- description: Translate strings and messages between 30+ languages with automatic source detection.
  name: Translate text in an agent or app
- description: Apply glossaries, style rules and translation memories so product and brand terms translate the same way every time.
  name: Keep terminology consistent
website: https://www.deepl.com/
---
