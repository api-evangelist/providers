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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The WordPress REST API served by mailoptin.io, plus the Model Context Protocol server exposed through the WordPress MCP Adapter at the mcp namespace. The REST root is a public, self-describing route i
  name: MailOptin Site REST API and MCP Server
  slug: mailoptin-site
artifact_total: 10
asyncapis:
- description: ''
  name: Mailoptin Webhooks
  slug: mailoptin-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://mailoptin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://mailoptin.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://mailoptin.io/section/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://mailoptin.io/support/
- group: company
  title: ''
  type: Blog
  url: https://mailoptin.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://mailoptin.io/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailoptin
- group: commercial
  title: ''
  type: Pricing
  url: https://mailoptin.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://my.mailoptin.io/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailoptin.io/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailoptin.io/privacy-policy/
- group: operate
  href: https://artifacts.apis.io/mailoptin/changelog/mailoptin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mailoptin-changelog.yml
- group: design
  href: https://artifacts.apis.io/mailoptin/lifecycle/mailoptin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailoptin-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/mailoptin/plans/mailoptin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailoptin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mailoptin/rate-limits/mailoptin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailoptin-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/mailoptin/packages/mailoptin-packages.yml
  title: ''
  type: Packages
  url: packages/mailoptin-packages.yml
- group: design
  href: https://artifacts.apis.io/mailoptin/asyncapi/mailoptin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mailoptin-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mailoptin/conformance/mailoptin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailoptin-conformance.yml
- group: design
  href: https://artifacts.apis.io/mailoptin/conventions/mailoptin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailoptin-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailoptin/errors/mailoptin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailoptin-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/mailoptin/authentication/mailoptin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailoptin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailoptin/scopes/mailoptin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mailoptin-scopes.yml
- group: agent
  href: https://artifacts.apis.io/mailoptin/mcp/mailoptin-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailoptin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mailoptin/well-known/mailoptin-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailoptin-well-known.yml
- group: agent
  href: https://artifacts.apis.io/mailoptin/llms/mailoptin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailoptin-llms.txt
- group: auth
  href: https://artifacts.apis.io/mailoptin/security/mailoptin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailoptin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mailoptin/terms/mailoptin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailoptin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailoptin/privacy/mailoptin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailoptin-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/mailoptin/data-license/mailoptin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailoptin-data-license.yml
created: '2026-08-12'
description: 'MailOptin is a WordPress lead-generation and email-automation plugin that converts website visitors into subscribers with popups, slide-ins, notification bars and inline optin forms, then sends one-off newsletters and event-triggered automated emails. It connects WordPress to more than sixty email marketing platforms, CRMs, form plugins, e-commerce and membership systems — Mailchimp, ActiveCampaign, HubSpot, AWeber, Klaviyo, Brevo, Salesforce, WooCommerce and others — and can post optin submissions to an arbitrary endpoint through a generic webhook connection. MailOptin is self-hosted software rather than a hosted service: it publishes no product API, no OpenAPI and no client SDK, and all functionality runs inside the customer''s own WordPress installation. Its own website, mailoptin.io, runs WordPress and does serve a public self-describing REST API together with an OAuth-protected Model Context Protocol server.'
finops:
- has_sources: true
  method: derived
  name: MailOptin Finops
  primary_unit: license
  service_category: ''
  slug: mailoptin-finops
  template: false
image: https://mailoptin.io/wp-content/uploads/2014/05/mailoptin-plugin-banner.png
layout: provider
mcp_servers:
- description: 'mailoptin.io runs a live Model Context Protocol server, exposed through the WordPress MCP Adapter as the `mcp` namespace of the site''s REST API. It was discovered from the RFC 9728 protected-resource '
  name: MailOptin Site MCP Server
  slug: mailoptin-site-mcp-server
modified: '2026-08-12'
name: MailOptin
nav: Providers
network: true
overview: 'MailOptin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Marketing, Marketing Automation, Lead Generation, and WordPress.


  The MailOptin catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  MailOptin''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 22 more developer resources.'
plans:
- name: MailOptin Plans Pricing
  plan_count: 4
  slug: mailoptin-plans-pricing
- name: MailOptin Price Estimates
  plan_count: 0
  slug: mailoptin-price-estimates
random_paper: 13
rate_limits:
- limit_count: 0
  name: MailOptin Rate Limits
  slug: mailoptin-rate-limits
scopes:
- name: MailOptin Scopes
  scope_count: 1
  slug: mailoptin-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 48.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 46.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 48.6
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
screenshot: https://apis.io/screenshots/mailoptin/mailoptin-2026-08-17T124048.png
security:
- kind: authentication
  name: MailOptin Authentication
  slug: mailoptin-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: MailOptin Domain Security
  slug: mailoptin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mailoptin
tags:
- Company
- Email Marketing
- Marketing Automation
- Lead Generation
- WordPress
- Newsletters
- Webhook
- MCP
- Plugins
website: https://mailoptin.io/
---
