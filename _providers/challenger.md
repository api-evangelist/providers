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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/challenger/hosts/challenger-hosts.yml
  title: ''
  type: Hosts
  url: hosts/challenger-hosts.yml
- group: build
  href: https://artifacts.apis.io/challenger/integrations/challenger-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/challenger-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/challenger/vendors/challenger-vendors.yml
  title: ''
  type: Vendors
  url: vendors/challenger-vendors.yml
- group: auth
  href: https://artifacts.apis.io/challenger/security/challenger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/challenger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.challenger.com.au/
- group: operate
  title: ''
  type: Support
  url: https://www.challenger.com.au/individual/help-and-support
- group: operate
  title: ''
  type: Contact
  url: https://www.challenger.com.au/about-us/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.challenger.com.au/individual/learn
- group: company
  title: ''
  type: News
  url: https://www.challenger.com.au/about-us/media-releases
- group: company
  title: ''
  type: AboutUs
  url: https://www.challenger.com.au/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.challenger.com.au/about-us/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.challenger.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.challenger.com.au/disclaimer
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/challenger-limited
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC4f0hwnRf3uUk8mxHKI29fQ
- group: other
  href: https://artifacts.apis.io/challenger/privacy/challenger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/challenger-privacy-policy.yml
created: '2026-10-21'
description: Challenger Limited (ABN 85 106 842 371, ASX-listed) is an Australian investment management and retirement income company. Through its life insurance subsidiary Challenger Life Company Limited it issues annuities (lifetime annuities, term annuities and the Fixed Term Direct annuity) and income products for aged care, and it offers managed investments to individuals, financial advisers and institutional investors. Its website serves individual, adviser and institutional audiences and an InvestorOnline login for customers; it does not publish a public developer portal or API documentation.
image: https://www.challenger.com.au/favicon.ico
layout: provider
modified: '2026-10-21'
name: Challenger
nav: Providers
network: true
overview: 'Challenger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Retirement Income, Annuities, and Investment Management.


  Challenger''s developer surface includes support, engineering blog, product news, YouTube channel, and 12 more developer resources.'
plans:
- name: Challenger Plans Pricing
  plan_count: 0
  slug: challenger-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Challenger Rate Limits
  slug: challenger-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 10.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.63
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/challenger/challenger-2026-11-03T123812.png
security:
- kind: domain-security
  name: Challenger Domain Security
  slug: challenger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: challenger
tags:
- Company
- Financial Services
- Retirement Income
- Annuities
- Investment Management
- Life Insurance
- Australia
website: https://www.challenger.com.au/
---
