---
access_model:
  confidence: high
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/grid/rate-limits/grid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grid-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://withgrid.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.saasgrid.com/
- group: operate
  title: ''
  type: Support
  url: https://help.saasgrid.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.saasgrid.com/articles/4405613168-getting-your-data-into-saasgrid
- group: company
  title: ''
  type: Blog
  url: https://www.withgrid.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.withgrid.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.withgrid.com/register
- group: start
  title: ''
  type: Login
  url: https://app.withgrid.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withgrid.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withgrid.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/grid/llms/grid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grid-llms.txt
- group: auth
  href: https://artifacts.apis.io/grid/security/grid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grid-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SaaSGrid
- group: agent
  href: https://artifacts.apis.io/grid/mcp/grid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grid-mcp.yml
- group: auth
  href: https://artifacts.apis.io/grid/authentication/grid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grid-authentication.yml
- group: design
  href: https://artifacts.apis.io/grid/conformance/grid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grid-conformance.yml
- group: auth
  href: https://artifacts.apis.io/grid/security/grid-trust-center.yml
  title: ''
  type: Compliance
  url: security/grid-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/grid/plans/grid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grid-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/grid/terms/grid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grid/privacy/grid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grid/eligibility/grid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grid-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/grid/data-license/grid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grid-data-license.yml
created: '2026-07-17'
description: Grid (formerly SaaSGrid) is a revenue operations and financial platform that gives SaaS finance teams, CFOs, and RevOps a single source of truth for pipeline, billing, ARR, retention, revenue, and cash. It connects CRMs, billing systems, and ERPs — including Salesforce, HubSpot, NetSuite, QuickBooks, Sage Intacct, and Xero — to automate invoicing and reconciliation, produce real-time ARR, NDR, and churn reporting, and power revenue forecasting and scenario planning inside shareable dashboards. Surfaced as a portfolio company of craft-ventures, kindred-ventures, and obvious-ventures.
image: https://app.saasgrid.com/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Grid operates an official REMOTE MCP server over the streamable-HTTP transport. It is the only programmatic surface Grid publishes — there is no public REST API, no OpenAPI, and no developer portal. T
  name: Grid MCP Server
  slug: grid
modified: '2026-08-13'
name: Grid
nav: Providers
network: true
overview: 'Grid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Revenue Operations, SaaS Metrics, and Billing.


  Grid''s developer surface includes documentation, support, getting-started guide, engineering blog, pricing, signup flow, authentication, and 16 more developer resources.'
plans:
- name: Grid Plans Pricing
  plan_count: 2
  slug: grid-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Grid Rate Limits
  slug: grid-rate-limits
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 28.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.0
    operational_transparency: 4.8
  previous_composite: 29.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grid/grid-2026-07-25T220324.png
security:
- kind: authentication
  name: Grid Authentication
  slug: grid-authentication
  summary_line: oauth2/http-bearer/saml2 · 3 schemes
- kind: domain-security
  name: Grid Domain Security
  slug: grid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Grid Trust Center
  slug: grid-trust-center
  summary_line: SOC 2 Type II
slug: grid
tags:
- Company
- Infrastructure
- Revenue Operations
- SaaS Metrics
- Billing
- Forecasting
- Financial Reporting
- FinOps
website: https://withgrid.com
---
