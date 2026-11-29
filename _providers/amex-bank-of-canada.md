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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.americanexpress.com/en-us/newsroom/
- group: auth
  href: https://artifacts.apis.io/amex-bank-of-canada/security/amex-bank-of-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amex-bank-of-canada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.americanexpress.com/en-ca/
- group: company
  title: ''
  type: About
  url: https://www.americanexpress.com/en-ca/company/about-american-express/
- group: auth
  title: ''
  type: RegulatoryDisclosures
  url: https://www.americanexpress.com/ca/en/company/legal/pillar-iii.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.americanexpress.com/en-ca/company/legal/online-terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.americanexpress.com/en-ca/company/legal/privacy-centre/privacy-statement/
- group: operate
  title: ''
  type: Support
  url: https://www.americanexpress.com/ca/en/customer-service/contact-us.html
- group: commercial
  href: https://artifacts.apis.io/amex-bank-of-canada/terms/amex-bank-of-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amex-bank-of-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amex-bank-of-canada/privacy/amex-bank-of-canada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amex-bank-of-canada-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/amex-bank-of-canada/data-license/amex-bank-of-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amex-bank-of-canada-data-license.yml
created: '2026-07-23'
description: Amex Bank of Canada is the Canadian banking subsidiary of the American Express Company (United States), incorporated in 1990 and headquartered in the Toronto area (Markham, Ontario). It is a Schedule II bank under Canada's Bank Act — a foreign-bank subsidiary regulated by the Office of the Superintendent of Financial Institutions (OSFI) and treated as a Category II small-and-medium-sized deposit-taking institution — and it issues American Express charge and credit cards to Canadian consumers and businesses. As a card-centric Schedule II bank, Amex Bank of Canada runs no first-party developer portal of its own; the global American Express developer platform at developer.americanexpress.com is operated by the U.S. parent (a separate profile), not by this Canadian entity. Canada's federal Consumer-Driven Banking (open-banking) framework, legislated in Budget 2024 and the 2024 Fall Economic Statement with the Financial Consumer Agency of Canada (FCAC) as overseer, is not yet operational,
  so consumer data access to Amex-Canada accounts today is voluntary and largely aggregator-based rather than served by a public first-party API. This is an identity/provider record; no public Canadian API surface is documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Amex Bank of Canada
nav: Providers
network: true
overview: 'Amex Bank of Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Schedule II Bank, and Foreign Bank Subsidiary.


  Amex Bank of Canada''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 20.4
      score: 6.3
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.67
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.1
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amex-bank-of-canada/amex-bank-of-canada-2026-07-25T200104.png
security:
- kind: domain-security
  name: Amex Bank of Canada Domain Security
  slug: amex-bank-of-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amex-bank-of-canada
tags:
- Financial Services
- Banking
- Canada
- Schedule II Bank
- Foreign Bank Subsidiary
- Credit Cards
- Payments
- Consumer-Driven Banking
website: https://www.americanexpress.com/en-ca/
---
