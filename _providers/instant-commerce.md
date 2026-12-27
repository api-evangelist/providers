---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted, remote Model Context Protocol server that lets external AI clients — Claude Desktop, Cursor and other MCP clients — work with an Instant project. Documented tools list, create, edit, publish a
  name: Instant MCP Server
  slug: instant-mcp-server
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/instant-commerce/security/instant-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instant-commerce-domain-security.yml
- group: company
  title: Instant (product)
  type: Website
  url: https://instant.so/
- group: other
  title: Instant Commerce
  type: Company
  url: https://instantcommerce.io/
- group: start
  title: Instant
  type: DeveloperPortal
  url: https://instant.so/
- group: docs
  title: Instant Help Center
  type: Documentation
  url: https://docs.instant.so
- group: commercial
  title: Pricing
  type: Pricing
  url: https://instant.so/pricing
- group: start
  title: Sign up
  type: SignUp
  url: https://app.instant.so/register
- group: start
  title: Log in
  type: Login
  url: https://app.instant.so/login
- group: company
  title: Blog
  type: Blog
  url: https://instant.so/blog
- group: operate
  title: Support
  type: Support
  url: mailto:support@instant.so
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://instant.so/terms-of-service
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://instant.so/privacy-policy
- group: operate
  title: Status
  type: StatusPage
  url: https://status.instant.so/
- group: operate
  title: Roadmap / Feedback
  type: Roadmap
  url: https://feedback.instant.so
- group: build
  title: instantcommerce on GitHub
  type: GitHubOrganization
  url: https://github.com/instantcommerce
- group: operate
  title: Product Updates
  type: ChangeLog
  url: https://instant.so/changelog
- group: operate
  href: https://artifacts.apis.io/instant-commerce/changelog/instant-commerce-changelog.yml
  title: Changelog (structured)
  type: ChangeLog
  url: changelog/instant-commerce-changelog.yml
- group: build
  href: https://artifacts.apis.io/instant-commerce/packages/instant-commerce-packages.yml
  title: First-party packages
  type: Packages
  url: packages/instant-commerce-packages.yml
- group: build
  href: https://artifacts.apis.io/instant-commerce/packages/instant-commerce-packages.yml
  title: Instant SDK
  type: SDKs
  url: packages/instant-commerce-packages.yml
- group: agent
  href: https://artifacts.apis.io/instant-commerce/mcp/instant-commerce-mcp.yml
  title: Instant MCP server
  type: MCPServer
  url: mcp/instant-commerce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/instant-commerce/llms/instant-commerce-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/instant-commerce-llms.txt
- group: auth
  href: https://artifacts.apis.io/instant-commerce/security/instant-commerce-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/instant-commerce-domain-security.yml
- group: docs
  title: Developer Documentation (block SDK + CLI)
  type: Documentation
  url: https://docs.instantcommerce.io/
- group: start
  title: Getting-started checklist
  type: GettingStarted
  url: https://docs.instant.so/en/articles/16068139-the-getting-started-checklist
- group: auth
  href: https://artifacts.apis.io/instant-commerce/authentication/instant-commerce-authentication.yml
  title: Authentication profile
  type: Authentication
  url: authentication/instant-commerce-authentication.yml
- group: design
  href: https://artifacts.apis.io/instant-commerce/conventions/instant-commerce-conventions.yml
  title: API conventions and runtime semantics
  type: Conventions
  url: conventions/instant-commerce-conventions.yml
- group: design
  href: https://artifacts.apis.io/instant-commerce/errors/instant-commerce-problem-types.yml
  title: Observed error catalog
  type: ErrorCatalog
  url: errors/instant-commerce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instant-commerce/conformance/instant-commerce-conformance.yml
  title: Standards conformance
  type: Conformance
  url: conformance/instant-commerce-conformance.yml
- group: design
  href: https://artifacts.apis.io/instant-commerce/lifecycle/instant-commerce-lifecycle.yml
  title: Versioning, deprecation and status posture
  type: Lifecycle
  url: lifecycle/instant-commerce-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/instant-commerce/plans/instant-commerce-plans-pricing.yml
  title: Plans and pricing
  type: Plans
  url: plans/instant-commerce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/instant-commerce/rate-limits/instant-commerce-rate-limits.yml
  title: Rate limits and consumption quotas
  type: RateLimits
  url: rate-limits/instant-commerce-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/instant-commerce/cli/instant-commerce-cli.yml
  title: Instant CLI
  type: CLI
  url: cli/instant-commerce-cli.yml
- group: design
  href: https://artifacts.apis.io/instant-commerce/components/instant-commerce-components.yml
  title: Storefront SDK and component surface
  type: Components
  url: components/instant-commerce-components.yml
- group: start
  href: https://artifacts.apis.io/instant-commerce/sandbox/instant-commerce-sandbox.yml
  title: CLI block-development sandbox
  type: Sandbox
  url: sandbox/instant-commerce-sandbox.yml
- group: design
  href: https://artifacts.apis.io/instant-commerce/data-model/instant-commerce-data-model.yml
  title: Entity graph
  type: DataModel
  url: data-model/instant-commerce-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/instant-commerce/terms/instant-commerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/instant-commerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/instant-commerce/privacy/instant-commerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/instant-commerce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/instant-commerce/eligibility/instant-commerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/instant-commerce-eligibility.yml
created: '2026-07-17'
description: 'Instant Commerce (product: Instant, instant.so) is an Amsterdam- and Miami-based AI-native eCommerce software company that builds an AI-powered, no-code page builder for Shopify. Merchants describe what they want and Instant''s AI agents generate complete store pages — landing pages, homepages, product and collection pages, popups and cart drawers — including layouts, copy and AI-generated imagery, plus Figma-to-Shopify conversion, A/B testing and conversion-rate optimization. The platform serves roughly 25,000 brands. Instant''s agent surface is a hosted, remote Model Context Protocol (MCP) server at api.instant.so/mcp, shipped 2026-06-02 and labelled beta, which lets Claude Desktop, Cursor and other MCP clients list, create, edit, publish and unpublish landing pages and drive the AI page-builder agent using a project-scoped bearer access token issued in the dashboard. There is no OpenAPI, no public REST reference and no OAuth; an earlier generation of developer tooling —
  the @instantcommerce/sdk React block SDK, the @instantcommerce/cli and the developer docs at docs.instantcommerce.io — is still published but has had no release since 2023. The company has raised about $10M and is backed by HV Capital. Added to the API Evangelist network as a portfolio-company lead and enriched from public sources.'
finops:
- has_sources: true
  method: derived
  name: Instant Commerce Finops
  primary_unit: subscription
  service_category: ''
  slug: instant-commerce-finops
  template: false
image: https://instantcommerce.io/og-image.jpg
layout: provider
mcp_servers:
- description: Instant operates a hosted, remote Model Context Protocol (MCP) server that lets external AI clients such as Claude Desktop and Cursor work with an Instant project. It was announced in the product chan
  name: Instant Commerce MCP Server
  slug: instant
modified: '2026-08-13'
name: Instant Commerce
nav: Providers
network: true
overview: 'Instant Commerce is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, E-Commerce, Shopify, and No-Code.


  Instant Commerce''s developer surface includes documentation, pricing, signup flow, engineering blog, support, changelog, getting-started guide, and 31 more developer resources.'
plans:
- name: Instant Commerce Plans Pricing
  plan_count: 5
  slug: instant-commerce-plans-pricing
- name: Instant Commerce Price Estimates
  plan_count: 0
  slug: instant-commerce-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: Instant Commerce Rate Limits
  slug: instant-commerce-rate-limits
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 45.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.92
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 45.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instant-commerce/instant-commerce-2026-07-25T222609.png
security:
- kind: authentication
  name: Instant Commerce Authentication
  slug: instant-commerce-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Instant Commerce Domain Security
  slug: instant-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: instant-commerce
tags:
- Company
- Ai Enterprise Software
- E-Commerce
- Shopify
- No-Code
- Page Builder
- Artificial Intelligence
- AI Agents
- Conversion Rate Optimization
- Developer Tools
- MCP
- Agent-Native
website: https://instant.so/
---
