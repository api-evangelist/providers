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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/navient/security/navient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navient-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/navient
- group: company
  title: ''
  type: Website
  url: https://www.navient.com
- group: company
  title: ''
  type: About
  url: https://www.navient.com/about
- group: company
  title: ''
  type: News
  url: https://news.navient.com
created: '2026-03-24'
description: Navient Corporation is a U.S. corporation based in Wilmington, Delaware, whose operations include servicing and collecting student loans. Following federal loan servicing transitions, education loan servicing was largely transferred to MOHELA. This repository tracks public APIs, developer tools, and machine-readable artifacts for Navient.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/navient.png
layout: provider
modified: '2026-05-02'
name: Navient
nav: Providers
network: true
overview: 'Navient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Student Loans, Financial Services, Loan Servicing, and Fortune 500.


  Navient''s developer surface includes product news and 4 more developer resources.'
press:
- date: ''
  title: Navient posts Q1 2026 profit and loan growth | JSM 8-K Filing
  url: https://www.stocktitan.net/sec-filings/JSM/8-k-navient-corp-reports-material-event-a203b99dadcc.html
- date: ''
  title: News Releases | Navient Corporation
  url: https://news.navient.com/press-releases?items_per_page=10&mobile=1&promote=All&field_nir_news_date_value%5Bmin%5D=&field_nir_news_date_value%5Bmax%5D=&field_nir_news_date_value_1=&field_nir_news_date_value_2=&items_per_page_toggle=1&page=24&order=field_nir_news_title&sort=asc
- date: ''
  title: Navient Acquires Xtend Healthcare
  url: https://www.wilmerhale.com/en/insights/news/navient-acquires-xtend-healthcare
- date: ''
  title: Navient Announces Leadership Structure Changes
  url: https://www.acainternational.org/news/navient-announces-leadership-structure-changes/
- date: ''
  title: Notified Public Relations Solutions
  url: https://insight.notified.com/hubfs/NF%20Whitepapers/Fact%20Sheets/PR-Product%20Sheet-PR%20Cloud-1.pdf?mobile=1
random_paper: 37
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 4.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.68
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/navient/navient-2026-06-20T190058.png
security:
- kind: domain-security
  name: Navient Domain Security
  slug: navient-domain-security
  summary_line: TLSv1.3 · DMARC
slug: navient
tags:
- Student Loans
- Financial Services
- Loan Servicing
- Fortune 500
website: https://www.navient.com
---
