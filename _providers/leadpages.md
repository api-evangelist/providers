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
    agent_card: near-conformant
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
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: RESTful API covering the full Leadpages platform across eight documented endpoint categories — Pages, Sites, Assets, Blogs, Analytics, Forms, Domains and Brand Kits — with JSON responses and bearer-to
  name: Leadpages REST API
  slug: leadpages-rest-api
- description: 'Hosted Model Context Protocol server exposing 47 tools across Pages, Sites, Assets, Blogs, Brand Kit and Utility categories, letting AI assistants build, publish, edit and manage landing pages, sites '
  name: Leadpages MCP Server
  slug: leadpages-mcp-server
- description: Agent2Agent endpoint for a nine-agent marketing team — Otto, Piper, Cash, Iris, Ray, Milo, Penn, Vera and Cam — that watches campaigns, proposes optimizations and, with explicit approval, executes cha
  name: Leadpages A2A Agent
  slug: leadpages-a2a-agent
artifact_total: 14
asyncapis:
- description: ''
  name: Leadpages Webhooks
  slug: leadpages-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://leadpages.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://leadpages.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://leadpages.com/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://leadpages.com/developers/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://leadpages.com/developers/docs#quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://leadpages.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://leadpages.com/free-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leadpages.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leadpages.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://leadpages.com/contact
- group: company
  title: ''
  type: Blog
  url: https://leadpages.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeadPages
- group: auth
  title: ''
  type: Security
  url: https://leadpages.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://leadpages.com/security
- group: auth
  href: https://artifacts.apis.io/leadpages/security/leadpages-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/leadpages-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/leadpages/security/leadpages-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leadpages-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leadpages/security/leadpages-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadpages-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leadpages/well-known/leadpages-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadpages-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadpages/a2a/leadpages-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/leadpages-a2a.yml
- group: agent
  href: https://artifacts.apis.io/leadpages/mcp/leadpages-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadpages-mcp.yml
- group: auth
  href: https://artifacts.apis.io/leadpages/authentication/leadpages-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadpages-authentication.yml
- group: auth
  href: https://artifacts.apis.io/leadpages/scopes/leadpages-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/leadpages-scopes.yml
- group: agent
  href: https://artifacts.apis.io/leadpages/llms/leadpages-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadpages-llms.txt
- group: commercial
  href: https://artifacts.apis.io/leadpages/plans/leadpages-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadpages-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/leadpages/rate-limits/leadpages-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/leadpages-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/leadpages/conformance/leadpages-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadpages-conformance.yml
- group: design
  href: https://artifacts.apis.io/leadpages/lifecycle/leadpages-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/leadpages-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/leadpages/conventions/leadpages-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadpages-conventions.yml
- group: design
  href: https://artifacts.apis.io/leadpages/asyncapi/leadpages-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/leadpages-webhooks.yml
- group: operate
  title: ''
  type: Contact
  url: mailto:press@leadpages.com
- group: commercial
  href: https://artifacts.apis.io/leadpages/terms/leadpages-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leadpages-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leadpages/privacy/leadpages-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leadpages-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leadpages/compliance/leadpages-compliance.yml
  title: ''
  type: Attestations
  url: compliance/leadpages-compliance.yml
- group: other
  href: https://artifacts.apis.io/leadpages/eligibility/leadpages-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leadpages-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leadpages/ai-preferences/leadpages-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leadpages-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leadpages/data-license/leadpages-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leadpages-data-license.yml
created: '2026-08-12'
description: Leadpages is an AI web platform with built-in conversion optimization, part of the Redbrick family of brands. It builds and hosts landing pages, multi-page sites and blogs that improve themselves through A/B testing, Smart Traffic variant routing, click and scroll heatmaps, dynamic text replacement and auto-personalization, with no traffic caps on any plan. For developers and agents it publishes a REST API covering pages, sites, assets, blogs, analytics, forms, custom domains and brand kits; a hosted Model Context Protocol server exposing 47 tools over OAuth 2.0 with PKCE; webhooks for page-publish, lead-capture and form-submission events; and an A2A agent card describing a nine-agent campaign team. Founded 2012 and rebuilt from scratch in 2026.
finops:
- has_sources: true
  method: derived
  name: Leadpages Finops
  primary_unit: subscription
  service_category: ''
  slug: leadpages-finops
  template: false
image: https://leadpages.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.leadpages.com over HTTP.
  name: Leadpages MCP Server
  slug: leadpages
modified: '2026-08-12'
name: Leadpages
nav: Providers
network: true
overview: 'Leadpages is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Landing Pages, Marketing, Conversion Optimization, and A/B Testing.


  The Leadpages catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Leadpages'' developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, support, engineering blog, and 29 more developer resources.'
plans:
- name: Leadpages Plans Pricing
  plan_count: 6
  slug: leadpages-plans-pricing
- name: Leadpages Price Estimates
  plan_count: 0
  slug: leadpages-price-estimates
random_paper: 14
rate_limits:
- limit_count: 0
  name: Leadpages Rate Limits
  slug: leadpages-rate-limits
scopes:
- name: Leadpages Scopes
  scope_count: 11
  slug: leadpages-scopes
  summary_line: 11 scopes · authorizationCode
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
    base: 53.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.33
  coverage:
    artifact_dirs: 30
    catalog_earned: 55.0
    catalog_earned_first_party: 12.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 55.8
    discoverability: 80.0
    operational_transparency: 21.4
  previous_composite: 58.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/leadpages/leadpages-2026-08-17T081052.png
security:
- kind: authentication
  name: Leadpages Authentication
  slug: leadpages-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Leadpages Domain Security
  slug: leadpages-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Leadpages Vulnerability Disclosure
  slug: leadpages-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Leadpages Trust Center
  slug: leadpages-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: leadpages
tags:
- Company
- Landing Pages
- Marketing
- Conversion Optimization
- A/B Testing
- Website Builder
- Lead Generation
- Content Management
- Agents
- Analytics
- A2A
website: https://leadpages.com/
---
