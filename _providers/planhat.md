---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 45.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Planhat's REST API for reading and writing every core Customer Platform object — companies, end users, licenses, conversations, notes, tasks, opportunities, deals, sales, invoices, assets, issues, tic
  name: Planhat REST API
  slug: planhat-rest-api
- description: High-throughput tracking endpoint for pushing user activities and product usage metrics into Planhat. Addressed by tenant UUID in the URL path (open / tenant-scoped), separate from the main authentica
  name: Planhat Analytics API
  slug: planhat-analytics-api
artifact_total: 10
asyncapis:
- description: ''
  name: Planhat Webhooks
  slug: planhat-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/planhat/plans/planhat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/planhat-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/planhat/security/planhat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/planhat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/planhat/security/planhat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planhat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.planhat.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.planhat.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.planhat.com/developers/api/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://www.planhat.com/developers/api/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.planhat.com/developers/api/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.planhat.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.planhat.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.planhat.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.planhat.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/planhat
- group: commercial
  title: ''
  type: Pricing
  url: https://www.planhat.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.planhat.com/legal/acceptable-use-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.planhat.com/legal/cookie-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.planhat.com/
- group: agent
  href: https://artifacts.apis.io/planhat/mcp/planhat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/planhat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/planhat/well-known/planhat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/planhat-well-known.yml
- group: auth
  href: https://artifacts.apis.io/planhat/authentication/planhat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/planhat-authentication.yml
- group: design
  href: https://artifacts.apis.io/planhat/conventions/planhat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/planhat-conventions.yml
- group: operate
  href: https://artifacts.apis.io/planhat/rate-limits/planhat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/planhat-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/planhat/errors/planhat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/planhat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/planhat/data-model/planhat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/planhat-data-model.yml
- group: design
  href: https://artifacts.apis.io/planhat/conformance/planhat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/planhat-conformance.yml
- group: design
  href: https://artifacts.apis.io/planhat/lifecycle/planhat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/planhat-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/planhat/changelog/planhat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/planhat-changelog.yml
- group: design
  href: https://artifacts.apis.io/planhat/asyncapi/planhat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/planhat-webhooks.yml
- group: build
  href: https://artifacts.apis.io/planhat/packages/planhat-packages.yml
  title: ''
  type: Packages
  url: packages/planhat-packages.yml
- group: start
  href: https://artifacts.apis.io/planhat/sandbox/planhat-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/planhat-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/planhat/llms/planhat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/planhat-llms.txt
- group: commercial
  href: https://artifacts.apis.io/planhat/terms/planhat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/planhat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/planhat/privacy/planhat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/planhat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/planhat/eligibility/planhat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/planhat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/planhat/ai-preferences/planhat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/planhat-ai-preferences.yml
created: '2026-07-17'
description: Planhat is a Customer Platform that unifies customer success, product usage, revenue and post-sales operations for B2B SaaS companies. It centralizes companies, end users, licenses, conversations, NPS, health scores and time-series usage metrics, then drives playbooks, automations and revenue workflows on top of that data. Planhat exposes a REST API (api.planhat.com), a separate high-throughput analytics/tracking endpoint (analytics.planhat.com), bulk upsert, an OAuth authorization server, and a remote MCP server (api.planhat.com/v1/mcp) for AI agents. Backed by Creandum and added to the API Evangelist network; this profile was enriched from Planhat's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Planhat Finops
  primary_unit: ''
  service_category: ''
  slug: planhat-finops
  template: true
image: https://www.planhat.com/
layout: provider
mcp_servers:
- description: Planhat operates an official remote MCP server that connects AI tools (Claude, ChatGPT, custom apps) to live Planhat Customer Platform data. Authenticated via OAuth 2.0 (client_id prefix pk_, client_s
  name: Planhat MCP Server
  slug: planhat
modified: '2026-07-20'
name: Planhat
nav: Providers
network: true
overview: 'Planhat is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Customer Success, Customer Platform, and CRM.


  The Planhat catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Planhat''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 28 more developer resources.'
plans:
- name: Planhat Plans Pricing
  plan_count: 1
  slug: planhat-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Planhat Rate Limits
  slug: planhat-rate-limits
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 53.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.62
  coverage:
    artifact_dirs: 29
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 73.8
  previous_composite: 54.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/planhat/planhat-2026-08-17T081257.png
security:
- kind: authentication
  name: Planhat Authentication
  slug: planhat-authentication
  summary_line: http/oauth2 · 4 schemes
- kind: domain-security
  name: Planhat Domain Security
  slug: planhat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Planhat Trust Center
  slug: planhat-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: planhat
tags:
- Company
- Software-as-a-Service
- Customer Success
- Customer Platform
- CRM
- Customer Data
- Analytics
- Revenue
- MCP
website: https://www.planhat.com/
---
