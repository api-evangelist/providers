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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GRIN's bi-directional REST API lets a brand's own software communicate with GRIN to synchronize creators, content, programs, and reporting data. Reference documentation is published on Stoplight at ap
  name: GRIN API
  slug: grin-api
- description: GRIN's hosted remote Model Context Protocol server for Gia, its AI agent for creator marketing. GRIN documents that "Gia connects to Claude, ChatGPT, and other assistants that support MCP", and the en
  name: GRIN Gia MCP Server
  slug: grin-gia-mcp-server
artifact_total: 12
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://grin.co/blog/feed/
- group: auth
  href: https://artifacts.apis.io/grin/security/grin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/grin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/grin/security/grin-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/grin-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/grin/security/grin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grin-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://grin.co/security/
- group: auth
  title: ''
  type: Compliance
  url: https://grin.co/security/
- group: company
  title: ''
  type: Website
  url: https://grin.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.grin.co/
- group: docs
  title: ''
  type: APIReference
  url: https://api.grin.co/
- group: docs
  title: ''
  type: Documentation
  url: https://help.grin.co
- group: operate
  title: ''
  type: Support
  url: https://help.grin.co
- group: operate
  title: ''
  type: Community
  url: https://community.grin.co/
- group: company
  title: ''
  type: Blog
  url: https://grin.co/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.grin.co/
- group: build
  title: ''
  type: Integrations
  url: https://grin.co/integrations/
- group: start
  title: ''
  type: SignUp
  url: https://grin.co/get-started/
- group: start
  title: ''
  type: Login
  url: https://app.grin.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grin.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grin.co/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://grin.co/pricing
- group: agent
  href: https://artifacts.apis.io/grin/mcp/grin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grin-mcp.yml
- group: auth
  href: https://artifacts.apis.io/grin/authentication/grin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grin/scopes/grin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grin-scopes.yml
- group: agent
  href: https://artifacts.apis.io/grin/well-known/grin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grin-well-known.yml
- group: agent
  href: https://artifacts.apis.io/grin/llms/grin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grin-llms.txt
- group: commercial
  href: https://artifacts.apis.io/grin/plans/grin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/grin/rate-limits/grin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/grin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/grin/lifecycle/grin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/grin/conventions/grin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/grin-conventions.yml
- group: design
  href: https://artifacts.apis.io/grin/conformance/grin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grin-conformance.yml
- group: build
  href: https://artifacts.apis.io/grin/packages/grin-packages.yml
  title: ''
  type: Packages
  url: packages/grin-packages.yml
- group: commercial
  href: https://artifacts.apis.io/grin/terms/grin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grin/privacy/grin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grin/compliance/grin-compliance.yml
  title: ''
  type: Attestations
  url: compliance/grin-compliance.yml
- group: other
  href: https://artifacts.apis.io/grin/eligibility/grin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grin/ai-preferences/grin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grin/data-license/grin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grin-data-license.yml
created: '2026-07-17'
description: GRIN is a creator management and influencer marketing platform for consumer and eCommerce brands, operating in the creator economy. Brands use GRIN to discover creators, manage relationships and content, run affiliate and ambassador programs, handle creator payments, track performance, and measure ROI at scale. The product line includes GRIN Classic, a manual creator and affiliate management platform, and Gia, an AI assistant that automates affiliate program management. GRIN exposes a bi-directional REST API (documented on Stoplight at api.grin.co) so a brand's own software can synchronize creators, content, and program data with GRIN, alongside native integrations for Shopify, Klaviyo, PayPal, Slack, and other commerce tools.
finops:
- has_sources: true
  method: derived
  name: Grin Finops
  primary_unit: subscription
  service_category: ''
  slug: grin-finops
  template: false
image: https://grin.co/wp-content/uploads/2022/11/2022_GRIN_Logo_Black_Transparent-Bkgnd-small.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.grin.co over HTTP requiring OAuth.
  name: Grin MCP Server
  slug: grin
modified: '2026-10-06'
name: Grin
nav: Providers
network: true
overview: 'Grin is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Influencer Marketing, Creator Economy, Creator Management, and Affiliate Marketing.


  Grin''s developer surface includes API reference, documentation, support, engineering blog, signup flow, pricing, authentication, and 30 more developer resources.'
plans:
- name: Grin Plans Pricing
  plan_count: 5
  slug: grin-plans-pricing
- name: Grin Price Estimates
  plan_count: 0
  slug: grin-price-estimates
random_paper: 32
rate_limits:
- limit_count: 0
  name: Grin Rate Limits
  slug: grin-rate-limits
scopes:
- name: Grin Scopes
  scope_count: 14
  slug: grin-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 41.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.24
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 46.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grin/grin-2026-07-25T220334.png
security:
- kind: authentication
  name: Grin Authentication
  slug: grin-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Grin Domain Security
  slug: grin-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Grin Vulnerability Disclosure
  slug: grin-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Grin Trust Center
  slug: grin-trust-center
  summary_line: SOC 2, GDPR
slug: grin
tags:
- Company
- Influencer Marketing
- Creator Economy
- Creator Management
- Affiliate Marketing
- Marketing
- Social Media
- E-Commerce
website: https://grin.co
---
