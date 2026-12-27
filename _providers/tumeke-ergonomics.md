---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: commercial
  href: https://artifacts.apis.io/tumeke-ergonomics/plans/tumeke-ergonomics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tumeke-ergonomics-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tumeke-ergonomics/lifecycle/tumeke-ergonomics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tumeke-ergonomics-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tumeke-ergonomics/llms/tumeke-ergonomics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tumeke-ergonomics-llms.txt
- group: other
  href: https://artifacts.apis.io/tumeke-ergonomics/hosts/tumeke-ergonomics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tumeke-ergonomics-hosts.yml
- group: other
  href: https://artifacts.apis.io/tumeke-ergonomics/vendors/tumeke-ergonomics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tumeke-ergonomics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tumeke-ergonomics/security/tumeke-ergonomics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tumeke-ergonomics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tumeke.io
- group: company
  title: ''
  type: About
  url: https://www.tumeke.io/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tumeke.io/product/packages
- group: start
  title: ''
  type: SignUp
  url: https://www.tumeke.io/free-trial-request
- group: other
  title: ''
  type: SignIn
  url: https://app.tumeke.io/
- group: operate
  title: ''
  type: Support
  url: https://www.tumeke.io/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.tumeke.io/updates
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tumeke.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.tumeke.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tumeke.io/terms-of-service-privacy-policy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tumeke.io/terms-of-service-privacy-policy
coverage:
  checked: '2026-12-25'
  detail: TuMeke is sold as a closed B2B SaaS (free-trial-request / request-demo gated by sales); the company publishes no developer portal, no API reference, no integrations page, and no docs host — /developer, /developers, /api, /docs and /integrations on www.tumeke.io all 404, api./docs./developer./developers.tumeke.io do not resolve, and the 4,268-line sitemap contains no developer URLs.
  evidence:
  - status: 404
    url: https://www.tumeke.io/developer
  - status: 404
    url: https://www.tumeke.io/developers
  - status: 404
    url: https://www.tumeke.io/api
  - status: 404
    url: https://www.tumeke.io/docs
  - status: 404
    url: https://www.tumeke.io/integrations
  - status: 200
    url: https://www.tumeke.io/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TuMeke Ergonomics (TuMeke, Inc.) is an AI-powered workplace safety platform that uses computer vision to deliver automated 3D ergonomic risk assessments across industries including airlines, manufacturing, food and beverage, automotive, chemical, warehouse and logistics, and insurance. Founded in 2019 and based in San Mateo, California, TuMeke helps safety professionals identify and reduce the risk of musculoskeletal disorders (MSDs) through on-the-spot coaching guidance, AI-driven recommendations, PDF reports, and executive dashboards — no wearables or specialized equipment required.
image: https://cdn.prod.website-files.com/63db9c753969af6272747b95/6a2b25b0d9af51f8698b3ec6_Home.png
layout: provider
modified: '2026-12-25'
name: TuMeke Ergonomics
nav: Providers
network: true
overview: 'TuMeke Ergonomics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ergonomics, Workplace Safety, Computer Vision, Artificial Intelligence, and Risk Assessment.


  TuMeke Ergonomics'' developer surface includes pricing, signup flow, support, engineering blog, and 13 more developer resources.'
plans:
- name: TuMeke Ergonomics Plans Pricing
  plan_count: 2
  slug: tumeke-ergonomics-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 19.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TuMeke Ergonomics Domain Security
  slug: tumeke-ergonomics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tumeke-ergonomics
tags:
- Ergonomics
- Workplace Safety
- Computer Vision
- Artificial Intelligence
- Risk Assessment
- Occupational Health
- EHS
- Musculoskeletal Disorders
website: https://tumeke.io
---
