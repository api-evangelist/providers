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
- group: commercial
  href: https://artifacts.apis.io/tempo-fit/plans/tempo-fit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tempo-fit-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tempo-fit/hosts/tempo-fit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tempo-fit-hosts.yml
- group: build
  href: https://artifacts.apis.io/tempo-fit/integrations/tempo-fit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tempo-fit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tempo-fit/vendors/tempo-fit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tempo-fit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tempo-fit/security/tempo-fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempo-fit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempo.fit/
- group: operate
  title: ''
  type: Support
  url: https://support.tempo.fit
- group: company
  title: ''
  type: Blog
  url: https://tempo.fit/blog
- group: company
  title: ''
  type: Newsroom
  url: https://tempo.fit/press
- group: start
  title: ''
  type: SignUp
  url: https://tempo.fit/signuptotrain
- group: start
  title: ''
  type: Login
  url: https://app.tempo.fit/
- group: commercial
  title: ''
  type: Pricing
  url: https://tempo.fit/shop
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tempo.fit/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tempo.fit/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tempo.fit/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Tempo sells consumer home-gym hardware and a training membership; tempo.fit has no developer, API or integrations pages (/developers and /integrations 404), its Freshdesk support KB returns no API articles, and no OpenAPI, GraphQL, MCP or A2A surface answered on tempo.fit, app.tempo.fit, assets.tempo.fit or support.tempo.fit.
  evidence:
  - status: 404
    url: https://tempo.fit/developers
  - status: 404
    url: https://tempo.fit/integrations
  - status: 200
    url: https://support.tempo.fit/support/search/solutions?term=api
  - status: 200
    url: https://tempo.fit/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tempo is a US connected-fitness company that sells AI-powered home gyms (Tempo Move, Tempo Studio, Tempo Core) with color-coded smart weights and 3D form tracking, paired with an on-demand personal-training membership delivered through its mobile, TV and Studio apps. It is backed by General Catalyst, Y Combinator, SoftBank Vision Fund, Norwest Venture Partners and DCM. Tempo publishes no public developer API; its only documented integrations are consumer syncs with Apple Watch and Apple Health.
image: https://www.datocms-assets.com/135987/1723905398-seo_image2-min.png
layout: provider
modified: '2026-12-24'
name: Tempo
nav: Providers
network: true
overview: 'Tempo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Connected Fitness, Home Gym, and Consumer Hardware.


  Tempo''s developer surface includes support, engineering blog, signup flow, pricing, and 11 more developer resources.'
plans:
- name: Tempo Plans Pricing
  plan_count: 1
  slug: tempo-fit-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 17.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tempo Domain Security
  slug: tempo-fit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tempo-fit
tags:
- Company
- Fitness
- Connected Fitness
- Home Gym
- Consumer Hardware
- Health
website: https://tempo.fit/
---
