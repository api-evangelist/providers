---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.matik.io/api/1.0/
  baseurl_source: declared
  description: OAuth 2.0 REST API for automating content generation with Matik — manage templates, generate presentations/documents/spreadsheets, run dynamic content queries against connected data sources, manage da
  name: Matik External API
  slug: matik-external-api
artifact_total: 12
asyncapis:
- description: ''
  name: Matik Webhooks
  slug: matik-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://matik.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.matik.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.matik.io/docs/category/matik-api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.matik.io/docs/matik/matik-external-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.matik.io/guides/quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.matik.io
- group: company
  title: ''
  type: Blog
  url: https://www.matik.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matik-io
- group: start
  title: ''
  type: SignUp
  url: https://www.matik.io/request-demo
- group: start
  title: ''
  type: Login
  url: https://app.matik.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.matik.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.matik.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.matik.io
- group: build
  title: ''
  type: Postman
  url: https://developer.matik.io/guides/oauth
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/matik-io/api-example-app
- group: auth
  title: ''
  type: Compliance
  url: https://www.matik.io/security
- group: auth
  href: https://artifacts.apis.io/matik/security/matik-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/matik-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/matik/authentication/matik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/matik-authentication.yml
- group: auth
  href: https://artifacts.apis.io/matik/scopes/matik-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/matik-scopes.yml
- group: agent
  href: https://artifacts.apis.io/matik/mcp/matik-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/matik-mcp.yml
- group: build
  href: https://artifacts.apis.io/matik/mcp/matik-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/matik-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/matik/asyncapi/matik-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/matik-webhooks.yml
- group: build
  href: https://artifacts.apis.io/matik/packages/matik-packages.yml
  title: ''
  type: Packages
  url: packages/matik-packages.yml
- group: design
  href: https://artifacts.apis.io/matik/errors/matik-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/matik-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/matik/rate-limits/matik-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/matik-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/matik/plans/matik-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/matik-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/matik/lifecycle/matik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/matik-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/matik/conventions/matik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/matik-conventions.yml
- group: design
  href: https://artifacts.apis.io/matik/conformance/matik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matik-conformance.yml
- group: auth
  href: https://artifacts.apis.io/matik/security/matik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matik-domain-security.yml
- group: design
  href: https://artifacts.apis.io/matik/data-model/matik-data-model.yml
  title: ''
  type: DataModel
  url: data-model/matik-data-model.yml
- group: agent
  href: https://artifacts.apis.io/matik/llms/matik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matik-llms.txt
- group: agent
  href: https://artifacts.apis.io/matik/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/matik/terms/matik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/matik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/matik/privacy/matik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/matik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/matik/compliance/matik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/matik-compliance.yml
- group: other
  href: https://artifacts.apis.io/matik/eligibility/matik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/matik-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/matik/ai-preferences/matik-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/matik-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/matik/data-license/matik-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/matik-data-license.yml
created: '2026-07-17'
description: Matik is a data-driven content automation platform that generates personalized presentations, documents, spreadsheets, reports, and emails directly from connected data sources — BI tools, CRMs, data warehouses, spreadsheets, and REST APIs. Teams in Sales, Customer Success, and Revenue Operations use templates with dynamic content, conditional logic, and AI-generated narratives to produce on-brand content at scale across Google Slides, PowerPoint, PDF, and email. Matik exposes a REST External API (OAuth 2.0) covering templates, presentations, dynamic content, data sources, bulk generation, analytics, webhooks, and AI query building, plus a beta MCP server for agent-driven content generation.
finops:
- has_sources: true
  method: derived
  name: Matik Finops
  primary_unit: ''
  service_category: ''
  slug: matik-finops
  template: true
image: https://cdn.prod.website-files.com/6169c25fc3b5f387dbc1b0ab/672c8fdcb72e6d3999cd7f45_Matik%20Logo%20On%20White%20Colored.png
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 8 tools listed.
  name: Matik MCP Server
  slug: matik
modified: '2026-08-14'
name: Matik
nav: Providers
network: true
overview: 'Matik is listed with 1 API on the [APIs.io](https://apis.io/) network: External API. Tagged areas include Company, Content Automation, Presentations, Documents, and Data-Driven Content.


  The Matik catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Matik''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 32 more developer resources.'
plans:
- name: Matik Plans Pricing
  plan_count: 0
  slug: matik-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Matik Rate Limits
  slug: matik-rate-limits
scopes:
- name: Matik Scopes
  scope_count: 2
  slug: matik-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 46.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.32
  coverage:
    artifact_dirs: 32
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.2
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 49.3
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
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matik/matik-2026-07-25T230412.png
security:
- kind: authentication
  name: Matik Authentication
  slug: matik-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Matik Domain Security
  slug: matik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Matik Trust Center
  slug: matik-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, GDPR
skill_count: 2
skills:
- name: Generate a presentation from a Matik template
  slug: matik-generate-presentation-from-template
  url: https://artifacts.apis.io/matik/skills/matik-generate-presentation-from-template.md
- name: Run a Matik dynamic content query
  slug: matik-run-dynamic-content
  url: https://artifacts.apis.io/matik/skills/matik-run-dynamic-content.md
slug: matik
tags:
- Company
- Content Automation
- Presentations
- Documents
- Data-Driven Content
- Sales Enablement
- Customer Success
- Revenue Operations
- Artificial Intelligence
- MCP
website: https://matik.io
---
