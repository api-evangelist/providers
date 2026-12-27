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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.lassie.co/
- group: company
  title: ''
  type: About
  url: https://www.lassie.co/om-oss
- group: agent
  href: https://artifacts.apis.io/lassie/llms/lassie-llms.txt
  title: llms.txt (Sweden)
  type: LLMsTxt
  url: llms/lassie-llms.txt
- group: agent
  href: https://artifacts.apis.io/lassie/llms/lassie-de-llms.txt
  title: llms.txt (Germany)
  type: LLMsTxt
  url: llms/lassie-de-llms.txt
- group: agent
  href: https://artifacts.apis.io/lassie/llms/lassie-fr-llms.txt
  title: llms.txt (France)
  type: LLMsTxt
  url: llms/lassie-fr-llms.txt
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lassie.co/faq
- group: operate
  title: ''
  type: Support
  url: https://www.lassie.co/kontakta-oss
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lassie.co/hundforsakring-pris
- group: start
  title: ''
  type: SignUp
  url: https://www.lassie.co/en/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lassie.co/villkor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lassie.co/integritetspolicy
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.lassie.co/cookiepolicy
- group: other
  title: ''
  type: Accessibility
  url: https://www.lassie.co/en/accessibility
- group: other
  title: ''
  type: Whistleblowing
  url: https://www.lassie.co/en/whistleblowing
- group: design
  href: https://artifacts.apis.io/lassie/conformance/lassie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lassie-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lassie/conformance/lassie-conformance.yml
  title: ''
  type: Compliance
  url: conformance/lassie-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lassie/security/lassie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lassie-domain-security.yml
- group: other
  title: Lassie for iOS
  type: Application
  url: https://apps.apple.com/se/app/lassie/id1533808157
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lassieco/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lassie_se/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCBS4ArF2BlR2TixpopcOrnQ
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Lassie.Sweden
- group: other
  href: https://artifacts.apis.io/lassie/privacy/lassie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lassie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lassie/eligibility/lassie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lassie-eligibility.yml
created: '2026-07-17'
description: 'Lassie is a Swedish insurtech that sells preventive digital pet insurance for dogs and cats. Founded in Stockholm in 2020, the company pairs veterinary-care cover with an app-based prevention programme: owners take courses designed by animal experts and earn up to SEK 500 a year off their premium. Cover includes unlimited digital vet consultations through FirstVet, 24-hour claims handling, direct settlement with clinics, no breed or age restrictions and no lock-in period. Lassie AB is an insurance intermediary supervised by Finansinspektionen under the Swedish Insurance Distribution Act (2018:1219); policies are underwritten by Dina Forsakring AB. The company operates in Sweden, Germany and France with 100+ staff and more than one million insured animals, and is backed by a16z and Balderton Capital. Lassie publishes no public developer API - its GraphQL backend at api.lassie.co is private to its own apps - but it does publish a per-market llms.txt, making it an early example
  of a consumer insurer building an agent-readable surface without an API programme.'
image: https://www.lassie.co/images/hero-image-og.png
layout: provider
modified: '2026-07-19'
name: Lassie
nav: Providers
network: true
overview: 'Lassie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Insurtech, Pet Insurance, and Pets.


  Lassie''s developer surface includes support, pricing, signup flow, YouTube channel, and 20 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 16.6
      score: 17.0
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - germany
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - france-iberia
    - nordics
  previous_composite: 18.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lassie/lassie-2026-07-25T224549.png
security:
- kind: domain-security
  name: Lassie Domain Security
  slug: lassie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lassie
tags:
- Company
- Insurance
- Insurtech
- Pet Insurance
- Pets
- Veterinary
- Consumer
- Sweden
- Germany
- France
- Financial Services
- Mobile App
website: https://www.lassie.co/
---
