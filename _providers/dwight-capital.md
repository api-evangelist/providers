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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 16
common:
- group: company
  title: ''
  type: Blog
  url: https://dwightcapital.com/news/
- group: auth
  href: https://artifacts.apis.io/dwight-capital/security/dwight-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dwight-capital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dwightcapital.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dwightcapital
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dwight-capital
- group: company
  title: ''
  type: About
  url: https://www.dwightcapital.com/about
- group: other
  title: ''
  type: Services
  url: https://www.dwightcapital.com/services
- group: other
  title: ''
  type: Team
  url: https://www.dwightcapital.com/team
- group: company
  title: ''
  type: News
  url: https://www.dwightcapital.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.dwightcapital.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.dwightcapital.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dwightcapital.com/privacy-policy
- group: start
  title: ''
  type: ServicingPortal
  url: https://www.dwightcapital.com/servicing-portal
- group: agent
  title: ''
  type: LlmsText
  url: https://dwightcapital.com/llms.txt
created: '2024-01-15'
description: Dwight Capital LLC is a leading commercial real estate finance company in the United States, with a loan servicing portfolio exceeding $15 billion across all affiliates. The firm originates Balance-Sheet Bridge and New Construction Loans, FHA/HUD Insured Loans, C-PACE Financing, Mezzanine Financing, and Preferred Equity for multifamily, healthcare, and mixed-use commercial real estate. Headquartered in New York City with an additional office in Sunny Isles Beach, Florida, Dwight is consistently ranked among the top FHA/HUD multifamily lenders in the country and operates as a privately held business specializing in bridge-to-HUD execution for commercial real estate sponsors.
features:
- description: Federally insured multifamily and healthcare loans under HUD programs including 223(f) acquisition/refinance, 221(d)(4) new construction and substantial rehabilitation, 223(a)(7) refinance, and 232 healthcare/seniors housing financing.
  name: FHA / HUD Insured Lending
- description: Short-term bridge financing with terms up to three years designed to position properties for a permanent FHA/HUD takeout. Borrowers receive time to stabilize operations and meet HUD underwriting requirements.
  name: Balance-Sheet Bridge Loans
- description: In-house construction lending program for multifamily and mixed-use properties, covering ground-up development of garden-style and mid-rise assets through substantial rehabilitation and adaptive reuse conversions.
  name: Balance-Sheet Construction Loans
- description: Commercial Property Assessed Clean Energy financing for energy efficiency, renewable energy, water conservation, and resiliency improvements on commercial real estate.
  name: C-PACE Financing
- description: Subordinate debt layered behind senior mortgages to bridge the gap between senior loan proceeds and the borrower's equity contribution on commercial real estate transactions.
  name: Mezzanine Financing
- description: Equity-style capital structured with priority distributions, used alongside senior debt to recapitalize, acquire, or develop multifamily and commercial properties.
  name: Preferred Equity
- description: Servicing portfolio exceeding $15 billion across all Dwight Capital affiliates, handling payment processing, escrow administration, draws, and asset management for HUD and balance-sheet loans.
  name: In-House Loan Servicing
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dwight-capital.png
integrations:
- description: Approved Multifamily Accelerated Processing (MAP) and LEAN Section 232 lender, originating and underwriting loans directly with HUD field offices and the Office of Multifamily Housing.
  name: HUD MAP & LEAN Programs
- description: HUD-insured loans are pooled into Ginnie Mae mortgage-backed securities, providing the capital markets execution behind the firm's FHA/HUD origination volume.
  name: Ginnie Mae MBS
- description: Direct origination relationships with multifamily, healthcare, and mixed-use property sponsors across the United States.
  name: Commercial Real Estate Sponsors
layout: provider
modified: '2026-10-06'
name: Dwight Capital
nav: Providers
network: true
overview: 'Dwight Capital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Commercial Real Estate, Real Estate Finance, HUD Lending, FHA Lending, and Bridge Lending.


  Dwight Capital''s developer surface includes engineering blog, product news, and 12 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 6.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.69
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dwight-capital/dwight-capital-2026-06-20T180330.png
security:
- kind: domain-security
  name: Dwight Capital Domain Security
  slug: dwight-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: dwight-capital
tags:
- Commercial Real Estate
- Real Estate Finance
- HUD Lending
- FHA Lending
- Bridge Lending
- Multifamily
- Mortgage
- Financial Services
use_cases:
- description: HUD 223(f) insured loans for the acquisition or refinance of existing market-rate, affordable, and subsidized multifamily housing properties.
  name: Multifamily Acquisition Financing
- description: HUD 221(d)(4) financing for ground-up multifamily construction or substantial rehabilitation projects requiring long-term, non-recourse, fixed-rate debt.
  name: New Construction & Substantial Rehab
- description: HUD Section 232 loans for skilled nursing facilities, assisted living, and intermediate care properties.
  name: Seniors Housing & Healthcare
- description: Sponsors use Dwight's bridge loan to acquire or stabilize a property, then refinance into a permanent FHA/HUD insured loan once HUD underwriting criteria are met.
  name: Bridge-to-HUD Execution
- description: Combine senior HUD or bank debt with mezzanine, preferred equity, or C-PACE from Dwight to maximize proceeds and lower blended cost of capital.
  name: Capital Stack Optimization
website: https://www.dwightcapital.com/
---
