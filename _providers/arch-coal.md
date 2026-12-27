---
access_model:
  confidence: high
  label: No public API program
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Machine-readable filing data for Core Natural Resources is available from the U.S. Securities and Exchange Commission, not from the company. The SEC EDGAR submissions API returns the full filing histo
  name: SEC EDGAR Filings (Core Natural Resources, CIK 1710366)
  slug: sec-edgar-filings
artifact_total: 18
common:
- group: commercial
  href: https://artifacts.apis.io/arch-coal/plans/arch-coal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arch-coal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arch-coal/rate-limits/arch-coal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arch-coal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arch-coal/finops/arch-coal-finops.yml
  title: ''
  type: FinOps
  url: finops/arch-coal-finops.yml
- group: company
  title: ''
  type: Website
  url: https://corenaturalresources.com/
- group: start
  title: ''
  type: Portal
  url: https://corenaturalresources.com/
- group: company
  title: ''
  type: Legacy Website
  url: https://archresources.com/
- group: company
  title: ''
  type: Investors
  url: https://corenaturalresources.com/investors/
- group: company
  title: ''
  type: News
  url: https://corenaturalresources.com/news-media/
- group: other
  title: ''
  type: Sustainability
  url: https://corenaturalresources.com/sustainability/
- group: other
  title: ''
  type: Suppliers
  url: https://corenaturalresources.com/suppliers/
- group: company
  title: ''
  type: Careers
  url: https://corenaturalresources.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://corenaturalresources.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corenaturalresources.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corenaturalresources.com/arch-terms-and-conditions/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/core-natural-resources
- group: auth
  href: https://artifacts.apis.io/arch-coal/security/arch-coal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arch-coal-domain-security.yml
- group: other
  href: https://artifacts.apis.io/arch-coal/privacy/arch-coal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arch-coal-privacy-policy.yml
created: '2026-03-23'
description: 'Arch Coal was a St. Louis-based producer and marketer of metallurgical and thermal coal, renamed Arch Resources in 2020. In January 2025 Arch Resources merged with CONSOL Energy in a merger of equals to form Core Natural Resources, Inc. (NYSE: CNR), headquartered in Canonsburg, Pennsylvania. The combined company operates the Pennsylvania Mining Complex, Leer, Leer South, West Elk, Black Thunder, and other mines across six U.S. states with 5,000+ employees, and holds stakes in East Coast marine export terminals. Core Natural Resources does not publish a public developer API. Its external digital surface is a corporate website at corenaturalresources.com plus a separate investor relations portal, both serving HTML and PDF only — the investor portal''s /rss and /feed paths were probed on 2026-07-25 and every one returns HTML, not XML. Machine-readable company data is available only through third-party channels, namely the SEC''s own EDGAR APIs.'
features:
- description: Low-Vol (Beckley, Itmann), High-Vol A (Leer, Leer South), and High-Vol B (Mountain Laurel) metallurgical coals for blast furnace steelmaking — roughly 12 million tons annually.
  name: Metallurgical Coal
- description: High CV thermal coal from the Pennsylvania Mining Complex and West Elk mine for power generation, cement, and industrial use — roughly 30 million tons annually.
  name: High Calorific Value Thermal Coal
- description: PRB sub-bituminous coal from Black Thunder and Coal Creek mines in Wyoming.
  name: Powder River Basin Thermal Coal
- description: Ownership stakes in East Coast marine export terminals, with roughly 25 million tons of owned annual export capacity.
  name: Marine Export Terminals
- description: Advanced materials and critical mineral extraction research turning coal-based carbon into products for aerospace and other industries.
  name: CONSOL Innovations
- description: Quarterly earnings, production and sales volume reporting, and SEC filings published as HTML and PDF through the investor relations portal and EDGAR.
  name: SEC Filings and Investor Reporting
finops:
- has_sources: true
  method: generated
  name: Arch Coal Finops
  primary_unit: ''
  service_category: Industrial / Mining
  slug: arch-coal-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arch-coal.png
integrations:
- description: All filings for CIK 0001710366 are available through EDGAR and the SEC's public JSON APIs at data.sec.gov.
  name: SEC EDGAR
- description: Shares trade on the New York Stock Exchange under the ticker CNR; market data flows through standard exchange and market data providers.
  name: NYSE
layout: provider
modified: '2026-07-25'
name: Arch Coal
nav: Providers
network: true
overview: 'Arch Coal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Coal, Metallurgical Coal, Thermal Coal, and Energy.


  Arch Coal''s developer surface includes developer portal, product news, and 15 more developer resources.'
plans:
- name: Arch Coal Plans Pricing
  plan_count: 1
  slug: arch-coal-plans-pricing
press:
- date: ''
  title: About Core Natural Resources
  url: https://corenaturalresources.com/about-core/
- date: ''
  title: Press Releases
  url: https://www.ftc.gov/news-events/news/press-releases?initialSessionID=144-1670540-8490742&page=379
- date: ''
  title: Arch Resources winding down massive US coal mine as ...
  url: https://www.spglobal.com/market-intelligence/en/news-insights/articles/2021/2/arch-resources-winding-down-massive-us-coal-mine-as-customer-base-dwindles-62788531
- date: ''
  title: Q4 2018 Arch Coal Inc Earnings Call Transcript
  url: https://www.gurufocus.com/news/2231894/q4-2018-arch-coal-inc-earnings-call-transcript?mobile=true
- date: ''
  title: Despite a strong quarter for its Powder River Basin ...
  url: https://www.facebook.com/cowboystatedaily/posts/despite-a-strong-quarter-for-its-powder-river-basin-operations-arch-resources-in/500718778737496/
random_paper: 34
rate_limits:
- limit_count: 1
  name: Arch Coal Rate Limits
  slug: arch-coal-rate-limits
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 13.2
      score: 6.3
      weight: 0.15
    base: 16.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arch-coal/arch-coal-2026-07-25T201016.png
security:
- kind: domain-security
  name: Arch Coal Domain Security
  slug: arch-coal-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: arch-coal
tags:
- Mining
- Coal
- Metallurgical Coal
- Thermal Coal
- Energy
- Core Natural Resources
- Investor Relations
- Fortune 500
use_cases:
- description: Analyze Core Natural Resources (NYSE:CNR) financial performance, production volumes, and market position through EDGAR filings and investor materials.
  name: Investment Research
- description: Follow the Arch Coal → Arch Resources → Core Natural Resources lineage, including the CONSOL Energy merger of equals completed January 2025.
  name: Merger and Lineage Tracking
- description: Access environmental, safety, and governance disclosures published through the corporate sustainability section.
  name: ESG and Safety Reporting
- description: Steel producers, utilities, and suppliers reference product specifications, terms and conditions, and the Supplier Code of Conduct.
  name: Supply Chain and Procurement
- description: Track metallurgical and thermal coal production, export capacity, and sales volumes for commodity market research.
  name: Commodity Market Analysis
website: https://corenaturalresources.com/
---
