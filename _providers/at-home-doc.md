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
  href: https://artifacts.apis.io/at-home-doc/security/at-home-doc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/at-home-doc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/at-home-doc/well-known/at-home-doc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/at-home-doc-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://at-home-doc.com
- group: company
  title: ''
  type: Blog
  url: https://at-home-doc.com/blog
- group: operate
  title: ''
  type: Support
  url: https://at-home-doc.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://at-home-doc.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://at-home-doc.com/assets/docs/Privacy-Policy-AHD.pdf
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/qa/app/metadoc/id1597568648
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.athomedoc
- group: company
  title: ''
  type: X-Facebook
  url: https://www.facebook.com/athomedoc
- group: company
  title: ''
  type: X-Instagram
  url: https://www.instagram.com/athomedoc/
- group: commercial
  href: https://artifacts.apis.io/at-home-doc/terms/at-home-doc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/at-home-doc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/at-home-doc/privacy/at-home-doc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/at-home-doc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/at-home-doc/eligibility/at-home-doc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/at-home-doc-eligibility.yml
created: '2026-07-17'
description: At-Home-Doc (now branded MetaDoc) is a Qatar-based healthcare SuperApp operated by Medihealth Solutions (MOPH Licence No. 2066) offering round-the-clock virtual and in-person medical care. Patients book on-demand video consultations, in-network clinic appointments, or home doctor visits through the app, alongside pharmacy delivery, lab-at-home services, family insurance packages, and a Med Coins loyalty rewards program. The platform bundles Meta Doc (virtual clinics for practitioners), Meta Patient (a patient community), and Medi Shop into a single consumer healthcare experience delivered over iOS and Android. Surfaced as a 500 Global portfolio company and enriched in the API Evangelist network; no public developer API, OpenAPI, SDK, or documentation surface is currently published.
image: https://at-home-doc.com/assets/logos/meta-doc1.svg
layout: provider
modified: '2026-07-18'
name: At-Home-Doc
nav: Providers
network: true
overview: 'At-Home-Doc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Home Care.


  At-Home-Doc''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - qatar
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/at-home-doc/at-home-doc-2026-07-25T201519.png
security:
- kind: domain-security
  name: At-Home-Doc Domain Security
  slug: at-home-doc-domain-security
  summary_line: TLSv1.3 · HSTS
slug: at-home-doc
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Home Care
- Pharmacy
- Qatar
- Mobile App
website: https://at-home-doc.com
---
