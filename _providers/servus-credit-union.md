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
  type: Blog
  url: https://servus.ca/newsroom
- group: auth
  href: https://artifacts.apis.io/servus-credit-union/security/servus-credit-union-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servus-credit-union-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.servus.ca/
- group: other
  title: ''
  type: OnlineBanking
  url: https://ib.servus.ca/
- group: operate
  title: ''
  type: Support
  url: https://www.servus.ca/about/contact-us
- group: auth
  title: ''
  type: Security
  url: https://www.servus.ca/legal-security/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.servus.ca/legal-security/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.servus.ca/legal-security/legal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/572573
- group: commercial
  href: https://artifacts.apis.io/servus-credit-union/terms/servus-credit-union-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/servus-credit-union-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/servus-credit-union/eligibility/servus-credit-union-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/servus-credit-union-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/servus-credit-union/data-license/servus-credit-union-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/servus-credit-union-data-license.yml
created: '2026-07-23'
description: 'Servus Credit Union Ltd. is a member-owned cooperative financial institution headquartered in Edmonton, Alberta, founded in 1938. It is Alberta''s largest credit union and, following its 2023 member-approved merger with connectFirst Credit Union, became Canada''s largest credit union by total assets (roughly $30 billion CAD), serving more than 500,000 members through about 100 branches and distributing profits back to members via its Profit Share program rather than to outside shareholders. As a provincially regulated Alberta credit union, Servus operates within a cooperative charter and offers retail and business banking, mortgages, loans, investments, and digital/mobile banking. On the open-finance front its posture is aggregator-only and honest: Servus runs no public first-party developer portal or documented public API. External data access to member accounts today is provided through third-party financial-data aggregators (Mastercard Open Banking / Finicity and Plaid)
  via consumer-permissioned connections, consistent with Canada''s voluntary, not-yet-operational Consumer-Driven Banking framework overseen by the Financial Consumer Agency of Canada (FCAC).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Servus Credit Union
nav: Providers
network: true
overview: 'Servus Credit Union is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Credit Union, and Cooperative.


  Servus Credit Union''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 20.4
      score: 15.0
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.75
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/servus-credit-union/servus-credit-union-2026-09-02T155014.png
security:
- kind: domain-security
  name: Servus Credit Union Domain Security
  slug: servus-credit-union-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: servus-credit-union
tags:
- Financial Services
- Banking
- Canada
- Credit Union
- Cooperative
- Alberta
- Open Banking
website: https://www.servus.ca/
---
