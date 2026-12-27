---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SMS Center HTTP API for sending and receiving SMS, EMS, binary SMS, email2sms, HLR, MMS, Voice, email newsletters and more.
  name: SMSC API
  slug: main
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/smsc/hosts/smsc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smsc-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.smsc.ru/
- group: auth
  href: https://artifacts.apis.io/smsc/security/smsc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smsc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://smsc.ru/
coverage:
  checked: '2026-10-28'
  detail: The API documentation at https://smsc.ru/api/ is public HTML with example endpoints but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other spec.
  evidence:
  - status: 200
    url: https://smsc.ru/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: SMS Центр – сервис для отправки и приема SMS‑сообщений, EMS и бинарные SMS, E‑mail2sms, HLR, MMS, Voice, E‑mail рассылки и другое. Гарантированная доставка сообщений по всему миру, удобные тарифы и API‑интеграция.
image: https://smsc.ru/im/new/smsc_logo.png
layout: provider
modified: '2026-10-28'
name: SMSC.ru
nav: Providers
network: true
overview: 'SMSC.ru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SMS, Messaging, Telecommunications, and Russia.


  SMSC.ru''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 0
  name: SMSC.ru Rate Limits
  slug: smsc-rate-limits
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 6.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.1
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/smsc/smsc-2026-11-03T143357.png
security:
- kind: authentication
  name: SMSC.ru Authentication
  slug: smsc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SMSC.ru Domain Security
  slug: smsc-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: smsc
tags:
- SMS
- Messaging
- Telecommunications
- Russia
website: https://smsc.ru/
---
