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
  url: https://blog.lalilo.com/feed/
- group: company
  title: ''
  type: Website
  url: https://lalilo.com/
- group: start
  title: ''
  type: Login
  url: https://app.lalilo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lalilo.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help2.renaissance.com/lalilo-en
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/lalilo/en/collections/739287-fr-foire-aux-questions
- group: company
  title: ''
  type: Blog
  url: https://blog.lalilo.com/presse/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lalalilo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.renaissance.com/R68618
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.renaissance.com/privacy/
- group: build
  href: https://artifacts.apis.io/lalilo/packages/lalilo-packages.yml
  title: ''
  type: Packages
  url: packages/lalilo-packages.yml
- group: agent
  href: https://artifacts.apis.io/lalilo/llms/lalilo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lalilo-llms.txt
- group: auth
  href: https://artifacts.apis.io/lalilo/security/lalilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lalilo-domain-security.yml
created: '2026-07-17'
description: 'Lalilo is an adaptive reading and literacy web application for primary-school classrooms, founded in Paris in 2016 and acquired by Renaissance (Wisconsin Rapids, USA) in 2021. It delivers roughly 90,000 interactive phonics, fluency and comprehension exercises that adapt in real time to each student, uses speech recognition to assess oral reading aloud, and gives teachers a dashboard for tracking progress and running differentiated small-group instruction. It is used by around 40,000 teachers and 400,000 students a year in France across cycles 2 and 3, with explicit support for DYS, allophone, ULIS, SEGPA and IME learners. Lalilo publishes no public API, developer portal or API documentation: the product is consumed through the teacher and student web applications at app.lalilo.com, and integration or rostering questions are handled through Renaissance support rather than a self-serve developer program.'
image: https://www.lalilo.com/_assets/v11/485604b61b151af7f5d48f6f1ad7eff4dd906228.png
layout: provider
modified: '2026-10-06'
name: Lalilo
nav: Providers
network: true
overview: 'Lalilo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Education, EdTech, and Literacy.


  Lalilo''s developer surface includes pricing, support, engineering blog, and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 18.4
      score: 13.0
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 8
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lalilo/lalilo-2026-07-25T224440.png
security:
- kind: domain-security
  name: Lalilo Domain Security
  slug: lalilo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lalilo
tags:
- Company
- Applicative Saas
- Education
- EdTech
- Literacy
- Reading
- K-12
- Adaptive Learning
- Speech Recognition
- France
website: https://lalilo.com/
---
