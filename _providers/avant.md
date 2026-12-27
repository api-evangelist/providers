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
  href: https://artifacts.apis.io/avant/security/avant-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/avant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/avant/security/avant-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/avant-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/avant/security/avant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avant.com
- group: company
  title: ''
  type: Blog
  url: https://www.avant.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.avant.com/
- group: operate
  title: ''
  type: Support
  url: https://support.avant.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avant.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avant.com/terms-of-use/
- group: agent
  href: https://artifacts.apis.io/avant/well-known/avant-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avant-well-known.yml
- group: auth
  href: https://artifacts.apis.io/avant/well-known/avant-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/avant-security.txt
- group: commercial
  href: https://artifacts.apis.io/avant/terms/avant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avant/eligibility/avant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avant-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/avant/data-license/avant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avant-data-license.yml
created: '2026-07-17'
description: Avant is a Chicago-based financial technology company that provides consumer credit products to middle-income U.S. consumers, primarily unsecured personal loans of roughly $2,000-$35,000 (9.95%-35.99% APR, 24-60 month terms) for debt consolidation, emergencies, home improvement, and other needs, alongside the Avant Credit Card issued through WebBank. Founded in 2012 and backed by investors including QED Investors and 500 Global, Avant operates a mobile-first lending and card-servicing platform with a customer help center, personal-finance blog, and SCRA support for military members. Avant is a consumer-facing product company and does not publish a public developer API or portal; this profile captures its public web, security, and support surfaces.
image: https://www.avant.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Avant
nav: Providers
network: true
overview: 'Avant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Personal Loans.


  Avant''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.4
      score: 16.8
      weight: 0.15
    base: 12.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 10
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
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avant/avant-2026-07-25T201907.png
security:
- kind: domain-security
  name: Avant Domain Security
  slug: avant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Avant Vulnerability Disclosure
  slug: avant-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: avant
tags:
- Company
- Financial Services
- Fintech
- Lending
- Personal Loans
- Credit Cards
- Consumer Finance
- Banking
website: https://www.avant.com
---
