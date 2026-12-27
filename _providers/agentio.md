---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agentio's hosted, remote Model Context Protocol server. A brand adds https://mcp.agentio.com/mcp to any MCP client (Claude, ChatGPT, or any other custom-connector host), authorizes over OAuth 2.1, and
  name: Agentio Brand Connector (MCP)
  slug: agentio-brand-connector-mcp
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.agentio.com
- group: company
  title: ''
  type: Blog
  url: https://www.agentio.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.agentio.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.agentio.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agentio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agentio.com/privacy
- group: auth
  href: https://artifacts.apis.io/agentio/security/agentio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentio-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.agentio.com/connector
- group: start
  title: ''
  type: GettingStarted
  url: https://www.agentio.com/connector
- group: start
  title: ''
  type: SignUp
  url: https://www.agentio.com/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agentio.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.agentio.com/security
- group: auth
  href: https://artifacts.apis.io/agentio/security/agentio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/agentio-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/agentio/mcp/agentio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentio/well-known/agentio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agentio/authentication/agentio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentio/scopes/agentio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentio-scopes.yml
- group: design
  href: https://artifacts.apis.io/agentio/conformance/agentio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentio-conformance.yml
- group: design
  href: https://artifacts.apis.io/agentio/conventions/agentio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentio-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentio/errors/agentio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentio/lifecycle/agentio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentio-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/agentio/packages/agentio-packages.yml
  title: ''
  type: Packages
  url: packages/agentio-packages.yml
- group: commercial
  href: https://artifacts.apis.io/agentio/plans/agentio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentio/rate-limits/agentio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentio-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/agentio/llms/agentio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentio-llms.txt
- group: commercial
  href: https://artifacts.apis.io/agentio/terms/agentio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentio/privacy/agentio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentio/compliance/agentio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/agentio-compliance.yml
- group: other
  href: https://artifacts.apis.io/agentio/eligibility/agentio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentio/ai-preferences/agentio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentio/data-license/agentio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentio-data-license.yml
created: '2026-07-17'
description: Agentio is an AI-native platform for creator advertising that connects brands with content creators across YouTube, Meta, and beyond. The two-sided platform gives brands agentic tooling to build, automate, and scale creator programs — handling creator matching and vetting, performance prediction from first-party creator data, campaign management, full-funnel measurement, and optimization — while giving creators personalized opportunities from top brands without manual negotiation. Founded by Arthur Leopold and Jonathan Meyers and based in Brooklyn, New York, Agentio holds official API marketing-partner status with closed advertising ecosystems and has raised $56M total, including a $40M Series B led by Forerunner at a $340M valuation. Agentio operates a private product application (app.agentio.com) and publishes no REST OpenAPI, GraphQL schema, or developer portal — but it does run a documented, production hosted MCP (Model Context Protocol) server, the Agentio Brand Connector
  at https://mcp.agentio.com/mcp, which lets a brand read its own campaigns, creator deals and deliverables, YouTube ad performance, and conversion reporting from any MCP client such as Claude or ChatGPT. Access is read-only, scoped to a single brand, and gated by OAuth 2.1 with PKCE and dynamic client registration.
image: https://cdn.prod.website-files.com/64dabf3558320122b88c5b84/6912391402abbaf1724f8173_agentio-logo-cropped%20(1).png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agentio.com over HTTP.
  name: Agentio Brand Connector
  slug: agentio-brand-connector
modified: '2026-08-12'
name: Agentio
nav: Providers
network: true
overview: 'Agentio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AdTech, Advertising, Creator Economy, and Influencer Marketing.


  Agentio''s developer surface includes engineering blog, support, documentation, getting-started guide, signup flow, authentication, and 25 more developer resources.'
plans:
- name: Agentio Plans Pricing
  plan_count: 0
  slug: agentio-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Agentio Rate Limits
  slug: agentio-rate-limits
scopes:
- name: Agentio Scopes
  scope_count: 1
  slug: agentio-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 15.1
      score: 31.4
      weight: 0.15
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.14
  coverage:
    artifact_dirs: 23
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 68.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/agentio/agentio-2026-07-25T181800.png
security:
- kind: authentication
  name: Agentio Authentication
  slug: agentio-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Agentio Domain Security
  slug: agentio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Agentio Trust Center
  slug: agentio-trust-center
  summary_line: SOC 2 Type 2
slug: agentio
tags:
- Company
- AdTech
- Advertising
- Creator Economy
- Influencer Marketing
- Marketing
- Artificial Intelligence
- YouTube
- MCP
- Agents
- Analytics
website: https://www.agentio.com
---
