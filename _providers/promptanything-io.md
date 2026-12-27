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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Prompt Anything Agentic Access
  operation_count: 6
  slug: promptanything-io-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets AI tools such as ChatGPT, Claude, Claude Code, Cursor, VS Code, Copilot Studio and Perplexity build enhanced prompts with Prompt Anything. Sign-in with Prom
  name: Prompt Anything MCP Server
  slug: prompt-anything-mcp-server
- baseURL: https://www.promptanything.io/api/v1
  baseurl_source: declared
  description: The Balance API from Prompt Anything, for balance.
  name: Prompt Anything Balance API
  slug: promptanything-io-balance-api
- baseURL: https://www.promptanything.io/api/v1
  baseurl_source: declared
  description: The Improve API from Prompt Anything, for improve.
  name: Prompt Anything Improve API
  slug: promptanything-io-improve-api
- baseURL: https://www.promptanything.io/api/v1
  baseurl_source: declared
  description: The Prompts API from Prompt Anything, for prompts.
  name: Prompt Anything Prompts API
  slug: promptanything-io-prompts-api
- baseURL: https://www.promptanything.io/api/v1
  baseurl_source: declared
  description: The Runs API from Prompt Anything, for runs.
  name: Prompt Anything Runs API
  slug: promptanything-io-runs-api
artifact_total: 23
asyncapis:
- description: ''
  name: Promptanything Io Webhooks
  slug: promptanything-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/promptanything-io/asyncapi/promptanything-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/promptanything-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/promptanything-io/agentic-access/promptanything-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/promptanything-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/promptanything-io/rate-limits/promptanything-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/promptanything-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/promptanything-io/plans/promptanything-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptanything-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/promptanything-io/rules/promptanything-io-rules.yml
  title: ''
  type: Spectral
  url: rules/promptanything-io-rules.yml
- group: design
  href: https://artifacts.apis.io/promptanything-io/json-ld/promptanything-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/promptanything-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/promptanything-io/vocabulary/promptanything-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/promptanything-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/promptanything-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/promptanything-io/data-model/promptanything-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/promptanything-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/promptanything-io/conventions/promptanything-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/promptanything-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/promptanything-io/errors/promptanything-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptanything-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/promptanything-io/errors/promptanything-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/promptanything-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/promptanything-io/conformance/promptanything-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/promptanything-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/promptanything-io/mcp/promptanything-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/promptanything-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/promptanything-io/mcp/promptanything-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptanything-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/promptanything-io/well-known/promptanything-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptanything-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptanything-io/hosts/promptanything-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/promptanything-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/promptanything-io/integrations/promptanything-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/promptanything-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/promptanything-io/vendors/promptanything-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/promptanything-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/promptanything-io/packages/promptanything-io-packages.yml
  title: ''
  type: SDKs
  url: packages/promptanything-io-packages.yml
- group: build
  href: https://artifacts.apis.io/promptanything-io/packages/promptanything-io-packages.yml
  title: ''
  type: Packages
  url: packages/promptanything-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/promptanything-io/authentication/promptanything-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/promptanything-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/promptanything-io/security/promptanything-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptanything-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptanything.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.promptanything.io/docs/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.promptanything.io/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.promptanything.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://www.promptanything.io/docs/connect
- group: operate
  title: ''
  type: Support
  url: https://www.promptanything.io/support
- group: operate
  title: ''
  type: FAQ
  url: https://www.promptanything.io/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptanything.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.promptanything.io/auth?mode=signup
- group: start
  title: ''
  type: Login
  url: https://www.promptanything.io/auth
- group: company
  title: ''
  type: About
  url: https://www.promptanything.io/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promptanything.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptanything.io/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.promptanything.io/cookies
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.promptanything.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.promptanything.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.promptanything.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.promptanything.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.promptanything.io/privacy
created: '2026-12-25'
description: Prompt Anything turns a rough idea into a full, specialized prompt for any AI model, built from the user's profile, business context and learned preferences, with clarifying questions, prompt improvement and fill-in-the-blanks follow-ups. It is operated by Dark Square LLC, a Florida limited liability company, and is available as a web app, a credit-billed REST API for server-side use, and a remote MCP server (OAuth or API key) that connects ChatGPT, Claude, Cursor, VS Code and other AI tools.
image: https://www.promptanything.io/og-image.png
json_schemas:
- name: AnswersRequest
  property_count: 2
  slug: promptanything-io-answers-request
- name: BlanksRequest
  property_count: 2
  slug: promptanything-io-blanks-request
- name: ImproveDone
  property_count: 7
  slug: promptanything-io-improve-done
- name: ImproveRequest
  property_count: 5
  slug: promptanything-io-improve-request
- name: PromptDone
  property_count: 8
  slug: promptanything-io-prompt-done
- name: PromptRequest
  property_count: 8
  slug: promptanything-io-prompt-request
jsonld:
- class_count: 13
  name: Promptanything Io Context
  property_count: 28
  slug: promptanything-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.promptanything.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: Prompt Anything MCP Server
  slug: prompt-anything
modified: '2026-12-25'
name: Prompt Anything
nav: Providers
network: true
overview: 'Prompt Anything publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Balance API, Improve API, Prompts API, and 2 more. Tagged areas include Company, Prompt Engineering, Artificial Intelligence, Generative AI, and LLM.


  The Prompt Anything catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Prompt Anything''s developer surface includes authentication, documentation, API reference, getting-started guide, support, FAQ, pricing, and 35 more developer resources.'
plans:
- name: Prompt Anything Plans Pricing
  plan_count: 4
  slug: promptanything-io-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Prompt Anything Rate Limits
  slug: promptanything-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Prompt Anything API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: promptanything-io-rules
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 17.9
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.53
  coverage:
    artifact_dirs: 25
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 62.2
    discoverability: 68.3
    operational_transparency: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Prompt Anything Authentication
  slug: promptanything-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Prompt Anything Domain Security
  slug: promptanything-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: check-credit-balance
  slug: promptanything-io-check-credit-balance
  url: https://artifacts.apis.io/promptanything-io/skills/promptanything-io-check-credit-balance.md
- name: create-enhanced-prompt
  slug: promptanything-io-create-enhanced-prompt
  url: https://artifacts.apis.io/promptanything-io/skills/promptanything-io-create-enhanced-prompt.md
- name: improve-prompt
  slug: promptanything-io-improve-prompt
  url: https://artifacts.apis.io/promptanything-io/skills/promptanything-io-improve-prompt.md
slug: promptanything-io
tags:
- Company
- Prompt Engineering
- Artificial Intelligence
- Generative AI
- LLM
- MCP
- Productivity
- Webhook
website: https://www.promptanything.io/
---
