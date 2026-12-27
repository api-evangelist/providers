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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 70.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 1
  name: Won.dev Agentic Access
  operation_count: 88
  slug: won-dev-agentic-access
  summary_line: 88 operations · 42 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP server over Streamable HTTP that gives agents the trade data, enrichment, signals and cold email APIs as tools. Clients connect with the URL alone and sign in with OAuth (MCP authorization '
  name: Won.dev MCP Server
  slug: won-dev-mcp-server
- description: 'Read-only MCP server over the Won.dev documentation and API reference, open without a key: search the docs, read a docs page as Markdown, and get one REST endpoint from the OpenAPI document.'
  name: Won.dev Docs MCP Server
  slug: won-dev-docs-mcp-server
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The account API from Won.dev, for account.
  name: Won.dev Account API
  slug: won-dev-account-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The Agent sign-up API from Won.dev, for agent sign-up.
  name: Won.dev Agent sign-up API
  slug: won-dev-agent-sign-up-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The conversations API from Won.dev, for conversations.
  name: Won.dev Conversations API
  slug: won-dev-conversations-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The email API from Won.dev, for email.
  name: Won.dev Email API
  slug: won-dev-email-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The enrich API from Won.dev, for enrich.
  name: Won.dev Enrich API
  slug: won-dev-enrich-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The events API from Won.dev, for events.
  name: Won.dev Events API
  slug: won-dev-events-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The monitors API from Won.dev, for monitors.
  name: Won.dev Monitors API
  slug: won-dev-monitors-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The signals API from Won.dev, for signals.
  name: Won.dev Signals API
  slug: won-dev-signals-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The tasks API from Won.dev, for tasks.
  name: Won.dev Tasks API
  slug: won-dev-tasks-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The trade API from Won.dev, for trade.
  name: Won.dev Trade API
  slug: won-dev-trade-api
- baseURL: https://api.won.dev/v1
  baseurl_source: declared
  description: The webhooks API from Won.dev, for webhooks.
  name: Won.dev Webhooks API
  slug: won-dev-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Won Dev Webhooks
  slug: won-dev-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/won-dev/agentic-access/won-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/won-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/won-dev/rate-limits/won-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/won-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/won-dev/plans/won-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/won-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/won-dev/rules/won-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/won-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/won-dev/json-ld/won-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/won-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/won-dev/vocabulary/won-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/won-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/won-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/won-dev/asyncapi/won-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/won-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/won-dev/data-model/won-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/won-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/won-dev/conventions/won-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/won-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/won-dev/conventions/won-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/won-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/won-dev/sandbox/won-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/won-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/won-dev/security/won-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/won-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/won-dev/scopes/won-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/won-dev-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://won.dev/docs/versioning#deprecation
- group: design
  href: https://artifacts.apis.io/won-dev/lifecycle/won-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/won-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/won-dev/errors/won-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/won-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/won-dev/conformance/won-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/won-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/won-dev/llms/won-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/won-dev-llms.txt
- group: build
  href: https://artifacts.apis.io/won-dev/mcp/won-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/won-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/won-dev/mcp/won-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/won-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/won-dev/well-known/won-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/won-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/won-dev/well-known/won-dev-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/won-dev-api-security.txt
- group: agent
  href: https://artifacts.apis.io/won-dev/well-known/won-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/won-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/won-dev/hosts/won-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/won-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/won-dev/vendors/won-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/won-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/won-dev/authentication/won-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/won-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/won-dev/security/won-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/won-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/won-dev/security/won-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/won-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://won.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://won.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://won.dev/docs/trade/hs-codes-search
- group: start
  title: ''
  type: GettingStarted
  url: https://won.dev/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://won.dev/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://won.dev/pricing
- group: start
  title: ''
  type: SignUp
  url: https://won.dev/auth/signup
- group: start
  title: ''
  type: Login
  url: https://won.dev/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://won.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://won.dev/privacy
- group: operate
  title: ''
  type: Support
  url: https://won.dev/contact
- group: company
  title: ''
  type: About
  url: https://won.dev/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://won.dev/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://won.dev/privacy
created: '2026-12-24'
description: 'Won.dev builds the outbound API for developers and AI agents: customs (trade) data to find importers and exporters by HS code and see who supplies them, company and people enrichment with verified work emails and phones, buying signals (hiring, funding, import surges), and cold email from warmed-up mailboxes with replies by webhook. It is offered as a REST API at api.won.dev/v1 described by a published OpenAPI 3.1 document, and as a remote MCP server at won.dev/mcp that signs in with OAuth, priced per result with test keys for a free sandbox.'
image: https://won.dev/opengraph-image
json_schemas:
- name: DryRun
  property_count: 5
  slug: won-dev-dry-run
jsonld:
- class_count: 2
  name: Won Dev Context
  property_count: 6
  slug: won-dev-context
layout: provider
mcp_servers:
- description: Remote MCP server at won.dev over streamable HTTP requiring OAuth; 56 tools listed.
  name: Won.dev MCP server
  slug: won-dev-mcp-server
modified: '2026-12-24'
name: Won.dev
nav: Providers
network: true
overview: 'Won.dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Agent sign-up API, Conversations API, and 10 more. Tagged areas include Company, Trade Data, Customs Data, Data Enrichment, and Sales Intelligence.


  The Won.dev catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Won.dev''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: Won.dev Plans Pricing
  plan_count: 4
  slug: won-dev-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Won.dev Rate Limits
  slug: won-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Won.dev API Rules
  rule_count: 56
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 10
  slug: won-dev-rules
scopes:
- name: Won.dev Scopes
  scope_count: 9
  slug: won-dev-scopes
  summary_line: 9 scopes
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.04
      facet: regulatory
      mean: 15.1
      score: 48.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.52
  coverage:
    artifact_dirs: 28
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 52.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Won.dev Authentication
  slug: won-dev-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Won.dev Domain Security
  slug: won-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Won.dev Vulnerability Disclosure
  slug: won-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: won-dev-enrich-and-verify
  slug: won-dev-enrich-and-verify
  url: https://artifacts.apis.io/won-dev/skills/won-dev-enrich-and-verify.md
- name: won-dev-find-importer-leads
  slug: won-dev-find-importer-leads
  url: https://artifacts.apis.io/won-dev/skills/won-dev-find-importer-leads.md
- name: won-dev-run-cold-email-campaign
  slug: won-dev-run-cold-email-campaign
  url: https://artifacts.apis.io/won-dev/skills/won-dev-run-cold-email-campaign.md
slug: won-dev
tags:
- Company
- Trade Data
- Customs Data
- Data Enrichment
- Sales Intelligence
- Cold Email
- Lead Generation
- MCP
- AI Agents
website: https://won.dev/
---
