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
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 74.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 1
  name: Alura Agentic Access
  operation_count: 209
  slug: alura-io-agentic-access
  summary_line: 209 operations · 84 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Remote Model Context Protocol server that gives AI assistants Alura's Etsy research, saved research, a seller's connected shops, Etsy rules and fees, and API credit usage. Clients add one URL and sign
  name: Alura MCP Server
  slug: alura-mcp-server
- baseURL: https://api.alura.io
  baseurl_source: declared
  description: The Etsy API from Alura, for etsy.
  name: Alura Etsy API
  slug: alura-io-etsy-api
- baseURL: https://api.alura.io
  baseurl_source: declared
  description: The Events API from Alura, for events.
  name: Alura Events API
  slug: alura-io-events-api
- baseURL: https://api.alura.io
  baseurl_source: declared
  description: The Me API from Alura, for me.
  name: Alura Me API
  slug: alura-io-me-api
- baseURL: https://api.alura.io
  baseurl_source: declared
  description: The Research API from Alura, for research.
  name: Alura Research API
  slug: alura-io-research-api
- baseURL: https://api.alura.io
  baseurl_source: declared
  description: The Usage API from Alura, for usage.
  name: Alura Usage API
  slug: alura-io-usage-api
- baseURL: https://api.alura.io
  baseurl_source: declared
  description: The Webhooks API from Alura, for webhooks.
  name: Alura Webhooks API
  slug: alura-io-webhooks-api
- baseURL: https://api.alura.io
  baseurl_source: declared
  description: The Workspace API from Alura, for workspace.
  name: Alura Workspace API
  slug: alura-io-workspace-api
artifact_total: 22
asyncapis:
- description: ''
  name: Alura Io Webhooks
  slug: alura-io-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/alura-io/well-known/alura-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alura-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/alura-io/agentic-access/alura-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alura-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/alura-io/rate-limits/alura-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alura-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alura-io/plans/alura-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alura-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alura-io/rules/alura-io-rules.yml
  title: ''
  type: Spectral
  url: rules/alura-io-rules.yml
- group: design
  href: https://artifacts.apis.io/alura-io/json-ld/alura-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alura-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/alura-io/vocabulary/alura-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alura-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/alura-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/alura-io/asyncapi/alura-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alura-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/alura-io/data-model/alura-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alura-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/alura-io/changelog/alura-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alura-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/alura-io/conventions/alura-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/alura-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/alura-io/conventions/alura-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alura-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.alura.io/legal/privacy-api.md
- group: auth
  href: https://artifacts.apis.io/alura-io/security/alura-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alura-io-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.alura.io/changelog
- group: design
  href: https://artifacts.apis.io/alura-io/lifecycle/alura-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alura-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/alura-io/errors/alura-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alura-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/alura-io/conformance/alura-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alura-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alura-io/llms/alura-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alura-io-llms.txt
- group: other
  href: https://artifacts.apis.io/alura-io/a2a/alura-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/alura-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/alura-io/mcp/alura-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/alura-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/alura-io/mcp/alura-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alura-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/alura-io/well-known/alura-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alura-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/alura-io/hosts/alura-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alura-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/alura-io/integrations/alura-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alura-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alura-io/vendors/alura-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alura-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.alura.io/status
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alura.io\
- group: auth
  href: https://artifacts.apis.io/alura-io/authentication/alura-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alura-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.alura.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alura.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alura.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alura.io/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.alura.io/changelog
- group: operate
  title: ''
  type: Support
  url: https://help.alura.io/
- group: company
  title: ''
  type: Blog
  url: https://www.alura.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.alura.io/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.alura.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.alura.io/signup
- group: start
  title: ''
  type: Login
  url: https://platform.alura.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alura.io/terms-of-service
- group: commercial
  title: API terms of use
  type: TermsOfService
  url: https://docs.alura.io/legal/api-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alura.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/alura-io/security/alura-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alura-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.alura.io/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.alura.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.alura.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://docs.alura.io/legal/privacy-api
- group: other
  title: ''
  type: DataResidency
  url: https://docs.alura.io/legal/privacy-api
created: '2026-12-24'
description: Alura is an Etsy research, listing optimization and analytics platform for Etsy sellers, providing sales, revenue and keyword data for Etsy products and shops alongside optimization, analytics and marketing tools. Its public Alura API (api.alura.io/v1) is a JSON API over HTTPS with bearer API keys and a published OpenAPI 3.1 contract covering Etsy market research, saved research, a seller's own connected shops (listings, orders, reviews, customers, Etsy Ads, messages), Etsy reference data, webhooks and events, and credit usage. Alura also runs a remote MCP server at mcp.alura.io with OAuth sign-in so AI assistants such as Claude, ChatGPT and Cursor can call the same operations.
image: https://www.alura.io/og-image
jsonld:
- class_count: 2
  name: Alura Io Context
  property_count: 22
  slug: alura-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.alura.io over streamable HTTP requiring OAuth; 84 tools listed.
  name: Alura
  slug: alura
modified: '2026-12-24'
name: Alura
nav: Providers
network: true
overview: 'Alura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Etsy API, Events API, Me API, and 5 more. Tagged areas include Company, Etsy, E-Commerce, Market Research, and Seller Tools.


  The Alura catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Alura''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 43 more developer resources.'
plans:
- name: Alura Plans Pricing
  plan_count: 4
  slug: alura-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 19
  name: Alura Rate Limits
  slug: alura-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Alura API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 6
  slug: alura-io-rules
score:
  band: exemplar
  composite: 71.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.15
      facet: regulatory
      mean: 15.1
      score: 49.4
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.68
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 75.2
    developer_ergonomics: 57.6
    discoverability: 86.7
    operational_transparency: 81.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Alura Authentication
  slug: alura-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Alura Domain Security
  slug: alura-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alura Vulnerability Disclosure
  slug: alura-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 4
skills:
- name: analyze-a-shop
  slug: alura-io-analyze-a-shop
  url: https://artifacts.apis.io/alura-io/skills/alura-io-analyze-a-shop.md
- name: research-etsy-product
  slug: alura-io-research-etsy-product
  url: https://artifacts.apis.io/alura-io/skills/alura-io-research-etsy-product.md
- name: subscribe-to-shop-events
  slug: alura-io-subscribe-to-shop-events
  url: https://artifacts.apis.io/alura-io/skills/alura-io-subscribe-to-shop-events.md
- name: update-listing-safely
  slug: alura-io-update-listing-safely
  url: https://artifacts.apis.io/alura-io/skills/alura-io-update-listing-safely.md
slug: alura-io
tags:
- Company
- Etsy
- E-Commerce
- Market Research
- Seller Tools
- Analytics
- Keyword Research
- MCP
website: https://www.alura.io/
---
