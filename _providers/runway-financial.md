---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Runway Financial Agentic Access
  operation_count: 4
  slug: runway-financial-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://runway-api.cfo.ai
  baseurl_source: declared
  description: 'Limited, read-only REST API to programmatically export Runway model pages (submodels) and database pages as CSV, optionally within a proposal (scenario) layer. Bearer-authenticated with an API secret '
  name: Runway Export API
  slug: runway-export-api
artifact_total: 11
collections:
- collection_type: open
  name: Runway Export API
  slug: open-runway-financial-export-api
common:
- group: auth
  href: https://artifacts.apis.io/runway-financial/security/runway-financial-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runway-financial-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runway-financial/security/runway-financial-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runway-financial-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://runway.cfo.ai/security
- group: auth
  href: https://artifacts.apis.io/runway-financial/security/runway-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runway-financial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runway.cfo.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://runway-docs.cfo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://runway-docs.cfo.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://runway-docs.cfo.ai/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://runway.cfo.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://runway.cfo.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://runway.cfo.ai/demo
- group: start
  title: ''
  type: Login
  url: https://v2.cfo.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://runway.cfo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runway.cfo.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@cfo.ai
- group: agent
  href: https://artifacts.apis.io/runway-financial/mcp/runway-financial-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/runway-financial-mcp.yml
- group: agent
  href: https://artifacts.apis.io/runway-financial/llms/runway-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runway-financial-llms.txt
- group: agent
  href: https://artifacts.apis.io/runway-financial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/runway-financial/authentication/runway-financial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runway-financial-authentication.yml
- group: agent
  href: https://artifacts.apis.io/runway-financial/agentic-access/runway-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runway-financial-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/runway-financial/rate-limits/runway-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runway-financial-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/runway-financial/errors/runway-financial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runway-financial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runway-financial/conventions/runway-financial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runway-financial-conventions.yml
- group: design
  href: https://artifacts.apis.io/runway-financial/data-model/runway-financial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runway-financial-data-model.yml
- group: design
  href: https://artifacts.apis.io/runway-financial/conformance/runway-financial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runway-financial-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://runway.cfo.ai/security
created: '2026-07-17'
description: Runway is a financial planning and analysis (FP&A) platform for high-growth teams, offering collaborative planning, budgeting, revenue and headcount forecasting, scenario modeling, and variance analysis over 750+ connected data sources (accounting, HRIS, CRM, revenue, and data warehouses). Beyond the application, Runway exposes a limited bearer-authenticated Export API for programmatic CSV export of model and database pages, and a hosted, OAuth-based read-only MCP server so Claude and other AI tools can search and read a Runway workspace. Runway migrated its primary domain from runway.com to cfo.ai and is a 500 Global portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runway-financial.png
layout: provider
mcp_servers:
- description: Runway's hosted (remote) MCP server lets Claude and other AI tools read a Runway workspace. The connection authenticates with OAuth through the browser login (no API keys to manage). All hosted MCP to
  name: Runway Financial MCP Server
  slug: runway
modified: '2026-07-21'
name: Runway Financial
nav: Providers
network: true
overview: 'Runway Financial is listed with 1 API on the [APIs.io](https://apis.io/) network: Runway Export API. Tagged areas include Company, Financial Planning, FP&A, Forecasting, and Budgeting.


  The Runway Financial catalog on APIs.io includes 1 Spectral governance ruleset.


  Runway Financial''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, authentication, and 19 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 1
  name: Runway Financial Rate Limits
  slug: runway-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Runway Financial API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: runway-financial-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 40.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.66
  coverage:
    artifact_dirs: 26
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 31.8
    contract_quality: 17.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 43.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/runway-financial/runway-financial-2026-08-17T081657.png
security:
- kind: authentication
  name: Runway Financial Authentication
  slug: runway-financial-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Runway Financial Domain Security
  slug: runway-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Runway Financial Vulnerability Disclosure
  slug: runway-financial-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Runway Financial Trust Center
  slug: runway-financial-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: Export a Runway page as CSV
  slug: runway-financial-export-page
  url: https://artifacts.apis.io/runway-financial/skills/runway-financial-export-page.md
slug: runway-financial
tags:
- Company
- Financial Planning
- FP&A
- Forecasting
- Budgeting
- Finance
- MCP
- Export API
- Software-as-a-Service
website: https://runway.cfo.ai
---
