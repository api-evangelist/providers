---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - rate-limits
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
api_count: 3
apis:
- description: 'The BEP U.S. Currency Reader Program provides free currency readers to blind and visually impaired individuals in the United States, enabling them to identify Federal Reserve Note denominations using '
  name: BEP U.S. Currency Reader Program
  slug: bep-currency-reader-program
- description: The BEP redeems severely damaged or mutilated Federal Reserve Notes as a free public service. Citizens can submit damaged currency for examination and potential redemption.
  name: BEP Mutilated Currency Redemption
  slug: bep-mutilated-currency-redemption
- description: BEP publishes currency production figures, annual reports, and historical data about Federal Reserve Note printing. Data is available via data.gov for programmatic access.
  name: BEP Data and Publications
  slug: bep-data-catalog
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/bureau-of-engraving-and-printing/plans/bureau-of-engraving-and-printing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bureau-of-engraving-and-printing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bureau-of-engraving-and-printing/rate-limits/bureau-of-engraving-and-printing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bureau-of-engraving-and-printing-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bureau-of-engraving-and-printing/finops/bureau-of-engraving-and-printing-finops.yml
  title: ''
  type: FinOps
  url: finops/bureau-of-engraving-and-printing-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bep.gov/news/
- group: auth
  href: https://artifacts.apis.io/bureau-of-engraving-and-printing/security/bureau-of-engraving-and-printing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bureau-of-engraving-and-printing-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bureau-of-engraving-and-printing
- group: company
  title: ''
  type: Website
  url: https://www.bep.gov/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bep.gov/footer/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.bep.gov/about-bep
- group: docs
  title: ''
  type: Documentation
  url: https://www.bep.gov/services
- group: operate
  title: ''
  type: Support
  url: https://www.bep.gov/contact-us
- group: agent
  href: https://artifacts.apis.io/bureau-of-engraving-and-printing/llms/bureau-of-engraving-and-printing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bureau-of-engraving-and-printing-llms.txt
- group: other
  href: https://artifacts.apis.io/bureau-of-engraving-and-printing/privacy/bureau-of-engraving-and-printing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bureau-of-engraving-and-printing-privacy-policy.yml
coverage:
  checked: '2026-09-05'
  detail: BEP is a Treasury manufacturing bureau whose two public services — free currency readers and mutilated-currency redemption — run on mailed paper forms, and its only software product is the free EyeNote end-user phone app; www.bep.gov has no developer page, no /api, no spec at any probed path, no GitHub organization, and its former data.gov organization (bep-gov) now returns 404.
  evidence:
  - status: 404
    url: https://www.bep.gov/developers
  - status: 404
    url: https://www.bep.gov/api
  - status: 404
    url: https://www.bep.gov/openapi.json
  - status: 404
    url: https://www.bep.gov/llms.txt
  - status: 404
    url: https://www.bep.gov/.well-known/api-catalog
  - status: 404
    url: https://catalog.data.gov/organization/bep-gov
  - status: 404
    url: https://api.github.com/orgs/bep-gov
  reason: no-developer-program
  state: none
created: '2024-11-25'
description: The Bureau of Engraving and Printing (BEP) is an agency of the U.S. Department of the Treasury that designs and produces U.S. currency (Federal Reserve Notes), postage stamps, and other official U.S. government security documents. BEP offers a U.S. Currency Reader Program for the visually impaired and provides a mutilated currency redemption service.
finops:
- has_sources: false
  method: generated
  name: Bureau of Engraving and Printing Finops
  primary_unit: request
  service_category: API
  slug: bureau-of-engraving-and-printing-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bureau-of-engraving-and-printing.png
layout: provider
modified: '2026-10-06'
name: Bureau of Engraving and Printing
nav: Providers
network: true
overview: 'Bureau of Engraving and Printing is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Currency, Engraving, Federal Government, Money, and Printing.


  Bureau of Engraving and Printing''s developer surface includes engineering blog, documentation, support, and 10 more developer resources.'
plans:
- name: Bureau of Engraving and Printing Plans Pricing
  plan_count: 0
  slug: bureau-of-engraving-and-printing-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Bureau of Engraving and Printing Rate Limits
  slug: bureau-of-engraving-and-printing-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 13.3
      score: 8.1
      weight: 0.15
    base: 13.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bureau-of-engraving-and-printing/bureau-of-engraving-and-printing-2026-06-20T173806.png
security:
- kind: domain-security
  name: Bureau of Engraving and Printing Domain Security
  slug: bureau-of-engraving-and-printing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bureau-of-engraving-and-printing
tags:
- Currency
- Engraving
- Federal Government
- Money
- Printing
- Security Printing
website: https://www.bep.gov/
---
