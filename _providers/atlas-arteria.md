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
  href: https://artifacts.apis.io/atlas-arteria/hosts/atlas-arteria-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlas-arteria-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlas-arteria/vendors/atlas-arteria-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlas-arteria-vendors.yml
- group: auth
  href: https://artifacts.apis.io/atlas-arteria/security/atlas-arteria-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlas-arteria-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atlasarteria.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlasarteria.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atlasarteria.com/important-information
- group: operate
  title: ''
  type: Support
  url: https://www.atlasarteria.com/contact
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.atlasarteria.com/investor-centre
- group: commercial
  href: https://artifacts.apis.io/atlas-arteria/terms/atlas-arteria-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlas-arteria-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlas-arteria/privacy/atlas-arteria-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlas-arteria-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/atlas-arteria/data-license/atlas-arteria-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlas-arteria-data-license.yml
created: '2026-10-21'
description: 'Atlas Arteria (ASX: ALX) is a global owner, operator and developer of toll roads, with a portfolio of four toll roads in France, Germany and the United States: APRR and ADELAC in France, the Warnow Tunnel in Germany, and the Chicago Skyway and Dulles Greenway in the US. Atlas Arteria comprises Atlas Arteria Limited (ATLAX) and Atlas Arteria International Limited (ATLIX). Its website is a corporate and investor-relations site; no public developer portal, API documentation or API is published.'
image: https://d3ar6irj6sybdw.cloudfront.net/stores/atlasarterialogo.png
layout: provider
modified: '2026-10-21'
name: Atlas Arteria
nav: Providers
network: true
overview: 'Atlas Arteria is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Toll Roads, Transportation, Infrastructure, and Investor Relations.


  Atlas Arteria''s developer surface includes support and 10 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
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
  previous_composite: 10.5
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/atlas-arteria/atlas-arteria-2026-11-03T121246.png
security:
- kind: domain-security
  name: Atlas Arteria Domain Security
  slug: atlas-arteria-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atlas-arteria
tags:
- Company
- Toll Roads
- Transportation
- Infrastructure
- Investor Relations
- ASX Listed
- Australia
website: https://atlasarteria.com/
---
