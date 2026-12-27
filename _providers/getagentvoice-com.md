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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: agent-voice Agentic Access
  operation_count: 41
  slug: getagentvoice-com-agentic-access
  summary_line: 41 operations · 15 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server over streamable HTTP that lets an agent list voices, speak text to an audio URL, check balance and status, and create, poll, list and cancel long-form jobs. Auth by MCP OAuth (scopes
  name: agent-voice MCP Server
  slug: agent-voice-mcp
- description: A2A 1.0 JSON-RPC agent that takes text in a message and returns audio as a task artifact; supports SendMessage, GetTask, CancelTask and ListTasks, with long text turned into a long-form task where ena
  name: agent-voice A2A Agent
  slug: agent-voice-a2a
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The account API from agent-voice, for account.
  name: agent-voice Account API
  slug: getagentvoice-com-account-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The auth API from agent-voice, for auth.
  name: agent-voice Auth API
  slug: getagentvoice-com-auth-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The billing API from agent-voice, for billing.
  name: agent-voice Billing API
  slug: getagentvoice-com-billing-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The console API from agent-voice, for console.
  name: agent-voice Console API
  slug: getagentvoice-com-console-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The Healthz API from agent-voice, for healthz.
  name: agent-voice Healthz API
  slug: getagentvoice-com-healthz-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The jobs API from agent-voice, for jobs.
  name: agent-voice Jobs API
  slug: getagentvoice-com-jobs-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The public API from agent-voice, for public.
  name: agent-voice Public API
  slug: getagentvoice-com-public-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The speech API from agent-voice, for speech.
  name: agent-voice Speech API
  slug: getagentvoice-com-speech-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The usage API from agent-voice, for usage.
  name: agent-voice Usage API
  slug: getagentvoice-com-usage-api
- baseURL: https://api.getagentvoice.com
  baseurl_source: declared
  description: The voices API from agent-voice, for voices.
  name: agent-voice Voices API
  slug: getagentvoice-com-voices-api
artifact_total: 30
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.getagentvoice.com`
- group: agent
  href: https://artifacts.apis.io/getagentvoice-com/agentic-access/getagentvoice-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getagentvoice-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/getagentvoice-com/rate-limits/getagentvoice-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getagentvoice-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/getagentvoice-com/plans/getagentvoice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getagentvoice-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/rules/getagentvoice-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getagentvoice-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/json-ld/getagentvoice-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getagentvoice-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/vocabulary/getagentvoice-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getagentvoice-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getagentvoice-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/data-model/getagentvoice-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getagentvoice-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/conventions/getagentvoice-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getagentvoice-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/conventions/getagentvoice-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getagentvoice-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getagentvoice-com/scopes/getagentvoice-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getagentvoice-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/lifecycle/getagentvoice-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getagentvoice-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/errors/getagentvoice-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getagentvoice-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getagentvoice-com/conformance/getagentvoice-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getagentvoice-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/getagentvoice-com/overlays/getagentvoice-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getagentvoice-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/getagentvoice-com/llms/getagentvoice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getagentvoice-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getagentvoice-com/a2a/getagentvoice-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getagentvoice-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/getagentvoice-com/mcp/getagentvoice-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/getagentvoice-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/getagentvoice-com/mcp/getagentvoice-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getagentvoice-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getagentvoice-com/well-known/getagentvoice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getagentvoice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getagentvoice-com/hosts/getagentvoice-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getagentvoice-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/getagentvoice-com/integrations/getagentvoice-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getagentvoice-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getagentvoice-com/vendors/getagentvoice-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getagentvoice-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getagentvoice-com/packages/getagentvoice-com-packages.yml
  title: ''
  type: Packages
  url: packages/getagentvoice-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://getagentvoice.com/sdk/
- group: auth
  href: https://artifacts.apis.io/getagentvoice-com/authentication/getagentvoice-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getagentvoice-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getagentvoice-com/security/getagentvoice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getagentvoice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getagentvoice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getagentvoice.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://getagentvoice.com/docs/quickstart/
- group: start
  title: ''
  type: Login
  url: https://getagentvoice.com/signin/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getagentvoice.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getagentvoice.com/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getagentvoice.com/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://getagentvoice.com/privacy/
created: '2026-12-23'
description: agent-voice is a text-to-speech service built for AI agents, offering Vietnamese and English voices through a REST API, a remote MCP server (streamable HTTP with OAuth or API-key auth) and an A2A agent. Agents list voices, synthesize short clips or streamed speech, and run long-form and multi-speaker jobs with SRT/VTT subtitles and character timestamps, with idempotent retries, documented limits and a machine-readable error catalog. Official Python and JavaScript SDKs are distributed from its own site, and a free monthly character allowance is offered with paid monthly plans.
image: https://getagentvoice.com/og/og-en.png
json_schemas:
- name: BalanceOut
  property_count: 7
  slug: getagentvoice-com-balance-out
- name: ConsoleBalanceOut
  property_count: 11
  slug: getagentvoice-com-console-balance-out
- name: JobIn
  property_count: 9
  slug: getagentvoice-com-job-in
- name: JobOut
  property_count: 16
  slug: getagentvoice-com-job-out
- name: SpeechBody
  property_count: 8
  slug: getagentvoice-com-speech-body
- name: VoiceOut
  property_count: 12
  slug: getagentvoice-com-voice-out
jsonld:
- class_count: 64
  name: Getagentvoice Com Context
  property_count: 212
  slug: getagentvoice-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.getagentvoice.com requiring OAuth; 8 tools listed.
  name: agent-voice MCP server
  slug: agent-voice-mcp-server
modified: '2026-12-23'
name: agent-voice
nav: Providers
network: true
overview: 'agent-voice publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Account API, Auth API, Billing API, and 9 more. Tagged areas include Company, Text-to-Speech, Voice, AI Agents, and MCP.


  The agent-voice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  agent-voice''s developer surface includes authentication, documentation, getting-started guide, and 33 more developer resources.'
plans:
- name: agent-voice Plans Pricing
  plan_count: 4
  slug: getagentvoice-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: agent-voice Rate Limits
  slug: getagentvoice-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: agent-voice API Rules
  rule_count: 50
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 7
  slug: getagentvoice-com-rules
scopes:
- name: agent-voice Scopes
  scope_count: 3
  slug: getagentvoice-com-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.96
      facet: regulatory
      mean: 17.9
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 50.6
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: agent-voice Authentication
  slug: getagentvoice-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: agent-voice Domain Security
  slug: getagentvoice-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: check-account-and-usage
  slug: getagentvoice-com-check-account-and-usage
  url: https://artifacts.apis.io/getagentvoice-com/skills/getagentvoice-com-check-account-and-usage.md
- name: long-form-job
  slug: getagentvoice-com-long-form-job
  url: https://artifacts.apis.io/getagentvoice-com/skills/getagentvoice-com-long-form-job.md
- name: speak-text
  slug: getagentvoice-com-speak-text
  url: https://artifacts.apis.io/getagentvoice-com/skills/getagentvoice-com-speak-text.md
slug: getagentvoice-com
tags:
- Company
- Text-to-Speech
- Voice
- AI Agents
- MCP
- A2A
- Audio
- Vietnamese
website: https://getagentvoice.com/
---
