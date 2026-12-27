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
  href: https://artifacts.apis.io/bluestem-brands/security/bluestem-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluestem-brands-domain-security.yml
- group: company
  title: Fingerhut (operating consumer brand of Bluestem Brands)
  type: Website
  url: https://www.fingerhut.com
- group: commercial
  title: Fingerhut Terms of Use
  type: TermsOfService
  url: https://www.fingerhut.com/Home/ShowPage/WebTermAndCondition
- group: commercial
  href: https://artifacts.apis.io/bluestem-brands/terms/bluestem-brands-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluestem-brands-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluestem-brands/eligibility/bluestem-brands-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluestem-brands-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bluestem-brands/data-license/bluestem-brands-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluestem-brands-data-license.yml
created: '2026-07-17'
description: Bluestem Brands, Inc. is an American multi-brand direct-to-consumer retailer headquartered in Eden Prairie, Minnesota. It is best known for Fingerhut, a credit-based catalog and online retailer that extends revolving credit (via partner WebBank) to underserved consumers so they can purchase brand-name merchandise across home, electronics, apparel, and general merchandise categories. Bluestem historically operated a broader portfolio of catalog and e-commerce brands and reaches shoppers through its websites, mobile apps, and printed catalogs. No public developer program, API, or documentation surface was found for Bluestem Brands or Fingerhut at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluestem-brands.png
layout: provider
modified: '2026-07-18'
name: Bluestem Brands
nav: Providers
network: true
overview: Bluestem Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer Credit, and Catalog Retail.
random_paper: 24
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluestem-brands/bluestem-brands-2026-07-25T203503.png
security:
- kind: domain-security
  name: Bluestem Brands Domain Security
  slug: bluestem-brands-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: bluestem-brands
tags:
- Company
- Retail
- E-Commerce
- Consumer Credit
- Catalog Retail
- Direct to Consumer
website: https://www.fingerhut.com
---
