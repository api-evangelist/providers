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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Continue Agentic Access
  operation_count: 8
  slug: continue-dev-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 3
apis:
- description: Open-source IDE plugins shipping for VS Code and JetBrains. Provide chat, edit, apply, autocomplete, and agent modes. Bring your own LLM (Anthropic, OpenAI, Mistral, OpenRouter, Ollama) or use the Con
  name: Continue IDE Extensions
  slug: ide-extensions
- description: 'Open-source command-line interface powering Continue''s source-controlled AI checks. Checks are markdown files in .continue/checks/ that run as full AI agents against pull requests and surface results '
  name: Continue CLI
  slug: continue-cli
- description: Hosted registry where teams publish and share assistants, blocks (models, rules, prompts, docs, MCP servers, context providers), and policy. Powers the Continue Hub IDE API and is the primary commerci
  name: Continue Hub
  slug: continue-hub
- description: Observability surface for tracking check outcomes, agent runs, and adoption metrics across an organization's repositories. Part of the Team and Company tiers.
  name: Continue Mission Control
  slug: mission-control
- baseURL: https://api.continue.dev
  baseurl_source: declared
  description: The Ide API from Continue — 8 operation(s) for ide.
  name: Continue Ide API
  phrasing_intents:
  - id: listAssistants
    intent: List IDE assistants with full configs
    question: Which AI assistants are available to me in the IDE?
  - id: getAssistant
    intent: Get one IDE assistant by slug
    question: How do I fetch a single assistant's configuration by its owner and package slug?
  - id: getFreeTrialStatus
    intent: Check my IDE free trial status
    question: Am I still on the free trial for chat and autocomplete?
  - id: getModelsAddOnCheckoutUrl
    intent: Get a checkout link for the models add-on
    question: How do I buy the models add-on for my IDE?
  - id: getPolicy
    intent: Get the organization's IDE policy
    question: What policy is configured for my organization?
  - id: syncSecrets
    intent: Resolve and sync IDE secrets
    question: How do I resolve my IDE secrets by name?
  - id: listAssistantFullSlugs
    intent: List full assistant slugs (disabled)
    question: Is the full assistant slug list still available?
  - id: listOrganizations
    intent: List organizations I belong to
    question: Which organizations is my IDE account a member of?
  phrasing_ops: 8
  slug: continue-dev-ide-api
artifact_total: 68
collections:
- collection_type: postman
  name: Continue Hub Ide API
  slug: postman-continue-dev-ide-api
- collection_type: open
  name: Continue Hub IDE API
  slug: open-continue-dev-hub-ide-api
- collection_type: open
  name: Continue Hub Ide API
  slug: open-continue-dev-ide-api
common:
- group: design
  href: https://artifacts.apis.io/continue-dev/rules/continue-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/continue-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/continue-dev/rules/continue-dev-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/continue-dev-jsonschema-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/continue-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/continue-dev/cli/continue-dev-cli.yml
  title: ''
  type: CLI
  url: cli/continue-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/continue-dev/errors/continue-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/continue-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/continue-dev/conformance/continue-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/continue-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/continue-dev/hosts/continue-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/continue-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/continue-dev/integrations/continue-dev-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/continue-dev-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/continue-dev/vendors/continue-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/continue-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/continue-dev/packages/continue-dev-packages.yml
  title: ''
  type: Packages
  url: packages/continue-dev-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.continue.dev/reference
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/continuedev/continue/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/continuedev/continue/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/continuedev/continue/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/continuedev/continue/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/continuedev/continue/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/continue/overview
- group: agent
  href: https://artifacts.apis.io/continue-dev/agentic-access/continue-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/continue-dev-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/continue-dev/security/continue-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/continue-dev-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/continue-dev/authentication/continue-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/continue-dev-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.continue.dev/
- group: start
  title: ''
  type: Portal
  url: https://www.continue.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.continue.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/continuedev
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/continuedev/continue
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/continuedev
- group: company
  title: ''
  type: Blog
  url: https://blog.continue.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.continue.dev/
- group: other
  title: ''
  type: Hub
  url: https://hub.continue.dev/
- group: commercial
  title: Apache 2.0
  type: License
  url: https://github.com/continuedev/continue/blob/main/LICENSE
- group: build
  title: TypeScript SDK (continue-sdk)
  type: SDKs
  url: https://github.com/continuedev/continue/tree/main/packages/continue-sdk/typescript
- group: build
  title: Python SDK (continue-sdk)
  type: SDKs
  url: https://github.com/continuedev/continue/tree/main/packages/continue-sdk/python
- group: build
  title: Instinct (open Next Edit model)
  type: Tools
  url: https://github.com/continuedev/instinct
- group: build
  title: Continue checks library
  type: CodeExamples
  url: https://github.com/continuedev/checks
- group: design
  href: https://artifacts.apis.io/continue-dev/rules/continue-dev-rules.yml
  title: ''
  type: SpectralRules
  url: rules/continue-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/continue-dev/vocabulary/continue-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/continue-dev-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/continue-dev/plans/continue-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/continue-dev-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/continue-dev/rate-limits/continue-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/continue-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/continue-dev/finops/continue-dev-finops.yml
  title: ''
  type: FinOps
  url: finops/continue-dev-finops.yml
- group: commercial
  href: https://artifacts.apis.io/continue-dev/terms/continue-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/continue-dev-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/continue-dev/data-license/continue-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/continue-dev-data-license.yml
created: '2026-05-08'
description: Continue is the open-source AI code assistant for VS Code and JetBrains, distributed under Apache 2.0. The Continue IDE extensions and the Continue CLI federate to any LLM provider — Anthropic, OpenAI, Mistral, OpenRouter, Ollama, and a Continue-managed proxy — and load their configuration from Continue Hub. Continue Hub (api.continue.dev) is the registry and IDE API that serves assistants, blocks, models, rules, prompts, docs, and MCP servers to the extensions, along with free-trial status, organization policy, secrets sync, and the Stripe checkout URL for the Models Add-On. Continue has also pivoted into "continuous AI" — source- controlled checks that live as markdown files under .continue/checks/ and run in CI as GitHub status checks.
examples:
- key_count: 5
  name: Continue Free Trial Status Example
  slug: continue-dev-free-trial-status-example
- key_count: 1
  name: Continue List Organizations Example
  slug: continue-dev-list-organizations-example
features:
- Open-source VS Code extension with 33k+ GitHub stars on continuedev/continue
- Open-source JetBrains plugin (IntelliJ, PyCharm, GoLand, WebStorm, etc.)
- Open-source Continue CLI for local and CI execution
- Source-controlled AI checks (.continue/checks/*.md) that run as GitHub status checks on every PR
- Source-controlled assistants (.continue/agents/*.yaml) versioned alongside code
- Continue Hub registry for sharing assistants, blocks, models, rules, prompts, docs, and MCP servers
- Continue Hub IDE API (api.continue.dev) with 8 REST endpoints under /ide for assistants, organizations, policy, free-trial, secrets, and checkout
- BYO LLM provider — Anthropic, OpenAI, Mistral, OpenRouter, Ollama, AWS Bedrock, Google, xAI, Together AI, Cerebras, SambaNova, and more via Hub blocks
- Continue-managed proxy (alwaysUseProxy=true) routes model traffic through Continue with pass-through billing
- On-prem proxy option for organizations that need to keep prompt traffic inside their network
- Free trial with per-user chat and autocomplete quota tracked via /ide/free-trial-status
- Models Add-On purchasable via /ide/get-models-add-on-checkout-url (Stripe)
- Organization policy (allowed models, secret handling, telemetry) returned by /ide/policy
- Secrets sync from Hub to IDE via /ide/sync-secrets
- Mission Control metrics for tracking check outcomes and agent runs across repos
- Apache 2.0 license on extensions and CLI
- Auto-generated TypeScript and Python SDKs from the OpenAPI spec at packages/continue-sdk
- Swagger UI for local API exploration via npm run swagger-ui in packages/continue-sdk
- 70+ official Continue Hub blocks (per-provider repos under github.com/continuedev)
- Instinct — Continue's open Next Edit model
- Bearer auth with API keys prefixed con_
finops:
- has_sources: true
  method: generated
  name: Continue Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: continue-dev-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/continue-dev.png
integrations:
- description: Use Claude Opus, Sonnet, and Haiku as the chat/edit/apply/autocomplete model inside Continue. Anthropic-continue-hub publishes ready-to-use blocks.
  name: Anthropic
- description: Use GPT-class models as Continue model providers via openai-continue-hub.
  name: OpenAI
- description: mistral-continue-hub publishes Mistral models as Continue blocks.
  name: Mistral
- description: openrouter-continue-hub federates to any OpenRouter-hosted model.
  name: OpenRouter
- description: ollama-continue-hub points Continue at a local Ollama server for zero-egress inference.
  name: Ollama
- description: bedrock-continue-hub uses Bedrock-hosted models, including Claude on Bedrock.
  name: AWS Bedrock
- description: google-continue-hub federates to Gemini and Vertex AI models.
  name: Google
- description: Per-provider Continue Hub repositories ship blocks for each.
  name: Together AI, xAI, Cerebras, SambaNova, Cohere, IBM watsonx, Novita, NCompass, Inception Labs, Relace, IONOS
- description: Continue checks run in CI and report status checks back to the GitHub PR. The check-cli, checks-cli, and suggestions-cli automate these flows.
  name: GitHub
- description: Starter tier and above can connect Continue agents to Slack, Sentry, and Snyk.
  name: Slack, Sentry, Snyk
- description: docker-continue-hub publishes Docker-authored blocks for Continue.
  name: Docker
- description: Continue assistants compose MCP servers as tool sources; Continue maintains a fork of the official MCP TypeScript SDK.
  name: Model Context Protocol
json_schemas:
- name: Continue Hub Assistant
  property_count: 7
  slug: continue-dev-assistant
- name: Continue Free Trial Status
  property_count: 5
  slug: continue-dev-free-trial-status
- name: Continue Hub Organization
  property_count: 4
  slug: continue-dev-organization
json_structures:
- name: Continue Assistant Structure
  property_count: 7
  slug: continue-dev-assistant-structure
jsonld:
- class_count: 0
  name: Continue Dev Context
  property_count: 5
  slug: continue-dev-context
layout: provider
modified: '2026-05-25'
name: Continue
nav: Providers
network: true
overview: 'Continue publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ide API, and 4 more. Tagged areas include Artificial Intelligence, Developer Tools, Code Assistant, Open Source, and VS Code.


  The Continue catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Continue''s developer surface includes CLI, API reference, authentication, developer portal, documentation, engineering blog, getting-started guide, and 34 more developer resources.'
plans:
- name: Continue Plans Pricing
  plan_count: 4
  slug: continue-dev-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Continue Rate Limits
  slug: continue-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Continue — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: continue-dev-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Continue API Rules
  rule_count: 5
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 3
  slug: continue-dev-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.2
  coverage:
    artifact_dirs: 39
    catalog_earned: 64.0
    catalog_earned_first_party: 0.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 71.1
    developer_ergonomics: 79.7
    discoverability: 69.6
    operational_transparency: 35.7
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/continue-dev/continue-dev-2026-06-20T174940.png
security:
- kind: authentication
  name: Continue Authentication
  slug: continue-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Continue Domain Security
  slug: continue-dev-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: continue-dev-list-assistants
  slug: continue-dev-list-assistants
  url: https://artifacts.apis.io/continue-dev/skills/continue-dev-list-assistants.md
slug: continue-dev
solutions:
- description: Codify coding standards as markdown checks; AI agents enforce them in CI on every pull request.
  name: Continuous AI for engineering teams
- description: Drop-in replacement for proprietary AI coding assistants without surrendering model choice or telemetry control.
  name: Open-source AI IDE for any LLM
- description: Centralize team assistants on Continue Hub instead of per-engineer config sprawl.
  name: Hub-managed assistant distribution
tags:
- Artificial Intelligence
- Developer Tools
- Code Assistant
- Open Source
- VS Code
- JetBrains
- CLI
- MCP
- Apache 2.0
use_cases:
- description: Use any frontier or local model directly inside VS Code and JetBrains without lock-in to one vendor.
  name: In-editor AI chat, edit, and apply
- description: Define checks as markdown in .continue/checks/, have AI enforce them on every PR, see results as GitHub status checks.
  name: Source-controlled coding standards enforced in CI
- description: Publish assistants on Continue Hub so every engineer pulls the same models, rules, prompts, docs, and MCP servers.
  name: Team-shared assistants
- description: Federate to a self-hosted Ollama, an OpenRouter account, or your own Anthropic/OpenAI key to keep AI spend on your existing provider.
  name: BYO LLM cost control
- description: Route model traffic through an on-prem Continue proxy so prompts and secrets never leave the corporate network.
  name: On-prem prompt isolation
- description: Run code completion against a local model for zero-egress, zero-cost inference.
  name: Local autocomplete with Ollama
- description: Compose MCP servers into a Continue assistant to give the agent access to internal tools without writing extension code.
  name: MCP tool integration
- description: Apply Continue's "standards as checks" model to legacy codebases — codify standards in markdown, then have AI agents drag the codebase toward them.
  name: Continuous AI
website: https://www.continue.dev/
---
