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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://networth.mx
- group: company
  title: ''
  type: Blog
  url: https://networth.mx/blog
- group: operate
  title: ''
  type: Support
  url: https://networth.mx/preguntas-frecuentes/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://networth.mx/aviso-de-privacidad
- group: start
  title: ''
  type: Login
  url: https://api.networth.mx/public/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/net-worth-consulting-m%C3%A9xico/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UC9uDBo5D7JzuXG5wO2Pfhow
- group: agent
  href: https://artifacts.apis.io/net-worth/llms/net-worth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/net-worth-llms.txt
- group: auth
  href: https://artifacts.apis.io/net-worth/security/net-worth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/net-worth-domain-security.yml
- group: other
  href: https://artifacts.apis.io/net-worth/privacy/net-worth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/net-worth-privacy-policy.yml
created: '2026-07-17'
description: netWorth (networth.mx) is a Mexico City fintech founded in 2016 and a 500 Startups (500 Global) Batch 10 company that helps individuals plan and manage retirement in Mexico. It specializes in Planes Personales de Retiro (PPR) and long-term savings and investment plans, combining human financial advisors (asesores) with digital tools such as retirement calculators and simulators, and commercializes plans backed by insurers and financial institutions such as Allianz and Skandia (Optimaxx Plus). The consumer product surfaces are a Webflow marketing site plus a client app at retiro.networth.mx and an authenticated portal at api.networth.mx; there is no public developer API, OpenAPI specification, or SDK program at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/net-worth.png
layout: provider
modified: '2026-07-20'
name: Net Worth
nav: Providers
network: true
overview: 'Net Worth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Retirement, Financial Planning, and Wealth Management.


  Net Worth''s developer surface includes engineering blog, support, YouTube channel, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 10.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/net-worth/net-worth-2026-08-07T184923.png
security:
- kind: domain-security
  name: Net Worth Domain Security
  slug: net-worth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: net-worth
tags:
- Company
- Fintech
- Retirement
- Financial Planning
- Wealth Management
- Insurance
- Mexico
- Investment
website: https://networth.mx
---
