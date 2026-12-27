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
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 2
  name: Amazon Lex Agentic Access
  operation_count: 115
  slug: amazon-lex-agentic-access
  summary_line: 115 operations · 63 acting · 2 human-in-the-loop
api_count: 16
apis:
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: Lex bot management
  name: Amazon Lex Bots API
  phrasing_intents:
  - id: CreateBot
    intent: Create a bot with name, role and privacy settings
    question: How do I create a new Lex bot with an IAM role and an idle session timeout?
  - id: ListBots
    intent: Create a bot via the POST /bots endpoint
    question: Is there a POST /bots variant for creating a Lex bot with no request fields?
  - id: GetBots
    intent: List my conversational bots
    question: Which Lex bots do I have in this account?
  - id: DeleteBot
    intent: Delete a bot and all its versions
    question: How do I delete a Lex bot entirely, including its Draft version?
  - id: DescribeBot
    intent: Get a bot's details
    question: What's the configuration and status of one of my bots?
  - id: UpdateBot
    intent: Update a bot's configuration
    question: How do I change the configuration of a bot that already exists?
  - id: BatchCreateCustomVocabularyItem
    intent: Add custom vocabulary items in bulk
    question: How do I teach my bot product names and jargon it keeps mishearing?
  - id: BatchDeleteCustomVocabularyItem
    intent: Delete custom vocabulary items in bulk
    question: Can I remove several specific words from my bot's custom vocabulary at once?
  phrasing_ops: 79
  slug: amazon-lex-bots-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The builtins API from Amazon Lex — 2 operation(s) for builtins.
  name: Amazon Lex Builtins API
  phrasing_intents:
  - id: ListBuiltInIntents
    intent: List built-in intents for a locale
    question: What ready-made intents does Amazon Lex offer for a language?
  - id: ListBuiltInSlotTypes
    intent: List built-in slot types for a locale
    question: Which built-in slot types like dates or numbers are available for a language?
  phrasing_ops: 2
  slug: amazon-lex-builtins-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The createuploadurl API from Amazon Lex — 1 operation(s) for createuploadurl.
  name: Amazon Lex Createuploadurl API
  phrasing_intents:
  - id: CreateUploadUrl
    intent: Get an upload URL for a bot import zip
    question: Where do I upload a bot zip archive before importing it into Lex?
  phrasing_ops: 1
  slug: amazon-lex-createuploadurl-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The exports API from Amazon Lex — 2 operation(s) for exports.
  name: Amazon Lex Exports API
  phrasing_intents:
  - id: CreateExport
    intent: Export a bot or locale to a zip archive
    question: How do I export my Lex bot definition as a zip file of JSON?
  - id: ListExports
    intent: List recent bot exports
    question: Which bot exports have I made in the last week?
  - id: DeleteExport
    intent: Delete an export and its files
    question: How do I delete a previous bot export and its S3 files?
  - id: DescribeExport
    intent: Get an export's status and download link
    question: Is my bot export finished, and where do I download it?
  - id: UpdateExport
    intent: Change the password on an export archive
    question: How do I change the password on a bot export zip?
  phrasing_ops: 5
  slug: amazon-lex-exports-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The imports API from Amazon Lex — 2 operation(s) for imports.
  name: Amazon Lex Imports API
  phrasing_intents:
  - id: DeleteImport
    intent: Delete an import and its uploaded file
    question: How do I remove a previous import and the zip file stored for it?
  - id: DescribeImport
    intent: Get an import's status
    question: Did my bot import succeed or fail?
  - id: ListImports
    intent: List recent bot imports
    question: Which bot imports have run in the last seven days?
  - id: StartImport
    intent: Import a bot from an uploaded zip
    question: How do I import a bot, locale or custom vocabulary from a zip I uploaded?
  phrasing_ops: 4
  slug: amazon-lex-imports-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The policy API from Amazon Lex — 3 operation(s) for policy.
  name: Amazon Lex Policy API
  phrasing_intents:
  - id: CreateResourcePolicy
    intent: Attach a new resource policy to a bot
    question: How do I attach a resource policy to a bot that doesn't have one yet?
  - id: DeleteResourcePolicy
    intent: Remove a bot's resource policy
    question: How do I remove the entire resource policy from a bot or alias?
  - id: DescribeResourcePolicy
    intent: Get a bot's resource policy
    question: What resource policy is attached to my bot or bot alias?
  - id: UpdateResourcePolicy
    intent: Replace a bot's resource policy
    question: How do I replace the whole resource policy on a bot alias with a new document?
  - id: CreateResourcePolicyStatement
    intent: Add a statement to a bot's resource policy
    question: Can I grant one principal access to my bot by adding a single policy statement?
  - id: DeleteResourcePolicyStatement
    intent: Remove one statement from a bot's policy
    question: How do I revoke one principal's access by deleting a single policy statement?
  phrasing_ops: 6
  slug: amazon-lex-policy-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The tags API from Amazon Lex — 1 operation(s) for tags.
  name: Amazon Lex Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a bot resource
    question: What tags are on my bot or bot alias?
  - id: TagResource
    intent: Add tags to a bot resource
    question: How do I tag a bot for cost allocation?
  - id: UntagResource
    intent: Remove tags from a bot resource
    question: How do I remove tags from a bot alias?
  phrasing_ops: 3
  slug: amazon-lex-tags-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The testexecutions API from Amazon Lex — 4 operation(s) for testexecutions.
  name: Amazon Lex Testexecutions API
  phrasing_intents:
  - id: DescribeTestExecution
    intent: Get a test run's status
    question: Is my bot test run finished yet?
  - id: ListTestExecutions
    intent: List test set runs
    question: Which test runs have been executed against my bots?
  - id: GetTestExecutionArtifactsUrl
    intent: Get a download link for test run results
    question: Where can I download the full result files from a bot test run?
  - id: ListTestExecutionResultItems
    intent: List a test run's result items
    question: Which test cases passed or failed in my bot test run?
  phrasing_ops: 4
  slug: amazon-lex-testexecutions-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The testsetdiscrepancy API from Amazon Lex — 1 operation(s) for testsetdiscrepancy.
  name: Amazon Lex Testsetdiscrepancy API
  phrasing_intents:
  - id: DescribeTestSetDiscrepancyReport
    intent: Get a test set discrepancy report
    question: What differences did the discrepancy report find between my test set and bot?
  phrasing_ops: 1
  slug: amazon-lex-testsetdiscrepancy-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The testsetgenerations API from Amazon Lex — 2 operation(s) for testsetgenerations.
  name: Amazon Lex Testsetgenerations API
  phrasing_intents:
  - id: DescribeTestSetGeneration
    intent: Check a test set generation job
    question: Has my test set generation job finished?
  - id: StartTestSetGeneration
    intent: Generate a test set from conversation logs
    question: Can I build a bot test set automatically from existing conversation logs?
  phrasing_ops: 2
  slug: amazon-lex-testsetgenerations-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The testsets API from Amazon Lex — 5 operation(s) for testsets.
  name: Amazon Lex Testsets API
  phrasing_intents:
  - id: DeleteTestSet
    intent: Delete a test set
    question: How do I delete a test set I no longer need?
  - id: DescribeTestSet
    intent: Get a test set's details
    question: What's in a particular test set and what's its status?
  - id: UpdateTestSet
    intent: Rename or redescribe a test set
    question: How do I rename a test set I already have?
  - id: ListTestSets
    intent: List my bot test sets
    question: Which test sets have I created for testing my Lex bots?
  - id: CreateTestSetDiscrepancyReport
    intent: Compare a test set against a bot
    question: How do I find which intents and slots in a test set don't exist in my bot?
  - id: StartTestExecution
    intent: Run a test set against a bot
    question: How do I run a test set against my bot alias to check its accuracy?
  - id: ListTestSetRecords
    intent: List the records in a test set
    question: What conversations and turns are stored inside a test set?
  phrasing_ops: 7
  slug: amazon-lex-testsets-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Lex Aliases API from Amazon Lex — 2 operation(s) for lex aliases.
  name: Amazon Lex Lex Aliases API
  phrasing_intents:
  - id: DeleteBotAlias
    intent: Delete a bot alias
    question: How do I remove an alias from a bot?
  - id: GetBotAlias
    intent: Get a bot alias
    question: Which bot version does a given alias point to?
  - id: PutBotAlias
    intent: Create or replace a bot alias
    question: How do I point an alias at a specific version of a bot?
  - id: GetBotAliases
    intent: List a bot's aliases
    question: What aliases exist for my bot?
  phrasing_ops: 4
  slug: amazon-lex-aliases-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Lex Channels API from Amazon Lex — 2 operation(s) for lex channels.
  name: Amazon Lex Lex Channels API
  phrasing_intents:
  - id: DeleteBotChannelAssociation
    intent: Disconnect a bot from a channel
    question: How do I stop a bot from messaging on a channel?
  - id: GetBotChannelAssociation
    intent: Get one bot-channel association
    question: How do I look up a single channel a bot is connected to?
  - id: GetBotChannelAssociations
    intent: List a bot's channel associations
    question: Which messaging platforms is my bot connected to?
  phrasing_ops: 3
  slug: amazon-lex-channels-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Lex Migrations API from Amazon Lex — 2 operation(s) for lex migrations.
  name: Amazon Lex Lex Migrations API
  phrasing_intents:
  - id: GetMigration
    intent: Get a Lex V1 to V2 migration
    question: Has my bot migration from Lex V1 to V2 finished?
  - id: GetMigrations
    intent: List Lex V1 to V2 migrations
    question: Which bots have I migrated from Lex V1 to V2?
  - id: StartMigration
    intent: Migrate a Lex V1 bot to V2
    question: How do I move my old Lex V1 bot to Lex V2?
  phrasing_ops: 3
  slug: amazon-lex-migrations-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Lex Operations API from Amazon Lex — 6 operation(s) for lex operations.
  name: Amazon Lex Lex Operations API
  phrasing_intents:
  - id: GetIntents
    intent: List intents
    question: Which intents are in my bot?
  - id: GetSlotTypes
    intent: List slot types
    question: What slot types have I defined?
  - id: GetUtterancesView
    intent: View bot utterances
    question: Which utterances has my bot failed to recognize?
  - id: PostText
    intent: Send text input to a bot
    question: How do I send a text message to my bot at runtime?
  - id: DeleteSlotTypeVersion
    intent: Delete a slot type version
    question: Can I delete an older version of a slot type?
  - id: PostContent
    intent: Send text or audio from a user to a Lex bot
    question: How do I send a user's text or audio input to a Lex bot through the runtime API?
  phrasing_ops: 6
  slug: amazon-lex-operations-api
- baseURL: https://models-v2-lex.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Lex Versions API from Amazon Lex — 9 operation(s) for lex versions.
  name: Amazon Lex Lex Versions API
  phrasing_intents:
  - id: CreateBotVersion
    intent: Create a new version of a bot
    question: How do I publish a new numbered version of my bot?
  - id: GetBotVersions
    intent: List a bot's versions
    question: What versions exist for my Lex bot?
  - id: CreateIntentVersion
    intent: Create a new version of an intent
    question: How do I publish a new numbered version of an intent?
  - id: GetIntentVersions
    intent: List an intent's versions
    question: Which versions of an intent exist?
  - id: CreateSlotTypeVersion
    intent: Create a new version of a slot type
    question: How do I publish a new numbered version of a slot type?
  - id: GetSlotTypeVersions
    intent: List a slot type's versions
    question: What versions exist for a slot type?
  - id: DeleteBotVersion
    intent: Delete a bot version
    question: How do I delete a numbered version of a bot?
  - id: DeleteIntentVersion
    intent: Delete an intent version
    question: How do I delete a numbered version of an intent?
  phrasing_ops: 15
  slug: amazon-lex-versions-api
artifact_total: 85
collections:
- collection_type: postman
  name: Amazon Lex Bots API
  slug: postman-amazon-lex-bots-api
- collection_type: open
  name: Amazon Lex Bots API
  slug: open-amazon-lex-bots-api
- collection_type: open
  name: Amazon Lex API
  slug: open-amazon-lex
- collection_type: open
  name: Amazon Lex API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/amazon-lex/rules/amazon-lex-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lex-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/rules/amazon-lex-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lex-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/rules/amazon-lex-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-lex-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/vocabulary/amazon-lex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-lex-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amazon-lex/hosts/amazon-lex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-lex-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-lex/vendors/amazon-lex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-lex-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: commercial
  href: https://artifacts.apis.io/amazon-lex/finops/amazon-lex-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-lex-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-lex/capabilities/amazon-lex-capability-edges.yml
  title: Amazon Lex Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-lex-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-lex/overlays/amazon-lex-models-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-lex-models-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amazon-lex/overlays/amazon-lex-runtime-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-lex-runtime-v2-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-lex/overview
- group: agent
  href: https://artifacts.apis.io/amazon-lex/agentic-access/amazon-lex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-lex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lex/security/amazon-lex-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-lex-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lex/security/amazon-lex-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-lex-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lex/security/amazon-lex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-lex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lex/authentication/amazon-lex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-lex-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/lex/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/lex/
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
  url: https://console.aws.amazon.com/lexv2/home
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: other
  title: ''
  type: knowledge-center
  url: https://repost.aws/knowledge-center
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AmazonWebServices
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/amazon-lex
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-lex/rules/amazon-lex-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-lex-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/vocabulary/amazon-lex-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-lex-vocabulary.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/lex/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/lexv2/latest/APIReference/Welcome.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/lexv2/latest/dg/getting-started.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/lex/pricing/
- group: other
  href: https://artifacts.apis.io/amazon-lex/smithy/amazon-lex-models-v2-2020-08-07.json
  title: AWS-published Smithy 2.0 service models (Model Building V2 + Runtime V2)
  type: Smithy
  url: smithy/amazon-lex-models-v2-2020-08-07.json
- group: build
  href: https://artifacts.apis.io/amazon-lex/packages/amazon-lex-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-lex-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-lex/packages/amazon-lex-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-lex-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-lex/cli/amazon-lex-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-lex-cli.yml
- group: agent
  href: https://artifacts.apis.io/amazon-lex/well-known/amazon-lex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-lex-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-lex/well-known/amazon-lex-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-lex-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-lex/mcp/amazon-lex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-lex-mcp.yml
- group: build
  href: https://artifacts.apis.io/amazon-lex/mcp/amazon-lex-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-lex-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/amazon-lex/llms/amazon-lex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-lex-llms.txt
- group: agent
  href: https://artifacts.apis.io/amazon-lex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/conformance/amazon-lex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-lex-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/errors/amazon-lex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-lex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/lifecycle/amazon-lex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-lex-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.aws.amazon.com/lexv2/latest/dg/migration.html
- group: design
  href: https://artifacts.apis.io/amazon-lex/conventions/amazon-lex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-lex-conventions.yml
- group: operate
  href: https://artifacts.apis.io/amazon-lex/changelog/amazon-lex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-lex-changelog.yml
- group: start
  href: https://artifacts.apis.io/amazon-lex/sandbox/amazon-lex-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amazon-lex-sandbox.yml
- group: design
  href: https://artifacts.apis.io/amazon-lex/data-model/amazon-lex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-lex-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-lex/plans/amazon-lex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-lex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-lex/rate-limits/amazon-lex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-lex-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/amazon-lex/examples/amazon-lex-bot-example.json
  title: ''
  type: Examples
  url: examples/amazon-lex-bot-example.json
- group: commercial
  href: https://artifacts.apis.io/amazon-lex/terms/amazon-lex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-lex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-lex/compliance/amazon-lex-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-lex-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-lex/eligibility/amazon-lex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-lex-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-lex/ai-preferences/amazon-lex-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-lex-ai-preferences.yml
created: '2024-01-15'
description: Amazon Lex is a fully managed artificial intelligence (AI) service with advanced natural language models to design, build, test, and deploy conversational interfaces in applications. It provides the deep learning functionalities of automatic speech recognition (ASR) for converting speech to text, and natural language understanding (NLU) to recognize the intent of the text, enabling you to build applications with highly engaging user experiences and lifelike conversational interactions.
examples:
- key_count: 7
  name: Amazon Lex Bot Example
  slug: amazon-lex-bot-example
- key_count: 7
  name: Amazon Lex Intent Example
  slug: amazon-lex-intent-example
features:
- description: Convert speech to text with high accuracy using the same deep learning technology as Amazon Alexa.
  name: Automatic Speech Recognition
- description: Understand the intent behind user input to build conversational interfaces.
  name: Natural Language Understanding
- description: Deploy bots across web, mobile, messaging channels (Slack, Facebook Messenger, Twilio), and contact centers.
  name: Multi-Channel Deployment
- description: Build intelligent contact center bots with native integration with Amazon Connect.
  name: Amazon Connect Integration
- description: Support multi-turn streaming conversations for complex dialog flows.
  name: Streaming Conversations
- description: Recognize user intents and extract slot values from natural language input.
  name: Intent Recognition
finops:
- has_sources: true
  method: derived
  name: Amazon Lex Finops
  primary_unit: text request
  service_category: ''
  slug: amazon-lex-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Deploy Lex bots in Amazon Connect contact flows for IVR and agent assist.
  name: Amazon Connect
- description: Combine Lex for dialog management with Kendra for intelligent document search.
  name: Amazon Kendra
- description: Use Lambda for fulfillment logic and business rules in bot conversations.
  name: AWS Lambda
- description: Convert bot text responses to natural speech using Amazon Polly TTS.
  name: Amazon Polly
json_schemas:
- name: Bot
  property_count: 7
  slug: amazon-lex-bot
- name: DeleteBotChannelAssociationRequest
  property_count: 3
  slug: amazon-lex-delete-bot-channel-association-request
- name: GetBotAliasRequest
  property_count: 2
  slug: amazon-lex-get-bot-alias-request
- name: GetBotAliasResponse
  property_count: 8
  slug: amazon-lex-get-bot-alias-response
- name: GetBotAliasesRequest
  property_count: 4
  slug: amazon-lex-get-bot-aliases-request
- name: GetBotAliasesResponse
  property_count: 2
  slug: amazon-lex-get-bot-aliases-response
- name: GetBotChannelAssociationRequest
  property_count: 3
  slug: amazon-lex-get-bot-channel-association-request
- name: GetBotChannelAssociationResponse
  property_count: 9
  slug: amazon-lex-get-bot-channel-association-response
- name: GetBotChannelAssociationsRequest
  property_count: 5
  slug: amazon-lex-get-bot-channel-associations-request
- name: GetBotChannelAssociationsResponse
  property_count: 2
  slug: amazon-lex-get-bot-channel-associations-response
- name: GetBotResponse
  property_count: 18
  slug: amazon-lex-get-bot-response
- name: GetIntentsRequest
  property_count: 3
  slug: amazon-lex-get-intents-request
- name: GetMigrationRequest
  property_count: 1
  slug: amazon-lex-get-migration-request
- name: GetMigrationResponse
  property_count: 10
  slug: amazon-lex-get-migration-response
- name: GetMigrationsRequest
  property_count: 6
  slug: amazon-lex-get-migrations-request
- name: GetMigrationsResponse
  property_count: 2
  slug: amazon-lex-get-migrations-response
- name: GetSlotTypesRequest
  property_count: 3
  slug: amazon-lex-get-slot-types-request
- name: Intent
  property_count: 7
  slug: amazon-lex-intent
- name: PostContentRequest
  property_count: 9
  slug: amazon-lex-post-content-request
- name: PostContentResponse
  property_count: 18
  slug: amazon-lex-post-content-response
- name: PostTextRequest
  property_count: 7
  slug: amazon-lex-post-text-request
- name: PostTextResponse
  property_count: 14
  slug: amazon-lex-post-text-response
- name: PutBotAliasRequest
  property_count: 7
  slug: amazon-lex-put-bot-alias-request
- name: PutBotAliasResponse
  property_count: 9
  slug: amazon-lex-put-bot-alias-response
- name: PutBotRequest
  property_count: 16
  slug: amazon-lex-put-bot-request
- name: PutBotResponse
  property_count: 20
  slug: amazon-lex-put-bot-response
- name: PutIntentRequest
  property_count: 16
  slug: amazon-lex-put-intent-request
- name: PutIntentResponse
  property_count: 19
  slug: amazon-lex-put-intent-response
- name: PutSlotTypeRequest
  property_count: 8
  slug: amazon-lex-put-slot-type-request
- name: StartMigrationRequest
  property_count: 5
  slug: amazon-lex-start-migration-request
- name: StartMigrationResponse
  property_count: 8
  slug: amazon-lex-start-migration-response
json_structures:
- name: Amazon Lex Bot Structure
  property_count: 7
  slug: amazon-lex-bot-structure
- name: Amazon Lex Intent Structure
  property_count: 7
  slug: amazon-lex-intent-structure
jsonld:
- class_count: 2
  name: Amazon Lex Context
  property_count: 7
  slug: amazon-lex-context
layout: provider
mcp_servers:
- description: Remote MCP server at aws-mcp.us-east-1.api.aws requiring an API key; 8 tools listed.
  name: Amazon Lex MCP Server
  slug: amazon-lex-mcp-yml
modified: '2026-09-17'
name: Amazon Lex
nav: Providers
network: true
overview: 'Amazon Lex is listed with 16 APIs on the [APIs.io](https://apis.io/) network, including Bots API, Builtins API, Createuploadurl API, and 13 more. Tagged areas include Artificial Intelligence, Conversational AI, Chatbots, Natural Language Processing, and Speech.


  The Amazon Lex catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Lex''s developer surface includes authentication, developer portal, documentation, support, engineering blog, developer console, signup flow, and 59 more developer resources.'
plans:
- name: Amazon Lex Plans Pricing
  plan_count: 6
  slug: amazon-lex-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 24
  name: Amazon Lex Rate Limits
  slug: amazon-lex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Lex — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 2
  slug: amazon-lex-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Amazon Lex API Rules
  rule_count: 60
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 3
  slug: amazon-lex-rules
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Amazon Lex API Rules
  rule_count: 24
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 14
  slug: amazon-lex-spectral-rules
score:
  band: exemplar
  composite: 82.7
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
    base: 79.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 82.68
  coverage:
    artifact_dirs: 48
    catalog_earned: 90.0
    catalog_earned_first_party: 24.0
    catalog_gap: 25.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 45.5
    contract_quality: 84.1
    developer_ergonomics: 82.0
    discoverability: 81.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 82.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/amazon-lex/amazon-lex-2026-06-20T171723.png
security:
- kind: authentication
  name: Amazon Lex Authentication
  slug: amazon-lex-authentication
  summary_line: sigv4 · 1 scheme
- kind: domain-security
  name: Amazon Lex Domain Security
  slug: amazon-lex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Lex Vulnerability Disclosure
  slug: amazon-lex-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Lex Trust Center
  slug: amazon-lex-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: build-and-ship-an-amazon-lex-v2-bot
  slug: amazon-lex-build-and-ship-a-bot
  url: https://artifacts.apis.io/amazon-lex/skills/amazon-lex-build-and-ship-a-bot.md
- name: converse-with-an-amazon-lex-v2-bot
  slug: amazon-lex-converse-with-a-bot
  url: https://artifacts.apis.io/amazon-lex/skills/amazon-lex-converse-with-a-bot.md
- name: snapshot-an-amazon-lex-bot-before-you-destroy-anything
  slug: amazon-lex-snapshot-before-you-destroy
  url: https://artifacts.apis.io/amazon-lex/skills/amazon-lex-snapshot-before-you-destroy.md
slug: amazon-lex
tags:
- Artificial Intelligence
- Conversational AI
- Chatbots
- Natural Language Processing
- Speech
- Voice
- Contact Center
- Customer Service
- Amazon Web Services
use_cases:
- description: Build self-service chatbots for customer support and FAQ handling.
  name: Customer Service Chatbot
- description: Automate contact center interactions with intelligent IVR and agent assist.
  name: Contact Center Automation
- description: Create employee-facing bots for IT help desk and HR self-service.
  name: Internal Help Desk
- description: Build shopping assistants that understand natural language product queries.
  name: E-Commerce Assistant
website: https://aws.amazon.com/lex/
---
