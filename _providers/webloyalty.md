---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 7.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/webloyalty/security/webloyalty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webloyalty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://webloyalty.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webloyalty.co.uk/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webloyalty.co.uk/privacy-cookies-policy/
- group: operate
  title: ''
  type: Support
  url: https://webloyalty.co.uk/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://webloyalty.co.uk/news-views/
- group: company
  title: ''
  type: BlogRSS
  url: https://webloyalty.co.uk/feed/
- group: agent
  href: https://artifacts.apis.io/webloyalty/mcp/webloyalty-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webloyalty-mcp.yml
- group: agent
  href: https://artifacts.apis.io/webloyalty/well-known/webloyalty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webloyalty-well-known.yml
- group: auth
  href: https://artifacts.apis.io/webloyalty/authentication/webloyalty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/webloyalty-authentication.yml
- group: auth
  href: https://artifacts.apis.io/webloyalty/scopes/webloyalty-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/webloyalty-scopes.yml
- group: design
  href: https://artifacts.apis.io/webloyalty/conformance/webloyalty-conformance.yml
  title: ''
  type: Conformance
  url: conformance/webloyalty-conformance.yml
- group: build
  href: https://artifacts.apis.io/webloyalty/packages/webloyalty-packages.yml
  title: ''
  type: Packages
  url: packages/webloyalty-packages.yml
- group: build
  href: https://artifacts.apis.io/webloyalty/packages/webloyalty-packages.yml
  title: ''
  type: SDKs
  url: packages/webloyalty-packages.yml
- group: design
  href: https://artifacts.apis.io/webloyalty/components/webloyalty-components.yml
  title: ''
  type: Components
  url: components/webloyalty-components.yml
- group: operate
  href: https://artifacts.apis.io/webloyalty/changelog/webloyalty-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/webloyalty-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/webloyalty/plans/webloyalty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webloyalty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/webloyalty/rate-limits/webloyalty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/webloyalty-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/webloyalty/llms/webloyalty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webloyalty-llms.txt
- group: commercial
  href: https://artifacts.apis.io/webloyalty/terms/webloyalty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webloyalty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webloyalty/privacy/webloyalty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webloyalty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webloyalty/eligibility/webloyalty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webloyalty-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/webloyalty/data-license/webloyalty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webloyalty-data-license.yml
created: '2026-07-17'
description: Webloyalty is a customer-engagement and loyalty-marketing company that helps ecommerce and retail businesses build stronger, more profitable customer relationships. Its market-leading rewards platform delivers savings, cashback, and shopping benefits to consumers, typically presented after an online transaction, while generating incremental secondary revenue for the retail partner. Founded in 1999 and historically part of the Affinion Group, the company operates localized programs across the United States, United Kingdom, France, Ireland, Spain, the Netherlands, Switzerland, Turkey, and Mexico. This API Evangelist profile was surfaced as a portfolio company of Canaan Partners. Webloyalty markets a consumer rewards/membership product and a partner engagement platform, and is a brand of Tenerity (formerly Affinion Group). It publishes no developer portal, API reference or OpenAPI — its commercial integration is sold as "bespoke API solutions" through sales. Its only public programmable
  surfaces are an OAuth-protected Model Context Protocol endpoint served from the UK site's WordPress REST API, and a first-party React Native SDK for embedding Webloyalty campaign banners in partner apps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/webloyalty.png
layout: provider
mcp_servers:
- description: 'Webloyalty''s UK site (webloyalty.co.uk) serves a live, OAuth-protected Model Context Protocol endpoint from inside its WordPress REST API. It is advertised by two real discovery documents on the same '
  name: Webloyalty MCP Server
  slug: webloyalty-mcp-server
modified: '2026-08-13'
name: Webloyalty
nav: Providers
network: true
overview: 'Webloyalty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loyalty, Rewards, E-Commerce, and Customer Engagement.


  Webloyalty''s developer surface includes support, engineering blog, authentication, changelog, and 19 more developer resources.'
plans:
- name: Webloyalty Plans Pricing
  plan_count: 0
  slug: webloyalty-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Webloyalty Rate Limits
  slug: webloyalty-rate-limits
scopes:
- name: Webloyalty Scopes
  scope_count: 1
  slug: webloyalty-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.39
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 51.7
    operational_transparency: 14.3
  previous_composite: 22.4
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/webloyalty/webloyalty-2026-09-02T170530.png
security:
- kind: authentication
  name: Webloyalty Authentication
  slug: webloyalty-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Webloyalty Domain Security
  slug: webloyalty-domain-security
  summary_line: TLSv1.2 · DMARC
slug: webloyalty
tags:
- Company
- Loyalty
- Rewards
- E-Commerce
- Customer Engagement
- Marketing
- Retail
- Cashback
- Loyalty & Incentives
website: http://webloyalty.com/
---
