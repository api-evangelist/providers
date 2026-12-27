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
- description: Auth-gated partner integration API for programmatic disbursement (mobile money and bank transfers) and collection (cash and mobile money) across the UEMOA zone. Access is provisioned for enterprise/pa
  name: Julaya Partner API
  slug: julaya-partner-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/julaya/security/julaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/julaya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://julaya.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pro.julaya.co/
- group: start
  title: ''
  type: SignUp
  url: https://pro.julaya.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://julaya.co/en/prices
- group: company
  title: ''
  type: Blog
  url: https://blog.julaya.co/
- group: operate
  title: ''
  type: Support
  url: https://julaya.co/en/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://julaya.co/en/legals
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://julaya.co/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Julaya
- group: operate
  title: ''
  type: StatusPage
  url: https://status.julaya.co
- group: other
  href: https://artifacts.apis.io/julaya/privacy/julaya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/julaya-privacy-policy.yml
created: '2026-07-17'
description: Julaya is a West African B2B fintech, founded in 2018 and headquartered in Abidjan, Cote d'Ivoire, that digitizes corporate financial operations across the UEMOA zone (Cote d'Ivoire, Senegal, Benin and Togo). Its pro account lets businesses send mobile money and bank transfers, collect cash and mobile-money deposits, pay suppliers and run payroll, and receive UEMOA-wide transfers via a Julaya IBAN, with multi-company sub-wallets, approval and signature workflows, real-time transaction tracking and accounting exports. Julaya is licensed as a payment establishment in Cote d'Ivoire and connects businesses to mobile-money rails including Orange Money, Wave, MTN MoMo, Moov and Wizall. A partner integration API (api.julaya.co) exposes disbursement and collection programmatically for enterprise customers.
image: https://julaya.co/favicon.ico
layout: provider
modified: '2026-07-19'
name: Julaya
nav: Providers
network: true
overview: 'Julaya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Mobile Money, Disbursements, and Collection.


  Julaya''s developer surface includes signup flow, pricing, engineering blog, support, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 16.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/julaya/julaya-2026-07-25T223259.png
security:
- kind: domain-security
  name: Julaya Domain Security
  slug: julaya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: julaya
tags:
- Company
- Payments
- Mobile Money
- Disbursements
- Collection
- Payroll
- Fintech
- West Africa
- UEMOA
- B2B Payments
- Financial Services
website: https://julaya.co
---
