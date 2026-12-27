---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic creation and management of gammas (presentations, documents, websites, and social posts). Asynchronous generate-and-poll workflow plus template, export, management, and analytics endpoint
  name: Gamma Generate API
  slug: gamma-generate-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/gamma/rate-limits/gamma-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gamma-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gamma/plans/gamma-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gamma-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/gamma/security/gamma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gamma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gamma.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gamma.app/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gamma.app/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.gamma.app/get-started/understanding-the-api-options
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.gamma.app/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.gamma.app/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.gamma.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gamma-app
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gamma.app/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.gamma.app/reference/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://gamma.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://gamma.app/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gamma.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gamma.app/privacy
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.gamma.app/mcp
- group: commercial
  href: https://artifacts.apis.io/gamma/terms/gamma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gamma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gamma/privacy/gamma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gamma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gamma/eligibility/gamma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gamma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gamma/ai-preferences/gamma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gamma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gamma/data-license/gamma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gamma-data-license.yml
created: '2026-07-17'
description: 'Gamma (Gamma Tech, Inc.) is an AI-native productivity platform for creating presentations, documents, websites, and social posts from a prompt or from existing content. Its public Generate API lets developers programmatically produce and manage gammas: generate from scratch or from a template, poll the asynchronous generation job, list workspace themes and folders, export to PDF, PPTX, or PNG, read and manage gammas, and pull document- and card-level engagement analytics. Authentication is via an X-API-KEY header (keys begin sk-gamma-) on Pro, Ultra, Teams, and Business plans, with credit-based billing. Gamma also ships an official remote MCP server (OAuth 2.0 with Dynamic Client Registration) and native integrations for Zapier, Make, n8n, Claude, and ChatGPT.'
finops:
- has_sources: true
  method: derived
  name: Gamma Finops
  primary_unit: ''
  service_category: ''
  slug: gamma-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gamma.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gamma.app over HTTP; 9 tools listed.
  name: Gamma MCP Server
  slug: gamma
modified: '2026-07-19'
name: Gamma
nav: Providers
network: true
overview: 'Gamma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Presentations, Documents, and Websites.


  Gamma''s developer surface includes documentation, API reference, getting-started guide, support, changelog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Gamma Plans Pricing
  plan_count: 4
  slug: gamma-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Gamma Rate Limits
  slug: gamma-rate-limits
scopes:
- name: Gamma Scopes
  scope_count: 2
  slug: gamma-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 17.9
      score: 27.1
      weight: 0.15
    base: 41.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.51
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 42.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gamma/gamma-2026-07-25T215428.png
security:
- kind: authentication
  name: Gamma Authentication
  slug: gamma-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Gamma Domain Security
  slug: gamma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gamma
tags:
- Company
- Productivity
- Presentations
- Documents
- Websites
- Artificial Intelligence
- Generative AI
- Content Generation
- Design
website: https://gamma.app/
---
