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
  url: https://www.afilio.de/
- group: company
  title: ''
  type: About
  url: https://www.afilio.de/ueber-uns
- group: company
  title: ''
  type: Blog
  url: https://www.afilio.de/ratgeber
- group: commercial
  title: ''
  type: Pricing
  url: https://www.afilio.de/mitgliedschaft
- group: start
  title: ''
  type: SignUp
  url: https://www.afilio.de/app/forms/de-product-selector/edit/
- group: start
  title: ''
  type: Login
  url: https://www.afilio.de/app/
- group: operate
  title: ''
  type: Support
  url: https://www.afilio.de/kontakt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.afilio.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afilio.de/datenschutz
- group: other
  title: ''
  type: Imprint
  url: https://www.afilio.de/impressum
- group: agent
  href: https://artifacts.apis.io/afilio/well-known/afilio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/afilio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/afilio/well-known/afilio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/afilio-security.txt
- group: agent
  href: https://artifacts.apis.io/afilio/llms/afilio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afilio-llms.txt
- group: auth
  href: https://artifacts.apis.io/afilio/security/afilio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afilio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/afilio/security/afilio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/afilio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.afilio.de/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/afilio/terms/afilio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/afilio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/afilio/privacy/afilio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/afilio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/afilio/eligibility/afilio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/afilio-eligibility.yml
created: '2026-07-17'
description: Afilio (Afilio - Gesellschaft für Vorsorge mbH) is a Berlin-based digital provision platform ("Vorsorgeplattform") that helps German families prepare for emergencies, care situations, and death. Through a paid membership, users create legally valid advance directives (Patientenverfügung), healthcare powers of attorney (Vorsorgevollmacht), and wills (Testament), and maintain a digital inventory of documents and assets. A central emergency card gives doctors and relatives 24/7 access to critical medical and provision information, and Afilio also assists with care-level (Pflegegrad) applications and expert consultation. Over four million families use the GDPR-compliant service. Afilio is a consumer (B2C) platform and does not currently publish a public developer API; this profile captures its public product, legal, and security surface. Backed by Speedinvest.
image: https://static.afilio.de/images/afilio_brand/logo_color_v2.min.svg
layout: provider
modified: '2026-07-17'
name: Afilio
nav: Providers
network: true
overview: 'Afilio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Estate Planning, Digital Provision, and Healthcare.


  Afilio''s developer surface includes engineering blog, pricing, signup flow, support, and 15 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    base: 16.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 18.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afilio/afilio-2026-07-25T181739.png
security:
- kind: domain-security
  name: Afilio Domain Security
  slug: afilio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Afilio Vulnerability Disclosure
  slug: afilio-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: afilio
tags:
- Company
- Legal Tech
- Estate Planning
- Digital Provision
- Healthcare
- Elder Care
- Consumer
- Germany
- GDPR
- Wills
website: https://www.afilio.de/
---
