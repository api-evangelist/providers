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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 14
common:
- group: auth
  href: https://artifacts.apis.io/mr-cooper-group/security/mr-cooper-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mr-cooper-group-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mrcooper.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.mrcooper.com/
- group: company
  title: ''
  type: ParentCompanyWebsite
  url: https://www.rocketcompanies.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.rocketcompanies.com/home/default.aspx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mrcooper/
- group: start
  title: ''
  type: Login
  url: https://www.mrcooper.com/login
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: Acquisition
  url: ''
- group: other
  title: ''
  type: Subsidiaries
  url: ''
- group: other
  title: ''
  type: History
  url: ''
created: '2026-05-23'
description: 'Mr. Cooper Group (formerly Nationstar Mortgage, NASDAQ: COOP) was a Coppell, Texas-based mortgage servicer with roughly $1.5T in unpaid principal balance under servicing and more than 4 million customers. It was acquired by Rocket Companies (NYSE: RKT) in an all-stock transaction announced March 31, 2025 (initial value $9.4B) and closed October 1, 2025 (final value approximately $14.2B). Mr. Cooper now operates as a Rocket Companies subsidiary; the corporate site mrcoopergroup.com redirects to rocketcompanies.com and the COOP ticker has been delisted. The consumer brand Mr. Cooper continues at mrcooper.com as one of seven Rocket Companies operating businesses (Rocket Mortgage, Redfin, Mr. Cooper, Rocket Homes, Rocket Close, Rocket Money, Rocket Loans). Mr. Cooper does not publish a public developer API or developer portal.'
features:
- description: Servicing of residential mortgage loans for approximately 4.3 million customers across the United States, covering payment processing, escrow, customer service, and loss mitigation.
  name: Mortgage Servicing
- description: Origination of home purchase, refinance, cash-out refinance, and home equity loans, now powered by Rocket Mortgage following the acquisition.
  name: Mortgage Origination
- description: Second-lien home equity products allowing customers to access equity 'without losing the rate on your first mortgage'.
  name: Home Equity Loans
- description: Mr. Cooper consumer portal at mrcooper.com providing account access, payment, statements, escrow management, and loan lookup.
  name: Online Self-Service
- description: Mr. Cooper mobile app for iOS and Android offering account management, payments, and document access.
  name: Mobile App
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mr-cooper-group.png
integrations:
- description: Mr. Cooper consumer mortgage originations are now branded 'Homeownership Powered by Rocket Mortgage' following the acquisition; mrcooper.com explicitly notes the two are 'separate companies uniting under the same parent organization'.
  name: Rocket Mortgage
- description: GSE counterparty for conforming loan servicing, securitization, and subservicing.
  name: Fannie Mae
- description: GSE counterparty for conforming loan servicing and subservicing.
  name: Freddie Mac
- description: Issuer relationship for FHA, VA, and USDA-backed mortgage-backed securities.
  name: Ginnie Mae
layout: provider
modified: '2026-05-23'
name: Mr. Cooper Group
nav: Providers
network: true
overview: 'Mr. Cooper Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mortgage, Mortgage Servicing, Financial Services, Real Estate, and Consumer Finance.


  Mr. Cooper Group''s developer surface includes engineering blog, authentication, and 5 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.78
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mr-cooper-group/mr-cooper-group-2026-08-07T184416.png
security:
- kind: domain-security
  name: Mr. Cooper Group Domain Security
  slug: mr-cooper-group-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mr-cooper-group
tags:
- Mortgage
- Mortgage Servicing
- Financial Services
- Real Estate
- Consumer Finance
- Acquired
- Rocket Companies
use_cases:
- description: Servicing third-party-originated and GSE-owned residential mortgages at scale, including conforming, FHA, VA, and USDA loans.
  name: Residential Mortgage Servicing
- description: Subservicing arrangements for banks, credit unions, and mortgage investors that own loans but outsource servicing operations.
  name: Mortgage Subservicing
- description: Servicing of delinquent, non-performing, and re-performing loans through the Rushmore Servicing subsidiary.
  name: Specialty Servicing
- description: REO management, valuation, title, and field services historically delivered through the Xome subsidiary.
  name: Real Estate Services
website: https://www.mrcooper.com/
---
