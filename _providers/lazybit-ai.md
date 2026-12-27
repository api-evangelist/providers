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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 42.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: 'Anonymous, read-only remote MCP server (streamable HTTP) that lets AI assistants search and read LazyBit''s own guides and plans without an account: get_started, search_lazybit_docs, get_lazybit_guide '
  name: LazyBit Docs MCP Server
  slug: lazybit-docs-mcp-server
- baseURL: https://lazybit.ai/docs
  baseurl_source: declared
  description: Plain HTTP GET endpoint that searches LazyBit's guides for AI assistants without MCP support and returns JSON results with guide, title, url and content for each matching section.
  name: LazyBit Docs Search API
  slug: lazybit-docs-search-api
- description: OAuth 2.1 protected remote MCP server (streamable HTTP, dynamic client registration) that connects an AI coding assistant to a LazyBit account so it can add a site, install the tags, verify the domain
  name: LazyBit Account MCP Server
  slug: lazybit-account-mcp-server
- description: Read-only per-site MCP server a LazyBit customer switches on for a verified site, letting any MCP-capable AI assistant get a description of the site, list, search and read its public pages from what t
  name: LazyBit Agent-Ready Site MCP Server
  slug: lazybit-site-mcp-server
- description: Browser script (agent.js) that embeds the LazyBit AI Agent chat on a web page, configured by script attributes and markup attributes and controlled through the window.AutoAgent JavaScript API (open, c
  name: LazyBit Agent SDK
  slug: lazybit-agent-sdk
- description: Browser script (at.js) that translates a whole website into the visitor's language, controlled through the window.AutoTranslation JavaScript API (setLocale, getLocale, allowed locales) with at:sdk-rea
  name: LazyBit Translate SDK
  slug: lazybit-translate-sdk
artifact_total: 22
asyncapis:
- description: ''
  name: Lazybit Ai Booking Webhooks
  slug: lazybit-ai-booking-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/lazybit-ai/plans/lazybit-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lazybit-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/rules/lazybit-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lazybit-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/json-ld/lazybit-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lazybit-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/lazybit-ai/vocabulary/lazybit-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lazybit-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lazybit-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/asyncapi/lazybit-ai-booking-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lazybit-ai-booking-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/data-model/lazybit-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lazybit-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/components/lazybit-ai-components.yml
  title: ''
  type: Components
  url: components/lazybit-ai-components.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/conventions/lazybit-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lazybit-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lazybit-ai/authentication/lazybit-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lazybit-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lazybit-ai/scopes/lazybit-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lazybit-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/lifecycle/lazybit-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lazybit-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lazybit-ai/conformance/lazybit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lazybit-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lazybit-ai/llms/lazybit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lazybit-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/lazybit-ai/mcp/lazybit-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/lazybit-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/lazybit-ai/well-known/lazybit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lazybit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lazybit-ai/hosts/lazybit-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lazybit-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/lazybit-ai/integrations/lazybit-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lazybit-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lazybit-ai/vendors/lazybit-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lazybit-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/lazybit-ai/packages/lazybit-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/lazybit-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/lazybit-ai/packages/lazybit-ai-packages.yml
  title: ''
  type: Packages
  url: packages/lazybit-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://lazybit.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lazybit.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://lazybit.ai/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://lazybit.ai/developers/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lazybit-ai
- group: commercial
  title: ''
  type: Pricing
  url: https://lazybit.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.lazybit.ai/login
- group: start
  title: ''
  type: Login
  url: https://dashboard.lazybit.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lazybit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lazybit.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://lazybit.ai/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://lazybit.ai/developers/troubleshooting
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lazybit-ai
- group: other
  title: ''
  type: X
  url: https://x.com/lazybit_ai
- group: auth
  title: ''
  type: Security
  url: https://lazybit.ai/developers/security
- group: auth
  href: https://artifacts.apis.io/lazybit-ai/security/lazybit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lazybit-ai-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lazybit.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://lazybit.ai/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://lazybit.ai/gdpr
- group: operate
  title: ''
  type: IncidentNotification
  url: https://lazybit.ai/dpa
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://lazybit.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://dashboard.lazybit.ai/mcp
  - status: 401
    url: https://dashboard.lazybit.ai/v1/graphql
  - status: 200
    url: https://lazybit.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'LazyBit makes a website AI-ready with a script tag: an AI Agent (named Luke by default) that answers visitors from the site''s own pages and documents and, with permission, acts on the page (navigating, filling forms, pressing buttons, taking bookings), and Translate, which shows the whole site in the visitor''s language. Both are configured from one dashboard and can run on LazyBit''s AI credits or the owner''s own OpenAI, Gemini, Anthropic or OpenRouter key. For AI assistants LazyBit publishes an anonymous docs MCP server and docs search endpoint, an OAuth-protected account MCP server that sets sites up and changes settings, a read-only per-site MCP server for agent-ready websites, and plugins for Claude Code, Codex, Cursor and Gemini CLI. LazyBit is operated by Aliaksei Yatsau, a sole trader registered in Krakow, Poland.'
image: https://lazybit.ai/assets/og-image-D14zyOKX.png
json_schemas:
- name: GetDocsSearchResponse
  property_count: 4
  slug: lazybit-ai-get-docs-search-response
jsonld:
- class_count: 1
  name: Lazybit Ai Context
  property_count: 4
  slug: lazybit-ai-context
layout: provider
mcp_servers:
- description: ''
  name: LazyBit MCP Server
  slug: mcp
- description: ''
  name: LazyBit MCP Server
  slug: mcp-2
modified: '2026-12-24'
name: LazyBit
nav: Providers
network: true
overview: 'LazyBit is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Docs Search API, and 5 more. Tagged areas include Company, AI Agents, Chatbots, Website Translation, and MCP.


  The LazyBit catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LazyBit''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 36 more developer resources.'
plans:
- name: LazyBit Plans Pricing
  plan_count: 4
  slug: lazybit-ai-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: LazyBit Rate Limits
  slug: lazybit-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LazyBit API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: lazybit-ai-rules
scopes:
- name: LazyBit Scopes
  scope_count: 9
  slug: lazybit-ai-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.28
      facet: regulatory
      mean: 17.9
      score: 53.1
      weight: 0.15
    base: 44.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.97
  coverage:
    artifact_dirs: 26
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.3
    developer_ergonomics: 60.5
    discoverability: 80.0
    operational_transparency: 21.4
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
    score: 53.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: LazyBit Authentication
  slug: lazybit-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: LazyBit Domain Security
  slug: lazybit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: lazybit-configure
  slug: lazybit-ai-lazybit-configure
  url: https://artifacts.apis.io/lazybit-ai/skills/lazybit-ai-lazybit-configure.md
- name: lazybit-knowledge-base
  slug: lazybit-ai-lazybit-knowledge-base
  url: https://artifacts.apis.io/lazybit-ai/skills/lazybit-ai-lazybit-knowledge-base.md
- name: lazybit-report
  slug: lazybit-ai-lazybit-report
  url: https://artifacts.apis.io/lazybit-ai/skills/lazybit-ai-lazybit-report.md
- name: lazybit-setup
  slug: lazybit-ai-lazybit-setup
  url: https://artifacts.apis.io/lazybit-ai/skills/lazybit-ai-lazybit-setup.md
- name: lazybit-translate
  slug: lazybit-ai-lazybit-translate
  url: https://artifacts.apis.io/lazybit-ai/skills/lazybit-ai-lazybit-translate.md
slug: lazybit-ai
tags:
- Company
- AI Agents
- Chatbots
- Website Translation
- MCP
- Customer Service
- Localization
- JavaScript SDK
website: https://lazybit.ai/
---
