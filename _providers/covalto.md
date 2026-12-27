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
  type: Website
  url: https://covalto.com/
- group: company
  title: ''
  type: Blog
  url: https://covalto.com/recursos/blog
- group: operate
  title: ''
  type: Support
  url: https://covalto.com/centro-de-ayuda
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://covalto.com/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cdn.prod.website-files.com/6943e39b4d24698bfcffdd87/69aa9027022514e9b97de74e_Covalto%20Te%CC%81rminos%20y%20Condiciones%20Banca%20por%20Internet.pdf
- group: start
  title: ''
  type: Login
  url: https://bancaenlinea.covalto.com/feb/authentication/start.action
- group: start
  title: ''
  type: SignUp
  url: https://obcuentas.covalto.com/
- group: auth
  href: https://artifacts.apis.io/covalto/security/covalto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covalto-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/covalto/well-known/covalto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/covalto-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/covalto/terms/covalto-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/covalto-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/covalto/privacy/covalto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/covalto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/covalto/eligibility/covalto-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/covalto-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/covalto/data-license/covalto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/covalto-data-license.yml
created: '2026-07-17'
description: Covalto (formerly Credijusto) is a Mexican digital bank for small and medium-sized businesses, headquartered in Mexico City. It offers business and personal checking accounts, fixed-rate investment products, quick working-capital credit (Agil Covalto), factoring, leasing (arrendamiento), and fiduciary trust services (fideicomisos). Covalto acquired a regulated Mexican banking license, making it one of the first fintechs in Mexico to become a fully licensed bank. Its digital surface spans online banking, digital account opening, and a credit application flow. Covalto is backed by QED Investors. As of the latest review it publishes no public API developer portal; its developer documentation at docs.covalto.com is gated behind Google Identity-Aware Proxy for internal use.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/covalto.png
layout: provider
modified: '2026-07-18'
name: Covalto
nav: Providers
network: true
overview: 'Covalto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Mexico, Fintech, and SME Lending.


  Covalto''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 20.4
      score: 6.9
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/covalto/covalto-2026-07-25T210535.png
security:
- kind: domain-security
  name: Covalto Domain Security
  slug: covalto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: covalto
tags:
- Company
- Banking
- Mexico
- Fintech
- SME Lending
- Digital Bank
- Factoring
- Leasing
- Business Accounts
- Investment
website: https://covalto.com/
---
