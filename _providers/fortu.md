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
  url: https://fortu.co.uk
- group: auth
  href: https://artifacts.apis.io/fortu/security/fortu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortu-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fortuwealth/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/fortu-wealth
- group: other
  title: ''
  type: CompaniesHouse
  url: https://find-and-update.company-information.service.gov.uk/company/11966971
created: '2026-07-17'
description: Fortu (Fortu Wealth Ltd) is a London-based fintech, founded in 2019, offering digital private banking for high-net-worth individuals and their businesses, including borderless multi-currency accounts, payments, and a curated selection of investment opportunities across fintech and real-estate-driven debt strategies. Fortu also operates a business-to-business Banking-as-a-Service (BaaS) platform that lets private banks, wealth managers, and multi-family offices roll out their own branded investment and payments products, with automated payment processing and an API-driven compliance-monitoring tool. Co-founded by co-CEOs Firdavs Shakhidi and Azmat Sultanov, the company was selected for the 500 Global startup accelerator and raised an oversubscribed crowdfunding round (~GBP 500k) on Seedrs. This profile was surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline; Fortu does not currently publish a public developer portal, API documentation, or OpenAPI,
  and its primary web deployment was offline (HTTP 402, disabled deployment) at the time of enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fortu.png
layout: provider
modified: '2026-07-19'
name: Fortu
nav: Providers
network: true
overview: Fortu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Private Banking, Wealth Management, and Banking as a Service.
random_paper: 0
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.05
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 2.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortu/fortu-2026-10-11T185040.png
security:
- kind: domain-security
  name: Fortu Domain Security
  slug: fortu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fortu
tags:
- Company
- Fintech
- Private Banking
- Wealth Management
- Banking as a Service
- Payments
- Compliance
- Embedded Finance
website: https://fortu.co.uk
---
