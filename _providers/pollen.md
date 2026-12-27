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
  href: https://artifacts.apis.io/pollen/security/pollen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pollen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pollentechnologies.com
- group: operate
  title: ''
  type: Support
  url: https://www.pollentechnologies.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.google.com/document/u/2/d/e/2PACX-1vS0kdVKlHYQt-xhST_YjOes_RT8i5eGjZ4S__cHMMNS1TboxE5GOYZ1hQ708M9ZVeafnoo6A3qMTzll/pub
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pollentechnologies.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/pollen/terms/pollen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pollen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pollen/privacy/pollen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pollen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pollen/eligibility/pollen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pollen-eligibility.yml
created: '2026-07-17'
description: Pollen Technologies is a London-based, FCA-authorised white-label fintech platform that lets any business launch its own banking and payments product with no code and a fully managed back office. The platform delivers programmatic payment delivery, instant named IBAN account opening, third-party bank account linking for real-time balances and transaction data, multi-currency payments across 148 currencies into more than 160 countries, local payment schemes, and virtual and physical cards. A managed compliance layer covers KYC, AML, transaction monitoring, client fund safeguarding and help-desk support under SLAs. Pollen Technologies Ltd is authorised by the Financial Conduct Authority under the Payment Services Regulations 2017 (firm reference 768011), founded in 2015 and backed by Seedcamp, Level39 and Q-Advisers. Access to the underlying payments and banking APIs is delivered as a managed, partner-only service rather than a public self-serve developer program, so no public
  API specifications, SDKs or developer portal are currently published.
image: https://cdn.prod.website-files.com/5fc23479afc1eb8088c7cfe6/5fc23479afc1ebab83c7d058_Icon_100px%20(2).png
layout: provider
modified: '2026-07-20'
name: Pollen
nav: Providers
network: true
overview: 'Pollen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Banking, and White Label.


  Pollen''s developer surface includes support and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 11.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.55
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.5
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
screenshot: https://apis.io/screenshots/pollen/pollen-2026-09-02T151651.png
security:
- kind: domain-security
  name: Pollen Domain Security
  slug: pollen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pollen
tags:
- Company
- Fintech
- Payments
- Banking
- White Label
- Open Banking
- Multi-Currency
- Compliance
- Embedded Finance
website: https://www.pollentechnologies.com
---
