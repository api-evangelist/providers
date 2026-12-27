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
  - scopes
  - rate-limits
  - security
  trial: false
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
    consent_identity: deployed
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
  score: 34.2
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Narrowly scoped official API that returns public Substack profile data for a given LinkedIn handle. Access requires accepting the Developer API Terms of Use, applying via form, and generating a token '
  name: Substack Developer API
  slug: substack-developer-api
- description: 'Official remote Model Context Protocol server that connects a Substack publication to an MCP-capable AI assistant (Claude, ChatGPT, Cursor). Read-only: it serves publication dashboard metrics, subscri'
  name: Substack MCP Server
  slug: substack-mcp-server
- description: Per-publication public RSS feeds available at https://{publication}.substack.com/feed for syndication and read-only access to posts. RSS 2.0 with the content, dc, atom and itunes namespaces; no creden
  name: Substack RSS Feeds
  slug: substack-rss-feeds
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/substack/security/substack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/substack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/substack/security/substack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/substack-domain-security.yml
- group: auth
  title: Substack Vulnerability Disclosure Policy
  type: Security
  url: https://substack.com/vulnerability-disclosure
- group: agent
  href: https://artifacts.apis.io/substack/mcp/substack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/substack-mcp.yml
- group: agent
  href: https://artifacts.apis.io/substack/well-known/substack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/substack-well-known.yml
- group: auth
  href: https://artifacts.apis.io/substack/authentication/substack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/substack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/substack/scopes/substack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/substack-scopes.yml
- group: design
  href: https://artifacts.apis.io/substack/conformance/substack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/substack-conformance.yml
- group: design
  href: https://artifacts.apis.io/substack/errors/substack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/substack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/substack/conventions/substack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/substack-conventions.yml
- group: design
  href: https://artifacts.apis.io/substack/lifecycle/substack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/substack-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.substack.com/
- group: operate
  href: https://artifacts.apis.io/substack/changelog/substack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/substack-changelog.yml
- group: operate
  href: https://artifacts.apis.io/substack/rate-limits/substack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/substack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/substack/plans/substack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/substack-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/substack/packages/substack-packages.yml
  title: ''
  type: Packages
  url: packages/substack-packages.yml
- group: design
  href: https://artifacts.apis.io/substack/components/substack-components.yml
  title: ''
  type: Components
  url: components/substack-components.yml
- group: agent
  href: https://artifacts.apis.io/substack/llms/substack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/substack-llms.txt
- group: company
  title: ''
  type: Website
  url: https://substack.com/
- group: company
  title: ''
  type: About
  url: https://substack.com/about
- group: operate
  title: ''
  type: Help
  url: https://support.substack.com/
- group: docs
  title: Substack Help Center
  type: Documentation
  url: https://support.substack.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://support.substack.com/hc/en-us/articles/43904995414164-How-to-contact-Substack-Support
- group: company
  title: ''
  type: Blog
  url: https://on.substack.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://on.substack.com/feed
- group: commercial
  title: ''
  type: Pricing
  url: https://support.substack.com/hc/en-us/articles/360037607131-How-much-does-Substack-cost
- group: commercial
  title: Substack revenue calculator
  type: Pricing
  url: https://substack.com/going-paid
- group: start
  title: ''
  type: SignUp
  url: https://substack.com/signup
- group: start
  title: ''
  type: Login
  url: https://substack.com/sign-in
- group: company
  title: ''
  type: Jobs
  url: https://substack.com/jobs
- group: operate
  title: ''
  type: Contact
  url: https://substack.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://substack.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://substack.com/privacy
- group: docs
  title: ''
  type: ContentGuidelines
  url: https://substack.com/content
- group: other
  title: ''
  type: Accessibility
  url: https://substack.com/accessibility
- group: other
  title: ''
  type: Sitemap
  url: https://substack.com/sitemap
- group: other
  title: ''
  type: BrandAssets
  url: https://substack.com/brand
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/substackinc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/substack
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SubstackInc
- group: commercial
  href: https://artifacts.apis.io/substack/terms/substack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/substack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/substack/privacy/substack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/substack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/substack/eligibility/substack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/substack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/substack/ai-preferences/substack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/substack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/substack/data-license/substack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/substack-data-license.yml
created: '2026-05-08'
description: Substack is an independent newsletter and media platform that lets writers, podcasters, video creators, and other culture makers publish directly to readers and monetize through paid subscriptions. Founded in 2017 by Chris Best (CEO), Jairaj Sethi (CTO), and Hamish McKenzie (CWO) and headquartered in San Francisco with a New York City office, Substack provides built-in subscription billing, paid posts, podcasting, chat, video, Notes, and a cross-publication recommendations network. Creators keep 90 percent of subscription revenue (less credit card fees) and own their mailing lists and content. The platform reports more than five million paid subscriptions and tens of millions of weekly active readers. Substack does not offer a general-purpose public REST API for managing publications, posts, or subscribers. It does publish a narrowly scoped official Developer API (released April 2026) that allows token-authenticated lookup of public Substack profiles by LinkedIn handle, gated
  by an application and Terms-of-Use process. Substack also runs an official remote MCP server at https://mcp.substack.com/api/v1/mcp, documented August 2026, which gives an MCP-capable AI assistant read-only access to publication analytics under OAuth 2.1 with the mcp:read scope, gated to Admins of Bestseller publications. Read access to public content is otherwise available via per-publication RSS feeds, and the broader integration ecosystem relies on reverse-engineered, unofficial JSON endpoints used by the Substack web application. Substack publishes no OpenAPI, no AsyncAPI, no webhooks and no first-party SDK in any package registry.
finops:
- has_sources: true
  method: derived
  name: Substack Finops
  primary_unit: payment
  service_category: ''
  slug: substack-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/substack.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.substack.com over HTTP requiring OAuth.
  name: Substack
  slug: substack
modified: '2026-08-13'
name: Substack
nav: Providers
network: true
overview: 'Substack is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Newsletters, Publishing, Creator Economy, Subscription, and Email.


  Substack''s developer surface includes authentication, changelog, documentation, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Substack Plans Pricing
  plan_count: 9
  slug: substack-plans-pricing
- name: Substack Price Estimates
  plan_count: 0
  slug: substack-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Substack Rate Limits
  slug: substack-rate-limits
scopes:
- name: Substack Scopes
  scope_count: 8
  slug: substack-scopes
  summary_line: 8 scopes · authorizationCode/deviceCode/implicit
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 38.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.26
  coverage:
    artifact_dirs: 29
    catalog_earned: 50.0
    catalog_earned_first_party: 12.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 71.7
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 42.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/substack/substack-2026-06-20T194631.png
security:
- kind: authentication
  name: Substack Authentication
  slug: substack-authentication
  summary_line: oauth2/openIdConnect/http · 4 schemes
- kind: domain-security
  name: Substack Domain Security
  slug: substack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Substack Vulnerability Disclosure
  slug: substack-vulnerability-disclosure
  summary_line: no policy recorded
slug: substack
tags:
- Newsletters
- Publishing
- Creator Economy
- Subscription
- Email
- Podcasts
- Notes
- Media
- Independent Media
- Paid Content
- MCP
- Agents
- RSS
- Analytics
website: https://substack.com/
---
