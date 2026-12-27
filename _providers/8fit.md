---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://8fit.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.withings.com/en-us — a different registrable domain (8fit.com -> withings.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/8fit/security/8fit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/8fit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/8fit/security/8fit-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/8fit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/8fit/security/8fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/8fit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/8fit/well-known/8fit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/8fit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/8fit/well-known/8fit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/8fit-security.txt
- group: company
  title: ''
  type: Website
  url: https://8fit.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://8fit.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://8fit.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://8fit.com/articles/
- group: start
  title: ''
  type: SignUp
  url: https://8fit.com/signup/
- group: start
  title: ''
  type: Login
  url: https://8fit.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://8fit.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://8fit.com/privacy/
created: '2026-07-17'
description: 8fit is a consumer health and fitness application offering personalized home workout programs (HIIT, boxing, Pilates, yoga, and meditation), custom healthy meal and nutrition plans, and holistic wellness guidance built around sustainable habit-building rather than quick fixes. Founded in Berlin and surfaced in the API Evangelist network as a portfolio company of Creandum, 8fit reached more than 40 million downloads before being acquired by Withings (a Gilde Healthcare portfolio company) in February 2022. Withings announced the discontinuation of the standalone 8fit app effective June 26, 2026, folding its nutrition and activity content into the Withings app and Withings+ service. 8fit is a mobile/web consumer app and does not publish a public developer API; this profile captures its public web, security, and identity surface.
image: https://images.ctfassets.net/90pc6zknij8o/QKISIkVdSR3h8d2wmF2tc/62dc9226c81562cffdd0a4418fe69904/web_link_image.png
layout: provider
modified: '2026-07-17'
name: 8fit
nav: Providers
network: true
overview: '8fit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Health, and Wellness.


  8fit''s developer surface includes support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 12.1
      score: 11.6
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/8fit/8fit-2026-07-25T181241.png
security:
- kind: domain-security
  name: 8fit Domain Security
  slug: 8fit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 8fit Vulnerability Disclosure
  slug: 8fit-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 8fit
tags:
- Company
- Consumer
- Fitness
- Health
- Wellness
- Nutrition
- Mobile App
website: https://8fit.com/
---
