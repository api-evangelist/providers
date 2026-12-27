---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - https://www.walnut.io/pricing
  - https://help.walnut.io/help/api/customer-data-api
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only REST API for Walnut demo analytics. Two data endpoints plus a health check — GET /demo-sessions returns individual demo-session records across 29 documented fields with filtering, offset pag
  name: Walnut Customer Data API
  slug: walnut-api
artifact_total: 10
asyncapis:
- description: ''
  name: Walnut Webhooks
  slug: walnut-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.walnut.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.walnut.io/help/api
- group: docs
  title: ''
  type: Documentation
  url: https://help.walnut.io/
- group: docs
  title: ''
  type: APIReference
  url: https://help.walnut.io/help/api/customer-data-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.walnut.io/help/api/quick-start
- group: operate
  title: ''
  type: Support
  url: https://help.walnut.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/teamwalnut
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamwalnut
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/teamwalnut/
- group: company
  title: ''
  type: Blog
  url: https://www.walnut.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.walnut.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.walnut.io/get-a-demo/
- group: start
  title: ''
  type: Login
  url: https://app.teamwalnut.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.walnut.io/msa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.walnut.io/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.walnut.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/walnutinc
- group: commercial
  href: https://artifacts.apis.io/walnut/plans/walnut-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walnut-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/walnut/rate-limits/walnut-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/walnut-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/walnut/finops/walnut-finops.yml
  title: ''
  type: FinOps
  url: finops/walnut-finops.yml
- group: auth
  href: https://artifacts.apis.io/walnut/security/walnut-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walnut-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/walnut/security/walnut-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/walnut-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/walnut/security/walnut-trust-center.yml
  title: ''
  type: Compliance
  url: security/walnut-trust-center.yml
- group: design
  href: https://artifacts.apis.io/walnut/conformance/walnut-conformance.yml
  title: ''
  type: Conformance
  url: conformance/walnut-conformance.yml
- group: auth
  href: https://artifacts.apis.io/walnut/authentication/walnut-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walnut-authentication.yml
- group: design
  href: https://artifacts.apis.io/walnut/conventions/walnut-conventions.yml
  title: ''
  type: Conventions
  url: conventions/walnut-conventions.yml
- group: design
  href: https://artifacts.apis.io/walnut/errors/walnut-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/walnut-problem-types.yml
- group: design
  href: https://artifacts.apis.io/walnut/data-model/walnut-data-model.yml
  title: ''
  type: DataModel
  url: data-model/walnut-data-model.yml
- group: design
  href: https://artifacts.apis.io/walnut/lifecycle/walnut-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/walnut-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/walnut/changelog/walnut-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/walnut-changelog.yml
- group: design
  href: https://artifacts.apis.io/walnut/components/walnut-components.yml
  title: ''
  type: Components
  url: components/walnut-components.yml
- group: start
  href: https://artifacts.apis.io/walnut/sandbox/walnut-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/walnut-sandbox.yml
- group: build
  href: https://artifacts.apis.io/walnut/packages/walnut-packages.yml
  title: ''
  type: Packages
  url: packages/walnut-packages.yml
- group: agent
  href: https://artifacts.apis.io/walnut/mcp/walnut-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/walnut-mcp.yml
- group: build
  href: https://artifacts.apis.io/walnut/mcp/walnut-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/walnut-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/walnut/asyncapi/walnut-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/walnut-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/walnut/llms/walnut-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walnut-llms.txt
- group: commercial
  href: https://artifacts.apis.io/walnut/terms/walnut-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/walnut-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/walnut/privacy/walnut-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/walnut-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/walnut/compliance/walnut-compliance.yml
  title: ''
  type: Attestations
  url: compliance/walnut-compliance.yml
- group: other
  href: https://artifacts.apis.io/walnut/eligibility/walnut-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/walnut-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/walnut/ai-preferences/walnut-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/walnut-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/walnut/data-license/walnut-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/walnut-data-license.yml
created: '2026-06-13'
description: Walnut is an AI-powered interactive demo platform for B2B go-to-market teams, used to capture a live product into an editable demo, personalize it at scale, embed it, and measure how buyers engage with it. Its developer surface is the Walnut Customer Data API — a read-only REST analytics API at customer-api.teamwalnut.com that returns demo-session records with 29 documented fields, plus filtering, offset pagination, field selection and multi-dimensional aggregation. Walnut also ships a first-party Model Context Protocol server that wraps the same three operations for AI assistants, and two signed webhook events for demo and playlist session completion. API and MCP access are exclusive to the enterprise Scale plan, and keys are issued by an account representative rather than self-service.
finops:
- has_sources: true
  method: searched
  name: Walnut Finops
  primary_unit: ''
  service_category: ''
  slug: walnut-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/walnut.png
layout: provider
mcp_servers:
- description: Walnut publishes a first-party Model Context Protocol server that wraps the Walnut Customer Data API and exposes its three read operations as MCP tools to Claude Desktop, Cursor, VS Code and any other
  name: Walnut MCP Server
  slug: walnut-mcp-server
modified: '2026-08-13'
name: Walnut
nav: Providers
network: true
overview: 'Walnut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Demo, Interactive Demos, Product Demos, Sales Enablement, and Demo Analytics.


  The Walnut catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Walnut''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 36 more developer resources.'
plans:
- name: Walnut Plans Pricing
  plan_count: 7
  slug: walnut-plans-pricing
- name: Walnut Price Estimates
  plan_count: 0
  slug: walnut-price-estimates
random_paper: 27
rate_limits:
- limit_count: 3
  name: Walnut Rate Limits
  slug: walnut-rate-limits
score:
  band: strong
  composite: 63.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 62.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.62
  coverage:
    artifact_dirs: 33
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 50.5
    developer_ergonomics: 62.8
    discoverability: 71.7
    operational_transparency: 69.0
  previous_composite: 63.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/walnut/walnut-2026-06-20T201221.png
security:
- kind: authentication
  name: Walnut Authentication
  slug: walnut-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Walnut Domain Security
  slug: walnut-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Walnut Trust Center
  slug: walnut-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA
slug: walnut
tags:
- Sales Demo
- Interactive Demos
- Product Demos
- Sales Enablement
- Demo Analytics
- Go-To-Market
- Webhook
- MCP
- Analytics
website: https://www.walnut.io/
---
