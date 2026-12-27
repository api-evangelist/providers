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
  url: https://www.koala.health/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.koala.health/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://www.koala.health/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.koala.health/support
- group: company
  title: ''
  type: Blog
  url: https://www.koala.health/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.koala.health/sign-in
- group: start
  title: ''
  type: Login
  url: https://www.koala.health/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.koala.health/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.koala.health/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.koala.health/state-notices
- group: design
  href: https://artifacts.apis.io/koala-health/conformance/koala-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/koala-health-conformance.yml
- group: company
  title: ''
  type: Press
  url: https://www.koala.health/press
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/koalahealth
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/koala-health
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/koala-health/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/KoalaHealth
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/koala_health/?hl=en
- group: agent
  href: https://artifacts.apis.io/koala-health/llms/koala-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koala-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/koala-health/security/koala-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koala-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/koala-health/terms/koala-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/koala-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/koala-health/privacy/koala-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/koala-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/koala-health/eligibility/koala-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/koala-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/koala-health/ai-preferences/koala-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/koala-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/koala-health/data-license/koala-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/koala-health-data-license.yml
created: '2026-07-17'
description: Koala Health is a digital pet pharmacy headquartered in Boston, Massachusetts that dispenses prescription medications, vitamins, supplements and veterinary diets for dogs and cats direct to pet parents, with an emphasis on chronic-condition medication management. Orders are packaged into date- and time-sorted pouches, refilled automatically, and prescriptions are fetched and verified directly with the pet parent's veterinarian. Koala also runs KoalaVet, a clinic-facing platform that integrates with veterinary PIMS (practice information management systems) to sync client and patient records two-way, let clinic teams review, approve and submit prescriptions in a few clicks, and operate a branded managed online pharmacy for the practice. The company is a licensed non-resident pharmacy across US states, is LegitScript certified and .pharmacy (NABP) verified. Koala Health publishes no public developer API, developer portal or API documentation as of this profile; api.koala.health
  resolves to an internal Rails/Heroku administrative application behind sign-in.
image: https://www.koala.health/images/og-image.jpg
layout: provider
modified: '2026-07-19'
name: Koala Health
nav: Providers
network: true
overview: 'Koala Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Health, Veterinary, Pharmacy, and Healthcare.


  Koala Health''s developer surface includes getting-started guide, support, engineering blog, signup flow, and 20 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.62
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/koala-health/koala-health-2026-07-25T224026.png
security:
- kind: domain-security
  name: Koala Health Domain Security
  slug: koala-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: koala-health
tags:
- Company
- Pet Health
- Veterinary
- Pharmacy
- Healthcare
- E-Commerce
- Prescriptions
- Animal Health
- Direct to Consumer
website: https://www.koala.health/
---
