---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: 'Ashland''s digital product finder tool enables customers to search and filter the specialty chemicals portfolio by application, industry, function, and chemistry type to identify the right ingredients '
  name: Ashland Product Finder
  slug: product-finder
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/ashland/plans/ashland-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ashland-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ashland/rate-limits/ashland-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ashland-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ashland/finops/ashland-finops.yml
  title: ''
  type: FinOps
  url: finops/ashland-finops.yml
- group: company
  title: ''
  type: Website
  url: https://ashland.com
- group: auth
  href: https://artifacts.apis.io/ashland/security/ashland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ashland-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ashland-inc
- group: start
  title: Ashland Website
  type: Portal
  url: https://www.ashland.com/
- group: operate
  title: Contact Us
  type: Support
  url: https://www.ashland.com/about/contact-us
created: '2024-12-03'
description: Ashland is a global specialty chemicals company headquartered in Wilmington, Delaware, that provides high-performance ingredients and additives for the pharmaceutical, personal care, food and beverage, coatings, adhesives, and industrial markets. The company's product portfolio includes cellulose ethers, vinyl pyrrolidone polymers, acrylates, and specialty polymers sold under brands such as Benecel, Klucel, Natrosol, Plasdone, and Povidone. Ashland serves over 10,000 customers in more than 100 countries. Ashland does not offer a public developer API but provides digital product selection tools, safety data sheets, and technical documentation through its website.
features:
- description: Specialty excipients for pharmaceutical formulations including binders, film coatings, controlled release polymers, and solubility enhancers.
  name: Pharmaceutical Excipients
- description: Functional ingredients for personal care formulations including thickeners, conditioning agents, and film formers for hair care, skin care, and color cosmetics.
  name: Personal Care Ingredients
- description: Food-grade specialty ingredients including thickeners, stabilizers, and texture modifiers for food and beverage applications.
  name: Food and Beverage Additives
- description: Specialty chemicals for coatings, adhesives, construction, and oilfield applications including cellulosics and acrylates.
  name: Industrial Specialties
- description: Comprehensive safety data sheets and technical documentation for all Ashland products accessible through the digital product portal.
  name: Safety Data Sheets
finops:
- has_sources: false
  method: generated
  name: Ashland Finops
  primary_unit: request
  service_category: API
  slug: ashland-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ashland.png
integrations:
- description: Ashland conducts B2B procurement and supplier management through enterprise SAP systems.
  name: SAP Supplier Portal
layout: provider
modified: '2026-09-16'
name: Ashland
nav: Providers
network: true
overview: 'Ashland is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chemicals, Specialty Chemicals, Pharmaceuticals, Personal Care, and Industrial.


  Ashland''s developer surface includes developer portal, support, and 6 more developer resources.'
plans:
- name: Ashland Plans Pricing
  plan_count: 3
  slug: ashland-plans-pricing
press:
- date: ''
  title: Ashland
  url: https://www.facebook.com/AshlandInc/posts/ashland-is-excited-for-the-much-anticipated-release-of-biodegradable-long-acting/1261814765949129/
- date: ''
  title: Pomerantz Law Firm Investigates Claims On Behalf of ...
  url: https://www.prnewswire.com/news-releases/investor-alert-pomerantz-law-firm-investigates-claims-on-behalf-of-investors-of-ashland-inc---ash-302765239.html
- date: ''
  title: 'Ashland Inc. (ASH) Investigation: Bronstein, Gewirtz & ...'
  url: https://natlawreview.com/press-releases/ashland-inc-ash-investigation-bronstein-gewirtz-grossman-llc-encourages
- date: ''
  title: Technology content resources in Ashland, VA
  url: https://www.teamlogicit.com/AshlandVA/Resources?query=productivity+%26+collaboration&page=2
- date: ''
  title: Press Releases | Ashland Inc. - Investor Relations
  url: https://investor.ashland.com/press-releases?mobile=1&page=8
random_paper: 11
rate_limits:
- limit_count: 5
  name: Ashland Rate Limits
  slug: ashland-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ashland/ashland-2026-10-11T180507.png
security:
- kind: domain-security
  name: Ashland Domain Security
  slug: ashland-domain-security
  summary_line: TLSv1.2 · DMARC
slug: ashland
tags:
- Chemicals
- Specialty Chemicals
- Pharmaceuticals
- Personal Care
- Industrial
- Fortune 500
use_cases:
- description: Pharmaceutical formulators source Ashland excipients for drug delivery systems including tablets, capsules, topicals, and controlled-release dosage forms.
  name: Pharmaceutical Formulation
- description: Cosmetic chemists use Ashland specialty ingredients to develop high-performance hair care, skin care, and color cosmetic formulations.
  name: Personal Care Product Development
- description: Manufacturers incorporate Ashland specialties into coatings, adhesives, construction materials, and oilfield applications for performance enhancement.
  name: Industrial Applications
website: https://ashland.com
---
