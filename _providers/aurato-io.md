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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Aurato Agentic Access
  operation_count: 76
  slug: aurato-io-agentic-access
  summary_line: 76 operations
api_count: 1
apis:
- description: Remote, stateless streamable-HTTP MCP server exposing the Aurato Graph to AI agents through twelve read-only tools for exploring entities, measurements, relationships and sources, reading payments new
  name: Aurato Graph MCP
  slug: aurato-graph-mcp
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Banks records and their Graph context.
  name: Aurato Banks API
  slug: aurato-io-banks-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: BIC and SWIFT institution records.
  name: Aurato BIC API
  slug: aurato-io-bic-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Bank and clearing-system member codes.
  name: Aurato BSC API
  slug: aurato-io-bsc-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Card-product catalog records.
  name: Aurato Cards API
  slug: aurato-io-cards-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Currencies records and their Graph context.
  name: Aurato Currencies API
  slug: aurato-io-currencies-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Published events with local dates, locations, organizers and sources.
  name: Aurato Events API
  slug: aurato-io-events-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: IIN and BIN range records and prefix lookup.
  name: Aurato IIN API
  slug: aurato-io-iin-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Markets records and their Graph context.
  name: Aurato Markets API
  slug: aurato-io-markets-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Canonical merchant category codes and network variants.
  name: Aurato MCC API
  slug: aurato-io-mcc-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Published payments news summaries, full articles and sources.
  name: Aurato News API
  slug: aurato-io-news-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Operators records and their Graph context.
  name: Aurato Operators API
  slug: aurato-io-operators-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Payment Methods records and their Graph context.
  name: Aurato Payment Methods API
  slug: aurato-io-payment-methods-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: PSPs records and their Graph context.
  name: Aurato PSPs API
  slug: aurato-io-psps-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Regulations records and their Graph context.
  name: Aurato Regulations API
  slug: aurato-io-regulations-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Regulators records and their Graph context.
  name: Aurato Regulators API
  slug: aurato-io-regulators-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Schemes records and their Graph context.
  name: Aurato Schemes API
  slug: aurato-io-schemes-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Standards records and their Graph context.
  name: Aurato Standards API
  slug: aurato-io-standards-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Public API discovery and health.
  name: Aurato System API
  slug: aurato-io-system-api
- baseURL: https://api.aurato.io
  baseurl_source: declared
  description: Systems records and their Graph context.
  name: Aurato Systems API
  slug: aurato-io-systems-api
artifact_total: 38
common:
- group: agent
  href: https://artifacts.apis.io/aurato-io/agentic-access/aurato-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aurato-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/aurato-io/rate-limits/aurato-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aurato-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aurato-io/plans/aurato-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aurato-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aurato-io/rules/aurato-io-rules.yml
  title: ''
  type: Spectral
  url: rules/aurato-io-rules.yml
- group: design
  href: https://artifacts.apis.io/aurato-io/json-ld/aurato-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aurato-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/aurato-io/vocabulary/aurato-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aurato-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aurato-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aurato-io/data-model/aurato-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aurato-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/aurato-io/conventions/aurato-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aurato-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aurato-io/scopes/aurato-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aurato-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://aurato.io/help#status
- group: design
  href: https://artifacts.apis.io/aurato-io/lifecycle/aurato-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aurato-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aurato-io/errors/aurato-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aurato-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aurato-io/conformance/aurato-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aurato-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/aurato-io/mcp/aurato-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aurato-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aurato-io/mcp/aurato-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aurato-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aurato-io/well-known/aurato-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aurato-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aurato-io/hosts/aurato-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aurato-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aurato-io/integrations/aurato-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aurato-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aurato-io/vendors/aurato-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aurato-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aurato-io/authentication/aurato-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aurato-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aurato-io/security/aurato-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurato-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aurato.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aurato.io/graph
- group: docs
  title: ''
  type: Documentation
  url: https://aurato.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://aurato.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aurato.io/docs
- group: operate
  title: ''
  type: Support
  url: https://aurato.io/help
- group: operate
  title: ''
  type: Contact
  url: https://aurato.io/contact
- group: company
  title: ''
  type: Blog
  url: https://aurato.io/blog
- group: company
  title: ''
  type: Newsroom
  url: https://aurato.io/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auratohq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aurato.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aurato.io/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/auratohq
- group: other
  title: ''
  type: X
  url: https://x.com/auratohq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@AuratoHQ
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://aurato.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aurato.io/privacy
created: '2026-12-24'
description: 'Aurato is a source-linked reference graph of global payments: payment methods, markets, schemes, payment systems, operators, PSPs, banks, regulators, regulations, standards, card products, payments news and industry events, plus IIN/BIN, BIC, MCC and bank sort/clearing code lookups. The Aurato Graph is published through Atlas (a public web explorer), a read-only REST API at api.aurato.io authenticated with account-owned bearer keys, and a remote MCP server at mcp.aurato.io that agents connect to with OAuth or an API key.'
image: https://aurato.io/pwa/icon-512.png
json_schemas:
- name: HealthResponse
  property_count: 3
  slug: aurato-io-health-response
- name: IdentifierCollectionResponse
  property_count: 3
  slug: aurato-io-identifier-collection-response
- name: MeasurementsResponse
  property_count: 3
  slug: aurato-io-measurements-response
- name: NewsCollectionResponse
  property_count: 0
  slug: aurato-io-news-collection-response
- name: SchemeHistoryResponse
  property_count: 3
  slug: aurato-io-scheme-history-response
- name: SchemeProfileResponse
  property_count: 3
  slug: aurato-io-scheme-profile-response
jsonld:
- class_count: 32
  name: Aurato Io Context
  property_count: 126
  slug: aurato-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.aurato.io requiring OAuth; 12 tools listed.
  name: Aurato Graph MCP
  slug: aurato-graph-mcp
modified: '2026-12-24'
name: Aurato
nav: Providers
network: true
overview: 'Aurato publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Banks API, BIC API, BSC API, and 17 more. Tagged areas include Company, Payments, Payment Methods, Reference Data, and Banking.


  The Aurato catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aurato''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, YouTube channel, and 32 more developer resources.'
plans:
- name: Aurato Plans Pricing
  plan_count: 3
  slug: aurato-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Aurato Rate Limits
  slug: aurato-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Aurato API Rules
  rule_count: 60
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 8
  slug: aurato-io-rules
scopes:
- name: Aurato Scopes
  scope_count: 2
  slug: aurato-io-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.78
      facet: regulatory
      mean: 19.5
      score: 31.4
      weight: 0.15
    base: 55.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.44
  coverage:
    artifact_dirs: 25
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 84.1
    developer_ergonomics: 57.6
    discoverability: 70.0
    operational_transparency: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Aurato Authentication
  slug: aurato-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Aurato Domain Security
  slug: aurato-io-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: aurato-io-identifier-lookup
  slug: aurato-io-identifier-lookup
  url: https://artifacts.apis.io/aurato-io/skills/aurato-io-identifier-lookup.md
- name: aurato-io-market-payment-landscape
  slug: aurato-io-market-payment-landscape
  url: https://artifacts.apis.io/aurato-io/skills/aurato-io-market-payment-landscape.md
- name: aurato-io-payments-news-events
  slug: aurato-io-payments-news-events
  url: https://artifacts.apis.io/aurato-io/skills/aurato-io-payments-news-events.md
slug: aurato-io
tags:
- Company
- Payments
- Payment Methods
- Reference Data
- Banking
- Card Data
- MCP
- Financial Data
website: https://aurato.io/
---
