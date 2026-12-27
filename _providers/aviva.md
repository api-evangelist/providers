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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://avivacredito.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avivacredito.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avivacredito.com/aviso-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://www.avivacredito.com/une/
- group: agent
  href: https://artifacts.apis.io/aviva/llms/aviva-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aviva-llms.txt
- group: auth
  href: https://artifacts.apis.io/aviva/security/aviva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aviva-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/aviva/terms/aviva-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aviva-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aviva/privacy/aviva-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aviva-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aviva/eligibility/aviva-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aviva-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aviva/ai-preferences/aviva-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aviva-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aviva/data-license/aviva-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aviva-data-license.yml
created: '2026-07-17'
description: Aviva (Aviva Financial, S.A. de C.V., SOFOM E.N.R.) is a Mexican fintech lender operating under the tagline "Tu historia importa." It offers quick, secured personal and business loans originated in person through a network of 100+ physical kiosks across central Mexico (Puebla, Hidalgo, Estado de Mexico, Morelos, Queretaro, Tlaxcala and Veracruz), using a video-call onboarding flow (the Aviva Onboarding System, AOS) with same-day or 24-hour direct-deposit disbursement. Products include Aviva Contigo (everyday expenses, up to $15,000), Aviva tu Negocio (business owners, up to $20,000), Aviva tu Compra (appliances at Bodega Aurrera), and Aviva tu Casa (construction materials via Construrama). Borrowers manage payments through the Aviva mobile app. Aviva was surfaced as a 500 Global portfolio company and added to the API Evangelist network. As of this enrichment pass Aviva publishes no public developer portal, API, SDKs, or OpenAPI - it exposes a consumer web/app and kiosk surface
  only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aviva.png
layout: provider
modified: '2026-07-18'
name: Aviva
nav: Providers
network: true
overview: 'Aviva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Lending, and Consumer Credit.


  Aviva''s developer surface includes support and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aviva/aviva-2026-07-25T201948.png
security:
- kind: domain-security
  name: Aviva Domain Security
  slug: aviva-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aviva
tags:
- Company
- Financial Services
- Fintech
- Lending
- Consumer Credit
- Loans
- SOFOM
- Mexico
website: https://avivacredito.com
---
