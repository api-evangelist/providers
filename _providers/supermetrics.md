---
access_model:
  confidence: high
  label: Self-serve signup with a 14-day free trial; Data API access is a paid extra
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://supermetrics.com/pricing
  - https://docs.supermetrics.com/docs/how-to-start-a-supermetrics-free-trial.md
  - authentication
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST Product API (v2) to query marketing data from connected data sources, with synchronous and asynchronous query execution, plus a Management API for API keys, saved queries, teams, data-source logi
  name: Supermetrics API
  slug: supermetrics-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/supermetrics/mcp/supermetrics-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/supermetrics-hosted-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://supermetrics.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://supermetrics.com/products/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.supermetrics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.supermetrics.com/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.supermetrics.com/apidocs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.supermetrics.com/docs/about-supermetrics-support.md
- group: company
  title: ''
  type: Blog
  url: https://supermetrics.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/supermetrics-public
- group: commercial
  title: ''
  type: Pricing
  url: https://supermetrics.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://supermetrics.com/start-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supermetrics.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supermetrics.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.supermetrics.com
- group: operate
  href: https://artifacts.apis.io/supermetrics/changelog/supermetrics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/supermetrics-changelog.yml
- group: design
  href: https://artifacts.apis.io/supermetrics/lifecycle/supermetrics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/supermetrics-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.supermetrics.com/docs/system-updates.md
- group: auth
  href: https://artifacts.apis.io/supermetrics/authentication/supermetrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/supermetrics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/supermetrics/scopes/supermetrics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/supermetrics-scopes.yml
- group: design
  href: https://artifacts.apis.io/supermetrics/errors/supermetrics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/supermetrics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/supermetrics/conventions/supermetrics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/supermetrics-conventions.yml
- group: build
  href: https://artifacts.apis.io/supermetrics/packages/supermetrics-packages.yml
  title: ''
  type: Packages
  url: packages/supermetrics-packages.yml
- group: build
  href: https://artifacts.apis.io/supermetrics/packages/supermetrics-packages.yml
  title: ''
  type: SDKs
  url: packages/supermetrics-packages.yml
- group: build
  href: https://artifacts.apis.io/supermetrics/cli/supermetrics-cli.yml
  title: ''
  type: CLI
  url: cli/supermetrics-cli.yml
- group: design
  href: https://artifacts.apis.io/supermetrics/components/supermetrics-components.yml
  title: ''
  type: Components
  url: components/supermetrics-components.yml
- group: agent
  href: https://artifacts.apis.io/supermetrics/mcp/supermetrics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/supermetrics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/supermetrics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/supermetrics/llms/supermetrics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/supermetrics-llms.txt
- group: agent
  href: https://artifacts.apis.io/supermetrics/well-known/supermetrics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/supermetrics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/supermetrics/well-known/supermetrics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/supermetrics-security.txt
- group: design
  href: https://artifacts.apis.io/supermetrics/conformance/supermetrics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supermetrics-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.supermetrics.com/
- group: auth
  href: https://artifacts.apis.io/supermetrics/security/supermetrics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/supermetrics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/supermetrics/security/supermetrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supermetrics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/supermetrics/security/supermetrics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/supermetrics-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://supermetrics.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/supermetrics/plans/supermetrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supermetrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/supermetrics/rate-limits/supermetrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/supermetrics-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/supermetrics/data-model/supermetrics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/supermetrics-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/supermetrics/terms/supermetrics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/supermetrics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/supermetrics/privacy/supermetrics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/supermetrics-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/supermetrics/deprecation/supermetrics-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/supermetrics-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/supermetrics/eligibility/supermetrics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/supermetrics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/supermetrics/ai-preferences/supermetrics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/supermetrics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/supermetrics/data-license/supermetrics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/supermetrics-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supermetrics-public/supermetrics-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supermetrics-public/claude-marketing-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/supermetrics-public/connector-builder-plugin
created: '2026-07-17'
description: Supermetrics is a marketing intelligence platform that automates the pipeline of marketing and advertising data from 100+ sources (Google Ads, Facebook/Meta Ads, TikTok, Google Analytics, LinkedIn Ads, and more) into spreadsheets, BI tools, and data warehouses. Its public Product API (v2) lets developers query that data programmatically over REST, run long-running extracts asynchronously, and manage teams, saved queries, data-source logins, and Data Warehouse backfills via a Management API. Authentication is by API key (Bearer) or a full OAuth2/OIDC flow, and Supermetrics also ships an official Python SDK, a Go CLI, an n8n node, and a hosted MCP server for connecting AI assistants to live marketing data.
finops:
- has_sources: true
  method: derived
  name: Supermetrics Finops
  primary_unit: month, billed monthly
  service_category: ''
  slug: supermetrics-finops
  template: false
image: https://supermetrics.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.supermetrics.com over HTTP.
  name: Supermetrics MCP Server
  slug: supermetrics
modified: '2026-08-13'
name: Supermetrics
nav: Providers
network: true
overview: 'Supermetrics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Analytics, Advertising, and Data.


  Supermetrics'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Supermetrics Plans Pricing
  plan_count: 5
  slug: supermetrics-plans-pricing
- name: Supermetrics Price Estimates
  plan_count: 0
  slug: supermetrics-price-estimates
random_paper: 38
rate_limits:
- limit_count: 3
  name: Supermetrics Rate Limits
  slug: supermetrics-rate-limits
scopes:
- name: Supermetrics Scopes
  scope_count: 13
  slug: supermetrics-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 53.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.26
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supermetrics/supermetrics-2026-08-17T082204.png
security:
- kind: authentication
  name: Supermetrics Authentication
  slug: supermetrics-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Supermetrics Domain Security
  slug: supermetrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Supermetrics Vulnerability Disclosure
  slug: supermetrics-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Supermetrics Trust Center
  slug: supermetrics-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 2
skills:
- name: Onboard an end user's data source with a login link
  slug: supermetrics-onboard-data-source
  url: https://artifacts.apis.io/supermetrics/skills/supermetrics-onboard-data-source.md
- name: Query marketing data (sync and async)
  slug: supermetrics-query-marketing-data
  url: https://artifacts.apis.io/supermetrics/skills/supermetrics-query-marketing-data.md
slug: supermetrics
tags:
- Company
- Marketing
- Analytics
- Advertising
- Data
- Reporting
- Business Intelligence
- Data Warehouse
website: https://supermetrics.com
---
