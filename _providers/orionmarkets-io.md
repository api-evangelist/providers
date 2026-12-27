---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
    mcp_server: verified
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
  score: 45.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.orionmarkets.io/v1
  baseurl_source: declared
  description: 'REST API for foreign trade shipment data: search companies by name or tax ID, company profiles and due diligence, suppliers and buyers by HS code, market analytics reports, export-market ranking, trad'
  name: ORIONMarkets.io REST API
  slug: orionmarkets-io-rest-api
- description: Remote Model Context Protocol server (Streamable HTTP, stateless) that lets Claude, ChatGPT, Cursor and custom agents search companies, find suppliers and buyers, check companies, analyse markets, ask
  name: ORIONMarkets.io MCP Server
  slug: orionmarkets-io-mcp-server
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/orionmarkets-io/rate-limits/orionmarkets-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orionmarkets-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orionmarkets-io/plans/orionmarkets-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orionmarkets-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/rules/orionmarkets-io-rules.yml
  title: ''
  type: Spectral
  url: rules/orionmarkets-io-rules.yml
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/json-ld/orionmarkets-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orionmarkets-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/vocabulary/orionmarkets-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orionmarkets-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orionmarkets-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/data-model/orionmarkets-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orionmarkets-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/orionmarkets-io/changelog/orionmarkets-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orionmarkets-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/conventions/orionmarkets-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orionmarkets-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/orionmarkets-io/authentication/orionmarkets-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orionmarkets-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orionmarkets-io/scopes/orionmarkets-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orionmarkets-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/lifecycle/orionmarkets-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orionmarkets-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/errors/orionmarkets-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/orionmarkets-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/orionmarkets-io/conformance/orionmarkets-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orionmarkets-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orionmarkets-io/llms/orionmarkets-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orionmarkets-io-llms.txt
- group: build
  href: https://artifacts.apis.io/orionmarkets-io/mcp/orionmarkets-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/orionmarkets-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orionmarkets-io/mcp/orionmarkets-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orionmarkets-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orionmarkets-io/well-known/orionmarkets-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orionmarkets-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/orionmarkets-io/hosts/orionmarkets-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/orionmarkets-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/orionmarkets-io/integrations/orionmarkets-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/orionmarkets-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/orionmarkets-io/security/orionmarkets-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orionmarkets-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orionmarkets.io/
- group: docs
  title: ''
  type: Documentation
  url: https://orionmarkets.io/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://orionmarkets.io/api/docs/
- group: docs
  title: Guides
  type: Documentation
  url: https://orionmarkets.io/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://orionmarkets.io/whats-new/
- group: commercial
  title: ''
  type: Pricing
  url: https://orionmarkets.io/pay/
- group: start
  title: ''
  type: SignUp
  url: https://orionmarkets.io/register/
- group: start
  title: ''
  type: Login
  url: https://orionmarkets.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orionmarkets.io/offer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orionmarkets.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://orionmarkets.io/faq/
- group: operate
  title: ''
  type: Contact
  url: https://orionmarkets.io/contacts/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orionmarkets-io
- group: agent
  title: ''
  type: LLMsTxt
  url: https://orionmarkets.io/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://orionmarkets.io/data-request/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.orionmarkets.io/mcp
  - status: 401
    url: https://api.orionmarkets.io/v1/graphql
  - status: 403
    url: https://orionmarkets.io/mcp
  - status: 200
    url: https://orionmarkets.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: ORIONMarkets.io is a foreign trade intelligence platform built on import and export shipment records. It offers importer and exporter company profiles, market analysis by HS product code, search for foreign buyers and suppliers, export-market ranking, trade trends, country overviews, monitoring alerts and a personal AI trade analyst, exposed to developers through a Bearer-key REST API at api.orionmarkets.io/v1 and a remote Streamable HTTP MCP server for AI assistants.
image: https://orionmarkets.io/assets/favicon/web-app-manifest-512x512.png
json_schemas:
- name: GetV1BillingResponse
  property_count: 4
  slug: orionmarkets-io-get-v1-billing-response
- name: GetV1CompanyOpportunitiesResponse
  property_count: 3
  slug: orionmarkets-io-get-v1-company-opportunities-response
- name: GetV1FindMarketsResponse
  property_count: 3
  slug: orionmarkets-io-get-v1-find-markets-response
- name: GetV1SearchResponse
  property_count: 4
  slug: orionmarkets-io-get-v1-search-response
- name: GetV1TrendsCellResponse
  property_count: 2
  slug: orionmarkets-io-get-v1-trends-cell-response
- name: GetV1TrendsResponse
  property_count: 3
  slug: orionmarkets-io-get-v1-trends-response
jsonld:
- class_count: 48
  name: Orionmarkets Io Context
  property_count: 50
  slug: orionmarkets-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.orionmarkets.io over streamable HTTP requiring OAuth; 36 tools listed.
  name: ORIONMarkets.io MCP Server
  slug: orionmarkets-io-mcp-server
modified: '2026-12-25'
name: ORIONMarkets.io
nav: Providers
network: true
overview: 'ORIONMarkets.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Trade Data, Import Export, Supply Chain, and Market Intelligence.


  The ORIONMarkets.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ORIONMarkets.io''s developer surface includes changelog, authentication, documentation, API reference, pricing, signup flow, support, and 29 more developer resources.'
plans:
- name: ORIONMarkets.io Plans Pricing
  plan_count: 3
  slug: orionmarkets-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: ORIONMarkets.io Rate Limits
  slug: orionmarkets-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ORIONMarkets.io API Rules
  rule_count: 47
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 6
  slug: orionmarkets-io-rules
scopes:
- name: ORIONMarkets.io Scopes
  scope_count: 1
  slug: orionmarkets-io-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 43.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.87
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
    contract_quality: 30.1
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 47.6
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
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ORIONMarkets.io Authentication
  slug: orionmarkets-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ORIONMarkets.io Domain Security
  slug: orionmarkets-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: orionmarkets-io-analyse-a-market
  slug: orionmarkets-io-analyse-a-market
  url: https://artifacts.apis.io/orionmarkets-io/skills/orionmarkets-io-analyse-a-market.md
- name: orionmarkets-io-company-due-diligence
  slug: orionmarkets-io-company-due-diligence
  url: https://artifacts.apis.io/orionmarkets-io/skills/orionmarkets-io-company-due-diligence.md
- name: orionmarkets-io-find-suppliers-or-buyers
  slug: orionmarkets-io-find-suppliers-or-buyers
  url: https://artifacts.apis.io/orionmarkets-io/skills/orionmarkets-io-find-suppliers-or-buyers.md
- name: orionmarkets-io-monitor-companies-and-markets
  slug: orionmarkets-io-monitor-companies-and-markets
  url: https://artifacts.apis.io/orionmarkets-io/skills/orionmarkets-io-monitor-companies-and-markets.md
slug: orionmarkets-io
tags:
- Company
- Trade Data
- Import Export
- Supply Chain
- Market Intelligence
- Company Data
- MCP
website: https://orionmarkets.io/
---
