---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Reflexivity's institutional REST API. Documented by the company as "JSON REST based services" whose requests are authenticated with an OAuth 2.0 Bearer token obtained from the Reflexivity OAuth servic
  name: Reflexivity API
  slug: reflexivity-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/reflexivity/rate-limits/reflexivity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reflexivity-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://reflexivity.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.tgl.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.tgl.ai/
- group: company
  title: ''
  type: Blog
  url: https://reflexivity.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://support.reflexivity.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://reflexivity.com/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reflexivity.com/en/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reflexivity.com/en/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reflexivity.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://reflexivity.com/en#solutions
- group: agent
  href: https://artifacts.apis.io/reflexivity/well-known/reflexivity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reflexivity-well-known.yml
- group: design
  href: https://artifacts.apis.io/reflexivity/lifecycle/reflexivity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reflexivity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/reflexivity/conformance/reflexivity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reflexivity-conformance.yml
- group: auth
  href: https://artifacts.apis.io/reflexivity/conformance/reflexivity-conformance.yml
  title: ''
  type: Compliance
  url: conformance/reflexivity-conformance.yml
- group: auth
  href: https://artifacts.apis.io/reflexivity/security/reflexivity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reflexivity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/reflexivity/llms/reflexivity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reflexivity-llms.txt
- group: commercial
  href: https://artifacts.apis.io/reflexivity/plans/reflexivity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reflexivity-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/reflexivity/packages/reflexivity-packages.yml
  title: ''
  type: Packages
  url: packages/reflexivity-packages.yml
- group: commercial
  href: https://artifacts.apis.io/reflexivity/terms/reflexivity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reflexivity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reflexivity/privacy/reflexivity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reflexivity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reflexivity/eligibility/reflexivity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reflexivity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reflexivity/ai-preferences/reflexivity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reflexivity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reflexivity/data-license/reflexivity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reflexivity-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Reflexivity markets a RESTful API and its own docs say the endpoints are "detailed in the OpenAPI specifications within the service documentation", but that documentation host (api-docs.tgl.ai) 301s to docs.reflexivity.com and returns a Theneo "no-project-found?reason=PASSWORD_PROTECTED" interstitial, while the spec paths under the live API host answer 401 rather than 404 — the contract exists and is served, only never anonymously.
  evidence:
  - status: 301
    url: https://api-docs.tgl.ai/
  - status: 200
    url: https://docs.reflexivity.com/no-project-found?reason=PASSWORD_PROTECTED
  - status: 401
    url: https://api.reflexivity.com/alfred/v1/openapi.json
  - status: 404
    url: https://api.reflexivity.com/openapi.json
  - status: 200
    url: https://identity.reflexivity.com/.well-known/oauth-authorization-server
  reason: customer-only-docs
  state: gated
created: '2026-08-26'
description: Reflexivity (founded 2019 in New York as Toggle AI) is an institutional investment analysis platform that pairs licensed market data from S&P Global, LSEG Datastream, Cboe and Nasdaq with explainable AI agents that write and execute code to answer research questions across more than 40,000 stocks, bonds and commodities. Its published capabilities are Deep Research, Knowledge Graph, Portfolio Insights, Scenario Analysis, Document Intelligence and Smart Screening, delivered through a browser terminal and through a RESTful API sold to technology teams for custom model deployment, white-label distribution and real-time data feeds. The company raised a $30M Series B in October 2024 led by Greycroft with Interactive Brokers participating, is SOC 2 Type 2 audited annually, and gates both API credentials and its API reference behind a sales relationship.
image: https://reflexivity.com/favicon.ico
layout: provider
modified: '2026-08-26'
name: Reflexivity
nav: Providers
network: true
overview: 'Reflexivity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Investment Analysis, Market Data, and Artificial Intelligence.


  Reflexivity''s developer surface includes documentation, API reference, engineering blog, support, signup flow, pricing, and 18 more developer resources.'
plans:
- name: Reflexivity Plans Pricing
  plan_count: 0
  slug: reflexivity-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Reflexivity Rate Limits
  slug: reflexivity-rate-limits
scopes:
- name: Reflexivity Scopes
  scope_count: 23
  slug: reflexivity-scopes
  summary_line: 23 scopes
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 20.6
      score: 33.8
      weight: 0.15
    base: 24.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reflexivity/reflexivity-2026-09-02T153231.png
security:
- kind: authentication
  name: Reflexivity Authentication
  slug: reflexivity-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Reflexivity Domain Security
  slug: reflexivity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reflexivity
tags:
- Company
- Financial Services
- Investment Analysis
- Market Data
- Artificial Intelligence
- Machine Learning
- Fintech
- Research
- Knowledge Graph
- Agents
website: https://reflexivity.com/en
---
