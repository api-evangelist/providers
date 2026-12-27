---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted Model Context Protocol server that doubles as Polar's HTTP API surface; invoke tools at POST https://api.polaranalytics.com/mcp/tool/<tool_name> with a Bearer API key. Exposes 8 tools for gener
  name: Polar Headless MCP
  slug: polar-headless-mcp
- description: First-party, server-side tracking pixel that captures the ecommerce customer journey from the merchant's own domain and builds a graph-based Lifetime ID. Client events are reported via the @polar-anal
  name: Polar Pixel
  slug: polar-pixel
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.polaranalytics.com
- group: agent
  href: https://artifacts.apis.io/polar-analytics/mcp/polar-analytics-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polar-analytics-mcp.yml
- group: agent
  href: https://artifacts.apis.io/polar-analytics/well-known/polar-analytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polar-analytics-well-known.yml
- group: auth
  href: https://artifacts.apis.io/polar-analytics/authentication/polar-analytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polar-analytics-authentication.yml
- group: design
  href: https://artifacts.apis.io/polar-analytics/conventions/polar-analytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polar-analytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/polar-analytics/conformance/polar-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polar-analytics-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.polaranalytics.com/policy
- group: agent
  href: https://artifacts.apis.io/polar-analytics/llms/polar-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polar-analytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/polar-analytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/polar-analytics/security/polar-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polar-analytics-domain-security.yml
- group: build
  href: https://artifacts.apis.io/polar-analytics/packages/polar-analytics-packages.yml
  title: ''
  type: Packages
  url: packages/polar-analytics-packages.yml
- group: build
  href: https://artifacts.apis.io/polar-analytics/packages/polar-analytics-packages.yml
  title: ''
  type: SDKs
  url: packages/polar-analytics-packages.yml
- group: design
  href: https://artifacts.apis.io/polar-analytics/lifecycle/polar-analytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/polar-analytics-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://polaranalytics.statuspage.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polar-analytics
- group: docs
  title: ''
  type: Documentation
  url: https://intercom.help/polar-app/en/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/polar-app/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.polaranalytics.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.polaranalytics.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.polaranalytics.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polaranalytics.com/policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polaranalytics.com/policy
- group: commercial
  href: https://artifacts.apis.io/polar-analytics/terms/polar-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polar-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polar-analytics/privacy/polar-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polar-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polar-analytics/eligibility/polar-analytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polar-analytics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/polar-analytics/ai-preferences/polar-analytics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/polar-analytics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/polar-analytics/data-license/polar-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polar-analytics-data-license.yml
created: '2026-07-17'
description: Polar Analytics is an all-in-one data analytics and AI platform purpose-built for Shopify-based ecommerce and DTC brands. It consolidates data from 45+ sources into a dedicated Snowflake warehouse, ships 400+ pre-built ecommerce metrics with a semantic layer, and adds a first-party pixel with lifetime ID, incrementality testing, Klaviyo audience enrichment, and advertising conversion signals for Meta and Google. Its AI layer includes agents for data analysis, media buying, email marketing, and inventory planning, all exposed to LLM clients through the hosted Polar Headless MCP server at api.polaranalytics.com/mcp with Bearer API-key and OAuth 2.0 access. Backed by point-nine.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/polar-analytics.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.polaranalytics.com over HTTP; 8 tools listed.
  name: Polar Headless MCP
  slug: polar-headless-mcp
modified: '2026-07-20'
name: Polar Analytics
nav: Providers
network: true
overview: 'Polar Analytics is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, E-Commerce, Shopify, and Business Intelligence.


  Polar Analytics'' developer surface includes authentication, documentation, support, pricing, engineering blog, and 22 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 28.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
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
    developer_ergonomics: 22.7
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 29.6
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
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polar-analytics/polar-analytics-2026-09-02T151642.png
security:
- kind: authentication
  name: Polar Analytics Authentication
  slug: polar-analytics-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Polar Analytics Domain Security
  slug: polar-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Generate an ecommerce analytics report with Polar
  slug: polar-analytics-generate-ecommerce-report
  url: https://artifacts.apis.io/polar-analytics/skills/polar-analytics-generate-ecommerce-report.md
slug: polar-analytics
tags:
- Company
- Analytics
- E-Commerce
- Shopify
- Business Intelligence
- MCP
- AI Agents
- Data
website: https://www.polaranalytics.com
---
