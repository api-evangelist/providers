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
  url: https://clify.co.kr
- group: company
  title: ''
  type: Blog
  url: https://blog.naver.com/clify_official
- group: operate
  title: ''
  type: Support
  url: mailto:support@clify.co.kr
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clify.co.kr/?mode=privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clify.co.kr/?mode=policy
- group: start
  title: ''
  type: SignUp
  url: https://clify.co.kr/site_join
- group: start
  title: ''
  type: Login
  url: https://clify.co.kr/login
- group: auth
  title: ''
  type: Compliance
  url: https://clify.co.kr
- group: design
  href: https://artifacts.apis.io/simpatico-project/conformance/simpatico-project-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpatico-project-conformance.yml
- group: auth
  href: https://artifacts.apis.io/simpatico-project/security/simpatico-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpatico-project-domain-security.yml
- group: other
  href: https://artifacts.apis.io/simpatico-project/compliance/simpatico-project-compliance.yml
  title: ''
  type: Attestations
  url: compliance/simpatico-project-compliance.yml
created: '2026-07-17'
description: Simpatico Project (유쾌한프로젝트, Yukwaehan Project Co., Ltd.) is a Korean B2B mental-wellness startup, backed by 500 Global, whose product Clify (클라이피, "Climb & Clarify") is an AI-based integrated mental-care and Employee Assistance Program (EAP) solution for individuals and companies. Clify uses a patented multimodal algorithm to fuse Face & Voice biosignals — blood-flow changes, micro-expressions and voice characteristics — into a roughly one-minute mental-state diagnosis (stress, anxiety, depression, burnout) that it claims exceeds 90% accuracy, and rolls the results up into an organization insight dashboard for HR (company-wide mental trends, high/low-risk teams, usage). Personal mental data is processed on-device and de-identified so it is never shared with the employer, and the company states it holds ISO 27001. Product surfaces include FAV (the Face & Voice AI diagnosis engine), an EAP counseling center, and the Clify organization-insight analytics. The public presence (clify.co.kr,
  an imweb-built marketing and account site) exposes no developer API, OpenAPI, SDK, or webhook surface at this time.
image: https://cdn.imweb.me/upload/S202504245c4b216b6d4e9/85766776b19c7.png
layout: provider
modified: '2026-07-21'
name: Simpatico Project
nav: Providers
network: true
overview: 'Simpatico Project is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Wellness, Employee Assistance Program, and EAP.


  Simpatico Project''s developer surface includes engineering blog, support, signup flow, and 8 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 12.1
      score: 13.5
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 33.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 15.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simpatico-project/simpatico-project-2026-09-02T155530.png
security:
- kind: domain-security
  name: Simpatico Project Domain Security
  slug: simpatico-project-domain-security
  summary_line: TLSv1.3 · DMARC
slug: simpatico-project
tags:
- Company
- Mental Health
- Wellness
- Employee Assistance Program
- EAP
- Human Resources
- Artificial Intelligence
- Digital Health
- South Korea
website: https://clify.co.kr
---
