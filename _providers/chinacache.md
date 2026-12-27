---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the ChinaCache/EdgeNext CDN and edge platform — manage CDN domains, cache purge and prefetch, security (DDoS/WAF) policies, and edge configuration. Documented in the EdgeNext Document Cen
  name: EdgeNext CDN API
  slug: edgenext-cdn-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/chinacache/security/chinacache-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chinacache-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edgenext.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://home.console.edgenext.com/#/doc/dashboard
- group: docs
  title: ''
  type: Documentation
  url: https://docs.edgenext.com/
- group: start
  title: ''
  type: SignUp
  url: https://home.console.edgenext.com/#/uc/register
- group: start
  title: ''
  type: Login
  url: https://account.console.edgenext.com/auth/realms/edgenext/protocol/openid-connect/auth
- group: company
  title: ''
  type: Blog
  url: https://www.edgenext.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.edgenext.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgenext.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgenext.com/legal
- group: operate
  title: ''
  type: StatusPage
  url: https://www.edgenext.com/network
created: '2026-07-17'
description: ChinaCache International Holdings was one of China's earliest and largest content delivery network (CDN) operators, founded in 1998 and formerly listed on NASDAQ. Its international CDN, edge computing, and cloud security business now operates under the EdgeNext brand at edgenext.com, delivering content acceleration, DDoS/WAF security, and edge compute across a network of 1500+ global points of presence and 90+ Tbps of capacity, with a strong footprint in China and other emerging markets. The company runs a customer console at home.console.edgenext.com with OpenID Connect (Keycloak) single sign-on and a REST API host at api.edgenext.com, documented in its online Document Center, for managing CDN domains, cache purge/prefetch, security policies, and edge configuration. The original chinacache.com domain now resolves to the EdgeNext web properties.
image: https://docs.edgenext.com/doc/logo192.png
layout: provider
modified: '2026-07-18'
name: ChinaCache (EdgeNext)
nav: Providers
network: true
overview: 'ChinaCache (EdgeNext) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CDN, Edge Computing, Cloud Security, and DDoS Protection.


  ChinaCache (EdgeNext)''s developer surface includes documentation, signup flow, engineering blog, support, and 7 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.3
  coverage:
    artifact_dirs: 4
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chinacache/chinacache-2026-07-25T205243.png
security:
- kind: domain-security
  name: ChinaCache (EdgeNext) Domain Security
  slug: chinacache-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chinacache
tags:
- Company
- CDN
- Edge Computing
- Cloud Security
- DDoS Protection
- WAF
- Media Delivery
- Networking
- China
website: https://www.edgenext.com
---
