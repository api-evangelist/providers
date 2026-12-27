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
- group: company
  title: ''
  type: Website
  url: https://www.generalmatter.com
- group: company
  title: ''
  type: Blog
  url: https://www.generalmatter.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.generalmatter.com/privacy-terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.generalmatter.com/privacy-terms
- group: auth
  href: https://artifacts.apis.io/general-matter/security/general-matter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-matter-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/general-matter/terms/general-matter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-matter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-matter/privacy/general-matter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-matter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/general-matter/eligibility/general-matter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/general-matter-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/general-matter/data-license/general-matter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-matter-data-license.yml
created: '2026-07-17'
description: General Matter is a domestic nuclear-fuel company founded in 2024 and based in California, building United States uranium enrichment capacity to produce low-enriched uranium (LEU) and high-assay low-enriched uranium (HALEU) for advanced commercial and government nuclear reactors. Co-founded by Scott Nolan and Lee Robinson and backed by Founders Fund, the company was awarded a $900M Department of Energy IDIQ contract and plans a $1.5B commercial enrichment facility at the former Paducah Gaseous Diffusion Plant in Kentucky, plus a lease on the Hanford Fuels and Materials Examination Facility in Washington. Its mission is to reduce American reliance on foreign nuclear fuel and strengthen energy independence. General Matter is an industrial energy manufacturer with no public developer API; this profile captures its identity, website properties, and domain-security posture.
image: https://images.prismic.io/generalmatter/Z_w9yOvxEdbNO-v5_GM-metaimage.png?auto=format,compress&rect=0,0,1200,630&w=1200&h=630
layout: provider
modified: '2026-07-19'
name: General Matter
nav: Providers
network: true
overview: 'General Matter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Nuclear, Nuclear Fuel, and Uranium Enrichment.


  General Matter''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 9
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
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/general-matter/general-matter-2026-07-25T215543.png
security:
- kind: domain-security
  name: General Matter Domain Security
  slug: general-matter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: general-matter
tags:
- Company
- Energy
- Nuclear
- Nuclear Fuel
- Uranium Enrichment
- HALEU
- Cleantech
website: https://www.generalmatter.com
---
