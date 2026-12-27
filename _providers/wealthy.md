---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Wealthy's broking (trading) API for Wealthy trading-account holders, as used by Wealthy's official open-source MCP server (github.com/wealthy/wealthy-mcp). It covers orders and baskets, holdings, posi
  name: Wealthy Broking API
  slug: wealthy-broking-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/wealthy/plans/wealthy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wealthy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wealthy/changelog/wealthy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wealthy-changelog.yml
- group: design
  href: https://artifacts.apis.io/wealthy/conventions/wealthy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wealthy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wealthy/authentication/wealthy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wealthy-authentication.yml
- group: agent
  href: https://artifacts.apis.io/wealthy/mcp/wealthy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wealthy-mcp.yml
- group: other
  href: https://artifacts.apis.io/wealthy/hosts/wealthy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wealthy-hosts.yml
- group: other
  href: https://artifacts.apis.io/wealthy/vendors/wealthy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wealthy-vendors.yml
- group: build
  href: https://artifacts.apis.io/wealthy/packages/wealthy-packages.yml
  title: ''
  type: SDKs
  url: packages/wealthy-packages.yml
- group: build
  href: https://artifacts.apis.io/wealthy/packages/wealthy-packages.yml
  title: ''
  type: Packages
  url: packages/wealthy-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.wealthy.in/partner-webinar/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wealthy.in/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.wealthy.in/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wealthy
- group: auth
  href: https://artifacts.apis.io/wealthy/security/wealthy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wealthy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wealthy.in/
- group: company
  title: ''
  type: About
  url: https://www.wealthy.in/partner/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.wealthy.in/insights
- group: operate
  title: ''
  type: Support
  url: https://www.wealthy.in/partner-support
- group: operate
  title: ''
  type: Contact
  url: https://www.wealthy.in/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.wealthy.in/faqs
- group: company
  title: ''
  type: Careers
  url: https://www.wealthy.in/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wealthy.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wealthy.in/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wealthy-in/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Wealthy_India
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC9l9bEJdh4amzSVExsGsm3g
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wealthy
created: '2026-12-24'
description: Wealthy is a Bengaluru, India wealth-tech company (Buildwealth Technologies Pvt. Ltd.; distribution through WealthyIN Customer Services Private Limited, an AMFI-registered mutual fund distributor, ARN-106846) founded in 2015 by Aditya Agarwal and Mathieu Guilmineau. Its Wealthy Partner app and web platform give mutual fund distributors and independent financial advisors client onboarding with instant KYC, portfolio and recommendation tools, investment products and support. It also offers investor apps and broking services. No public developer API or API documentation is published.
image: https://i.wlycdn.com/wealthy-home-page/partner-metaimage-new.png
layout: provider
mcp_servers:
- description: Wealthy's official open-source MCP server (Go, MIT) for Wealthy trading-account holders. It runs on the user's own machine and wraps Wealthy's broking API for orders, quotes, holdings/positions/order-
  name: Wealthy MCP Server
  slug: wealthy-mcp-server
modified: '2026-12-24'
name: Wealthy
nav: Providers
network: true
overview: 'Wealthy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Mutual Funds, and Financial Advisors.


  Wealthy''s developer surface includes changelog, authentication, signup flow, pricing, engineering blog, support, FAQ, and 20 more developer resources.'
plans:
- name: Wealthy Plans Pricing
  plan_count: 1
  slug: wealthy-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Wealthy Rate Limits
  slug: wealthy-rate-limits
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 32.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wealthy Authentication
  slug: wealthy-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wealthy Domain Security
  slug: wealthy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: wealthy
tags:
- Company
- Fintech
- Wealth Management
- Mutual Funds
- Financial Advisors
- India
- Investing
website: https://www.wealthy.in/
---
