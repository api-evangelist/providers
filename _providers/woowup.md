---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted, remote Model Context Protocol server operated by WoowUp at mcp.woowup.com. Streamable-HTTP transport, OAuth 2.1 bearer authentication with RFC 8414 authorization-server and RFC 9728 protected-
  name: WoowUp MCP Server
  slug: woowup-mcp-server
- description: REST API for syncing customers (multi-ID), purchases, products, categories, branches, coupons, benefits, points, user events, custom attributes, abandoned carts, blacklists, segment exports, and integ
  name: WoowUp API v3
  slug: woowup-api-v3
artifact_total: 10
asyncapis:
- description: ''
  name: Woowup Webhooks
  slug: woowup-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.woowup.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/woowup/security/woowup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/woowup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.woowup.com
- group: company
  title: ''
  type: Blog
  url: https://www.woowup.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.woowup.com/planes-y-precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.woowup.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.woowup.com/legal/privacypolicy
- group: operate
  title: ''
  type: Support
  url: https://help.woowup.com/es/
- group: start
  title: ''
  type: Login
  url: https://app.woowup.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/woowup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.woowup.com
- group: start
  title: ''
  type: GettingStarted
  url: https://woowup-docs.gitbook.io/woowup-developer-docs/master
- group: agent
  href: https://artifacts.apis.io/woowup/llms/woowup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/woowup-llms.txt
- group: build
  href: https://artifacts.apis.io/woowup/packages/woowup-packages.yml
  title: ''
  type: Packages
  url: packages/woowup-packages.yml
- group: build
  href: https://artifacts.apis.io/woowup/packages/woowup-packages.yml
  title: ''
  type: SDKs
  url: packages/woowup-packages.yml
- group: agent
  href: https://artifacts.apis.io/woowup/well-known/woowup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/woowup-well-known.yml
- group: design
  href: https://artifacts.apis.io/woowup/conformance/woowup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/woowup-conformance.yml
- group: design
  href: https://artifacts.apis.io/woowup/errors/woowup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/woowup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/woowup/lifecycle/woowup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/woowup-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/woowup/authentication/woowup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/woowup-authentication.yml
- group: design
  href: https://artifacts.apis.io/woowup/conventions/woowup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/woowup-conventions.yml
- group: operate
  href: https://artifacts.apis.io/woowup/rate-limits/woowup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/woowup-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/woowup/components/woowup-components.yml
  title: ''
  type: Components
  url: components/woowup-components.yml
- group: design
  href: https://artifacts.apis.io/woowup/data-model/woowup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/woowup-data-model.yml
- group: agent
  href: https://artifacts.apis.io/woowup/mcp/woowup-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/woowup-mcp.yml
- group: auth
  href: https://artifacts.apis.io/woowup/scopes/woowup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/woowup-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/woowup/plans/woowup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/woowup-plans-pricing.yml
- group: docs
  title: ''
  type: APIReference
  url: https://woowup-docs.gitbook.io/woowup-developer-docs/api/users
- group: commercial
  href: https://artifacts.apis.io/woowup/terms/woowup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/woowup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/woowup/privacy/woowup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/woowup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/woowup/eligibility/woowup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/woowup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/woowup/ai-preferences/woowup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/woowup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/woowup/data-license/woowup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/woowup-data-license.yml
created: '2026-07-17'
description: WoowUp is a customer marketing and loyalty CRM platform built for retail and ecommerce brands across Latin America. Founded in Buenos Aires and backed by 500 Global, WoowUp centralizes customer, purchase, and product data from POS and ecommerce platforms (VTEX, Magento, Shopify, WooCommerce, PrestaShop, Tienda Nube) and activates it through segmentation, campaigns, loyalty programs, web push notifications, and abandoned-cart recovery. Its REST API v3 lets developers sync users (multi-ID), purchases, products, coupons, benefits, points, and custom events, with client libraries published in PHP.
finops:
- has_sources: true
  method: derived
  name: WoowUp Finops
  primary_unit: subscription
  service_category: ''
  slug: woowup-finops
  template: false
image: https://www.woowup.com/hubfs/Logo/favicon_.png
layout: provider
mcp_servers:
- description: 'WoowUp operates two reachable MCP surfaces. The primary one is a first-party hosted server at https://mcp.woowup.com/mcp — remote, streamable-HTTP, OAuth 2.1-protected, and gated: tools/list and initi'
  name: WoowUp MCP Server
  slug: woowup-mcp-yml
modified: '2026-10-06'
name: WoowUp
nav: Providers
network: true
overview: 'WoowUp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Loyalty, Customer Data, and Marketing Automation.


  The WoowUp catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  WoowUp''s developer surface includes engineering blog, pricing, support, documentation, getting-started guide, authentication, API reference, and 26 more developer resources.'
plans:
- name: WoowUp Plans Pricing
  plan_count: 4
  slug: woowup-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: WoowUp Rate Limits
  slug: woowup-rate-limits
scopes:
- name: WoowUp Scopes
  scope_count: 4
  slug: woowup-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials/deviceCode/implicit
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 49.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.93
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 51.9
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/woowup/woowup-2026-08-17T082935.png
security:
- kind: authentication
  name: WoowUp Authentication
  slug: woowup-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: WoowUp Domain Security
  slug: woowup-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: woowup
tags:
- Company
- CRM
- Loyalty
- Customer Data
- Marketing Automation
- Retail
- E-Commerce
- Push Notifications
- Loyalty & Incentives
website: https://www.woowup.com
---
