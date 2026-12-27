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
- group: auth
  href: https://artifacts.apis.io/first-nations-bank-of-canada/security/first-nations-bank-of-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/first-nations-bank-of-canada-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/first-nations-bank-of-canada/well-known/first-nations-bank-of-canada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/first-nations-bank-of-canada-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.fnbc.ca/
- group: other
  title: ''
  type: OnlineBanking
  url: https://online.fnbc.ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/first-nations-bank-of-canada
- group: company
  title: ''
  type: Blog
  url: https://www.fnbc.ca/about/media-centre/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fnbc.ca/about/regulatory/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fnbc.ca/about/regulatory/privacy-code
- group: operate
  title: ''
  type: Support
  url: https://www.fnbc.ca/contact-us
- group: other
  title: ''
  type: Regulatory
  url: https://www.fnbc.ca/about/regulatory/regulatory-and-CDIC
- group: commercial
  href: https://artifacts.apis.io/first-nations-bank-of-canada/terms/first-nations-bank-of-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/first-nations-bank-of-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/first-nations-bank-of-canada/privacy/first-nations-bank-of-canada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/first-nations-bank-of-canada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/first-nations-bank-of-canada/eligibility/first-nations-bank-of-canada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/first-nations-bank-of-canada-eligibility.yml
created: '2026-07-23'
description: 'First Nations Bank of Canada (FNBC) is a Schedule I federally regulated chartered bank under the Bank Act, chartered on 19 November 1996 and headquartered in Saskatoon, Saskatchewan. It is the first Canadian chartered bank to be independently controlled by Indigenous shareholders — roughly 88% Indigenous owned and controlled by 78 Indigenous shareholder groups from Nunavut, Northwest Territories, Yukon, Saskatchewan, Manitoba, Alberta and Quebec — and focuses on serving the Indigenous marketplace, with over 90% of its loans going directly to Indigenous communities, many of its branches on reserve, and CDIC-insured deposits. On the open-finance and API front, FNBC runs no first-party developer portal and publishes no public API: probes of developer.fnbc.ca, api.fnbc.ca and developers.fnbc.ca all fail to resolve, and the fnbc.ca site exposes only retail online-banking and a mobile app, not a documented API surface. Canada''s federal Consumer-Driven Banking framework (legislated
  via Budget 2024 / Fall Economic Statement 2024, with FCAC as overseer) is not yet operational, so third-party access to FNBC account data today is voluntary and effectively aggregator-mediated (Flinks, Plaid and similar), not a first-party open-banking API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: First Nations Bank of Canada
nav: Providers
network: true
overview: 'First Nations Bank of Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Schedule I Bank, and Indigenous.


  First Nations Bank of Canada''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/first-nations-bank-of-canada/first-nations-bank-of-canada-2026-07-25T214606.png
security:
- kind: domain-security
  name: First Nations Bank of Canada Domain Security
  slug: first-nations-bank-of-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: first-nations-bank-of-canada
tags:
- Financial Services
- Banking
- Canada
- Schedule I Bank
- Indigenous
- Consumer-Driven Banking
- Interac
website: https://www.fnbc.ca/
---
