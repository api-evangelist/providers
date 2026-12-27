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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FinData Agentic Access
  operation_count: 8
  slug: findata-com-agentic-access
  summary_line: 8 operations
api_count: 3
apis:
- baseURL: https://api.findata.com
  baseurl_source: declared
  description: Company lookup
  name: FinData Companies API
  slug: findata-com-companies-api
- baseURL: https://api.findata.com
  baseurl_source: declared
  description: Reported corporate-action facts
  name: FinData Corporate actions API
  slug: findata-com-corporate-actions-api
- baseURL: https://api.findata.com
  baseurl_source: declared
  description: Metric definitions and reported observations
  name: FinData Fundamentals API
  slug: findata-com-fundamentals-api
- description: Read-only remote Streamable HTTP MCP server that lets OAuth-capable agent clients search companies and retrieve SEC-reported fundamentals, filings, structured filing facts and reported corporate-actio
  name: FinData MCP Server
  slug: findata-com-mcp-server
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/findata-com/capabilities/findata-com-capability-edges.yml
  title: FinData Business Capability Map
  type: CapabilityMap
  url: capabilities/findata-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/findata-com/rate-limits/findata-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/findata-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/findata-com/conventions/findata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/findata-com-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://findata.com/status.html
- group: design
  href: https://artifacts.apis.io/findata-com/json-ld/findata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/findata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/findata-com/data-model/findata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/findata-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/findata-com/changelog/findata-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/findata-com-changelog.yml
- group: start
  href: https://artifacts.apis.io/findata-com/sandbox/findata-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/findata-com-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://findata.com/security.html
- group: operate
  title: ''
  type: Deprecation
  url: https://findata.com/deprecation
- group: design
  href: https://artifacts.apis.io/findata-com/lifecycle/findata-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/findata-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/findata-com/llms/findata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findata-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/findata-com/well-known/findata-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/findata-com-security.txt
- group: agent
  href: https://artifacts.apis.io/findata-com/well-known/findata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findata-com-well-known.yml
- group: start
  title: ''
  type: Sandbox
  url: https://findata.com/sandbox
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findata.com/privacy
- group: auth
  href: https://artifacts.apis.io/findata-com/security/findata-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/findata-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/findata-com/agentic-access/findata-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/findata-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/findata-com/plans/findata-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findata-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/findata-com/rules/findata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/findata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/findata-com/vocabulary/findata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/findata-com/errors/findata-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/findata-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/findata-com/conformance/findata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findata-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/findata-com/hosts/findata-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/findata-com/vendors/findata-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findata-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.findata.com/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/findata-com/scopes/findata-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/findata-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/findata-com/authentication/findata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/findata-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/findata-com/security/findata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findata.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.findata.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.findata.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.findata.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://findata.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.findata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://findata.com/docs
created: '2026-11-13'
description: FinData provides financial data and SEC fundamentals through its API, offering market data, historical fundamentals, and company financial statements. Users can explore revenue, net income, cash flow, assets, liabilities, and other key metrics for public companies, with data sourced directly from SEC filings. The platform aims to give researchers, analysts, and developers a clearer perspective on company performance and market trends, supporting integration into research workflows and applications.
image: https://findata.com/social-preview-branded.png
jsonld:
- class_count: 1
  name: Findata Com Context
  property_count: 3
  slug: findata-com-context
layout: provider
mcp_servers:
- description: Read-only Streamable HTTP MCP server for SEC-reported company fundamentals, filings, structured filing facts and reported corporate-action facts.
  name: FinData MCP
  slug: findata-mcp
modified: '2026-12-03'
name: FinData
nav: Providers
network: true
overview: 'FinData publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Companies API, Corporate actions API, Fundamentals API, and 1 more. Tagged areas include Financial Data, SEC Fundamentals, Market Data, Research, and SEC Filings.


  The FinData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FinData''s developer surface includes changelog, sandbox, authentication, documentation, engineering blog, pricing, support, and 29 more developer resources.'
plans:
- name: FinData Plans Pricing
  plan_count: 3
  slug: findata-com-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: FinData Rate Limits
  slug: findata-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: FinData API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: findata-com-rules
scopes:
- name: FinData Scopes
  scope_count: 1
  slug: findata-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 20.6
      score: 38.8
      weight: 0.15
    base: 58.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.32
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.9
    developer_ergonomics: 51.2
    discoverability: 90.0
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: FinData Authentication
  slug: findata-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: FinData Domain Security
  slug: findata-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FinData Vulnerability Disclosure
  slug: findata-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: findata-com
tags:
- Financial Data
- SEC Fundamentals
- Market Data
- Research
- SEC Filings
- MCP
website: https://findata.com
---
