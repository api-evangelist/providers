---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 1
  name: Aider Agentic Access
  operation_count: 40
  slug: aider-agentic-access
  summary_line: 40 operations · 32 acting · 1 human-in-the-loop
api_count: 15
apis:
- description: Aider exposes a Python module entrypoint (`python -m aider`) and an importable package (`aider.main.main`) so Aider can be embedded in Python scripts, CI workflows, and other agents. The same flags an
  name: Aider Python Module
  slug: python-module
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Commands That Manage the Chat Session and History.
  name: Aider Chat API
  slug: aider-chat-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Commands That Drive Code Edits and Diffs.
  name: Aider Editing API
  slug: aider-editing-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Commands That Manage Files in the Chat Session.
  name: Aider Files API
  slug: aider-files-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Commands That Wrap Git Operations.
  name: Aider Git API
  slug: aider-git-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Launch-Time Configuration via Flags, YAML, and Environment Variables.
  name: Aider Launch API
  slug: aider-launch-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Repository-Map Inspection.
  name: Aider Map API
  slug: aider-map-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Commands That Switch or Query LLM Models.
  name: Aider Models API
  slug: aider-models-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Chat Modes (Code, Architect, Ask, Help, Context).
  name: Aider Modes API
  slug: aider-modes-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Commands That Run Linters and Tests.
  name: Aider Quality API
  slug: aider-quality-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Session Lifecycle Commands.
  name: Aider Session API
  slug: aider-session-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Settings, Tokens, and Reasoning Controls.
  name: Aider Settings API
  slug: aider-settings-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Voice-to-Code Input.
  name: Aider Voice API
  slug: aider-voice-api
- baseURL: cli://aider
  baseurl_source: spec
  description: Aider Commands That Pull in Web Content.
  name: Aider Web API
  slug: aider-web-api
- baseURL: https://github.com/Aider-AI/aider
  baseurl_source: declared
  description: Aider Commands That Move Data In and Out of the Session.
  name: Aider I/O API
  slug: aider-i-o-api
artifact_total: 146
collections:
- collection_type: open
  name: Aider CLI Chat API
  slug: open-aider-chat-api
- collection_type: open
  name: Aider CLI
  slug: open-aider-cli
- collection_type: open
  name: Aider CLI Chat Editing API
  slug: open-aider-editing-api
- collection_type: open
  name: Aider CLI Chat Files API
  slug: open-aider-files-api
- collection_type: open
  name: Aider CLI Chat Git API
  slug: open-aider-git-api
- collection_type: open
  name: Aider CLI Chat IO API
  slug: open-aider-io-api
- collection_type: open
  name: Aider CLI Chat Launch API
  slug: open-aider-launch-api
- collection_type: open
  name: Aider CLI Chat Map API
  slug: open-aider-map-api
- collection_type: open
  name: Aider CLI Chat Models API
  slug: open-aider-models-api
- collection_type: open
  name: Aider CLI Chat Modes API
  slug: open-aider-modes-api
- collection_type: open
  name: Aider CLI Chat Quality API
  slug: open-aider-quality-api
- collection_type: open
  name: Aider CLI Chat Session API
  slug: open-aider-session-api
- collection_type: open
  name: Aider CLI Chat Settings API
  slug: open-aider-settings-api
- collection_type: open
  name: Aider CLI Chat Voice API
  slug: open-aider-voice-api
- collection_type: open
  name: Aider CLI Chat Web API
  slug: open-aider-web-api
common:
- group: agent
  href: https://artifacts.apis.io/aider/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aider/rules/aider-rules.yml
  title: ''
  type: Spectral
  url: rules/aider-rules.yml
- group: design
  href: https://artifacts.apis.io/aider/rules/aider-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/aider-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/aider/json-ld/aider-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aider-context.jsonld
- group: design
  href: https://artifacts.apis.io/aider/data-model/aider-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aider-data-model.yml
- group: design
  href: https://artifacts.apis.io/aider/errors/aider-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aider-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aider/conformance/aider-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aider-conformance.yml
- group: other
  href: https://artifacts.apis.io/aider/hosts/aider-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aider-hosts.yml
- group: other
  href: https://artifacts.apis.io/aider/vendors/aider-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aider-vendors.yml
- group: build
  href: https://artifacts.apis.io/aider/packages/aider-packages.yml
  title: ''
  type: SDKs
  url: packages/aider-packages.yml
- group: build
  href: https://artifacts.apis.io/aider/packages/aider-packages.yml
  title: ''
  type: Packages
  url: packages/aider-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aider.chat/docs/legal/privacy.html
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Aider-AI/aider/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/Aider-AI/aider/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/aider/agentic-access/aider-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aider-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aider/security/aider-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aider-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aider/authentication/aider-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aider-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://aider.chat/
- group: docs
  title: ''
  type: Documentation
  url: https://aider.chat/docs/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Aider-AI/aider
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Aider-AI
- group: operate
  title: ''
  type: Issues
  url: https://github.com/Aider-AI/aider/issues
- group: other
  title: ''
  type: PyPI
  url: https://pypi.org/project/aider-chat/
- group: other
  title: ''
  type: Installation
  url: https://aider.chat/docs/install.html
- group: docs
  title: ''
  type: UsageGuide
  url: https://aider.chat/docs/usage.html
- group: other
  title: ''
  type: Configuration
  url: https://aider.chat/docs/config.html
- group: operate
  title: ''
  type: SupportedModels
  url: https://aider.chat/docs/llms.html
- group: other
  title: ''
  type: Leaderboard
  url: https://aider.chat/docs/leaderboards/
- group: company
  title: ''
  type: Blog
  url: https://aider.chat/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://aider.chat/HISTORY.html
- group: commercial
  title: ''
  type: License
  url: https://github.com/Aider-AI/aider/blob/main/LICENSE.txt
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/Tv2uQnR88V
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/paulgauthier
- group: design
  title: ''
  type: Conventions
  url: https://github.com/Aider-AI/conventions
- group: other
  title: ''
  type: Benchmarks
  url: https://github.com/Aider-AI/polyglot-benchmark
- group: build
  title: aider-install Bootstrapper
  type: Tools
  url: https://github.com/Aider-AI/aider-install
- group: build
  title: grep-ast Repository Map Helper
  type: Tools
  url: https://github.com/Aider-AI/grep-ast
- group: build
  title: Polyglot Benchmark Suite
  type: Tools
  url: https://github.com/Aider-AI/polyglot-benchmark
- group: build
  title: Refactor Benchmark Suite
  type: Tools
  url: https://github.com/Aider-AI/refactor-benchmark
- group: build
  title: SWE-Bench Harness
  type: Tools
  url: https://github.com/Aider-AI/aider-swe-bench
- group: build
  title: MCP Server (Community — disler/aider-mcp-server)
  type: Tools
  url: https://github.com/disler/aider-mcp-server
- group: build
  title: MCP Server (Community — sengokudaikon/aider-mcp-server)
  type: Tools
  url: https://github.com/sengokudaikon/aider-mcp-server
- group: build
  title: MCP Package Manager for Aider (mcpm-aider)
  type: Tools
  url: https://github.com/lutzleonhardt/mcpm-aider
- group: build
  title: NeoVim Plugin (aider.nvim)
  type: Integrations
  url: https://github.com/joshuavial/aider.nvim
- group: design
  href: https://artifacts.apis.io/aider/rules/aider-rules.yml
  title: ''
  type: Rules
  url: rules/aider-rules.yml
- group: design
  href: https://artifacts.apis.io/aider/vocabulary/aider-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aider-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/aider/rate-limits/aider-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aider-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/aider/json-ld/aider-cli-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aider-cli-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/aider/terms/aider-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aider-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/aider/data-license/aider-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aider-data-license.yml
created: '2026-05-08'
description: 'Aider is an open-source, terminal-based AI pair programmer that edits code directly inside a developer''s local Git repository. Written in Python and distributed via PyPI under the Apache 2.0 license, Aider is a BYO-LLM tool: the user supplies API keys for hosted models (Anthropic Claude, OpenAI, DeepSeek, Google Gemini, OpenRouter, Mistral, xAI, GROQ, Cohere, GitHub Copilot, Azure OpenAI, Amazon Bedrock, Vertex AI) or points it at local models running through Ollama, LM Studio, or any OpenAI-compatible endpoint. Distinguishing capabilities include a repository-wide codebase map that lets the model reason about files it has not been shown, multi-file architectural edits with diff-based patching, automatic Git commits with conventional commit messages, a lint/test/repair loop, image and URL context, voice-to-code, and an IDE bridge via `--watch-files` that picks up `AI!` / `AI?` comments written from any editor. Aider supports 100+ programming languages via tree-sitter, publishes
  a public LLM coding leaderboard (the polyglot benchmark across C++, Go, Java, JavaScript, Python, Rust), and has accumulated 45K+ GitHub stars with 4.5K+ forks. The product surface is a rich CLI (40+ in-chat slash commands across four chat modes: code, architect, ask, help) plus a Python module entrypoint (`python -m aider`); there is no hosted SaaS, no Aider-operated REST API, and no app-level rate-limiting or billing — all model inference is delegated to the user''s chosen provider, and any pricing, rate limits, and FinOps surface live with that provider.'
examples:
- key_count: 2
  name: Aider Cli Add Files Request Example
  slug: aider-cli-add-files-request-example
- key_count: 1
  name: Aider Cli Ask Request Example
  slug: aider-cli-ask-request-example
- key_count: 2
  name: Aider Cli Ask Response Example
  slug: aider-cli-ask-response-example
- key_count: 1
  name: Aider Cli Chat Mode Request Example
  slug: aider-cli-chat-mode-request-example
- key_count: 1
  name: Aider Cli Commit Request Example
  slug: aider-cli-commit-request-example
- key_count: 2
  name: Aider Cli Commit Result Example
  slug: aider-cli-commit-result-example
- key_count: 2
  name: Aider Cli Diff Result Example
  slug: aider-cli-diff-result-example
- key_count: 1
  name: Aider Cli Drop Files Request Example
  slug: aider-cli-drop-files-request-example
- key_count: 3
  name: Aider Cli Edit Request Example
  slug: aider-cli-edit-request-example
- key_count: 5
  name: Aider Cli Edit Result Example
  slug: aider-cli-edit-result-example
- key_count: 2
  name: Aider Cli File Listing Example
  slug: aider-cli-file-listing-example
- key_count: 1
  name: Aider Cli File Path Request Example
  slug: aider-cli-file-path-request-example
- key_count: 22
  name: Aider Cli Launch Config Example
  slug: aider-cli-launch-config-example
- key_count: 1
  name: Aider Cli Lint Request Example
  slug: aider-cli-lint-request-example
- key_count: 1
  name: Aider Cli Model Catalog Example
  slug: aider-cli-model-catalog-example
- key_count: 1
  name: Aider Cli Model Selection Example
  slug: aider-cli-model-selection-example
- key_count: 1
  name: Aider Cli Reasoning Effort Request Example
  slug: aider-cli-reasoning-effort-request-example
- key_count: 2
  name: Aider Cli Repository Map Example
  slug: aider-cli-repository-map-example
- key_count: 10
  name: Aider Cli Settings Snapshot Example
  slug: aider-cli-settings-snapshot-example
- key_count: 2
  name: Aider Cli Shell Request Example
  slug: aider-cli-shell-request-example
- key_count: 3
  name: Aider Cli Shell Result Example
  slug: aider-cli-shell-result-example
- key_count: 1
  name: Aider Cli Thinking Tokens Request Example
  slug: aider-cli-thinking-tokens-request-example
- key_count: 4
  name: Aider Cli Token Usage Example
  slug: aider-cli-token-usage-example
- key_count: 2
  name: Aider Cli Voice Transcript Example
  slug: aider-cli-voice-transcript-example
- key_count: 1
  name: Aider Cli Web Fetch Request Example
  slug: aider-cli-web-fetch-request-example
- key_count: 2
  name: Aider Cli Web Fetch Result Example
  slug: aider-cli-web-fetch-result-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aider.png
json_schemas:
- name: AddFilesRequest
  property_count: 2
  slug: aider-add-files-request
- name: AskRequest
  property_count: 1
  slug: aider-ask-request
- name: AskResponse
  property_count: 2
  slug: aider-ask-response
- name: ChatModeRequest
  property_count: 1
  slug: aider-chat-mode-request
- name: AddFilesRequest
  property_count: 2
  slug: aider-cli-add-files-request
- name: AskRequest
  property_count: 1
  slug: aider-cli-ask-request
- name: AskResponse
  property_count: 2
  slug: aider-cli-ask-response
- name: ChatModeRequest
  property_count: 1
  slug: aider-cli-chat-mode-request
- name: CommitRequest
  property_count: 1
  slug: aider-cli-commit-request
- name: CommitResult
  property_count: 2
  slug: aider-cli-commit-result
- name: DiffResult
  property_count: 2
  slug: aider-cli-diff-result
- name: DropFilesRequest
  property_count: 1
  slug: aider-cli-drop-files-request
- name: EditRequest
  property_count: 3
  slug: aider-cli-edit-request
- name: EditResult
  property_count: 5
  slug: aider-cli-edit-result
- name: FileListing
  property_count: 2
  slug: aider-cli-file-listing
- name: FilePathRequest
  property_count: 1
  slug: aider-cli-file-path-request
- name: LaunchConfig
  property_count: 22
  slug: aider-cli-launch-config
- name: LintRequest
  property_count: 1
  slug: aider-cli-lint-request
- name: ModelCatalog
  property_count: 1
  slug: aider-cli-model-catalog
- name: ModelSelection
  property_count: 1
  slug: aider-cli-model-selection
- name: ReasoningEffortRequest
  property_count: 1
  slug: aider-cli-reasoning-effort-request
- name: RepositoryMap
  property_count: 2
  slug: aider-cli-repository-map
- name: SettingsSnapshot
  property_count: 10
  slug: aider-cli-settings-snapshot
- name: ShellRequest
  property_count: 2
  slug: aider-cli-shell-request
- name: ShellResult
  property_count: 3
  slug: aider-cli-shell-result
- name: ThinkingTokensRequest
  property_count: 1
  slug: aider-cli-thinking-tokens-request
- name: TokenUsage
  property_count: 4
  slug: aider-cli-token-usage
- name: VoiceTranscript
  property_count: 2
  slug: aider-cli-voice-transcript
- name: WebFetchRequest
  property_count: 1
  slug: aider-cli-web-fetch-request
- name: WebFetchResult
  property_count: 2
  slug: aider-cli-web-fetch-result
- name: CommandResult
  property_count: 2
  slug: aider-command-result
- name: CommitRequest
  property_count: 1
  slug: aider-commit-request
- name: CommitResult
  property_count: 2
  slug: aider-commit-result
- name: DiffResult
  property_count: 2
  slug: aider-diff-result
- name: DropFilesRequest
  property_count: 1
  slug: aider-drop-files-request
- name: EditRequest
  property_count: 3
  slug: aider-edit-request
- name: EditResult
  property_count: 5
  slug: aider-edit-result
- name: FileListing
  property_count: 2
  slug: aider-file-listing
- name: FilePathRequest
  property_count: 1
  slug: aider-file-path-request
- name: LaunchConfig
  property_count: 22
  slug: aider-launch-config
- name: LintRequest
  property_count: 1
  slug: aider-lint-request
- name: ModelCatalog
  property_count: 1
  slug: aider-model-catalog
- name: ModelSelection
  property_count: 1
  slug: aider-model-selection
- name: ReasoningEffortRequest
  property_count: 1
  slug: aider-reasoning-effort-request
- name: RepositoryMap
  property_count: 2
  slug: aider-repository-map
- name: SettingsSnapshot
  property_count: 10
  slug: aider-settings-snapshot
- name: ShellRequest
  property_count: 2
  slug: aider-shell-request
- name: ShellResult
  property_count: 3
  slug: aider-shell-result
- name: ThinkingTokensRequest
  property_count: 1
  slug: aider-thinking-tokens-request
- name: TokenUsage
  property_count: 4
  slug: aider-token-usage
- name: VoiceTranscript
  property_count: 2
  slug: aider-voice-transcript
- name: WebFetchRequest
  property_count: 1
  slug: aider-web-fetch-request
- name: WebFetchResult
  property_count: 2
  slug: aider-web-fetch-result
json_structures:
- name: Aider Cli Add Files Request Structure
  property_count: 2
  slug: aider-cli-add-files-request-structure
- name: Aider Cli Ask Request Structure
  property_count: 1
  slug: aider-cli-ask-request-structure
- name: Aider Cli Ask Response Structure
  property_count: 2
  slug: aider-cli-ask-response-structure
- name: Aider Cli Chat Mode Request Structure
  property_count: 1
  slug: aider-cli-chat-mode-request-structure
- name: Aider Cli Commit Request Structure
  property_count: 1
  slug: aider-cli-commit-request-structure
- name: Aider Cli Commit Result Structure
  property_count: 2
  slug: aider-cli-commit-result-structure
- name: Aider Cli Diff Result Structure
  property_count: 2
  slug: aider-cli-diff-result-structure
- name: Aider Cli Drop Files Request Structure
  property_count: 1
  slug: aider-cli-drop-files-request-structure
- name: Aider Cli Edit Request Structure
  property_count: 3
  slug: aider-cli-edit-request-structure
- name: Aider Cli Edit Result Structure
  property_count: 5
  slug: aider-cli-edit-result-structure
- name: Aider Cli File Listing Structure
  property_count: 2
  slug: aider-cli-file-listing-structure
- name: Aider Cli File Path Request Structure
  property_count: 1
  slug: aider-cli-file-path-request-structure
- name: Aider Cli Launch Config Structure
  property_count: 22
  slug: aider-cli-launch-config-structure
- name: Aider Cli Lint Request Structure
  property_count: 1
  slug: aider-cli-lint-request-structure
- name: Aider Cli Model Catalog Structure
  property_count: 1
  slug: aider-cli-model-catalog-structure
- name: Aider Cli Model Selection Structure
  property_count: 1
  slug: aider-cli-model-selection-structure
- name: Aider Cli Reasoning Effort Request Structure
  property_count: 1
  slug: aider-cli-reasoning-effort-request-structure
- name: Aider Cli Repository Map Structure
  property_count: 2
  slug: aider-cli-repository-map-structure
- name: Aider Cli Settings Snapshot Structure
  property_count: 10
  slug: aider-cli-settings-snapshot-structure
- name: Aider Cli Shell Request Structure
  property_count: 2
  slug: aider-cli-shell-request-structure
- name: Aider Cli Shell Result Structure
  property_count: 3
  slug: aider-cli-shell-result-structure
- name: Aider Cli Thinking Tokens Request Structure
  property_count: 1
  slug: aider-cli-thinking-tokens-request-structure
- name: Aider Cli Token Usage Structure
  property_count: 4
  slug: aider-cli-token-usage-structure
- name: Aider Cli Voice Transcript Structure
  property_count: 2
  slug: aider-cli-voice-transcript-structure
- name: Aider Cli Web Fetch Request Structure
  property_count: 1
  slug: aider-cli-web-fetch-request-structure
- name: Aider Cli Web Fetch Result Structure
  property_count: 2
  slug: aider-cli-web-fetch-result-structure
jsonld:
- class_count: 26
  name: Aider Cli Context
  property_count: 63
  slug: aider-cli-context
- class_count: 28
  name: Aider Context
  property_count: 60
  slug: aider-context
layout: provider
modified: '2026-05-30'
name: Aider
nav: Providers
network: true
overview: 'Aider is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Chat API, Editing API, Files API, and 12 more. Tagged areas include Artificial Intelligence, AI Pair Programming, Developer Tools, CLI, and Command Line.


  The Aider catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Aider''s developer surface includes authentication, documentation, GitHub presence, engineering blog, changelog, tooling, and 44 more developer resources.'
random_paper: 37
rate_limits:
- limit_count: 4
  name: Aider Rate Limits
  slug: aider-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Aider — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: aider-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Aider API Rules
  rule_count: 38
  severity_counts:
    error: 19
    hint: 0
    info: 4
    warn: 15
  slug: aider-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    - against: base
      contribution: 1.75
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.35
  coverage:
    artifact_dirs: 31
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 31.8
    contract_quality: 31.1
    developer_ergonomics: 41.2
    discoverability: 62.5
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 14
      marker_coverage: 93.3
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aider/aider-2026-06-20T170838.png
security:
- kind: authentication
  name: Aider Authentication
  slug: aider-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Aider Domain Security
  slug: aider-domain-security
  summary_line: TLSv1.3 · DNSSEC
skill_count: 3
skills:
- name: aider-editing
  slug: aider-editing
  url: https://artifacts.apis.io/aider/skills/aider-editing.md
- name: aider-reset-chat
  slug: aider-reset-chat
  url: https://artifacts.apis.io/aider/skills/aider-reset-chat.md
- name: aider-switch-models
  slug: aider-switch-models
  url: https://artifacts.apis.io/aider/skills/aider-switch-models.md
slug: aider
tags:
- Artificial Intelligence
- AI Pair Programming
- Developer Tools
- CLI
- Command Line
- Coding Assistant
- Code Generation
- Open Source
- Python
- Apache 2.0
- LLM
- Version Control
- BYO-LLM
- Terminal
- Polyglot
- Tree-sitter
- Repository Map
- Pair Programming
website: https://aider.chat/
---
