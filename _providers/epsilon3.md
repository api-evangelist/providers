---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'REST API for the Epsilon3 operations platform, organized into roughly twenty API families: Builds (work orders, parts, inventory, purchase and sale orders, vendors, tooling, shipments), Chat, Commandi'
  name: Epsilon3 REST API
  slug: epsilon3-rest-api
- description: 'SocketIO and webhook realtime interface for integrating third-party systems with running Epsilon3 procedures. Four namespaces are published: commanding (/v1/commands/realtime), external data (/v1/exte'
  name: Epsilon3 Realtime API
  slug: epsilon3-realtime-api
- description: 'Hosted, remote Model Context Protocol server exposing Epsilon3 procedures, runs, parts and inventory, and issues to MCP-capable assistants. Read-only in the current preview: it can search, open, query'
  name: Epsilon3 MCP Server
  slug: epsilon3-mcp-server
artifact_total: 13
asyncapis:
- description: ''
  name: Epsilon3 Realtime Webhooks
  slug: epsilon3-realtime-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.epsilon3.io/behind-the-console?format=rss
- group: company
  title: ''
  type: Website
  url: https://www.epsilon3.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.epsilon3.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.epsilon3.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.epsilon3.io/#introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://support.epsilon3.io/en/articles/8779712-generate-api-key
- group: operate
  title: ''
  type: Support
  url: https://www.epsilon3.io/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.epsilon3.io/
- group: company
  title: ''
  type: Blog
  url: https://www.epsilon3.io/behind-the-console
- group: commercial
  title: ''
  type: Pricing
  url: https://www.epsilon3.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.epsilon3.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.epsilon3.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.epsilon3.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.epsilon3.io/
- group: auth
  href: https://artifacts.apis.io/epsilon3/security/epsilon3-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/epsilon3-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.epsilon3.io/security
- group: operate
  href: https://artifacts.apis.io/epsilon3/changelog/epsilon3-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/epsilon3-changelog.yml
- group: design
  href: https://artifacts.apis.io/epsilon3/lifecycle/epsilon3-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epsilon3-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/epsilon3/lifecycle/epsilon3-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/epsilon3-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/epsilon3/authentication/epsilon3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epsilon3-authentication.yml
- group: auth
  href: https://artifacts.apis.io/epsilon3/scopes/epsilon3-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/epsilon3-scopes.yml
- group: design
  href: https://artifacts.apis.io/epsilon3/conventions/epsilon3-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epsilon3-conventions.yml
- group: operate
  href: https://artifacts.apis.io/epsilon3/rate-limits/epsilon3-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epsilon3-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epsilon3/plans/epsilon3-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epsilon3-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/epsilon3/errors/epsilon3-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epsilon3-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epsilon3/conformance/epsilon3-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epsilon3-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epsilon3/well-known/epsilon3-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epsilon3-well-known.yml
- group: agent
  href: https://artifacts.apis.io/epsilon3/mcp/epsilon3-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/epsilon3-mcp.yml
- group: build
  href: https://artifacts.apis.io/epsilon3/mcp/epsilon3-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/epsilon3-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/epsilon3/asyncapi/epsilon3-realtime-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/epsilon3-realtime-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/epsilon3/llms/epsilon3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epsilon3-llms.txt
- group: build
  href: https://artifacts.apis.io/epsilon3/packages/epsilon3-packages.yml
  title: ''
  type: Packages
  url: packages/epsilon3-packages.yml
- group: auth
  href: https://artifacts.apis.io/epsilon3/security/epsilon3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epsilon3-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/epsilon3/terms/epsilon3-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epsilon3-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epsilon3/privacy/epsilon3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/epsilon3-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/epsilon3/compliance/epsilon3-compliance.yml
  title: ''
  type: Attestations
  url: compliance/epsilon3-compliance.yml
- group: other
  href: https://artifacts.apis.io/epsilon3/eligibility/epsilon3-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epsilon3-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/epsilon3/ai-preferences/epsilon3-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/epsilon3-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/epsilon3/data-license/epsilon3-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epsilon3-data-license.yml
created: '2026-08-12'
description: Epsilon3 is a US-based operations software provider whose platform turns static procedures into live, executable, auditable workflows for high-reliability teams in space, defense, aerospace manufacturing, and energy. The product spans procedure authoring and execution (runs), work orders, parts and inventory, purchase and sale orders, tooling and maintenance, shipments, project schedules, issues, test and requirements management, skills, and telemetry/commanding. Its developer surface is a per-workspace API-key REST API at api.epsilon3.io/v1 documented across roughly twenty API families and 200-plus endpoints, a SocketIO and webhook realtime interface for commanding, external data, notifications and telemetry streaming, and a hosted read-only Model Context Protocol server at mcp.epsilon3.io fronted by OAuth 2.1 with dynamic client registration and fifteen published scopes. Customers include NASA, Blue Origin, Redwire, Axiom Space and AeroVironment; deployment options span multi-tenant
  cloud, UK and EU regions, on-premises, and FedRAMP High on AWS GovCloud.
finops:
- has_sources: true
  method: derived
  name: Epsilon3 Finops
  primary_unit: user
  service_category: ''
  slug: epsilon3-finops
  template: false
image: https://static1.squarespace.com/static/602ec1c9965913605a250907/t/666747f4afb0bc6004370ebf/1785952863858/Epsilon3+Logo+2130x1200.jpg?format=1500w
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.epsilon3.io over HTTP; 7 tools listed.
  name: Epsilon3 MCP Server
  slug: epsilon3
modified: '2026-10-06'
name: Epsilon3
nav: Providers
network: true
overview: 'Epsilon3 is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aerospace, Space, Defense, and Manufacturing.


  The Epsilon3 catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Epsilon3''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Epsilon3 Plans Pricing
  plan_count: 3
  slug: epsilon3-plans-pricing
- name: Epsilon3 Price Estimates
  plan_count: 0
  slug: epsilon3-price-estimates
random_paper: 13
rate_limits:
- limit_count: 3
  name: Epsilon3 Rate Limits
  slug: epsilon3-rate-limits
scopes:
- name: Epsilon3 Scopes
  scope_count: 15
  slug: epsilon3-scopes
  summary_line: 15 scopes · authorizationCode
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 57.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.35
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.0
    catalog_earned_first_party: 24.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 52.3
    discoverability: 80.0
    operational_transparency: 71.4
  previous_composite: 60.3
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/epsilon3/epsilon3-2026-08-17T080928.png
security:
- kind: authentication
  name: Epsilon3 Authentication
  slug: epsilon3-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Epsilon3 Domain Security
  slug: epsilon3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Epsilon3 Trust Center
  slug: epsilon3-trust-center
  summary_line: SOC 2 Type II, FedRAMP High Authorization, NIST SP 800-171, DFARS 252.204-7012, CMMC, ITAR, EAR
slug: epsilon3
tags:
- Company
- Aerospace
- Space
- Defense
- Manufacturing
- Procedures
- Workflows
- Inventory
- Telemetry
- Test Management
- Project Management
- MCP
website: https://www.epsilon3.io/
---
