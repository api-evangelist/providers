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
    cli: na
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
    pagination_ratio: na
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
  score: 43.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.chatamatic.io/api/agent/v1
  baseurl_source: declared
  description: 'REST API for a Chatamatic workspace: list, create, edit, duplicate and delete comment-to-DM campaigns and set the posts they listen on; list, count, export, update and delete leads; read analytics, th'
  name: Chatamatic API
  slug: chatamatic-io-api
- description: 'Remote MCP server (Streamable HTTP) that lets AI assistants such as Claude, ChatGPT, Cursor, VS Code and Claude Code manage a Chatamatic workspace: create and edit campaigns, activate, pause and archi'
  name: Chatamatic MCP Server
  slug: chatamatic-io-mcp
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/chatamatic-io/rate-limits/chatamatic-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatamatic-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chatamatic-io/plans/chatamatic-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatamatic-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chatamatic-io/rules/chatamatic-io-rules.yml
  title: ''
  type: Spectral
  url: rules/chatamatic-io-rules.yml
- group: design
  href: https://artifacts.apis.io/chatamatic-io/json-ld/chatamatic-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chatamatic-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/chatamatic-io/vocabulary/chatamatic-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chatamatic-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/chatamatic-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/chatamatic-io/data-model/chatamatic-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chatamatic-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/chatamatic-io/conventions/chatamatic-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatamatic-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/chatamatic-io/authentication/chatamatic-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chatamatic-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chatamatic-io/scopes/chatamatic-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chatamatic-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/chatamatic-io/lifecycle/chatamatic-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatamatic-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatamatic-io/errors/chatamatic-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chatamatic-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chatamatic-io/conformance/chatamatic-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatamatic-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chatamatic-io/llms/chatamatic-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatamatic-io-llms.txt
- group: build
  href: https://artifacts.apis.io/chatamatic-io/mcp/chatamatic-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/chatamatic-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/chatamatic-io/mcp/chatamatic-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chatamatic-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chatamatic-io/well-known/chatamatic-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatamatic-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatamatic-io/hosts/chatamatic-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chatamatic-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chatamatic-io/integrations/chatamatic-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chatamatic-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chatamatic-io/vendors/chatamatic-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chatamatic-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chatamatic-io/packages/chatamatic-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chatamatic-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chatamatic-io/packages/chatamatic-io-packages.yml
  title: ''
  type: Packages
  url: packages/chatamatic-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://chatamatic.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chatamatic.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://chatamatic.io/docs/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://chatamatic.io/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://chatamatic.io/docs/billing/
- group: operate
  title: ''
  type: Support
  url: https://chatamatic.io/docs/troubleshooting/
- group: start
  title: ''
  type: SignUp
  url: https://app.chatamatic.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.chatamatic.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chatamatic
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/chatamatic/comment-to-dm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatamatic.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatamatic.io/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chatamatic.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/chatamatic-io/security/chatamatic-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatamatic-io-domain-security.yml
- group: other
  title: ''
  type: Subprocessors
  url: https://chatamatic.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chatamatic.io/data-deletion/
- group: other
  title: ''
  type: ExitAssistance
  url: https://chatamatic.io/privacy/
created: '2026-12-24'
description: 'Chatamatic is comment-to-DM automation for Instagram, Facebook Pages and Messenger, WhatsApp, Threads and LinkedIn Pages: a creator asks people to comment a keyword, and Chatamatic replies to each of them within seconds with a link, code or message and saves them as a lead. It exposes a REST API (api.chatamatic.io/api/agent/v1) authenticated with workspace API keys (prefixed cmk_) for reading and configuring campaigns, leads, analytics, trigger logs and connected accounts, and a remote MCP server at https://mcp.chatamatic.io (Streamable HTTP, OAuth 2.1 or API key) listed in the official MCP Registry and the Claude and ChatGPT plugin directories. Neither surface can send messages, change billing or manage members. Chatamatic is operated by MiCCA OÜ, a private limited company registered in Estonia.'
image: https://chatamatic.io/assets/img/og-default.png
jsonld:
- class_count: 1
  name: Chatamatic Io Context
  property_count: 1
  slug: chatamatic-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.chatamatic.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: Chatamatic MCP Server
  slug: io-chatamatic-chatamatic
modified: '2026-12-24'
name: Chatamatic
nav: Providers
network: true
overview: 'Chatamatic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Marketing Automation, Instagram, and Messaging.


  The Chatamatic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chatamatic''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, support, signup flow, and 32 more developer resources.'
plans:
- name: Chatamatic Plans Pricing
  plan_count: 4
  slug: chatamatic-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 2
  name: Chatamatic Rate Limits
  slug: chatamatic-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Chatamatic API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: chatamatic-io-rules
scopes:
- name: Chatamatic Scopes
  scope_count: 7
  slug: chatamatic-io-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 17.9
      score: 39.1
      weight: 0.15
    base: 41.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.67
  coverage:
    artifact_dirs: 24
    catalog_earned: 67.8
    catalog_earned_first_party: 20.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 17.2
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Chatamatic Authentication
  slug: chatamatic-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Chatamatic Domain Security
  slug: chatamatic-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: chatamatic-launch-comment-campaign
  slug: chatamatic-io-launch-comment-campaign
  url: https://artifacts.apis.io/chatamatic-io/skills/chatamatic-io-launch-comment-campaign.md
slug: chatamatic-io
tags:
- Company
- Social Media
- Marketing Automation
- Instagram
- Messaging
- Lead Generation
- MCP
- Chatbots
website: https://chatamatic.io/
---
