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
  href: https://artifacts.apis.io/meridian-credit-union/security/meridian-credit-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meridian-credit-union-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meridiancu.ca/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meridian-credit-union
- group: operate
  title: ''
  type: Support
  url: https://www.meridiancu.ca/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meridiancu.ca/about-meridian/privacy-and-security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meridiancu.ca/about-meridian/legal/personal-membership-terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/meridian-credit-union/llms/meridian-credit-union-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meridian-credit-union-llms.txt
- group: commercial
  href: https://artifacts.apis.io/meridian-credit-union/terms/meridian-credit-union-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meridian-credit-union-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meridian-credit-union/privacy/meridian-credit-union-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meridian-credit-union-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meridian-credit-union/eligibility/meridian-credit-union-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meridian-credit-union-eligibility.yml
created: '2026-07-23'
description: 'Meridian Credit Union is Ontario''s largest credit union and one of the largest in Canada — a member-owned financial cooperative headquartered in St. Catharines and Toronto, serving more than 365,000 members with roughly CAD $31 billion in assets under management, over 2,200 employees, and more than 75 years of history. Formed in 2005 through the merger of Niagara Credit Union and HEPCOE Credit Union, Meridian offers personal, business, and wealth banking and owns Meridian OneCap Credit Corp. (commercial equipment leasing and financing); it previously operated the federally chartered digital bank motusbank, which was wound down in 2023. As a provincially regulated Ontario credit union — overseen by the Financial Services Regulatory Authority of Ontario (FSRA), with member deposits insured under Ontario''s credit-union deposit-insurance scheme — Meridian is a cooperative, not a Schedule I or Schedule II bank. It publishes no first-party public developer API and no downloadable
  OpenAPI specification. Consumer-permissioned account-data access today is aggregator-mediated rather than first-party: Plaid maintains a Meridian institution connector, and the Central 1 / Flinks Outbound seam provides API-based data sharing for member credit unions. Canada''s federal Consumer-Driven Banking framework (legislated in 2024 with the Financial Consumer Agency of Canada / FCAC as overseer) is not yet operational, so Meridian''s open-finance participation remains voluntary and aggregator-based.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Meridian Credit Union
nav: Providers
network: true
overview: 'Meridian Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Credit Union, and Cooperative.


  Meridian Credit Union''s developer surface includes support and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.79
      facet: regulatory
      mean: 20.4
      score: 1.8
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meridian-credit-union/meridian-credit-union-2026-08-07T172600.png
security:
- kind: domain-security
  name: Meridian Credit Union Domain Security
  slug: meridian-credit-union-domain-security
  summary_line: TLSv1.3 · DMARC
slug: meridian-credit-union
tags:
- Financial Services
- Banking
- Canada
- Credit Union
- Cooperative
- Ontario
website: https://www.meridiancu.ca/
---
