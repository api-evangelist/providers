---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, serverInfo "checkmypayrate" 1.0.0) for comparing a salary with CheckMyPayRate's OECD/Eurostat-derived statistical benchmarks. Its tools/list retu
  name: CheckMyPayRate MCP Server
  slug: checkmypayrate-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/checkmypayrate-com/plans/checkmypayrate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkmypayrate-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/checkmypayrate-com/conventions/checkmypayrate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkmypayrate-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/checkmypayrate-com/authentication/checkmypayrate-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkmypayrate-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/checkmypayrate-com/lifecycle/checkmypayrate-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/checkmypayrate-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/checkmypayrate-com/lifecycle/checkmypayrate-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/checkmypayrate-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/checkmypayrate-com/mcp/checkmypayrate-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/checkmypayrate-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/checkmypayrate-com/hosts/checkmypayrate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/checkmypayrate-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/checkmypayrate-com/integrations/checkmypayrate-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/checkmypayrate-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/checkmypayrate-com/vendors/checkmypayrate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/checkmypayrate-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://checkmypayrate.com/united-states/registered-nurses
- group: auth
  href: https://artifacts.apis.io/checkmypayrate-com/security/checkmypayrate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkmypayrate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://checkmypayrate.com/
- group: company
  title: ''
  type: About
  url: https://checkmypayrate.com/about
- group: company
  title: ''
  type: Blog
  url: https://checkmypayrate.com/insights
- group: operate
  title: ''
  type: Support
  url: https://checkmypayrate.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://checkmypayrate.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://checkmypayrate.com/terms
- group: commercial
  href: https://artifacts.apis.io/checkmypayrate-com/terms/checkmypayrate-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/checkmypayrate-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/checkmypayrate-com/privacy/checkmypayrate-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/checkmypayrate-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/checkmypayrate-com/eligibility/checkmypayrate-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/checkmypayrate-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/checkmypayrate-com/data-license/checkmypayrate-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/checkmypayrate-com-data-license.yml
created: '2026-11-03'
description: CheckMyPayRate (checkmypayrate.com) is a free, independent salary checker that compares a user's gross pay against statistical benchmarks for 20 countries and 13 sectors in each country's local currency, with monthly, annual and hourly input, net salary calculators, insights articles and a downloadable CC BY 4.0 benchmark dataset (CSV and JSON) derived from OECD average annual wages and Eurostat sector pay ratios. It was surfaced via the MCP registry harvest.
image: https://checkmypayrate.com/og-image.png
layout: provider
mcp_servers:
- description: Remote streamable-HTTP MCP server for comparing a gross annual salary with CheckMyPayRate statistical benchmarks derived from OECD and Eurostat public data.
  name: CheckMyPayRate MCP Server
  slug: checkmypayrate
modified: '2026-11-03'
name: CheckMyPayRate
nav: Providers
network: true
overview: 'CheckMyPayRate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Salary, Compensation, Benchmarks, and Labor Market Data.


  CheckMyPayRate''s developer surface includes authentication, signup flow, engineering blog, support, and 17 more developer resources.'
plans:
- name: CheckMyPayRate Plans Pricing
  plan_count: 1
  slug: checkmypayrate-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: CheckMyPayRate Rate Limits
  slug: checkmypayrate-com-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 13.3
      score: 14.1
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.07
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/checkmypayrate-com/checkmypayrate-com-2026-12-08T195906.png
security:
- kind: authentication
  name: CheckMyPayRate Authentication
  slug: checkmypayrate-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CheckMyPayRate Domain Security
  slug: checkmypayrate-com-domain-security
  summary_line: TLSv1.3
slug: checkmypayrate-com
tags:
- Company
- Salary
- Compensation
- Benchmarks
- Labor Market Data
- Open Data
- Calculators
website: https://checkmypayrate.com/
---
