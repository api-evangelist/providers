---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The Cboe LiveVol All Access API is a REST API suite offering quote and trade details for equities and options via live, delayed, and historical endpoints. Endpoint groups cover Market at a Glance (opt
  name: Cboe LiveVol All Access API
  slug: cboe-livevol-all-access-api
- description: 'Public, unauthenticated JSON endpoints served from cdn.cboe.com that back the delayed-quote pages on cboe.com. Provide delayed quotes and full option chains for equities and Cboe indices (for example '
  name: Cboe Delayed Quotes API
  slug: cboe-delayed-quotes-api
- baseURL: https://id.livevol.com
  baseurl_source: declared
  description: Cboe Global Markets API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Cboe Global Markets API
  slug: cboe-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/cboe/changelog/cboe-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cboe-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/cboe/finops/cboe-finops.yml
  title: ''
  type: FinOps
  url: finops/cboe-finops.yml
- group: design
  href: https://artifacts.apis.io/cboe/rules/cboe-rules.yml
  title: ''
  type: Spectral
  url: rules/cboe-rules.yml
- group: design
  href: https://artifacts.apis.io/cboe/json-ld/cboe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cboe-context.jsonld
- group: design
  href: https://artifacts.apis.io/cboe/vocabulary/cboe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cboe-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cboe/data-model/cboe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cboe-data-model.yml
- group: other
  href: https://artifacts.apis.io/cboe/hosts/cboe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cboe-hosts.yml
- group: build
  href: https://artifacts.apis.io/cboe/integrations/cboe-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cboe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cboe/vendors/cboe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cboe-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://ir.cboe.com/news/default.aspx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cboe
- group: company
  title: ''
  type: Website
  url: https://www.cboe.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://datashop.cboe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.livevol.com/v1/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.livevol.com/v1/docs/Help
- group: start
  title: ''
  type: GettingStarted
  url: https://api.livevol.com/v1/docs/Home/Authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://datashop.cboe.com/cboe-all-access-api
- group: start
  title: ''
  type: SignUp
  url: https://datashop.cboe.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datashop.cboe.com/data-policies
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cboe.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://datashop.cboe.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.cboe.com/insights/
- group: operate
  title: ''
  type: ChangeLog
  url: https://datashop.cboe.com/releasenotes
- group: operate
  title: ''
  type: StatusPage
  url: https://www.cboe.com/system-status/
- group: auth
  href: https://artifacts.apis.io/cboe/authentication/cboe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cboe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cboe/scopes/cboe-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cboe-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cboe/well-known/cboe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cboe-well-known.yml
- group: design
  href: https://artifacts.apis.io/cboe/conformance/cboe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cboe-conformance.yml
- group: design
  href: https://artifacts.apis.io/cboe/errors/cboe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cboe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cboe/lifecycle/cboe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cboe-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cboe/rate-limits/cboe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cboe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cboe/plans/cboe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cboe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cboe/conventions/cboe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cboe-conventions.yml
- group: start
  href: https://artifacts.apis.io/cboe/sandbox/cboe-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cboe-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cboe/mcp/cboe-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cboe-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cboe/security/cboe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cboe-domain-security.yml
- group: other
  href: https://artifacts.apis.io/cboe/privacy/cboe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cboe-privacy-policy.yml
coverage:
  checked: '2026-12-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's documented API hosts.
  evidence:
  - status: 404
    url: https://api.livevol.com/openapi.json
  - status: 0
    url: https://api.cboe.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-05'
description: Cboe Global Markets is one of the world's largest exchange holding companies, operating options, futures, equities, and FX markets including the Cboe Options Exchange, home of the VIX Index and SPX options. Cboe offers market data programmatically through the Cboe DataShop platform and the LiveVol All Access API — a REST API suite covering real-time, delayed, and historical options and equities quotes and trades, Greeks and implied volatility analytics, earnings events, custom market scanners, and trade review — secured with OAuth 2.0 via the LiveVol identity service, plus free public delayed-quote JSON endpoints that back cboe.com quote pages.
finops:
- has_sources: true
  method: derived
  name: Cboe Global Markets Finops
  primary_unit: points/mo
  service_category: ''
  slug: cboe-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cboe.png
json_schemas:
- name: PostConnectTokenRequest
  property_count: 3
  slug: cboe-post-connect-token-request
- name: PostConnectTokenResponse
  property_count: 4
  slug: cboe-post-connect-token-response
jsonld:
- class_count: 2
  name: Cboe Context
  property_count: 6
  slug: cboe-context
layout: provider
modified: '2026-07-22'
name: Cboe Global Markets
nav: Providers
network: true
overview: 'Cboe Global Markets is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Market Data, Options, Stocks, Derivatives, and Volatility.


  The Cboe Global Markets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cboe Global Markets'' developer surface includes changelog, documentation, API reference, getting-started guide, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: Cboe Global Markets Plans Pricing
  plan_count: 3
  slug: cboe-plans-pricing
- name: Cboe Global Markets Price Estimates
  plan_count: 0
  slug: cboe-price-estimates
random_paper: 9
rate_limits:
- limit_count: 4
  name: Cboe Global Markets Rate Limits
  slug: cboe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Cboe Global Markets API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: cboe-rules
scopes:
- name: Cboe Global Markets Scopes
  scope_count: 42
  slug: cboe-scopes
  summary_line: 42 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    base: 52.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.29
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 25.7
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 54.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cboe/cboe-2026-06-20T174055.png
security:
- kind: authentication
  name: Cboe Global Markets Authentication
  slug: cboe-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Cboe Global Markets Domain Security
  slug: cboe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cboe
tags:
- Market Data
- Options
- Stocks
- Derivatives
- Volatility
- Financial Markets
- Exchange
- Trading
website: https://www.cboe.com/
---
