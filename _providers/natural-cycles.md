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
  url: https://www.naturalcycles.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.naturalcycles.com/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.naturalcycles.com/cyclematters
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naturalcycles.com/other/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naturalcycles.com/other/legal/terms
- group: auth
  href: https://artifacts.apis.io/natural-cycles/well-known/natural-cycles-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/natural-cycles-security.txt
- group: agent
  href: https://artifacts.apis.io/natural-cycles/well-known/natural-cycles-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/natural-cycles-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.naturalcycles.com/other/legal/bug-bounty
- group: auth
  href: https://artifacts.apis.io/natural-cycles/security/natural-cycles-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/natural-cycles-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/natural-cycles/security/natural-cycles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natural-cycles-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/natural-cycles/terms/natural-cycles-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/natural-cycles-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/natural-cycles/privacy/natural-cycles-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/natural-cycles-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/natural-cycles/eligibility/natural-cycles-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/natural-cycles-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/natural-cycles/ai-preferences/natural-cycles-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/natural-cycles-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/natural-cycles/data-license/natural-cycles-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/natural-cycles-data-license.yml
created: '2026-07-17'
description: Natural Cycles is a Swedish women's-health company behind the first birth-control application cleared by the US FDA (2018) and CE-marked in Europe as a Class IIb medical device. Its subscription app uses a proprietary temperature-based algorithm to identify fertile and non-fertile days from a user's daily basal body temperature, supporting both preventing and planning pregnancy as well as cycle, ovulation, and perimenopause tracking. Temperature is captured with a paired Bluetooth basal thermometer or through consumer wearables the app integrates with — Apple Watch, Oura Ring, and the NC B1 band. Natural Cycles publishes clinical research, an educational content library (CycleMatters), an e-commerce shop for thermometers and tests, and a public bug-bounty / responsible-disclosure program, but it does not expose a public developer API, developer portal, or OpenAPI. Backed by EQT Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/natural-cycles.png
layout: provider
modified: '2026-07-20'
name: Natural Cycles
nav: Providers
network: true
overview: 'Natural Cycles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Femtech, Women''s Health, and Fertility.


  Natural Cycles'' developer surface includes engineering blog and 14 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.66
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/natural-cycles/natural-cycles-2026-08-07T184708.png
security:
- kind: domain-security
  name: Natural Cycles Domain Security
  slug: natural-cycles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Natural Cycles Vulnerability Disclosure
  slug: natural-cycles-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: natural-cycles
tags:
- Company
- Health Tech
- Femtech
- Women's Health
- Fertility
- Birth Control
- Cycle Tracking
- Wearables
- Digital Health
- Medical Devices
- Sweden
website: https://www.naturalcycles.com/
---
