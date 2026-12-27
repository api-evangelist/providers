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
  href: https://artifacts.apis.io/dalma/security/dalma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dalma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dalma.co
- group: company
  title: ''
  type: Blog
  url: https://www.dalma.co/blog
- group: operate
  title: Help Center
  type: Support
  url: https://intercom.help/dalma/fr/
- group: start
  title: Get a quote
  type: SignUp
  url: https://signup.dalma.co/redirect/marketing
- group: start
  title: ''
  type: Login
  url: https://app.dalma.co/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://editique.dalma.co/formule_dalma/latest/Dalma-Politique_de_confidentialite.pdf
- group: commercial
  title: Conditions Generales d'Utilisation
  type: TermsOfService
  url: https://editique.dalma.co/formule_dalma/latest/CGU_dalma_fr.pdf
- group: commercial
  href: https://artifacts.apis.io/dalma/terms/dalma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dalma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dalma/privacy/dalma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dalma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dalma/eligibility/dalma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dalma-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dalma/ai-preferences/dalma-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dalma-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dalma/data-license/dalma-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dalma-data-license.yml
created: '2026-07-17'
description: Dalma is a French insurtech offering pet health insurance for dogs and cats, reimbursing veterinary bills (up to 100%, no deductible, EUR 2,500 annual ceiling) with fast payouts (50% within 30 seconds) and unlimited teleconsultations with veterinarians via its mobile app. Founded in Paris and backed by Northzone, Dalma insures 60,000+ pets across France and has expanded to Germany. It is a direct-to-consumer insurance brand with a member app (app.dalma.co) and a quote/subscription funnel; it publishes no public developer API, OpenAPI definition, SDK, or developer portal at this time.
image: https://cdn.prod.website-files.com/634915d4d2f3b49c54003f2f/63495fa74a6db349680f164a_dalma.png
layout: provider
modified: '2026-07-18'
name: Dalma
nav: Providers
network: true
overview: 'Dalma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Insurance, Insurtech, and Pet Insurance.


  Dalma''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.71
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dalma/dalma-2026-07-25T211146.png
security:
- kind: domain-security
  name: Dalma Domain Security
  slug: dalma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dalma
tags:
- Company
- Consumer
- Insurance
- Insurtech
- Pet Insurance
- Pets
- Veterinary
- France
website: https://www.dalma.co
---
