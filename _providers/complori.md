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
  href: https://artifacts.apis.io/complori/security/complori-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complori-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://complori.com
- group: commercial
  title: ''
  type: Pricing
  url: https://complori.com/preise
- group: start
  title: ''
  type: SignUp
  url: https://app.complori.com/probestunde
- group: operate
  title: ''
  type: Support
  url: https://faq.complori.com/knowledge
- group: company
  title: ''
  type: Blog
  url: https://complori.com/magazin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.complori.com/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.complori.com/datenschutz/
- group: commercial
  href: https://artifacts.apis.io/complori/terms/complori-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complori-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complori/privacy/complori-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complori-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complori/eligibility/complori-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complori-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/complori/data-license/complori-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complori-data-license.yml
created: '2026-07-17'
description: Complori is a Berlin, Germany based online education company that teaches children and young people to code through live, small-group video classes led by qualified coaches in a protected digital space. Its programs span programming with Minecraft, Python, JavaScript game development, app development, and financial literacy, backed by a learning platform with challenges and exercises, a mobile learning app, completion certificates, flexible family-friendly scheduling, and holiday camps. Complori operates a B2C consumer education service (with parents as the decision-makers) rather than a developer-facing API product, and runs an education scholarship program to broaden access across socioeconomic backgrounds. Backed by Speedinvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/complori.png
layout: provider
modified: '2026-07-18'
name: Complori
nav: Providers
network: true
overview: 'Complori is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Coding.


  Complori''s developer surface includes pricing, signup flow, support, engineering blog, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complori/complori-2026-07-25T210156.png
security:
- kind: domain-security
  name: Complori Domain Security
  slug: complori-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: complori
tags:
- Company
- Education
- EdTech
- E-Learning
- Coding
- Programming
- Kids
- Germany
website: https://complori.com
---
