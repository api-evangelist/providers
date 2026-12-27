---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP, OAuth sign-in with a Bunzy account) that lets AI assistants list and read blog projects and articles, create, edit, publish and unpublish article
  name: Bunzy SEO MCP Server
  slug: bunzy-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/bunzy-io/rate-limits/bunzy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bunzy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bunzy-io/plans/bunzy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bunzy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bunzy-io/conventions/bunzy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bunzy-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bunzy-io/authentication/bunzy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bunzy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bunzy-io/scopes/bunzy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bunzy-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/bunzy-io/conformance/bunzy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bunzy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bunzy-io/mcp/bunzy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bunzy-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bunzy-io/well-known/bunzy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bunzy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/bunzy-io/hosts/bunzy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bunzy-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bunzy-io/integrations/bunzy-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bunzy-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/bunzy-io/packages/bunzy-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bunzy-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bunzy-io/packages/bunzy-io-packages.yml
  title: ''
  type: Packages
  url: packages/bunzy-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bunzy-io/security/bunzy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bunzy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bunzy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://bunzy.io/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://bunzy.io/onboarding
- group: start
  title: ''
  type: Login
  url: https://app.bunzy.io/login
- group: company
  title: ''
  type: Blog
  url: https://bunzy.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bunzy.io/#pricing
- group: operate
  title: ''
  type: Support
  url: https://bunzy.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bunzy.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bunzy.io/legal/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://bunzy.io/legal/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://bunzy.io/legal/privacy
created: '2026-12-24'
description: Bunzy is an AI SEO autopilot from KLOE LLC (listed in the MCP Registry as Bunzy SEO) that analyzes a business, researches keywords, and writes, illustrates and auto-publishes long-form blog articles to the customer's own site through CMS integrations such as WordPress, Shopify, Webflow, Wix, Ghost and Notion, with backlink building and SEO/GEO scoring aimed at ranking on Google and being recommended by AI assistants. Its remote MCP connector at mcp.bunzy.io lets Claude, ChatGPT, Perplexity, Cursor, VS Code and other assistants manage articles, read Google Search Console performance, research keywords and apply SEO fixes after an OAuth sign-in.
image: https://bunzy.io/icon1.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.bunzy.io over streamable HTTP requiring OAuth; 24 tools listed.
  name: Bunzy SEO MCP server
  slug: io-bunzy-seo
modified: '2026-12-24'
name: Bunzy
nav: Providers
network: true
overview: 'Bunzy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Content Marketing, Artificial Intelligence, and MCP.


  Bunzy''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, and 18 more developer resources.'
plans:
- name: Bunzy Plans Pricing
  plan_count: 1
  slug: bunzy-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: Bunzy Rate Limits
  slug: bunzy-io-rate-limits
scopes:
- name: Bunzy Scopes
  scope_count: 7
  slug: bunzy-io-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 15.1
      score: 34.0
      weight: 0.15
    base: 32.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 68.3
    operational_transparency: 28.6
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
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bunzy Authentication
  slug: bunzy-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bunzy Domain Security
  slug: bunzy-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bunzy-io
tags:
- Company
- SEO
- Content Marketing
- Artificial Intelligence
- MCP
- Blogging
- Keyword Research
- Publishing
website: https://bunzy.io/
---
