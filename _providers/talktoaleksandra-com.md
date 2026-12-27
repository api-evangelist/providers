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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Aleksandra Safronova's online consultation services.
  name: Talk to Aleksandra API
  slug: talk-to-aleksandra-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/talktoaleksandra-com/security/talktoaleksandra-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/talktoaleksandra-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/talktoaleksandra-com/llms/talktoaleksandra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talktoaleksandra-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/talktoaleksandra-com/well-known/talktoaleksandra-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/talktoaleksandra-com-security.txt
- group: agent
  href: https://artifacts.apis.io/talktoaleksandra-com/well-known/talktoaleksandra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talktoaleksandra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/talktoaleksandra-com/hosts/talktoaleksandra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talktoaleksandra-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/talktoaleksandra-com/vendors/talktoaleksandra-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talktoaleksandra-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/talktoaleksandra-com/security/talktoaleksandra-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/talktoaleksandra-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/talktoaleksandra-com/security/talktoaleksandra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talktoaleksandra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talktoaleksandra.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talktoaleksandra.com/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://talktoaleksandra.com/offer/
- group: commercial
  title: ''
  type: Pricing
  url: https://talktoaleksandra.com/offer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://talktoaleksandra.com/privacy/
coverage:
  checked: '2026-11-26'
  detail: The provider's site lists an API reference page (https://talktoaleksandra.com/api) which returns 404 and no OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 404
    url: https://talktoaleksandra.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Александра Сафронова – русскоязычный психолог‑консультант, живущая в Нидерландах и предоставляющая онлайн‑консультации на русском языке для клиентов из Европы, Израиля и США. Она помогает справиться с тревогой, адаптацией после переезда, отношениями и самооценкой, предлагая 50‑минутные сеансы за 35 €. На сайте представлены её дипломы, сертификаты, условия работы и возможность записаться через онлайн‑календарь.
image: https://talktoaleksandra.com/og/default.jpg
layout: provider
modified: '2026-11-26'
name: Александра Сафронова
nav: Providers
network: true
overview: 'Александра Сафронова is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Psychology, Online Consultation, Russian, Netherlands, and Mental Health.


  Александра Сафронова''s developer surface includes getting-started guide, pricing, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 12.1
      score: 13.7
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Александра Сафронова Domain Security
  slug: talktoaleksandra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Александра Сафронова Vulnerability Disclosure
  slug: talktoaleksandra-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: talktoaleksandra-com
tags:
- Psychology
- Online Consultation
- Russian
- Netherlands
- Mental Health
- Company
website: https://talktoaleksandra.com/
---
