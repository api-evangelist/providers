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
  href: https://artifacts.apis.io/inkblot-therapy/security/inkblot-therapy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkblot-therapy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkblottherapy.com/
- group: company
  title: ''
  type: About
  url: https://inkblottherapy.com/about
- group: company
  title: ''
  type: Blog
  url: https://inkblottherapy.com/blog
- group: operate
  title: ''
  type: Support
  url: https://inkblot.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://registration.inkblottherapy.com/
- group: start
  title: ''
  type: Login
  url: https://app.inkblottherapy.com/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inkblottherapy.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inkblottherapy.com/conditions
created: '2026-07-17'
description: Inkblot Therapy is a Canadian digital mental health platform, part of GreenShield, that delivers secure virtual therapy and counselling online. It matches individuals to licensed counsellors, social workers, psychotherapists, and psychologists using a clinically designed questionnaire, and delivers confidential video sessions. Inkblot serves individuals directly, employers and organizations through Employee Assistance Programs (EAP) and mental health benefits, and practitioners who provide care on the platform. The company operates consumer and business web applications (app.inkblottherapy.com, business.inkblottherapy.com) but does not publish a public developer program, API documentation, SDKs, or an OpenAPI description. This profile was surfaced as a Techstars portfolio company and added to the API Evangelist network as a lead; enrichment reflects the public web and DNS/security surface only.
image: https://inkblottherapy.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: Inkblot Therapy
nav: Providers
network: true
overview: 'Inkblot Therapy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Healthcare, Telehealth, and Therapy.


  Inkblot Therapy''s developer surface includes engineering blog, support, signup flow, and 6 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.04
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inkblot-therapy/inkblot-therapy-2026-07-25T222441.png
security:
- kind: domain-security
  name: Inkblot Therapy Domain Security
  slug: inkblot-therapy-domain-security
  summary_line: DMARC
slug: inkblot-therapy
tags:
- Company
- Mental Health
- Healthcare
- Telehealth
- Therapy
- Digital Health
- Employee Assistance Program
- Wellness
website: https://inkblottherapy.com/
---
