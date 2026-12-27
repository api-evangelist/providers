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
  - scopes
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://hemmingway.io/v1
  baseurl_source: declared
  description: 'OpenAI-compatible Chat Completions and model listing API for the Hemmingway-1.5, Hemmingway-1 and Hemmingway-Script writing models, with streaming, thinking controls, image input and function calling '
  name: Hemmingway API
  slug: hemmingway-api
- description: Adults-only (18+) OpenAI-compatible Chat Completions endpoint for Hemmingway Unlocked, answering with the uncensored Hemmingway-1 model. Accepts Unlocked membership keys or eligible prepaid keys, whic
  name: Hemmingway Unlocked API
  slug: hemmingway-unlocked-api
- description: Official remote Model Context Protocol server (Streamable HTTP with OAuth sign-in, scope writing:run) that lets Claude, Codex CLI and other MCP clients draft and rewrite prose with Hemmingway-1.5 on t
  name: Hemmingway MCP Server
  slug: hemmingway-mcp-server
artifact_total: 15
common:
- group: operate
  href: https://artifacts.apis.io/hemmingway-io/rate-limits/hemmingway-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hemmingway-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hemmingway-io/plans/hemmingway-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hemmingway-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hemmingway-io/rules/hemmingway-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hemmingway-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hemmingway-io/json-ld/hemmingway-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hemmingway-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hemmingway-io/vocabulary/hemmingway-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hemmingway-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hemmingway-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hemmingway-io/data-model/hemmingway-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hemmingway-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/hemmingway-io/cli/hemmingway-io-cli.yml
  title: ''
  type: CLI
  url: cli/hemmingway-io-cli.yml
- group: design
  href: https://artifacts.apis.io/hemmingway-io/conventions/hemmingway-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hemmingway-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/lukeckprobierts/hemmingway-skills/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/hemmingway-io/security/hemmingway-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hemmingway-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hemmingway-io/authentication/hemmingway-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hemmingway-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hemmingway-io/scopes/hemmingway-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hemmingway-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/hemmingway-io/lifecycle/hemmingway-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hemmingway-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hemmingway-io/errors/hemmingway-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hemmingway-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hemmingway-io/conformance/hemmingway-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hemmingway-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hemmingway-io/llms/hemmingway-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hemmingway-io-llms.txt
- group: build
  href: https://artifacts.apis.io/hemmingway-io/mcp/hemmingway-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/hemmingway-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/hemmingway-io/mcp/hemmingway-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hemmingway-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hemmingway-io/well-known/hemmingway-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hemmingway-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hemmingway-io/hosts/hemmingway-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hemmingway-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/hemmingway-io/integrations/hemmingway-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hemmingway-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hemmingway-io/vendors/hemmingway-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hemmingway-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/hemmingway-io/packages/hemmingway-io-packages.yml
  title: ''
  type: SDKs
  url: packages/hemmingway-io-packages.yml
- group: build
  href: https://artifacts.apis.io/hemmingway-io/packages/hemmingway-io-packages.yml
  title: ''
  type: Packages
  url: packages/hemmingway-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://hemmingway.io/docs/#quick-start
- group: auth
  href: https://artifacts.apis.io/hemmingway-io/security/hemmingway-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemmingway-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hemmingway.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hemmingway.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://hemmingway.io/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hemmingway.io/platform/
- group: company
  title: ''
  type: Blog
  url: https://hemmingway.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://hemmingway.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://hemmingway.io/app/?signin=1
- group: start
  title: ''
  type: SignUp
  url: https://hemmingway.io/app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hemmingway.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hemmingway.io/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://hemmingway.io/press/
- group: operate
  title: ''
  type: Support
  url: https://hemmingway.io/contact/
- group: company
  title: ''
  type: About
  url: https://hemmingway.io/about/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hemmingway.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lukeckprobierts
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/HemmingwayAI
- group: build
  title: ''
  type: Integrations
  url: https://hemmingway.io/apps/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://hemmingway.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hemmingway.io/privacy/
- group: other
  title: ''
  type: NoticeAndAction
  url: https://hemmingway.io/terms/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://hemmingway.io/api/mcp
  - status: 200
    url: https://hemmingway.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Hemmingway, made by Hemmingway AI (Pty) Ltd (registered in South Africa, team in South Africa and Switzerland), trains open-weights writing models (Hemmingway-1.5 and Hemmingway-1, 27B, CC BY-NC 4.0) meant to write the way a person writes, and builds the web, Mac, Windows and Android apps around them. Developers reach the models through an OpenAI-compatible Chat Completions API at hemmingway.io/v1 (Bearer keys prefixed hemmingway_live_, prepaid credit or plan keys), an adults-only Unlocked endpoint at wise.hemmingway.io/v1, an official OAuth-protected remote MCP server, a local stdio MCP server and an agent CLI skill.
image: https://hemmingway.io/media/og-default.png?v=1
json_schemas:
- name: GetV1ModelsResponse
  property_count: 1
  slug: hemmingway-io-get-v1-models-response
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: hemmingway-io-post-v1-chat-completions-request
jsonld:
- class_count: 2
  name: Hemmingway Io Context
  property_count: 4
  slug: hemmingway-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at hemmingway.io over streamable HTTP requiring OAuth; 4 tools listed.
  name: Hemmingway MCP Server
  slug: io-github-lukeckprobierts-hemmingway
modified: '2026-12-25'
name: Hemmingway
nav: Providers
network: true
overview: 'Hemmingway is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, LLM, Writing, and OpenAI-Compatible.


  The Hemmingway catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hemmingway''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Hemmingway Plans Pricing
  plan_count: 6
  slug: hemmingway-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 9
  name: Hemmingway Rate Limits
  slug: hemmingway-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Hemmingway API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: hemmingway-io-rules
scopes:
- name: Hemmingway Scopes
  scope_count: 1
  slug: hemmingway-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.05
      facet: regulatory
      mean: 15.1
      score: 48.8
      weight: 0.15
    base: 51.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 73.8
    discoverability: 81.7
    operational_transparency: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Hemmingway Authentication
  slug: hemmingway-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Hemmingway Domain Security
  slug: hemmingway-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Hemmingway Vulnerability Disclosure
  slug: hemmingway-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: rewrite-like-a-person
  slug: hemmingway-io-rewrite-like-a-person
  url: https://artifacts.apis.io/hemmingway-io/skills/hemmingway-io-rewrite-like-a-person.md
slug: hemmingway-io
tags:
- Company
- Artificial Intelligence
- LLM
- Writing
- OpenAI-Compatible
- MCP
- Text Generation
- Open Weights
website: https://hemmingway.io/
---
