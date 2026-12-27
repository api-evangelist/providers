---
access_model:
  confidence: high
  label: Self-serve signup, 14-day trial, API from the Pro plan up
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - authentication
  - plans
  - rate-limits
  trial: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API (v2.0) to programmatically create static and dynamic QR Codes across 20+ campaign types, apply design templates, generate codes in bulk from CSV/XLSX, manage Digital Business Cards, leads and
  name: Uniqode QR Code API
  slug: uniqode-qr-code-api
artifact_total: 15
asyncapis:
- description: ''
  name: Beaconstac Webhooks
  slug: beaconstac-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.uniqode.com/blog/feed
- group: company
  title: ''
  type: Website
  url: https://www.uniqode.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.uniqode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.uniqode.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.uniqode.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uniqode.com/en/articles/6064771-getting-started-with-static-and-dynamic-qr-code-api
- group: build
  title: ''
  type: Postman
  url: https://apidocs.uniqode.com/
- group: build
  href: https://artifacts.apis.io/beaconstac/collections/beaconstac-uniqode-api.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/beaconstac-uniqode-api.postman_collection.json
- group: company
  title: ''
  type: Blog
  url: https://www.uniqode.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.uniqode.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.uniqode.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.uniqode.com/pricing
- group: commercial
  href: https://artifacts.apis.io/beaconstac/plans/beaconstac-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beaconstac-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.uniqode.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.uniqode.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uniqode.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uniqode.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mobstac
- group: operate
  title: ''
  type: StatusPage
  url: https://status.uniqode.com/
- group: operate
  href: https://artifacts.apis.io/beaconstac/changelog/beaconstac-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beaconstac-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.uniqode.com/security
- group: auth
  href: https://artifacts.apis.io/beaconstac/security/beaconstac-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beaconstac-trust-center.yml
- group: design
  href: https://artifacts.apis.io/beaconstac/conformance/beaconstac-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beaconstac-conformance.yml
- group: auth
  href: https://artifacts.apis.io/beaconstac/security/beaconstac-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beaconstac-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beaconstac/authentication/beaconstac-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beaconstac-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beaconstac/scopes/beaconstac-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beaconstac-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.uniqode.com/.well-known/openid-configuration
- group: agent
  href: https://artifacts.apis.io/beaconstac/mcp/beaconstac-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beaconstac-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beaconstac/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beaconstac/lifecycle/beaconstac-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beaconstac-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beaconstac/conventions/beaconstac-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beaconstac-conventions.yml
- group: design
  href: https://artifacts.apis.io/beaconstac/data-model/beaconstac-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beaconstac-data-model.yml
- group: design
  href: https://artifacts.apis.io/beaconstac/errors/beaconstac-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beaconstac-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/beaconstac/rate-limits/beaconstac-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beaconstac-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/beaconstac/asyncapi/beaconstac-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beaconstac-webhooks.yml
- group: build
  href: https://artifacts.apis.io/beaconstac/packages/beaconstac-packages.yml
  title: ''
  type: Packages
  url: packages/beaconstac-packages.yml
- group: design
  href: https://artifacts.apis.io/beaconstac/components/beaconstac-components.yml
  title: ''
  type: Components
  url: components/beaconstac-components.yml
- group: agent
  href: https://artifacts.apis.io/beaconstac/well-known/beaconstac-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beaconstac-well-known.yml
- group: agent
  href: https://artifacts.apis.io/beaconstac/llms/beaconstac-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beaconstac-llms.txt
created: '2026-07-17'
description: Beaconstac (now Uniqode) is a B2B SaaS platform for creating, customizing, and tracking dynamic QR Codes and Digital Business Cards at scale, connecting physical touchpoints to measurable digital experiences for 50,000+ brands. Its REST API (v2.0) covers QR Codes and templates, bulk CSV generation, Digital Business Cards, leads, wallet passes, feedback forms, tags, places, media, organizations, users and webhooks, plus a separate RPC reporting endpoint for scan analytics; the contract is published as a 96-request Postman collection rather than an OpenAPI. REST auth is a dashboard-issued token in the Authorization header plus an Organization ID, gated to the Pro plan and above at 10-100 requests/second by tier. Uniqode also runs a hosted, OAuth-protected MCP server at mcp.uniqode.com for QR management and analytics from Claude. SOC 2 Type II, ISO 27001:2022, HIPAA and GDPR compliant. Formerly MobStac / Beaconstac; backed by Accel.
finops:
- has_sources: true
  method: derived
  name: Beaconstac Finops
  primary_unit: user
  service_category: ''
  slug: beaconstac-finops
  template: false
image: https://cdn.prod.website-files.com/6669ecc72092c5122374cf32/6731094d55afbe708065f595_uniqode-opengraph.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.uniqode.com over HTTP requiring OAuth.
  name: Beaconstac MCP Server
  slug: uniqode
modified: '2026-10-06'
name: Beaconstac
nav: Providers
network: true
overview: 'Beaconstac is listed with 1 API on the [APIs.io](https://apis.io/) network: Uniqode QR Code API. Tagged areas include Company, Big Data, QR Codes, Digital Business Cards, and Marketing.


  The Beaconstac catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Beaconstac''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Beaconstac Plans Pricing
  plan_count: 5
  slug: beaconstac-plans-pricing
- name: Beaconstac Price Estimates
  plan_count: 0
  slug: beaconstac-price-estimates
random_paper: 3
rate_limits:
- limit_count: 3
  name: Beaconstac Rate Limits
  slug: beaconstac-rate-limits
scopes:
- name: Beaconstac Scopes
  scope_count: 6
  slug: beaconstac-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 54.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.84
  coverage:
    artifact_dirs: 27
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 57.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beaconstac/beaconstac-2026-07-25T202531.png
security:
- kind: authentication
  name: Beaconstac Authentication
  slug: beaconstac-authentication
  summary_line: apiKey/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Beaconstac Domain Security
  slug: beaconstac-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Beaconstac Trust Center
  slug: beaconstac-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, ISO 27001:2022, HIPAA, GDPR, UK GDPR
skill_count: 4
skills:
- name: Generate QR Codes in bulk from a CSV
  slug: beaconstac-bulk-qr-generation
  url: https://artifacts.apis.io/beaconstac/skills/beaconstac-bulk-qr-generation.md
- name: Create a dynamic QR Code and read its scan analytics
  slug: beaconstac-create-and-track-dynamic-qr
  url: https://artifacts.apis.io/beaconstac/skills/beaconstac-create-and-track-dynamic-qr.md
- name: Issue Digital Business Cards for a team and collect leads
  slug: beaconstac-issue-cards-and-collect-leads
  url: https://artifacts.apis.io/beaconstac/skills/beaconstac-issue-cards-and-collect-leads.md
- name: Subscribe to Uniqode events with a webhook
  slug: beaconstac-subscribe-to-webhooks
  url: https://artifacts.apis.io/beaconstac/skills/beaconstac-subscribe-to-webhooks.md
slug: beaconstac
tags:
- Company
- Big Data
- QR Codes
- Digital Business Cards
- Marketing
- Analytics
- Software-as-a-Service
- Proximity
- Webhook
- MCP
website: https://www.uniqode.com
---
