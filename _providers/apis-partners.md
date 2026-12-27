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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/apis-partners/security/apis-partners-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apis-partners-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apis.pe/
- group: company
  title: ''
  type: About
  url: https://apis.pe/about-us/
- group: other
  title: ''
  type: Team
  url: https://apis.pe/our-team/
- group: other
  title: ''
  type: Portfolio
  url: https://apis.pe/portfolio/our-portfolio/
- group: company
  title: ''
  type: Blog
  url: https://apis.pe/news/
- group: operate
  title: ''
  type: Support
  url: https://apis.pe/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apis.pe/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/apis-partners/well-known/apis-partners-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apis-partners-well-known.yml
- group: auth
  href: https://artifacts.apis.io/apis-partners/authentication/apis-partners-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apis-partners-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apis-partners/scopes/apis-partners-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apis-partners-scopes.yml
created: '2026-07-17'
description: Apis Partners is a London-headquartered private equity asset manager investing in tech-enabled financial infrastructure and financial services businesses across Europe and Growth Markets. With additional offices in Dubai and Singapore, the firm backs companies in payments, digital banking, insurance technology and lending, taking minority positions with governance rights. Apis manages approximately $2.3 billion in assets under management and reports over $1 billion in portfolio realizations, with portfolio companies reaching more than 244 million people. It was surfaced as a portfolio company of Anthemis and added to the API Evangelist network for enrichment; the firm is an investor rather than an API producer, so it exposes no public developer API surface.
image: https://apis.pe/wp-content/uploads/2021/03/apis-logo.png
layout: provider
modified: '2026-07-17'
name: Apis Partners
nav: Providers
network: true
overview: 'Apis Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture, Private Equity, Fintech, and Financial Services.


  Apis Partners'' developer surface includes engineering blog, support, authentication, and 8 more developer resources.'
random_paper: 33
scopes:
- name: Apis Partners Scopes
  scope_count: 2
  slug: apis-partners-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    base: 10.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apis-partners/apis-partners-2026-07-25T200639.png
security:
- kind: authentication
  name: Apis Partners Authentication
  slug: apis-partners-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Apis Partners Domain Security
  slug: apis-partners-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: apis-partners
tags:
- Company
- Venture
- Private Equity
- Fintech
- Financial Services
- Payments
- Investor
- Emerging Markets
website: https://apis.pe/
---
