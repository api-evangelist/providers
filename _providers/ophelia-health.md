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
  type: BlogRSS
  url: https://ophelia.com/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/opheliahealth
- group: auth
  href: https://artifacts.apis.io/ophelia-health/security/ophelia-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ophelia-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ophelia.com
- group: commercial
  title: ''
  type: Pricing
  url: https://ophelia.com/insurance-and-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ophelia.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ophelia.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://ophelia.com/blog
- group: operate
  title: ''
  type: Support
  url: https://ophelia.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://my.ophelia.com/welcome
- group: start
  title: ''
  type: Login
  url: https://my.ophelia.com/welcome/signin
- group: commercial
  href: https://artifacts.apis.io/ophelia-health/terms/ophelia-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ophelia-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ophelia-health/privacy/ophelia-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ophelia-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ophelia-health/eligibility/ophelia-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ophelia-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ophelia-health/ai-preferences/ophelia-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ophelia-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ophelia-health/data-license/ophelia-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ophelia-health-data-license.yml
created: '2026-07-17'
description: Ophelia is a telehealth company providing private, evidence-based medication-assisted treatment (MAT) for opioid use disorder from home. Founded in 2019 by Zack Gray and Mattan Griffel and headquartered in New York City, Ophelia connects patients with licensed clinicians for video visits, prescribes Suboxone (buprenorphine + naloxone) sent to a local pharmacy, and provides ongoing care-team support seven days a week. The subscription service accepts most major insurance plans, including Medicaid, and is licensed to provide care across 49 states and Washington, D.C. Ophelia is a direct-to-consumer clinical service and does not publish a public developer API, SDK, or partner API program; this profile captures its public web presence and domain security posture.
image: https://cdn.prod.website-files.com/63235599a30434033ca3d1c3/6361395eee27477cec36be5e_ophelia-nav-logo.svg
layout: provider
modified: '2026-10-06'
name: Ophelia Health
nav: Providers
network: true
overview: 'Ophelia Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Opioid Use Disorder.


  Ophelia Health''s developer surface includes pricing, engineering blog, support, signup flow, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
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
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.3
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
screenshot: https://apis.io/screenshots/ophelia-health/ophelia-health-2026-08-07T190725.png
security:
- kind: domain-security
  name: Ophelia Health Domain Security
  slug: ophelia-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ophelia-health
tags:
- Company
- Health
- Healthcare
- Telehealth
- Opioid Use Disorder
- Addiction Treatment
- Mental Health
- Digital Health
- Medication-Assisted Treatment
website: https://ophelia.com
---
