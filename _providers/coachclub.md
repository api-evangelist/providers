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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/coachclub/security/coachclub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coachclub-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coachclub/llms/coachclub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coachclub-llms.txt
- group: commercial
  href: https://artifacts.apis.io/coachclub/plans/coachclub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coachclub-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://coachclub.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://coachclub.com/nos-abonnements-cours-de-sport/
- group: company
  title: ''
  type: Blog
  url: https://coachclub.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://coachclub.com/feed/
- group: operate
  title: ''
  type: FAQ
  url: https://coachclub.com/faq/
- group: operate
  title: ''
  type: Support
  url: https://coachclub.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coachclub.com/conditions-generales-de-vente-cgv/
- group: start
  title: ''
  type: Login
  url: https://mon.coachclub.com/login
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/coachclubbymoveyourfit
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/coachclubbymoveyourfit/
- group: commercial
  href: https://artifacts.apis.io/coachclub/terms/coachclub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coachclub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coachclub/eligibility/coachclub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coachclub-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coachclub/data-license/coachclub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coachclub-data-license.yml
coverage:
  checked: '2026-08-17'
  detail: CoachClub ships a consumer fitness-video subscription and nothing else — the member application at mon.coachclub.com is a hosted Kajabi tenant (CNAME endpoint.mykajabi.com) that 404s every spec and .well-known path, and the only host named api.coachclub.com is a bare nginx catch-all on EC2 that answers 200 with a zero-byte body for every path, including a nonsense control path, so it serves no contract at all.
  evidence:
  - status: 404
    url: https://coachclub.com/openapi.json
  - status: 404
    url: https://coachclub.com/.well-known/agent-card.json
  - status: 404
    url: https://mon.coachclub.com/openapi.json
  - status: 200
    url: https://api.coachclub.com/zzz-nonsense-abc
  - status: 200
    url: https://coachclub.com/llms.txt
  - status: 503
    url: https://signup.coachclub.com/
  reason: no-developer-program
  state: none
created: '2026-08-17'
description: 'CoachClub — branded "CoachClub by Move Your Fit" — is a French direct-to-consumer online sport and wellness coaching service founded in 2010 in France by Leslie Vartabedian and backed by Serena. Subscribers answer a questionnaire covering goals, physical ability, health and availability, and receive a tailored training and nutrition programme drawn from a library of more than 1,100 on-demand coaching videos spanning over 30 disciplines — fitness, musculation, yoga, danse, cardio boxe, pilates, stretching, bien-être and prénatal/postnatal — graded across three difficulty levels and paired with twelve weeks of healthy recipes, accessible 24/7 from computer, tablet, smartphone or television. The public marketing site runs on WordPress and the member application is a hosted Kajabi tenant at mon.coachclub.com. CoachClub sells an end-user subscription only: it publishes no public API, SDK, webhook catalog, developer portal or machine-readable specification.'
image: https://coachclub.com/wp-content/uploads/2025/02/logo-coachclub-2025.webp
layout: provider
modified: '2026-08-17'
name: CoachClub
nav: Providers
network: true
overview: 'CoachClub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Health and Wellness, and Online Coaching.


  CoachClub''s developer surface includes pricing, engineering blog, FAQ, support, and 12 more developer resources.'
plans:
- name: CoachClub Plans Pricing
  plan_count: 3
  slug: coachclub-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coachclub/coachclub-2026-09-02T145116.png
security:
- kind: domain-security
  name: CoachClub Domain Security
  slug: coachclub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coachclub
tags:
- Company
- Consumer
- Fitness
- Health and Wellness
- Online Coaching
- Video Streaming
- Subscription
- Nutrition
- France
website: https://coachclub.com/
---
