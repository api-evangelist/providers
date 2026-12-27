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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tumomento-com/llms/tumomento-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tumomento-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tumomento-com/hosts/tumomento-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tumomento-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tumomento-com/security/tumomento-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tumomento-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tumomento.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tumomento.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.tumomento.com/perfil/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tumomento.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tumomento.com/aviso-de-privacidad
- group: operate
  title: ''
  type: Support
  url: https://www.tumomento.com/preguntas-frecuentes
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tumomento.com/aviso-de-privacidad
coverage:
  checked: '2026-12-24'
  detail: Momento Seguros is a consumer auto insurer whose site, llms.txt and sitemap list only insurance products, guides and a quote flow; portal.tumomento.com is an insurance customer portal shell and api.tumomento.com answers 404 at its root, with no published API docs or contract.
  evidence:
  - status: 200
    url: https://www.tumomento.com/
  - status: 200
    url: https://www.tumomento.com/llms.txt
  - status: 200
    url: https://portal.tumomento.com/
  - status: 404
    url: https://api.tumomento.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Momento Seguros, S.A. de C.V. is a Mexican digital auto insurer regulated by the CNSF, founded in Mexico City in 2021 and backed by Y Combinator. It issues and pays its own auto, motorcycle, pickup and commercial-use policies, including Uso Chofer APP coverage for Uber and DiDi drivers and delivery riders, with quoting and purchase fully online and policy management through its web and mobile apps. It publishes no public developer API.
image: https://site-assets.plasmic.app/486a84dab28c01e8a19faabe1368d2c2.png
layout: provider
modified: '2026-12-24'
name: Momento Seguros
nav: Providers
network: true
overview: 'Momento Seguros is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Auto Insurance, Insurtech, and Mexico.


  Momento Seguros'' developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: Momento Seguros Plans Pricing
  plan_count: 0
  slug: tumomento-com-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 16.6
      score: 12.0
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Momento Seguros Domain Security
  slug: tumomento-com-domain-security
  summary_line: TLSv1.2 · DMARC
slug: tumomento-com
tags:
- Company
- Insurance
- Auto Insurance
- Insurtech
- Mexico
- Motorcycle Insurance
website: https://www.tumomento.com/
---
