---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: CacheBoost Agentic Access
  operation_count: 19
  slug: cache-boost-com-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.cache-boost.com/v1
  baseurl_source: declared
  description: The Auth API from CacheBoost — 1 operation(s) for auth.
  name: CacheBoost Auth API
  slug: cache-boost-com-auth-api
- baseURL: https://api.cache-boost.com/v1
  baseurl_source: declared
  description: The Boosts API from CacheBoost — 3 operation(s) for boosts.
  name: CacheBoost Boosts API
  slug: cache-boost-com-boosts-api
- baseURL: https://api.cache-boost.com/v1
  baseurl_source: declared
  description: The Runs API from CacheBoost — 2 operation(s) for runs.
  name: CacheBoost Runs API
  slug: cache-boost-com-runs-api
- baseURL: https://api.cache-boost.com/v1
  baseurl_source: declared
  description: The Sitemaps API from CacheBoost — 2 operation(s) for sitemaps.
  name: CacheBoost Sitemaps API
  slug: cache-boost-com-sitemaps-api
- baseURL: https://api.cache-boost.com/v1
  baseurl_source: declared
  description: The Sites API from CacheBoost — 5 operation(s) for sites.
  name: CacheBoost Sites API
  slug: cache-boost-com-sites-api
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/cache-boost-com/plans/cache-boost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cache-boost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cache-boost-com/data-model/cache-boost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cache-boost-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/cache-boost-com/authentication/cache-boost-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cache-boost-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/cache-boost-com/errors/cache-boost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cache-boost-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/cache-boost-com/llms/cache-boost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cache-boost-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cache-boost-com/well-known/cache-boost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cache-boost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cache-boost-com/hosts/cache-boost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cache-boost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cache-boost-com/vendors/cache-boost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cache-boost-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cache-boost-com/security/cache-boost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cache-boost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cache-boost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cache-boost.com/support/guides/allow-traffic
- group: docs
  title: ''
  type: APIReference
  url: https://www.cache-boost.com/support/api-reference/overview
- group: company
  title: ''
  type: Blog
  url: https://www.cache-boost.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cache-boost.com/support/getting-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.cache-boost.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cache-boost.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cache-boost.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.cache-boost.com/register
- group: start
  title: ''
  type: Login
  url: https://app.cache-boost.com/login
- group: commercial
  href: https://artifacts.apis.io/cache-boost-com/terms/cache-boost-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cache-boost-com-terms-of-service.yml
- group: docs
  href: https://artifacts.apis.io/cache-boost-com/ai-preferences/cache-boost-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cache-boost-com-ai-preferences.yml
created: '2026-11-03'
description: CacheBoost provides automatic cache warming for websites, improving performance, SEO, and user experience. It supports WordPress, Magento, PrestaShop, and other platforms, offering configurable request rates and integration via webhooks for CI/CD pipelines. The service works with any CDN or caching layer, ensuring visitors receive fast page loads from a warm cache.
image: https://www.cache-boost.com/img/og.png
json_schemas:
- name: Boost
  property_count: 17
  slug: cache-boost-com-boost
- name: RunDetail
  property_count: 13
  slug: cache-boost-com-run-detail
- name: Run
  property_count: 11
  slug: cache-boost-com-run
- name: SiteCreated
  property_count: 5
  slug: cache-boost-com-site-created
- name: SiteDetail
  property_count: 5
  slug: cache-boost-com-site-detail
- name: Site
  property_count: 4
  slug: cache-boost-com-site
- name: Sitemap
  property_count: 6
  slug: cache-boost-com-sitemap
- name: WarmRun
  property_count: 9
  slug: cache-boost-com-warm-run
jsonld:
- class_count: 7
  name: Cache Boost Com Context
  property_count: 35
  slug: cache-boost-com-context
layout: provider
modified: '2026-11-03'
name: CacheBoost
nav: Providers
network: true
overview: 'CacheBoost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Boosts API, Runs API, and 2 more. Tagged areas include Cache, Performance, SEO, WordPress, and CDN.


  The CacheBoost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CacheBoost''s developer surface includes authentication, documentation, API reference, engineering blog, getting-started guide, support, pricing, and 14 more developer resources.'
plans:
- name: CacheBoost Plans Pricing
  plan_count: 4
  slug: cache-boost-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: CacheBoost API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 1
  slug: cache-boost-com-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.58
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.5
    catalog_earned_first_party: 12.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 70.3
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CacheBoost Authentication
  slug: cache-boost-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CacheBoost Domain Security
  slug: cache-boost-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cache-boost-com
tags:
- Cache
- Performance
- SEO
- WordPress
- CDN
website: https://cache-boost.com/
---
