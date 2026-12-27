---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: Xiaoe's Open API (开放API) for integrating store data and operations — users, products, orders, refunds, live broadcasts, learning/course data, marketing (coupons, group-buy, promoters) and points — int
  name: Xiaoe Open API
  slug: xiaoe-open-api
artifact_total: 5
asyncapis:
- description: ''
  name: Sem Message Push Webhooks
  slug: sem-message-push-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/sem/security/sem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xiaoe-tech.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.xiaoe-tech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-doc.xiaoe-tech.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.xiaoe-tech.com/api_list.html
- group: start
  title: ''
  type: GettingStarted
  url: https://api-doc.xiaoe-tech.com/read_before/access_guide.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://api-doc.xiaoe-tech.com/log.html
- group: operate
  href: https://artifacts.apis.io/sem/changelog/sem-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sem-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sem/authentication/sem-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sem-authentication.yml
- group: design
  href: https://artifacts.apis.io/sem/errors/sem-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sem-error-codes.yml
- group: design
  href: https://artifacts.apis.io/sem/conventions/sem-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sem-conventions.yml
- group: design
  href: https://artifacts.apis.io/sem/asyncapi/sem-message-push-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sem-message-push-webhooks.yml
- group: build
  href: https://artifacts.apis.io/sem/packages/sem-packages.yml
  title: ''
  type: Packages
  url: packages/sem-packages.yml
- group: build
  href: https://artifacts.apis.io/sem/packages/sem-packages.yml
  title: ''
  type: SDKs
  url: packages/sem-packages.yml
- group: operate
  href: https://artifacts.apis.io/sem/rate-limits/sem-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sem-rate-limits.yml
created: '2026-07-17'
description: Xiaoe (小鹅通), operated by Shenzhen Xiaoe Network Technology Co., Ltd., is a Chinese private-domain (私域) marketing and content-commerce SaaS platform that helps businesses convert public-channel audiences into owned WeChat-based channels. Its product suite spans knowledge/course delivery, live-streaming e-commerce, a mini-program mall, enterprise SCRM, training academies, community circles, points/loyalty, and promoter (affiliate) programs across 20+ industries. Xiaoe exposes an Open API (开放API) at api.xiaoe-tech.com covering users, products, orders, payments, live broadcasts, learning data, marketing and points, using access_token authentication, a code/msg/data response envelope, and an encrypted message-push (webhook) event system. The "sem" subdomain is Xiaoe's search-marketing landing surface; the company was surfaced as a portfolio company of Qiming Venture Partners.
image: https://www.xiaoe-tech.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Xiaoe (小鹅通)
nav: Providers
network: true
overview: 'Xiaoe (小鹅通) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Private Domain, Content Commerce, and Live Streaming.


  The Xiaoe (小鹅通) catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Xiaoe (小鹅通)''s developer surface includes documentation, API reference, getting-started guide, changelog, authentication, and 10 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 1
  name: Xiaoe (小鹅通) Rate Limits
  slug: sem-rate-limits
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.4
      score: 7.8
      weight: 0.15
    base: 25.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sem/sem-2026-09-02T154825.png
security:
- kind: authentication
  name: Xiaoe (小鹅通) Authentication
  slug: sem-authentication
  summary_line: access_token · 0 schemes
- kind: domain-security
  name: Xiaoe (小鹅通) Domain Security
  slug: sem-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sem
tags:
- Company
- Software-as-a-Service
- Private Domain
- Content Commerce
- Live Streaming
- Education
- E-Commerce
- Marketing
- WeChat
- China
website: https://www.xiaoe-tech.com
---
