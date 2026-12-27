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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/pseg/security/pseg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pseg-domain-security.yml
- group: build
  href: https://artifacts.apis.io/pseg/packages/pseg-packages.yml
  title: No first-party SDKs; two community packages recorded
  type: Packages
  url: packages/pseg-packages.yml
- group: agent
  href: https://artifacts.apis.io/pseg/llms/pseg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pseg-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.pseg.com/
- group: company
  title: PSEG Long Island
  type: Website
  url: https://www.psegliny.com/
- group: company
  title: ''
  type: About
  url: https://corporate.pseg.com/
- group: company
  title: ''
  type: Blog
  url: https://corporate.pseg.com/newsroom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pseg
- group: build
  title: PSEG Long Island — first-party org, zero public repositories
  type: GitHubOrganization
  url: https://github.com/PSEGLI
- group: start
  title: ''
  type: Login
  url: https://nj.myaccount.pseg.com/user/login
- group: operate
  title: Customer support, PSE&G New Jersey
  type: Support
  url: https://nj.myaccount.pseg.com/customersupport
- group: operate
  title: Customer support, PSEG Long Island
  type: Support
  url: https://www.psegliny.com/en/myaccount/customersupport
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corporate.pseg.com/websitetermsandconditions
- group: commercial
  title: Privacy Policy, published on the Website Terms & Conditions page (last updated 2025-01-15)
  type: PrivacyPolicy
  url: https://corporate.pseg.com/websitetermsandconditions
- group: other
  title: PSE&G New Jersey electric tariffs — filed rate schedules, not data
  type: Rates
  url: https://nj.pseg.com/aboutpseg/regulatorypage/electrictariffs
- group: docs
  title: ''
  type: Documentation
  url: https://www.psegliny.com/myaccount/serviceandrates/mysmartenergy
- group: docs
  title: ''
  type: Documentation
  url: https://nj.myaccount.pseg.com/myservicepublic/smartmeters
- group: commercial
  href: https://artifacts.apis.io/pseg/terms/pseg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pseg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pseg/privacy/pseg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pseg-privacy-policy.yml
created: '2026-07-27'
description: 'Public Service Enterprise Group (PSEG) is a diversified energy holding company headquartered in Newark, New Jersey. Its regulated utility subsidiary Public Service Electric and Gas (PSE&G) is New Jersey''s largest electric and gas distribution utility, and PSEG Long Island operates the transmission and distribution system on behalf of the Long Island Power Authority. PSEG sits squarely in the utility-retailer tier of the United States energy value chain — it meters, bills, and serves end customers, and it sells generation into the PJM wholesale market rather than publishing that market''s data itself. Its API posture is honestly closed. There is no developer portal: developer., developers., api., docs., and data.pseg.com do not resolve, and /developers, /api, and /docs on pseg.com return the site''s soft-404 page. Green Button is present only as a file: PSEG Long Island''s MySmartEnergy FAQ states customers can "download data information in CSV or Green Button (.XML) format,"
  which is Download My Data behind a customer login, not Connect My Data. There is no documented programmatic third-party access to customer usage data — in the New Jersey BPU AMI docket PSE&G described manual secondary-user sharing, a Letter of Authorization with spreadsheets emailed back, and EDI for BPU-licensed suppliers. Grid data is equally closed: the PSE&G NJ and PSEG Long Island outage maps are vendor-hosted KUBRA StormCenter applications with no published data API. Open market data for this territory comes from PJM and the EIA, not from PSEG.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pseg.png
layout: provider
modified: '2026-07-27'
name: PSEG
nav: Providers
network: true
overview: 'PSEG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Utilities, Electricity, and Gas.


  PSEG''s developer surface includes engineering blog, support, documentation, and 16 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.45
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pseg/pseg-2026-09-02T152303.png
security:
- kind: domain-security
  name: PSEG Domain Security
  slug: pseg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pseg
tags:
- Energy
- United States
- Utilities
- Electricity
- Gas
- Smart Metering
- Green Button
- Grid
- New Jersey
website: https://www.pseg.com/
---
