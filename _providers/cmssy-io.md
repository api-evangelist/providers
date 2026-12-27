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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 44.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The admin GraphQL API at https://api.cmssy.io/graphql, called with a cs_ workspace API token (or a commerce connection key) to define models, create and import records, patch fields and run the Commer
  name: Cmssy Admin GraphQL API
  slug: admin-graphql-api
- description: The public, typed GraphQL Delivery API that reads published pages, layouts, site config, models and records for rendering in a Next.js, Astro, React Router or React frontend. It is scoped per workspac
  name: Cmssy GraphQL Delivery API
  slug: delivery-graphql-api
- description: 'The hosted Cmssy MCP server that lets Claude, Codex, Cursor or any MCP client create pages, edit blocks, manage models, records, media, forms and orders in a workspace, signing in over OAuth or using '
  name: Cmssy MCP Server
  slug: mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/cmssy-io/rate-limits/cmssy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cmssy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cmssy-io/plans/cmssy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cmssy-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cmssy-io/cli/cmssy-io-cli.yml
  title: ''
  type: CLI
  url: cli/cmssy-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/cmssy-io/changelog/cmssy-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cmssy-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cmssy-io/conventions/cmssy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cmssy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cmssy-io/conventions/cmssy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cmssy-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cmssy-io/authentication/cmssy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cmssy-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cmssy-io/lifecycle/cmssy-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cmssy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cmssy-io/lifecycle/cmssy-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cmssy-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cmssy-io/errors/cmssy-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cmssy-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cmssy-io/conformance/cmssy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cmssy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cmssy-io/llms/cmssy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cmssy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cmssy-io/mcp/cmssy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cmssy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cmssy-io/well-known/cmssy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cmssy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cmssy-io/hosts/cmssy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cmssy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cmssy-io/integrations/cmssy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cmssy-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cmssy-io/vendors/cmssy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cmssy-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/cmssy-io/packages/cmssy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/cmssy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/cmssy-io/packages/cmssy-io-packages.yml
  title: ''
  type: Packages
  url: packages/cmssy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/cmssy-io/security/cmssy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cmssy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cmssy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cmssy.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.cmssy.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cmssy.com/docs/start/quickstart
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.cmssy.com/help
- group: operate
  title: ''
  type: Support
  url: https://www.cmssy.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.cmssy.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cmssy.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cmssy.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.cmssy.io/signup
- group: start
  title: ''
  type: Login
  url: https://www.cmssy.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cmssy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cmssy.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.cmssy.com/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cmssy.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cmssy-io
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.cmssy.com/llms.txt
- group: company
  title: ''
  type: About
  url: https://www.cmssy.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cmssy/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cmssy
- group: other
  title: ''
  type: X
  url: https://x.com/cmssy_io
created: '2026-12-24'
description: Cmssy is a hosted headless CMS with native commerce that an AI agent can run. Teams model structured content, typed blocks and products in a Cmssy workspace, edit them visually or through any MCP client (Claude, Cursor and others) via the hosted Cmssy MCP server or the @cmssy/mcp-server package, and render them in their own Next.js, Astro, React Router or React frontend with the Cmssy SDK. Published content is read over a typed GraphQL Delivery API, while built-in commerce covers products, carts, orders, discounts, refunds and order pipelines. Every field is multilingual by default. The marketing site is www.cmssy.com; the application, sign-up and API live on cmssy.io.
image: https://assets.cmssy.io/695a526b09373a29a6c4a082/78aa0167-cmssy-og-default.png
layout: provider
mcp_servers:
- description: 'Official Cmssy MCP server that lets Claude, Codex, Cursor or any MCP client read and edit a Cmssy workspace: pages, blocks, models, records, media, forms, orders, commerce and webhooks. It is hosted a'
  name: Cmssy MCP Server
  slug: cmssy-mcp-server
modified: '2026-12-24'
name: Cmssy
nav: Providers
network: true
overview: 'Cmssy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Headless CMS, Content Management, E-Commerce, and GraphQL.


  Cmssy''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 34 more developer resources.'
plans:
- name: Cmssy Plans Pricing
  plan_count: 3
  slug: cmssy-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 85
  name: Cmssy Rate Limits
  slug: cmssy-io-rate-limits
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 56.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 45.1
    developer_ergonomics: 62.8
    discoverability: 80.0
    operational_transparency: 78.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cmssy Authentication
  slug: cmssy-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Cmssy Domain Security
  slug: cmssy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: cmssy-io
tags:
- Company
- Headless CMS
- Content Management
- E-Commerce
- GraphQL
- MCP
- AI Agents
- Next.js
website: https://www.cmssy.com/
---
