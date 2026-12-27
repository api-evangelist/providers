---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Versioned JSON REST API over the Crawl Census store ("Every number on this site, as JSON"). Read endpoints for a domain's latest audit (/site/{domain}), live scans (/scan), census aggregates (/census)
  name: Crawl Census API
  slug: crawlcensus-com-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/crawlcensus-com/rate-limits/crawlcensus-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crawlcensus-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crawlcensus-com/plans/crawlcensus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crawlcensus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crawlcensus-com/conventions/crawlcensus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crawlcensus-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crawlcensus-com/authentication/crawlcensus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crawlcensus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/crawlcensus-com/lifecycle/crawlcensus-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crawlcensus-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crawlcensus-com/errors/crawlcensus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crawlcensus-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/crawlcensus-com/llms/crawlcensus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crawlcensus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/crawlcensus-com/mcp/crawlcensus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crawlcensus-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/crawlcensus-com/hosts/crawlcensus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crawlcensus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crawlcensus-com/vendors/crawlcensus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crawlcensus-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/crawlcensus-com/packages/crawlcensus-com-packages.yml
  title: ''
  type: SDKs
  url: packages/crawlcensus-com-packages.yml
- group: build
  href: https://artifacts.apis.io/crawlcensus-com/packages/crawlcensus-com-packages.yml
  title: ''
  type: Packages
  url: packages/crawlcensus-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://crawlcensus.com/site/statuspage.io
- group: start
  title: ''
  type: SignUp
  url: https://crawlcensus.com/site/register.it
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crawlcensus.com/site/privacymanager.io
- group: auth
  href: https://artifacts.apis.io/crawlcensus-com/security/crawlcensus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crawlcensus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crawlcensus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://crawlcensus.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://crawlcensus.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://crawlcensus.com/pricing
- group: company
  title: ''
  type: About
  url: https://crawlcensus.com/about
- group: operate
  title: ''
  type: Support
  url: mailto:hello@crawlcensus.com
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/taylorsmithgg/ai-access-check
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/taylorsmithgg/ai-crawler-registry
created: '2026-11-04'
description: Crawl Census (crawlcensus.com) is an independent, unfunded measurement service that audits what AI crawlers and answer engines can actually read on any website. It checks robots.txt policy against 39 tracked AI crawler tokens, sends live requests under real crawler user agents to catch edge blocking, scores JavaScript-free readability, structured data and llms.txt, and publishes a public, CC BY 4.0 record of roughly 30,000 domains and who blocks whom. Access is free via the web, a JSON REST API at /api/v1, and a remote MCP server.
image: https://crawlcensus.com/og/default.png
layout: provider
mcp_servers:
- description: Audit how AI crawlers and answer engines can read a website, and query the public census of who blocks whom.
  name: Crawl Census MCP Server
  slug: crawl-census-mcp-server
modified: '2026-11-04'
name: Crawl Census
nav: Providers
network: true
overview: 'Crawl Census is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Crawlers, SEO, Web Measurement, and Open Data.


  Crawl Census'' developer surface includes authentication, signup flow, documentation, API reference, pricing, support, and 18 more developer resources.'
plans:
- name: Crawl Census Plans Pricing
  plan_count: 1
  slug: crawlcensus-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Crawl Census Rate Limits
  slug: crawlcensus-com-rate-limits
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 13.3
      score: 11.5
      weight: 0.15
    base: 30.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.26
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crawl Census Authentication
  slug: crawlcensus-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Crawl Census Domain Security
  slug: crawlcensus-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: crawlcensus-com
tags:
- Company
- AI Crawlers
- SEO
- Web Measurement
- Open Data
- llms.txt
- MCP
website: https://crawlcensus.com/
---
