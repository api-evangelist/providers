---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/alterna-savings/security/alterna-savings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alterna-savings-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alterna-savings/well-known/alterna-savings-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alterna-savings-well-known.yml
- group: auth
  href: https://artifacts.apis.io/alterna-savings/authentication/alterna-savings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alterna-savings-authentication.yml
- group: other
  href: https://artifacts.apis.io/alterna-savings/well-known/alterna-savings-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/alterna-savings-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/alterna-savings/scopes/alterna-savings-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alterna-savings-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.alterna.ca/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alterna.ca/en/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alterna.ca/en/privacy-and-security
- group: operate
  title: ''
  type: Support
  url: https://www.alterna.ca/en/about-us/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.alterna.ca/en/personal/resource-centre/advice-for-life-blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alternasavings
- group: other
  href: https://artifacts.apis.io/alterna-savings/privacy/alterna-savings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alterna-savings-privacy-policy.yml
created: '2026-07-23'
description: Alterna Savings and Credit Union Limited is a member-owned financial cooperative (credit union) founded in 1908 as the Civil Service Savings and Loan Society, headquartered in Ottawa, Ontario and regulated provincially by the Financial Services Regulatory Authority of Ontario (FSRAO). It is one of Ontario's largest credit unions, serving roughly 217,000 members with about C$10.8 billion in assets across branches in Ontario, and operates the federally regulated direct-banking subsidiary Alterna Bank, one of Canada's earliest digital-first banks. Alterna offers personal and business banking, mortgages, lending, investments and insurance. Consistent with Canada's voluntary, not-yet-operational Consumer-Driven Banking framework (legislated in Budget 2024 / Fall Economic Statement 2024 with the FCAC as overseer), Alterna Savings exposes NO public first-party developer portal or documented API. Digital access is delivered through its online and mobile banking apps and the Interac
  e-Transfer consumer rail; any third-party data access today is aggregator/screen-scraping based rather than a first-party API. This is an identity-only record with an honest no-public-API posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Alterna Savings
nav: Providers
network: true
overview: 'Alterna Savings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Credit Union, and Cooperative.


  Alterna Savings'' developer surface includes authentication, support, engineering blog, and 9 more developer resources.'
random_paper: 31
scopes:
- name: Alterna Savings Scopes
  scope_count: 2
  slug: alterna-savings-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.4
      score: 19.8
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alterna-savings/alterna-savings-2026-07-25T195822.png
security:
- kind: authentication
  name: Alterna Savings Authentication
  slug: alterna-savings-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Alterna Savings Domain Security
  slug: alterna-savings-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: alterna-savings
tags:
- Financial Services
- Banking
- Canada
- Credit Union
- Cooperative
- Consumer-Driven Banking
- Interac
website: https://www.alterna.ca/
---
