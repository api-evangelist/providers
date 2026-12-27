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
  type: BlogRSS
  url: https://www.drivio.in/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.drivio.in/
- group: company
  title: ''
  type: About
  url: https://www.drivio.in/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.drivio.in/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drivio.in/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drivio.in/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.drivio.in/about-us
- group: design
  href: https://artifacts.apis.io/drivio/conformance/drivio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/drivio-conformance.yml
- group: auth
  href: https://artifacts.apis.io/drivio/security/drivio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drivio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/drivio/llms/drivio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/drivio-llms.txt
- group: other
  href: https://artifacts.apis.io/drivio/privacy/drivio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/drivio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/drivio/compliance/drivio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/drivio-compliance.yml
created: '2026-07-17'
description: Drivio (Drivio Technologies Pvt Ltd) is a tech-enabled, omni-channel two-wheeler financing marketplace in India that connects motorcycle, scooter, and electric-vehicle buyers with banks and NBFCs. Founded in 2022 by Saurabh Tripathi and Ankur Bhardwaj and headquartered in the Delhi NCR region (Gurugram / New Delhi), the platform offers EMI calculators, instant eligibility checks, curated finance offers, vehicle comparison, and same-day loan approval and disbursal through lending partners including IDFC First Bank, Bajaj Auto Credit, L&T Financial Services, HDB Financial Services, Moneyplus Financial Services, and Arthmate. Drivio is an ISO/IEC 27001 certified company and is backed by 500 Global.
image: https://www.drivio.in/images/logo.png
layout: provider
modified: '2026-10-06'
name: Drivio
nav: Providers
network: true
overview: 'Drivio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Lending, Fintech, and Two-Wheeler Financing.


  Drivio''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 15.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/drivio/drivio-2026-07-25T212422.png
security:
- kind: domain-security
  name: Drivio Domain Security
  slug: drivio-domain-security
  summary_line: TLSv1.2 · HSTS
slug: drivio
tags:
- Company
- Financial Services
- Lending
- Fintech
- Two-Wheeler Financing
- Loans
- EMI
- India
- Marketplace
- Electric Vehicles
website: https://www.drivio.in/
---
