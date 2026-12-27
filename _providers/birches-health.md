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
  type: Blog
  url: https://bircheshealth.com/press
- group: auth
  href: https://artifacts.apis.io/birches-health/security/birches-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/birches-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bircheshealth.com/
- group: company
  title: ''
  type: About
  url: https://bircheshealth.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bircheshealth.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bircheshealth.com/termsandconditions
- group: commercial
  title: ''
  type: Pricing
  url: https://bircheshealth.com/insurance-coverage-for-gambling-addiction-and-pricing
- group: operate
  title: ''
  type: Support
  url: https://bircheshealth.com/faq
- group: start
  title: ''
  type: SignUp
  url: https://intake.bircheshealth.com/
- group: start
  title: ''
  type: Login
  url: https://engagement.bircheshealth.com
- group: commercial
  href: https://artifacts.apis.io/birches-health/terms/birches-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/birches-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/birches-health/privacy/birches-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/birches-health-privacy-policy.yml
created: '2026-07-17'
description: Birches Health is a fully virtual behavioral addiction treatment provider specializing in gambling disorder and related compulsive behaviors such as sports betting, day trading, video gaming, and pornography. Founded in 2023 and headquartered in Phoenix, Arizona, the company delivers confidential online care from licensed gambling counselors, peer mentors, financial coaches, and group therapy across all 50 states. Birches Health partners with 18+ state governments that have legalized sports betting and 100+ national insurance plans (including UnitedHealthcare, Cigna, Aetna, and Blue Cross Blue Shield) so most clients pay $0-25 per session, with a core program completed in about 12 weeks. The company has raised approximately $20M from AlleyCorp, General Catalyst, and Will Ventures. Birches Health does not currently publish a public developer API, portal, or specification; this profile captures its identity and public web surface.
image: https://framerusercontent.com/assets/t8EsDTzp3DjAYcpjAxrhpHrAOo.jpg
layout: provider
modified: '2026-10-06'
name: Birches Health
nav: Providers
network: true
overview: 'Birches Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Behavioral Health, Telehealth, and Mental Health.


  Birches Health''s developer surface includes engineering blog, pricing, support, signup flow, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.38
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.4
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
screenshot: https://apis.io/screenshots/birches-health/birches-health-2026-07-25T203110.png
security:
- kind: domain-security
  name: Birches Health Domain Security
  slug: birches-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: birches-health
tags:
- Company
- Healthcare
- Behavioral Health
- Telehealth
- Mental Health
- Addiction Treatment
- Gambling
- Digital Health
website: https://bircheshealth.com/
---
