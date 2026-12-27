---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A free, public remote MCP server (Streamable HTTP) registered in the official MCP Registry as io.brandshare/backlink-checker. Its read-only tools check that partner pages really link to a site with th
  name: Brand Share Backlink Checker MCP Server
  slug: backlink-checker-mcp
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/brandshare-io/rate-limits/brandshare-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandshare-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandshare-io/plans/brandshare-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandshare-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brandshare-io/conventions/brandshare-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandshare-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/brandshare-io/llms/brandshare-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandshare-io-llms.txt
- group: other
  href: https://artifacts.apis.io/brandshare-io/hosts/brandshare-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brandshare-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/brandshare-io/vendors/brandshare-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brandshare-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/brandshare-io/security/brandshare-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandshare-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brandshare.io/
- group: company
  title: ''
  type: Blog
  url: https://brandshare.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://brandshare.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://brandshare.io/register/
- group: start
  title: ''
  type: Login
  url: https://brandshare.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brandshare.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brandshare.io/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://brandshare.io/contact/
- group: company
  title: ''
  type: About
  url: https://brandshare.io/about/
- group: start
  title: ''
  type: GettingStarted
  url: https://brandshare.io/how-it-works/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brandshareio
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://brandshare.io/privacy-policy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://brandshare.io/privacy-policy/
created: '2026-12-24'
description: 'Brand Share (Brand Share, LLC, Newark, Delaware) runs brandshare.io, a free backlink matcher and business directory: any business can list its brand for free, get a multilingual brand page with a direct link to its website, and be matched with complementary, non-competing businesses to swap backlinks that its crawler verifies on both sides. For AI agents it publishes the Brand Share Backlink Checker, a free remote MCP server (Streamable HTTP, no account or API key) whose read-only tools check whether named partner pages link to a site and whether the sites a business links to link back. Its phone app is called Backlink Matcher.'
image: https://brandshare.io/images/og-home.png
layout: provider
mcp_servers:
- description: Free remote MCP server from Brand Share. Two read-only tools that read public web pages to check backlinks and reciprocal links. No account, no API key.
  name: Brand Share Backlink Checker MCP Server
  slug: brand-share-backlink-checker-mcp-server
modified: '2026-12-24'
name: Brand Share
nav: Providers
network: true
overview: 'Brand Share is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Backlinks, Link Building, and Business Directory.


  Brand Share''s developer surface includes engineering blog, pricing, signup flow, support, getting-started guide, and 15 more developer resources.'
plans:
- name: Brand Share Plans Pricing
  plan_count: 4
  slug: brandshare-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: Brand Share Rate Limits
  slug: brandshare-io-rate-limits
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 28.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brand Share Domain Security
  slug: brandshare-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brandshare-io
tags:
- Company
- SEO
- Backlinks
- Link Building
- Business Directory
- MCP
- Marketing
website: https://brandshare.io/
---
