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
- group: other
  href: https://artifacts.apis.io/brambles/hosts/brambles-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brambles-hosts.yml
- group: auth
  href: https://artifacts.apis.io/brambles/security/brambles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brambles-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brambles.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.brambles.com/news
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.brambles.com/investor-centre
- group: operate
  title: ''
  type: Contact
  url: https://www.brambles.com/enquiries
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brambles.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brambles.com/privacy-notice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brambles
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/brambleslimited
- group: commercial
  href: https://artifacts.apis.io/brambles/terms/brambles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brambles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brambles/privacy/brambles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brambles-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brambles/eligibility/brambles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brambles-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brambles/data-license/brambles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brambles-data-license.yml
created: '2026-10-21'
description: Brambles Limited (ABN 89 118 896 021, ASX-listed) is a pooling solutions company specialising in the provision of reusable pallets, crates and containers and associated logistics services through its CHEP and IFCO brands, with a digital supply-chain arm (BXB Digital). Its corporate site at brambles.com publishes investor, sustainability, governance and news content; no public developer portal, API documentation or API reference was found on the Brambles site or the BXB Digital page it links to (checked 2026-10-21).
image: https://www.brambles.com/Content/img/logo.svg
layout: provider
modified: '2026-10-21'
name: Brambles
nav: Providers
network: true
overview: Brambles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Supply Chain, Pallet Pooling, and Reusable Packaging.
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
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
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brambles/brambles-2026-11-03T122453.png
security:
- kind: domain-security
  name: Brambles Domain Security
  slug: brambles-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: brambles
tags:
- Company
- Logistics
- Supply Chain
- Pallet Pooling
- Reusable Packaging
- Sustainability
- Australia
website: https://www.brambles.com/
---
