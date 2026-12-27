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
- group: company
  title: ''
  type: Website
  url: https://mattilda.io/
- group: company
  title: ''
  type: Blog
  url: https://mattilda.io/blog/
- group: start
  title: ''
  type: Login
  url: https://app.mattilda.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mattilda.io/terminos-y-condiciones/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mattilda.io/aviso-privacidad/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mattilda.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mattilda.io/
- group: auth
  href: https://artifacts.apis.io/mattilda/security/mattilda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mattilda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mattilda/security/mattilda-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mattilda-trust-center.yml
- group: design
  href: https://artifacts.apis.io/mattilda/lifecycle/mattilda-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mattilda-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/mattilda/well-known/mattilda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mattilda-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/mattilda/terms/mattilda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mattilda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mattilda/privacy/mattilda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mattilda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mattilda/eligibility/mattilda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mattilda-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mattilda/ai-preferences/mattilda-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mattilda-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mattilda/data-license/mattilda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mattilda-data-license.yml
created: '2026-07-17'
description: Mattilda is a financial management platform for private educational institutions across Latin America, operating in Mexico, Colombia, and Ecuador. It automates tuition collection and payment processing, offers tuition advances that guarantee schools receive full monthly tuition on the first day regardless of family payment rates, and provides academic operations and admissions tools under its Algebraix product line. Families can pay through multiple channels, including WhatsApp. Mattilda operates under the oversight of Mexico's financial authorities CNBV and CONDUSEF and is backed by QED Investors. Mattilda does not currently expose a public developer API, SDKs, or documentation portal; this profile captures the company's public identity, status page, and Vanta-hosted trust center.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mattilda.png
layout: provider
modified: '2026-07-20'
name: Mattilda
nav: Providers
network: true
overview: 'Mattilda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Education, and EdTech.


  Mattilda''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 16.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.81
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mattilda/mattilda-2026-07-25T230433.png
security:
- kind: domain-security
  name: Mattilda Domain Security
  slug: mattilda-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Mattilda Trust Center
  slug: mattilda-trust-center
  summary_line: trust center published
slug: mattilda
tags:
- Company
- Fintech
- Payments
- Education
- EdTech
- Tuition
- Latin America
- Mexico
website: https://mattilda.io/
---
