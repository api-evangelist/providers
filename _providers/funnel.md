---
access_model:
  confidence: high
  label: Demo/sales required
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - authentication
  - https://funnel.io/pricing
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
    error_semantics: derived
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'The Funnel Control Plane API provides configuration-management operations for a Funnel subscription — workspaces, data sources, custom dimensions and metrics, and data exports to BigQuery, Snowflake, '
  name: Funnel Control Plane API
  slug: funnel-control-plane-api
- description: Funnel MCP is Funnel's first-party hosted, remote Model Context Protocol server. It exposes a Funnel workspace's harmonized cross-channel marketing data, semantic field definitions and workspace conte
  name: Funnel MCP
  slug: funnel-mcp
- description: The Funnel File Import Webhook API is a documented inbound HTTP endpoint that lets a customer hand Funnel links to data files for ingestion into a File Import data source. A per-source webhook URL and
  name: Funnel File Import Webhook API
  slug: funnel-file-import-webhook-api
artifact_total: 14
asyncapis:
- description: ''
  name: Funnel Webhooks
  slug: funnel-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://funnel.io/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://funnel.io/
- group: docs
  title: ''
  type: Documentation
  url: https://help.funnel.io/en/
- group: docs
  title: ''
  type: APIReference
  url: https://registry.terraform.io/providers/funnel-io/funnel/latest/docs
- group: company
  title: ''
  type: Blog
  url: https://funnel.io/blog
- group: operate
  title: ''
  type: Support
  url: https://help.funnel.io/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://funnel.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.funnel.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://funnel.io/general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://funnel.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/funnel-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.funnel.io
- group: build
  href: https://artifacts.apis.io/funnel/packages/funnel-packages.yml
  title: ''
  type: Packages
  url: packages/funnel-packages.yml
- group: build
  href: https://artifacts.apis.io/funnel/packages/funnel-packages.yml
  title: ''
  type: SDKs
  url: packages/funnel-packages.yml
- group: auth
  href: https://artifacts.apis.io/funnel/authentication/funnel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/funnel-authentication.yml
- group: design
  href: https://artifacts.apis.io/funnel/conventions/funnel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/funnel-conventions.yml
- group: design
  href: https://artifacts.apis.io/funnel/data-model/funnel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/funnel-data-model.yml
- group: design
  href: https://artifacts.apis.io/funnel/lifecycle/funnel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/funnel-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/funnel/changelog/funnel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/funnel-changelog.yml
- group: design
  href: https://artifacts.apis.io/funnel/conformance/funnel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/funnel-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://funnel.io/funnel-information-security-overview
- group: auth
  href: https://artifacts.apis.io/funnel/security/funnel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/funnel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/funnel/security/funnel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funnel-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/funnel/llms/funnel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/funnel-llms.txt
- group: agent
  href: https://artifacts.apis.io/funnel/well-known/funnel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/funnel-well-known.yml
- group: agent
  href: https://artifacts.apis.io/funnel/mcp/funnel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/funnel-mcp.yml
- group: auth
  href: https://artifacts.apis.io/funnel/scopes/funnel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/funnel-scopes.yml
- group: design
  href: https://artifacts.apis.io/funnel/errors/funnel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/funnel-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/funnel/rate-limits/funnel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/funnel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/funnel/plans/funnel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/funnel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/funnel/asyncapi/funnel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/funnel-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/funnel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: Quickstart
  url: https://help.funnel.io/en/articles/15014203-quick-start-guide-using-funnel-mcp
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.funnel.io/en/
- group: start
  title: ''
  type: Login
  url: https://app.funnel.io/
- group: commercial
  href: https://artifacts.apis.io/funnel/terms/funnel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/funnel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/funnel/privacy/funnel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/funnel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/funnel/compliance/funnel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/funnel-compliance.yml
- group: other
  href: https://artifacts.apis.io/funnel/eligibility/funnel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/funnel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/funnel/data-license/funnel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/funnel-data-license.yml
created: '2026-07-17'
description: Funnel (funnel.io) is a marketing intelligence and marketing data hub that helps agencies and brands become more data-driven. It connects to hundreds of advertising, analytics, CRM, and social data platforms, then automatically collects, normalizes, and transforms that marketing data into a single, business-ready model. Funnel exports the harmonized data to cloud data warehouses (BigQuery, Snowflake), Google Cloud Storage, BI and visualization tools, and back to ad platforms, and layers on advanced marketing measurement (Marketing Mix Modeling and Multi-Touch Attribution) plus dashboards and reporting. Programmatic configuration is exposed through the Funnel Control Plane API, consumed via an official Terraform provider and an OAuth 2.0 client-credentials (Auth0) system-user flow, with regional US and EU data residency. Funnel also ships a first-party hosted MCP server (Funnel MCP) that exposes six read-only tools over OAuth to Claude, ChatGPT, Cursor and other MCP clients,
  plus a documented inbound file-import webhook API. Funnel publishes no OpenAPI or AsyncAPI for any of the three surfaces.
finops:
- has_sources: true
  method: derived
  name: Funnel Finops
  primary_unit: estimate at $500k–$1m average monthly ad spend
  service_category: ''
  slug: funnel-finops
  template: false
image: https://funnel.io/hubfs/Blog%20images.006.jpeg
layout: provider
mcp_servers:
- description: Funnel's first-party hosted, remote MCP server. It exposes a Funnel workspace's harmonized cross-channel marketing data, field/semantic definitions and workspace context to any MCP-compatible client (
  name: Funnel MCP
  slug: funnel-mcp
modified: '2026-10-06'
name: Funnel
nav: Providers
network: true
overview: 'Funnel is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Marketing Intelligence, Marketing Data, and Analytics.


  The Funnel catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Funnel''s developer surface includes documentation, API reference, engineering blog, support, pricing, signup flow, authentication, and 33 more developer resources.'
plans:
- name: Funnel Plans Pricing
  plan_count: 6
  slug: funnel-plans-pricing
- name: Funnel Price Estimates
  plan_count: 0
  slug: funnel-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Funnel Rate Limits
  slug: funnel-rate-limits
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 54.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.47
  coverage:
    artifact_dirs: 31
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 92.6
    contract_governance: 18.2
    contract_quality: 44.2
    developer_ergonomics: 48.3
    discoverability: 80.0
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/funnel/funnel-2026-07-25T215322.png
security:
- kind: authentication
  name: Funnel Authentication
  slug: funnel-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Funnel Domain Security
  slug: funnel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Funnel Trust Center
  slug: funnel-trust-center
  summary_line: ISO 27001:2022, SOC 2 Type II, CSA STAR Level 1
skill_count: 2
skills:
- name: Provision Funnel workspaces, data sources and exports
  slug: funnel-provision-control-plane
  url: https://artifacts.apis.io/funnel/skills/funnel-provision-control-plane.md
- name: Query Funnel marketing data over MCP
  slug: funnel-query-marketing-data
  url: https://artifacts.apis.io/funnel/skills/funnel-query-marketing-data.md
slug: funnel
tags:
- Company
- Marketing
- Marketing Intelligence
- Marketing Data
- Analytics
- Advertising
- Data Integration
- ETL
- Data Warehouse
- Attribution
- Reporting
- Business Intelligence
- MCP
- AI Agents
- Marketing Mix Modeling
website: https://funnel.io/
---
