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
    event_surface_described: documented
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public tracking API for Correios and Total Express shipments, offering free trial, webhook notifications and e‑commerce integrations.
  name: Seurastreio API
  slug: seurastreio-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/seurastreio-com-br/llms/seurastreio-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seurastreio-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/seurastreio-com-br/well-known/seurastreio-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seurastreio-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/seurastreio-com-br/hosts/seurastreio-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seurastreio-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/seurastreio-com-br/vendors/seurastreio-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seurastreio-com-br-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://seurastreio.com.br/api-docs/webhooks
- group: start
  title: ''
  type: SignUp
  url: https://seurastreio.com.br/signup
- group: auth
  href: https://artifacts.apis.io/seurastreio-com-br/security/seurastreio-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seurastreio-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seurastreio.com.br/
coverage:
  checked: '2026-11-24'
  detail: The API documentation page returns a JavaScript‑rendered HTML shell without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://seurastreio.com.br/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Seu Rastreio provides a public tracking service for Correios and Total Express shipments, offering a free 7‑day trial API, webhook notifications, reverse logistics, and WhatsApp integration for e‑commerce businesses. The platform includes a dashboard for order management, supports API keys, and offers paid plans with transparent quotas.
image: https://seurastreio.com.br/opengraph-image?77a33b5f93a919d8
layout: provider
modified: '2026-11-24'
name: Seu Rastreio
nav: Providers
network: true
overview: 'Seu Rastreio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tracking, E-Commerce, Logistics, and Brazil.


  Seu Rastreio''s developer surface includes signup flow and 7 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.48
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seu Rastreio Domain Security
  slug: seurastreio-com-br-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seurastreio-com-br
tags:
- Tracking
- E-Commerce
- Logistics
- Brazil
website: https://seurastreio.com.br/
---
