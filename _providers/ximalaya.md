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
  - sandbox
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The core Ximalaya Open Platform HTTP+JSON API on api.ximalaya.com: free on-demand content (albums, tracks, categories, tags), paid on-demand content metadata, content search with hot/suggest words, re'
  name: Ximalaya Open Platform API
  slug: ximalaya-open-platform-api
- description: 'The paid-content and distribution HTTP+JSON API on mpay.ximalaya.com: product/price lookup (get_price_info, get_gradient_activity_price_info), album and track distribution (distribute, v2/distribute, '
  name: Ximalaya Paid Content & Distribution API
  slug: ximalaya-open-pay-distribution-api
artifact_total: 8
asyncapis:
- description: ''
  name: Ximalaya Callbacks Webhooks
  slug: ximalaya-callbacks-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ximalaya.com/blog/
- group: auth
  href: https://artifacts.apis.io/ximalaya/security/ximalaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ximalaya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ximalaya.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.ximalaya.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.ximalaya.com/doc/api
- group: docs
  title: ''
  type: APIReference
  url: https://open.ximalaya.com/doc/api
- group: start
  title: ''
  type: GettingStarted
  url: https://open.ximalaya.com/doc/quickStart
- group: start
  title: ''
  type: SignUp
  url: https://open.ximalaya.com/developer/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open.ximalaya.com/doc/detailQuickStart?categoryId=18&articleId=35
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://open.ximalaya.com/doc/detailQuickStart?categoryId=18&articleId=78
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/XimalayaCloud
- group: start
  href: https://artifacts.apis.io/ximalaya/sandbox/ximalaya-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ximalaya-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://open.ximalaya.com/doc/tool
- group: auth
  href: https://artifacts.apis.io/ximalaya/authentication/ximalaya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ximalaya-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ximalaya/scopes/ximalaya-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ximalaya-scopes.yml
- group: design
  href: https://artifacts.apis.io/ximalaya/errors/ximalaya-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ximalaya-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/ximalaya/rate-limits/ximalaya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ximalaya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ximalaya/plans/ximalaya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ximalaya-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ximalaya/conventions/ximalaya-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ximalaya-conventions.yml
- group: design
  href: https://artifacts.apis.io/ximalaya/lifecycle/ximalaya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ximalaya-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ximalaya/conformance/ximalaya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ximalaya-conformance.yml
- group: design
  href: https://artifacts.apis.io/ximalaya/data-model/ximalaya-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ximalaya-data-model.yml
- group: design
  href: https://artifacts.apis.io/ximalaya/asyncapi/ximalaya-callbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ximalaya-callbacks-webhooks.yml
- group: build
  href: https://artifacts.apis.io/ximalaya/packages/ximalaya-packages.yml
  title: ''
  type: Packages
  url: packages/ximalaya-packages.yml
- group: build
  href: https://artifacts.apis.io/ximalaya/packages/ximalaya-packages.yml
  title: ''
  type: SDKs
  url: packages/ximalaya-packages.yml
- group: design
  href: https://artifacts.apis.io/ximalaya/components/ximalaya-components.yml
  title: ''
  type: Components
  url: components/ximalaya-components.yml
- group: agent
  href: https://artifacts.apis.io/ximalaya/llms/ximalaya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ximalaya-llms.txt
- group: agent
  href: https://artifacts.apis.io/ximalaya/mcp/ximalaya-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ximalaya-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/ximalaya/terms/ximalaya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ximalaya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ximalaya/privacy/ximalaya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ximalaya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ximalaya/eligibility/ximalaya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ximalaya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ximalaya/ai-preferences/ximalaya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ximalaya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ximalaya/data-license/ximalaya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ximalaya-data-license.yml
created: '2026-09-04'
description: Ximalaya (喜马拉雅) is China's largest online audio and podcast platform, distributing audiobooks, radio dramas, children's content, courses, news and live broadcast radio. Its developer surface is the Ximalaya Open Platform (open.ximalaya.com), a partner-oriented program that lets mobile apps, smart speakers, in-car head units, H5 sub-sites and WeChat mini-programs embed Ximalaya audio. The platform publishes a documented HTTP+JSON API across two hosts — api.ximalaya.com for content, search, recommendation, OAuth2 accounts, user data and analytics callbacks, and mpay.ximalaya.com for paid-content distribution, pricing and orders — secured by an app_key plus an HMAC-SHA1/MD5 request signature, with OAuth 2.0 access tokens for user-private data.
image: https://s1.xmcdn.com/yx/open-website/last/build/favicon.ico
layout: provider
modified: '2026-10-06'
name: Ximalaya
nav: Providers
network: true
overview: 'Ximalaya is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audio, Podcasts, Audiobooks, and Media.


  The Ximalaya catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ximalaya''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, sandbox, developer console, and 26 more developer resources.'
plans:
- name: Ximalaya Plans Pricing
  plan_count: 0
  slug: ximalaya-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 3
  name: Ximalaya Rate Limits
  slug: ximalaya-rate-limits
scopes:
- name: Ximalaya Scopes
  scope_count: 6
  slug: ximalaya-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.96
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 32.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ximalaya/ximalaya-2026-10-11T195255.png
security:
- kind: authentication
  name: Ximalaya Authentication
  slug: ximalaya-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Ximalaya Domain Security
  slug: ximalaya-domain-security
  summary_line: TLSv1.2 · DNSSEC
slug: ximalaya
tags:
- Company
- Audio
- Podcasts
- Audiobooks
- Media
- Content Distribution
- Streaming
- China
- Entertainment
website: https://www.ximalaya.com/
---
