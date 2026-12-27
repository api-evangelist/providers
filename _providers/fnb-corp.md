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
api_count: 1
apis:
- description: F.N.B. Corporation publishes no first-party developer API. Consumer-permissioned account, balance and transaction data for First National Bank of Pennsylvania is available only through third-party dat
  name: FNB Consumer Data Access (Aggregator-Only)
  slug: fnb-aggregator-data-access
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.fnb-online.com/about-us/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.fnb-online.com/documentcenter/account/login
- group: auth
  href: https://artifacts.apis.io/fnb-corp/security/fnb-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fnb-corp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fnb-online.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fnb-online.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fnb-online.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.fnb-online.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/f-n-b--corporation
- group: agent
  href: https://artifacts.apis.io/fnb-corp/llms/fnb-corp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fnb-corp-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fnb-corp/terms/fnb-corp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fnb-corp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fnb-corp/privacy/fnb-corp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fnb-corp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fnb-corp/eligibility/fnb-corp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fnb-corp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fnb-corp/data-license/fnb-corp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fnb-corp-data-license.yml
created: '2026-07-23'
description: 'F.N.B. Corporation (NYSE: FNB) is a diversified financial services holding company headquartered in Pittsburgh, Pennsylvania, and the parent of First National Bank of Pennsylvania, an FDIC-insured, state-chartered commercial bank. With roughly $50 billion in total assets at year-end 2025, FNB is a regional super-community bank operating around 350 branches across seven states and Washington, D.C. (Pennsylvania, Ohio, Maryland, West Virginia, North Carolina, South Carolina and Virginia), offering commercial banking, consumer banking and wealth management through its eStore digital platform. On open finance, FNB exposes NO first-party public developer portal or documented API: the developer/api subdomains of fnb-online.com redirect to the marketing homepage and no developer documentation is published. Consumer-permissioned account and transaction data is reachable only through third-party aggregators (notably Plaid), not a first-party FNB API. No direct Financial Data Exchange
  (FDX) membership or public CFPB Section 1033 posture is documented by the institution as of this profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: F.N.B. Corporation
nav: Providers
network: true
overview: 'F.N.B. Corporation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Regional Bank, and Consumer Banking.


  F.N.B. Corporation''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 17.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.15
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fnb-corp/fnb-corp-2026-07-25T214900.png
security:
- kind: domain-security
  name: F.N.B. Corporation Domain Security
  slug: fnb-corp-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: fnb-corp
tags:
- Financial Services
- Banking
- United States
- Regional Bank
- Consumer Banking
- Commercial Banking
- Wealth Management
- Open Finance
website: https://www.fnb-online.com/
---
