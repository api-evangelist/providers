---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ruuf/plans/ruuf-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ruuf-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ruuf/llms/ruuf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ruuf-llms.txt
- group: other
  href: https://artifacts.apis.io/ruuf/hosts/ruuf-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ruuf-hosts.yml
- group: build
  href: https://artifacts.apis.io/ruuf/integrations/ruuf-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ruuf-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ruuf/vendors/ruuf-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ruuf-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ruuf.cl
- group: company
  title: ''
  type: Blog
  url: https://ruuf.cl/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ruuf.cl/precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ruuf.cl/terminos-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ruuf.cl/politica-privacidad
- group: operate
  title: ''
  type: Support
  url: https://ruuf.cl/contacto
- group: operate
  title: ''
  type: FAQ
  url: https://ruuf.cl/preguntas-frecuentes
- group: start
  title: ''
  type: SignUp
  url: https://get.ruuf.cl/onboarding
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ruufsolar/
- group: auth
  href: https://artifacts.apis.io/ruuf/security/ruuf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ruuf-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ruuf.cl/politica-privacidad
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ruuf.cl/politica-privacidad
coverage:
  checked: '2026-12-23'
  detail: RUUF is a residential solar installer whose site (ruuf.cl, its own llms.txt, get.ruuf.cl quote app and partners.ruuf.cl installer portal) documents no developer program, API reference or published contract; api.ruuf.cl answers only a backend health string and was not exercised because RUUF does not document it.
  evidence:
  - status: 200
    url: https://ruuf.cl/llms.txt
  - status: 200
    url: https://ruuf.cl/tecnologia/ruuf-app
  - status: 200
    url: https://api.ruuf.cl/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: RUUF (RUUF SpA) is a Chilean residential solar company backed by Y Combinator (W23) that designs, finances and installs rooftop solar panel, battery and EV charger systems for homes across Chile. It offers automatic online quotes built from satellite imagery of the roof (get.ruuf.cl), financing in installments, SEC-certified installation and full Net Billing (Ley 21.118) paperwork, plus an installer partner platform (partners.ruuf.cl). RUUF publishes no public developer API or API documentation.
image: https://framerusercontent.com/images/5POGitSZ903gMI5vKEhYPeq0Fs.png
layout: provider
modified: '2026-12-23'
name: RUUF
nav: Providers
network: true
overview: 'RUUF is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar Energy, Renewable Energy, Residential Solar, and Chile.


  RUUF''s developer surface includes engineering blog, pricing, support, FAQ, signup flow, and 12 more developer resources.'
plans:
- name: RUUF Plans Pricing
  plan_count: 7
  slug: ruuf-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 13.2
      score: 14.4
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RUUF Domain Security
  slug: ruuf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ruuf
tags:
- Company
- Solar Energy
- Renewable Energy
- Residential Solar
- Chile
- Energy
- Y Combinator
website: https://ruuf.cl
---
