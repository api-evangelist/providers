---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Acely offers an online SAT/ACT test preparation platform with various pricing plans.
  name: Acely API
  slug: acely-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/acely/plans/acely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acely-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/acely/well-known/acely-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/acely-help-security.txt
- group: agent
  href: https://artifacts.apis.io/acely/well-known/acely-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acely-well-known.yml
- group: other
  href: https://artifacts.apis.io/acely/hosts/acely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acely-hosts.yml
- group: other
  href: https://artifacts.apis.io/acely/vendors/acely-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acely-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.acely.com/en/
- group: start
  title: ''
  type: SignUp
  url: https://acely.com/sign-up
- group: company
  title: ''
  type: Newsroom
  url: https://acely.com/press
- group: docs
  title: ''
  type: Documentation
  url: https://help.acely.com/
- group: auth
  href: https://artifacts.apis.io/acely/security/acely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acely.com
- group: commercial
  title: ''
  type: Pricing
  url: https://acely.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://acely.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acely.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acely.com/terms
coverage:
  detail: Acely's website provides pricing and product info but no machine‑readable API specification was found despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://acely.com/openapi.json
  - status: 404
    url: https://api.acely.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Acely provides personalized SAT and ACT test preparation through an online platform that offers free practice tests, diagnostic assessments, and customized study plans. Users can access bite‑size lessons, track progress, and receive AI‑driven tutoring to improve scores. The service emphasizes flexibility, affordability, and a data‑backed approach to help students achieve higher results on standardized exams.
image: https://acely.com/images/logo_splash.webp
layout: provider
modified: '2026-12-06'
name: Acely
nav: Providers
network: true
overview: 'Acely is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Test Prep, SAT, ACT, and E-Learning.


  Acely''s developer surface includes support, signup flow, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Acely Plans Pricing
  plan_count: 3
  slug: acely-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 23.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 23.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acely/acely-2026-12-08T090907.png
security:
- kind: domain-security
  name: Acely Domain Security
  slug: acely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acely
tags:
- Education
- Test Prep
- SAT
- ACT
- E-Learning
- Company
website: https://acely.com
---
