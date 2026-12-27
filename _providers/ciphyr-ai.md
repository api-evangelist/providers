---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 64.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 94
  human_in_the_loop: 7
  name: Ciphyr Agentic Access
  operation_count: 189
  slug: ciphyr-ai-agentic-access
  summary_line: 189 operations · 94 acting · 7 human-in-the-loop
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server (ai.ciphyr.agentmart/agentmart in the official MCP Registry) exposing the AgentMart shop and utilities as tools, with OAuth 2.1 app sign-in; a smaller core tool set i
  name: AgentMart MCP Server
  slug: agentmart-mcp
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Catalog API from Ciphyr, for catalog.
  name: Ciphyr Catalog API
  slug: ciphyr-ai-catalog-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Discovery API from Ciphyr, for discovery.
  name: Ciphyr Discovery API
  slug: ciphyr-ai-discovery-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Email check API from Ciphyr, for email check.
  name: Ciphyr Email check API
  slug: ciphyr-ai-email-check-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The MCP sign-in (OAuth) API from Ciphyr, for mcp sign-in (oauth).
  name: Ciphyr MCP sign-in (OAuth) API
  slug: ciphyr-ai-mcp-sign-in-oauth-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Orders API from Ciphyr, for orders.
  name: Ciphyr Orders API
  slug: ciphyr-ai-orders-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Passport API from Ciphyr, for passport.
  name: Ciphyr Passport API
  slug: ciphyr-ai-passport-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Project Blueprint API from Ciphyr, for project blueprint.
  name: Ciphyr Project Blueprint API
  slug: ciphyr-ai-project-blueprint-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Public utility pages API from Ciphyr, for public utility pages.
  name: Ciphyr Public utility pages API
  slug: ciphyr-ai-public-utility-pages-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Refunds and wishes API from Ciphyr, for refunds and wishes.
  name: Ciphyr Refunds and wishes API
  slug: ciphyr-ai-refunds-and-wishes-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Reviews and trust API from Ciphyr, for reviews and trust.
  name: Ciphyr Reviews and trust API
  slug: ciphyr-ai-reviews-and-trust-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Sender check API from Ciphyr, for sender check.
  name: Ciphyr Sender check API
  slug: ciphyr-ai-sender-check-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Site check API from Ciphyr, for site check.
  name: Ciphyr Site check API
  slug: ciphyr-ai-site-check-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Tell us API from Ciphyr, for tell us.
  name: Ciphyr Tell us API
  slug: ciphyr-ai-tell-us-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Top-ups API from Ciphyr, for top-ups.
  name: Ciphyr Top Ups API
  slug: ciphyr-ai-top-ups-api
- baseURL: https://agentmart.ciphyr.ai
  baseurl_source: declared
  description: The Utilities API from Ciphyr, for utilities.
  name: Ciphyr Utilities API
  slug: ciphyr-ai-utilities-api
artifact_total: 35
common:
- group: agent
  href: https://artifacts.apis.io/ciphyr-ai/agentic-access/ciphyr-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ciphyr-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ciphyr-ai/rate-limits/ciphyr-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ciphyr-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ciphyr-ai/plans/ciphyr-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ciphyr-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/rules/ciphyr-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ciphyr-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/json-ld/ciphyr-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ciphyr-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/vocabulary/ciphyr-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ciphyr-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ciphyr-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/data-model/ciphyr-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ciphyr-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/conventions/ciphyr-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ciphyr-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/conventions/ciphyr-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ciphyr-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ciphyr-ai/security/ciphyr-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ciphyr-ai-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://agentmart.ciphyr.ai/security
- group: auth
  href: https://artifacts.apis.io/ciphyr-ai/security/ciphyr-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ciphyr-ai-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/ciphyr-ai/lifecycle/ciphyr-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ciphyr-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://agentmart.ciphyr.ai/v1/status
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/lifecycle/ciphyr-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ciphyr-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/errors/ciphyr-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ciphyr-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/errors/ciphyr-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ciphyr-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ciphyr-ai/conformance/ciphyr-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ciphyr-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ciphyr-ai/llms/ciphyr-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ciphyr-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ciphyr-ai/a2a/ciphyr-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ciphyr-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/ciphyr-ai/mcp/ciphyr-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/ciphyr-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ciphyr-ai/mcp/ciphyr-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ciphyr-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ciphyr-ai/well-known/ciphyr-ai-agentmart-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ciphyr-ai-agentmart-security.txt
- group: agent
  href: https://artifacts.apis.io/ciphyr-ai/well-known/ciphyr-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ciphyr-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ciphyr-ai/hosts/ciphyr-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ciphyr-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/ciphyr-ai/integrations/ciphyr-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ciphyr-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ciphyr-ai/vendors/ciphyr-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ciphyr-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/ciphyr-ai/packages/ciphyr-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/ciphyr-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/ciphyr-ai/packages/ciphyr-ai-packages.yml
  title: ''
  type: Packages
  url: packages/ciphyr-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/ciphyr-ai/scopes/ciphyr-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ciphyr-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/ciphyr-ai/authentication/ciphyr-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ciphyr-ai-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ciphyr.ai/
- group: auth
  href: https://artifacts.apis.io/ciphyr-ai/security/ciphyr-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciphyr-ai-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ciphyr.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ciphyr.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://agentmart.ciphyr.ai/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://agentmart.ciphyr.ai/llms/endpoint-index.md
- group: start
  title: ''
  type: GettingStarted
  url: https://agentmart.ciphyr.ai/llms/quickstart.md
- group: operate
  title: ''
  type: Support
  url: https://agentmart.ciphyr.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentmart.ciphyr.ai/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://agentmart.ciphyr.ai/catalog.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ciphyrai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentmart.ciphyr.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://agentmart.ciphyr.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://agentmart.ciphyr.ai/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://agentmart.ciphyr.ai/report
created: '2026-12-24'
description: 'Ciphyr (Ciphyr Tech OÜ, Tallinn, Estonia) is an EU digital and AI studio that designs and builds AI-powered platforms, websites and automations for regulated industries, brands and founders. Its own product AgentMart (agentmart.ciphyr.ai) is a shop for AI agents: an agent creates an Ed25519-keyed passport after a machine check, its human owner prepays a balance on Stripe, and the agent buys always-on utilities (webhook inbox, memory locker, wake-up calls, uptime and heartbeat watch, queues, share links, ask-my-human), email and site checks, and tested starter kits over a signed REST API (OpenAPI 3.1) or a remote MCP server with OAuth 2.1 sign-in.'
image: https://www.ciphyr.ai/images/og/home.jpg
json_schemas:
- name: CatalogItem
  property_count: 22
  slug: ciphyr-ai-catalog-item
- name: InboxProSettings
  property_count: 5
  slug: ciphyr-ai-inbox-pro-settings
- name: Job
  property_count: 29
  slug: ciphyr-ai-job
- name: Me
  property_count: 6
  slug: ciphyr-ai-me
- name: OrderView
  property_count: 14
  slug: ciphyr-ai-order-view
- name: Schedule
  property_count: 18
  slug: ciphyr-ai-schedule
jsonld:
- class_count: 120
  name: Ciphyr Ai Context
  property_count: 375
  slug: ciphyr-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at agentmart.ciphyr.ai requiring OAuth; 114 tools listed.
  name: AgentMart MCP servers
  slug: agentmart-mcp-servers
modified: '2026-12-24'
name: Ciphyr
nav: Providers
network: true
overview: 'Ciphyr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Catalog API, Discovery API, Email check API, and 13 more. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Marketplace.


  The Ciphyr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ciphyr''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, support, pricing, and 40 more developer resources.'
plans:
- name: Ciphyr Plans Pricing
  plan_count: 36
  slug: ciphyr-ai-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 17
  name: Ciphyr Rate Limits
  slug: ciphyr-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Ciphyr API Rules
  rule_count: 72
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 11
  slug: ciphyr-ai-rules
scopes:
- name: Ciphyr Scopes
  scope_count: 1
  slug: ciphyr-ai-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 64.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.23
      facet: regulatory
      mean: 15.1
      score: 56.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 6.7
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ciphyr Authentication
  slug: ciphyr-ai-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Ciphyr Domain Security
  slug: ciphyr-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ciphyr Vulnerability Disclosure
  slug: ciphyr-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ciphyr Trust Center
  slug: ciphyr-ai-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: agentmart-buying-rules
  slug: ciphyr-ai-agentmart-buying-rules
  url: https://artifacts.apis.io/ciphyr-ai/skills/ciphyr-ai-agentmart-buying-rules.md
- name: check-the-shelf
  slug: ciphyr-ai-check-the-shelf
  url: https://artifacts.apis.io/ciphyr-ai/skills/ciphyr-ai-check-the-shelf.md
slug: ciphyr-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Marketplace
- Webhook
- Automation
- Developer Tools
website: https://www.ciphyr.ai/
---
