---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 31.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, OAuth-protected MCP server (OAuth authorization code with S256 PKCE) giving compatible AI clients access to approved CrawlRaven data, including Search Console performance, stored Technical SEO
  name: CrawlRaven MCP Server
  slug: crawlraven-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/crawlraven-com/integrations/crawlraven-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crawlraven-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/crawlraven-com/rate-limits/crawlraven-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlraven-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlraven-com/plans/crawlraven-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlraven-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crawlraven-com/changelog/crawlraven-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crawlraven-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/crawlraven-com/conventions/crawlraven-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/crawlraven-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/crawlraven-com/conventions/crawlraven-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlraven-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crawlraven-com/authentication/crawlraven-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlraven-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crawlraven-com/scopes/crawlraven-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crawlraven-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/crawlraven-com/lifecycle/crawlraven-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlraven-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlraven-com/errors/crawlraven-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlraven-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/crawlraven-com/conformance/crawlraven-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crawlraven-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crawlraven-com/llms/crawlraven-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlraven-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/crawlraven-com/mcp/crawlraven-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawlraven-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crawlraven-com/well-known/crawlraven-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crawlraven-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/crawlraven-com/hosts/crawlraven-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlraven-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crawlraven-com/vendors/crawlraven-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crawlraven-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/crawlraven-com/security/crawlraven-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlraven-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlraven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://crawlraven.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://crawlraven.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://crawlraven.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://crawlraven.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlraven.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://crawlraven.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.crawlraven.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.crawlraven.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crawlraven.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlraven.com/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://crawlraven.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crawl-raven/
- group: commercial
  href: https://artifacts.apis.io/crawlraven-com/terms/crawlraven-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crawlraven-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crawlraven-com/privacy/crawlraven-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crawlraven-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crawlraven-com/eligibility/crawlraven-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crawlraven-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crawlraven-com/ai-preferences/crawlraven-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crawlraven-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crawlraven-com/data-license/crawlraven-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crawlraven-com-data-license.yml
created: '2026-11-04'
description: CrawlRaven is an SEO analytics and technical audit tool that joins Google Search Console and GA4 data with imported Ahrefs or Semrush keyword lists and a 200-point site crawl in one workspace, telling teams what to write, what to update and what to fix first. It offers content opportunities, target keyword tracking, Technical SEO audits and a remote MCP server (https://mcp.crawlraven.com/mcp) for connecting Claude, ChatGPT and Cursor; its documentation states that no public REST API is offered in CrawlRaven v2. Plans start at $29/month with a 7-day free trial.
image: https://crawlraven.com/opengraph-image?8240bb30f5883708
layout: provider
mcp_servers:
- description: Official remote, OAuth-protected MCP server from CrawlRaven giving AI clients scope-dependent access to Search Console performance, stored Technical SEO audits, imported Generative AI snapshots, linke
  name: CrawlRaven MCP Server
  slug: crawlraven-mcp-server
modified: '2026-11-04'
name: CrawlRaven
nav: Providers
network: true
overview: 'CrawlRaven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Search Console, Google Analytics, and Technical SEO Audit.


  CrawlRaven''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, support, and 28 more developer resources.'
plans:
- name: CrawlRaven Plans Pricing
  plan_count: 6
  slug: crawlraven-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: CrawlRaven Rate Limits
  slug: crawlraven-com-rate-limits
scopes:
- name: CrawlRaven Scopes
  scope_count: 11
  slug: crawlraven-com-scopes
  summary_line: 11 scopes
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 37.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.17
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CrawlRaven Authentication
  slug: crawlraven-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CrawlRaven Domain Security
  slug: crawlraven-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crawlraven-com
tags:
- Company
- SEO
- Search Console
- Google Analytics
- Technical SEO Audit
- Analytics
- MCP
- Marketing
website: https://crawlraven.com/
---
