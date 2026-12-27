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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HotLikeShop provides a marketplace for digital account credentials. Documentation is behind a login page at /auth/login.
  name: HotLikeShop API
  slug: hotlikeshop-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hotlikeshop-com/llms/hotlikeshop-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hotlikeshop-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hotlikeshop-com/hosts/hotlikeshop-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hotlikeshop-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotlikeshop-com/vendors/hotlikeshop-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hotlikeshop-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotlikeshop.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://hotlikeshop.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotlikeshop.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://hotlikeshop.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://hotlikeshop.com/blog
- group: auth
  href: https://artifacts.apis.io/hotlikeshop-com/security/hotlikeshop-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotlikeshop-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotlikeshop.com/
coverage:
  checked: '2026-11-11'
  detail: Documentation redirects to a login page requiring authentication, preventing access to API specs.
  evidence:
  - status: 200
    url: https://hotlikeshop.com/api-docs
  reason: auth-required
  state: gated
created: '2026-11-11'
description: 'HotLikeShop is a Vietnamese online marketplace specializing in the sale of digital account credentials for platforms such as Facebook, Netflix, Google, and AI tools. It offers automated 24/7 delivery, competitive pricing, and clear warranty terms, positioning itself as the #1 trusted digital account warehouse in Vietnam.'
image: https://hotlikeshop.com/assets/img/bannersite.png
layout: provider
modified: '2026-11-11'
name: HotLikeShop
nav: Providers
network: true
overview: 'HotLikeShop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Digital Accounts, Vietnam, and E-Commerce.


  HotLikeShop''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/hotlikeshop-com/hotlikeshop-com-2026-12-08T215126.png
security:
- kind: domain-security
  name: HotLikeShop Domain Security
  slug: hotlikeshop-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hotlikeshop-com
tags:
- Company
- Marketplace
- Digital Accounts
- Vietnam
- E-Commerce
website: https://hotlikeshop.com/
---
