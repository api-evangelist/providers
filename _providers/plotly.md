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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: A remote Model Context Protocol server published by Plotly that lets AI agents search and read the Dash documentation directly. Exposes list_pages, search_pages and get_page_as_markdown. Authenticated
  name: Dash Docs MCP Server
  slug: dash-docs-mcp-server
- description: The first-party GraphQL management API for Dash Enterprise, served from each customer's own Dash Enterprise host at /Manager/graphql. Covers app lifecycle, collaborators, environment variables, linked
  name: Dash Enterprise GraphQL API
  slug: dash-enterprise-graphql-api
artifact_total: 11
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/plotly/dds-client/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/plotly/security/plotly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plotly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plotly.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dash.plotly.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dash.plotly.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dash.plotly.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://dash.plotly.com/installation
- group: operate
  title: ''
  type: Support
  url: https://dash.plotly.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.plotly.com/
- group: company
  title: ''
  type: Blog
  url: https://plotly.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plotly
- group: commercial
  title: ''
  type: Pricing
  url: https://plotly.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://signin.cloud.plotly.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plotly.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plotly.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://plotly.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.plotly.com/
- group: auth
  title: ''
  type: Compliance
  url: https://plotly.com/security/
- group: agent
  href: https://artifacts.apis.io/plotly/well-known/plotly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plotly-well-known.yml
- group: agent
  href: https://artifacts.apis.io/plotly/mcp/plotly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plotly-mcp.yml
- group: docs
  href: https://artifacts.apis.io/plotly/graphql/plotly-dash-enterprise-graphql.yml
  title: ''
  type: GraphQL
  url: graphql/plotly-dash-enterprise-graphql.yml
- group: agent
  href: https://artifacts.apis.io/plotly/llms/plotly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plotly-llms.txt
- group: build
  href: https://artifacts.apis.io/plotly/packages/plotly-packages.yml
  title: ''
  type: Packages
  url: packages/plotly-packages.yml
- group: build
  href: https://artifacts.apis.io/plotly/packages/plotly-packages.yml
  title: ''
  type: SDKs
  url: packages/plotly-packages.yml
- group: build
  href: https://artifacts.apis.io/plotly/cli/plotly-cli.yml
  title: ''
  type: CLI
  url: cli/plotly-cli.yml
- group: commercial
  href: https://artifacts.apis.io/plotly/plans/plotly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plotly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/plotly/rate-limits/plotly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plotly-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/plotly/authentication/plotly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plotly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plotly/scopes/plotly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plotly-scopes.yml
- group: design
  href: https://artifacts.apis.io/plotly/conformance/plotly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plotly-conformance.yml
- group: design
  href: https://artifacts.apis.io/plotly/lifecycle/plotly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plotly-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/plotly/changelog/plotly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/plotly-changelog.yml
- group: design
  href: https://artifacts.apis.io/plotly/conventions/plotly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plotly-conventions.yml
- group: design
  href: https://artifacts.apis.io/plotly/errors/plotly-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/plotly-error-codes.yml
- group: design
  href: https://artifacts.apis.io/plotly/components/plotly-components.yml
  title: ''
  type: Components
  url: components/plotly-components.yml
- group: design
  href: https://artifacts.apis.io/plotly/data-model/plotly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plotly-data-model.yml
- group: auth
  href: https://artifacts.apis.io/plotly/security/plotly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plotly-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/plotly/terms/plotly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plotly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plotly/compliance/plotly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plotly-compliance.yml
- group: other
  href: https://artifacts.apis.io/plotly/eligibility/plotly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plotly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/plotly/data-license/plotly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plotly-data-license.yml
created: '2026-08-26'
description: Plotly is a Montreal-based data visualization and analytics company behind the open-source Plotly graphing libraries (plotly.js, plotly.py, Plotly.R, Plotly.NET, plotly.rs, Dash.jl) and the Dash framework for building interactive analytical web applications in Python. Its commercial products are Plotly Studio, an AI-native desktop application that generates Dash data apps from a dataset; Plotly Cloud, the hosted publishing and sharing platform for Dash and Studio apps; and Dash Enterprise, the self-hosted data app platform used by financial services, healthcare and life sciences, energy, and retail organizations. Plotly's machine-readable surfaces are a remote Dash Docs MCP server, an OAuth 2.1/OIDC authorization server for Plotly Cloud, and a first-party GraphQL management API for Dash Enterprise. The legacy Chart Studio Cloud REST API was retired on 2025-10-31.
finops:
- has_sources: true
  method: derived
  name: Plotly Finops
  primary_unit: creator seat
  service_category: ''
  slug: plotly-finops
  template: false
image: https://plotly.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at dash.plotly.com over HTTP requiring OAuth; 3 tools listed.
  name: Plotly MCP Server
  slug: plotly-dash-documentation
modified: '2026-08-26'
name: Plotly
nav: Providers
network: true
overview: 'Plotly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Visualization, Analytics, Data Apps, and Business Intelligence.


  Plotly''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Plotly Plans Pricing
  plan_count: 4
  slug: plotly-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Plotly Rate Limits
  slug: plotly-rate-limits
scopes:
- name: Plotly Scopes
  scope_count: 4
  slug: plotly-scopes
  summary_line: 4 scopes · authorization_code/refresh_token/device_code/client_credentials
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 45.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.88
  coverage:
    artifact_dirs: 31
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 49.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plotly/plotly-2026-09-02T151532.png
security:
- kind: authentication
  name: Plotly Authentication
  slug: plotly-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Plotly Domain Security
  slug: plotly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plotly Vulnerability Disclosure
  slug: plotly-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Plotly Trust Center
  slug: plotly-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 42001
slug: plotly
tags:
- Company
- Data Visualization
- Analytics
- Data Apps
- Business Intelligence
- Open Source
- Python
- JavaScript
- Charts
- Dashboards
- Developer Tools
- MCP
website: https://plotly.com
---
