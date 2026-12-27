---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Search for Community Reinvestment Act (CRA), enforcement, and institution data for OCC-regulated national banks, federal savings associations, and federal branches and agencies of foreign banking orga
  name: OCC Financial Institution Search API
  slug: financial-institution-search
- description: Search and retrieve Community Reinvestment Act (CRA) performance evaluations for national banks and federal savings associations. Records available from April 1996 onward, searchable by charter number
  name: OCC CRA Performance Evaluations Search API
  slug: cra-performance-evaluations
- description: Search and retrieve enforcement actions taken by the OCC against national banks, federal savings associations, and individuals. Searchable by bank name, person name, city, state, date range, enforceme
  name: OCC Enforcement Actions Search API
  slug: enforcement-actions
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/occ/security/occ-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/occ-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.occ.treas.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.occ.treas.gov/about/policies/developer-resources.html
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/postman-government/office-of-the-comptroller-of-the-currency-occ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/office-of-the-comptroller-of-the-currency
- group: company
  title: ''
  type: Blog
  url: https://www.occ.treas.gov/news-issuances/news-releases/index-news-releases.html
- group: commercial
  href: https://artifacts.apis.io/occ/plans/occ-plans-pricing.yml
  title: ''
  type: Pricing
  url: plans/occ-plans-pricing.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.occ.treas.gov/
- group: other
  title: ''
  type: X
  url: https://twitter.com/USOCC
- group: commercial
  href: https://artifacts.apis.io/occ/plans/occ-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/occ-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/occ/rate-limits/occ-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/occ-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/occ/finops/occ-finops.yml
  title: ''
  type: FinOps
  url: finops/occ-finops.yml
- group: company
  title: ''
  type: About
  url: https://apps.occ.gov/CAAS_CATS
created: '2026-06-13'
description: The Office of the Comptroller of the Currency (OCC) charters, regulates, and supervises all national banks and federal savings associations, as well as federal branches and agencies of foreign banks. The OCC provides REST APIs and data tools for national bank and federal savings association data, Community Reinvestment Act (CRA) performance evaluations, enforcement actions, and bank licensing and corporate applications information.
finops:
- has_sources: false
  method: generated
  name: Office of the Comptroller of the Currency (OCC) Finops
  primary_unit: ''
  service_category: ''
  slug: occ-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/occ.png
jsonld:
- class_count: 11
  name: Occ Context
  property_count: 1
  slug: occ-context
layout: provider
modified: '2026-07-25'
name: Office of the Comptroller of the Currency (OCC)
nav: Providers
network: true
overview: 'Office of the Comptroller of the Currency (OCC) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Federal, Regulations, National Banks, and Financial Institutions.


  The Office of the Comptroller of the Currency (OCC) catalog on APIs.io includes 1 JSON-LD context.


  Office of the Comptroller of the Currency (OCC)''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Office of the Comptroller of the Currency (OCC) Plans Pricing
  plan_count: 1
  slug: occ-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Office of the Comptroller of the Currency (OCC) Rate Limits
  slug: occ-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 20.4
      score: 7.4
      weight: 0.15
    base: 17.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/occ/occ-2026-06-20T190555.png
security:
- kind: domain-security
  name: Office of the Comptroller of the Currency (OCC) Domain Security
  slug: occ-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: occ
tags:
- Banking
- Federal
- Regulations
- National Banks
- Financial Institutions
- CRA
- Enforcement
- Licensing
website: https://www.occ.treas.gov/
---
