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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/wesfarmers/well-known/wesfarmers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wesfarmers-well-known.yml
- group: other
  href: https://artifacts.apis.io/wesfarmers/hosts/wesfarmers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wesfarmers-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.wesfarmers.com.au/docs/default-source/reports/2026-annual-report.pdf
- group: auth
  href: https://artifacts.apis.io/wesfarmers/security/wesfarmers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wesfarmers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wesfarmers.com.au/
- group: company
  title: ''
  type: About
  url: https://www.wesfarmers.com.au/who-we-are/who-we-are
- group: company
  title: ''
  type: Blog
  url: https://www.wesfarmers.com.au/util/news-media/latest-news
- group: operate
  title: ''
  type: Support
  url: https://www.wesfarmers.com.au/util/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wesfarmers.com.au/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wesfarmers.com.au/security-privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wesfarmers
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wesfarmers
- group: commercial
  href: https://artifacts.apis.io/wesfarmers/terms/wesfarmers-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wesfarmers-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wesfarmers/privacy/wesfarmers-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wesfarmers-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/wesfarmers/data-license/wesfarmers-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wesfarmers-data-license.yml
created: '2026-10-22'
description: 'Wesfarmers is an Australian diversified conglomerate. Its businesses include Bunnings (home improvement and outdoor living), Kmart Group (general merchandise and apparel), Officeworks (office and technology products), Wesfarmers Health (health, beauty and wellbeing products and wholesale pharmacy distribution), Wesfarmers Chemicals, Energy and Fertilisers, and industrial and safety product distribution, along with a data and digital ecosystem. It has not published a public developer portal or public API documentation on wesfarmers.com.au. (Surfaced via the API Evangelist harvest backlog, source: australia-apidays-2026.)'
image: https://www.wesfarmers.com.au/ResourcePackages/Wesfarmers/assets/dist/img/favicon.ico
layout: provider
modified: '2026-10-22'
name: Wesfarmers
nav: Providers
network: true
overview: 'Wesfarmers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Conglomerate, Australia, and Home Improvement.


  Wesfarmers'' developer surface includes documentation, engineering blog, support, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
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
  previous_composite: 13.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wesfarmers/wesfarmers-2026-11-03T150128.png
security:
- kind: domain-security
  name: Wesfarmers Domain Security
  slug: wesfarmers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wesfarmers
tags:
- Company
- Retail
- Conglomerate
- Australia
- Home Improvement
- Health
- Chemicals
- ASX Listed
website: https://www.wesfarmers.com.au/
---
