---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: Flutch Agentic Access
  operation_count: 26
  slug: flutch-ai-agentic-access
  summary_line: 26 operations · 15 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 sign-in with an email code) for managing a Flutch workspace from Claude, ChatGPT, Claude Code or Codex - agents and configs, conversations, contacts, funn
  name: Flutch MCP Server
  slug: flutch-mcp-server
- description: OpenAI- and Anthropic-format endpoint at router.flutch.ai that routes chat completions, responses, embeddings and messages requests to OpenAI, Anthropic and Mistral models with a Flutch key, with fall
  name: Flutch Model Router
  slug: flutch-model-router
- baseURL: https://api.flutch.ai
  baseurl_source: declared
  description: The API / Datasets API from Flutch, for api / datasets.
  name: Flutch API / Datasets API
  slug: flutch-ai-api-datasets-api
- baseURL: https://api.flutch.ai
  baseurl_source: declared
  description: The API / External API from Flutch, for api / external.
  name: Flutch API / External API
  slug: flutch-ai-api-external-api
- baseURL: https://api.flutch.ai
  baseurl_source: declared
  description: The Graph Registry API from Flutch, for graph registry.
  name: Flutch Graph Registry API
  slug: flutch-ai-graph-registry-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/flutch-ai/overlays/flutch-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/flutch-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/flutch-ai/agentic-access/flutch-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flutch-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/flutch-ai/rate-limits/flutch-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flutch-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flutch-ai/plans/flutch-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flutch-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/rules/flutch-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/flutch-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/json-ld/flutch-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flutch-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/flutch-ai/vocabulary/flutch-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flutch-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flutch-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/data-model/flutch-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flutch-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/components/flutch-ai-components.yml
  title: ''
  type: Components
  url: components/flutch-ai-components.yml
- group: build
  href: https://artifacts.apis.io/flutch-ai/cli/flutch-ai-cli.yml
  title: ''
  type: CLI
  url: cli/flutch-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/flutch-ai/changelog/flutch-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flutch-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/conventions/flutch-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flutch-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/flutch-ai/lifecycle/flutch-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flutch-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/lifecycle/flutch-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flutch-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/errors/flutch-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flutch-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flutch-ai/conformance/flutch-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flutch-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flutch-ai/llms/flutch-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flutch-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/flutch-ai/mcp/flutch-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/flutch-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flutch-ai/mcp/flutch-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flutch-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flutch-ai/well-known/flutch-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flutch-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/flutch-ai/hosts/flutch-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flutch-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/flutch-ai/integrations/flutch-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flutch-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flutch-ai/vendors/flutch-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flutch-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/flutch-ai/packages/flutch-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/flutch-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/flutch-ai/packages/flutch-ai-packages.yml
  title: ''
  type: Packages
  url: packages/flutch-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/flutch-ai/authentication/flutch-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flutch-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flutch-ai/security/flutch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flutch-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flutch.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://flutch.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://flutch.ai/docs/quick-start
- group: docs
  title: ''
  type: APIReference
  url: https://flutch.ai/docs/agent-api
- group: company
  title: ''
  type: Blog
  url: https://flutch.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flutchai
- group: commercial
  title: ''
  type: Pricing
  url: https://flutch.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.flutch.ai/signup
- group: start
  title: ''
  type: Login
  url: https://console.flutch.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flutch.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flutch.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://flutch.ai/security
- group: operate
  title: ''
  type: Support
  url: mailto:support@flutch.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://flutch.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://flutch.ai/security
- group: other
  title: ''
  type: DataResidency
  url: https://flutch.ai/security
created: '2026-12-24'
description: Flutch is a developer platform for customer-facing AI agents, operated by SAB Core LLC. Agents run on a ready-made graph or on the customer's own code behind a webhook, and are given knowledge bases, tools from a catalog or the customer's own MCP servers, channels (web chat widget, Telegram, Instagram, email and the customer's own app through the Chat API and SDK), an inbox with handoff to people, contacts, funnels, traces, usage limits and Quality Control. Developers work with it through the console, a remote MCP server, the Flutch SDK and CLI, the Agent API at api.flutch.ai, and a model router that fronts OpenAI, Anthropic and Mistral models behind one key.
image: https://flutch.ai/og/en/home.jpg
json_schemas:
- name: ApiInvokeDto
  property_count: 7
  slug: flutch-ai-api-invoke-dto
- name: ApiTelegramLinkDto
  property_count: 5
  slug: flutch-ai-api-telegram-link-dto
- name: RegisterGraphDto
  property_count: 14
  slug: flutch-ai-register-graph-dto
- name: UpdateStatusDto
  property_count: 1
  slug: flutch-ai-update-status-dto
- name: ValidateManifestDto
  property_count: 14
  slug: flutch-ai-validate-manifest-dto
- name: ValidationResultDto
  property_count: 2
  slug: flutch-ai-validation-result-dto
jsonld:
- class_count: 8
  name: Flutch Ai Context
  property_count: 27
  slug: flutch-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flutch.ai over streamable HTTP requiring OAuth; 109 tools listed.
  name: Flutch MCP server
  slug: flutch-mcp-server
modified: '2026-12-24'
name: Flutch
nav: Providers
network: true
overview: 'Flutch publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including API / Datasets API, API / External API, Graph Registry API, and 2 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Conversational AI, and Customer Service.


  The Flutch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Flutch''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, API reference, engineering blog, and 37 more developer resources.'
plans:
- name: Flutch Plans Pricing
  plan_count: 1
  slug: flutch-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Flutch Rate Limits
  slug: flutch-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Flutch API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 1
  slug: flutch-ai-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.79
  coverage:
    artifact_dirs: 30
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Flutch Authentication
  slug: flutch-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Flutch Domain Security
  slug: flutch-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: flutch-ai-chat-with-an-agent
  slug: flutch-ai-chat-with-an-agent
  url: https://artifacts.apis.io/flutch-ai/skills/flutch-ai-chat-with-an-agent.md
- name: flutch-ai-manage-datasets
  slug: flutch-ai-manage-datasets
  url: https://artifacts.apis.io/flutch-ai/skills/flutch-ai-manage-datasets.md
- name: flutch-ai-read-a-users-conversations
  slug: flutch-ai-read-a-users-conversations
  url: https://artifacts.apis.io/flutch-ai/skills/flutch-ai-read-a-users-conversations.md
slug: flutch-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Conversational AI
- Customer Service
- Chatbots
- MCP
- LLM Router
website: https://flutch.ai/
---
