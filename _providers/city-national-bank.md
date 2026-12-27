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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/city-national-bank/security/city-national-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/city-national-bank-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/city-national-bank/security/city-national-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/city-national-bank-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cnb.com/privacy-security.html
- group: agent
  href: https://artifacts.apis.io/city-national-bank/llms/city-national-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/city-national-bank-llms.txt
- group: start
  title: ''
  type: Login
  url: https://www.cnb.com/personal-banking/online-banking.html
- group: company
  title: ''
  type: Website
  url: https://www.cnb.com/
- group: company
  title: ''
  type: About
  url: https://www.cnb.com/about-us.html
- group: company
  title: ''
  type: Blog
  url: https://www.cnb.com/personal-banking/insights.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cnb.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cnb.com/legal.html
- group: operate
  title: ''
  type: Support
  url: https://www.cnb.com/contact-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/city-national-bank
- group: other
  href: https://artifacts.apis.io/city-national-bank/eligibility/city-national-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/city-national-bank-eligibility.yml
created: '2026-07-23'
description: 'City National Bank is a national bank chartered in the United States and a wholly owned subsidiary of Royal Bank of Canada (RBC) since 2015, headquartered in Los Angeles, California and known historically as "the bank to the stars" for its deep roots in the entertainment industry. With roughly $98 billion in assets, it is an FDIC-insured, super-regional institution offering personal, business, and private banking, wealth management, treasury management, and capital markets services, with industry expertise across entertainment, healthcare, real estate, technology, and law. City National operates as CN Bank in Florida. It runs NO first-party public developer portal or documented public API: developer.cnb.com and developers.cnb.com do not resolve and api.cnb.com returns 404. Consistent with the voluntary, fragmented US open-finance model, consumer-permissioned account data is reached through third-party aggregators (Plaid, MX, Finicity, Akoya) rather than a direct City National
  API. As a covered depository institution it falls under the emerging CFPB Section 1033 Personal Financial Data Rights rule, but no City-National-specific 1033 or FDX participation posture is publicly documented. Its Canadian parent RBC runs a separate developer portal (developer.rbc.com) under a different charter that does not expose City National Bank APIs.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: City National Bank
nav: Providers
network: true
overview: 'City National Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Super-Regional Bank, and National Bank.


  City National Bank''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.73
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/city-national-bank/city-national-bank-2026-07-25T205437.png
security:
- kind: domain-security
  name: City National Bank Domain Security
  slug: city-national-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: City National Bank Vulnerability Disclosure
  slug: city-national-bank-vulnerability-disclosure
  summary_line: Hackerone
slug: city-national-bank
tags:
- Financial Services
- Banking
- United States
- Super-Regional Bank
- National Bank
- Private Banking
- Wealth Management
- Open Finance
website: https://www.cnb.com/
---
