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
  href: https://artifacts.apis.io/lenz-therapeutics/security/lenz-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenz-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lenz-tx.com/
- group: company
  title: ''
  type: About
  url: https://lenz-tx.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://lenz-tx.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://lenz-tx.com/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lenz-tx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lenz-tx.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://ir.lenz-tx.com/news-events/press-releases
- group: company
  title: ''
  type: BlogRSS
  url: https://ir.lenz-tx.com/news-events/press-releases/rss
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.lenz-tx.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lenztx
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lenz_tx
- group: commercial
  href: https://artifacts.apis.io/lenz-therapeutics/terms/lenz-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lenz-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lenz-therapeutics/privacy/lenz-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lenz-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lenz-therapeutics/eligibility/lenz-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lenz-therapeutics-eligibility.yml
coverage:
  checked: '2026-08-25'
  detail: LENZ Therapeutics sells an FDA-approved eye drop, not software — its entire public estate is a ten-page WordPress marketing site (lenz-tx.com), a VIZZ product site and an investor-relations portal, with no /developers, /api or /docs page, no api./developer./docs. subdomain resolving in DNS, and no GitHub organization under any spelling of the name.
  evidence:
  - status: 404
    url: https://lenz-tx.com/developers
  - status: 404
    url: https://lenz-tx.com/openapi.json
  - status: 0
    url: https://api.lenz-tx.com/
  - status: 404
    url: https://api.github.com/orgs/lenz-tx
  - status: 200
    url: https://lenz-tx.com/page-sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-25'
description: 'LENZ Therapeutics, Inc. (Nasdaq: LENZ) is a commercial-stage ophthalmic pharmaceutical company headquartered in San Diego, California, focused on the commercialization of VIZZ (aceclidine ophthalmic solution) 1.44% — the first and only FDA-approved aceclidine-based eye drop for the treatment of presbyopia. LENZ commercializes VIZZ in the United States and establishes international licensing partnerships to provide access globally. The company publishes no developer program, public API, SDK, or machine-readable API description of any kind; its public surface is a ten-page WordPress marketing site, a VIZZ product site, and an investor-relations portal carrying SEC filings and a press-release RSS feed.'
image: https://lenz-tx.com/wp-content/uploads/2022/06/gb_home_1200x630.jpg
layout: provider
modified: '2026-08-25'
name: LENZ Therapeutics
nav: Providers
network: true
overview: 'LENZ Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Healthcare.


  LENZ Therapeutics'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.18
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lenz-therapeutics/lenz-therapeutics-2026-09-02T150237.png
security:
- kind: domain-security
  name: LENZ Therapeutics Domain Security
  slug: lenz-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lenz-therapeutics
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Healthcare
- Ophthalmology
- Presbyopia
- Drug Development
- Public Company
website: https://lenz-tx.com/
---
