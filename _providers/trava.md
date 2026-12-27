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
- group: other
  href: https://artifacts.apis.io/trava/hosts/trava-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trava-hosts.yml
- group: auth
  href: https://artifacts.apis.io/trava/security/trava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trava-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usetrava.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.usetrava.com/demo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trava-hq
- group: company
  title: ''
  type: Twitter
  url: https://x.com/travaHQ
coverage:
  checked: '2026-12-24'
  detail: usetrava.com is a two-page Framer marketing site (homepage and /demo) for an early-access customs-audit product with no docs, API reference or spec; app.usetrava.com is the customer app and api./docs.usetrava.com return Vercel DEPLOYMENT_NOT_FOUND.
  evidence:
  - status: 200
    url: https://www.usetrava.com/sitemap.xml
  - status: 404
    url: https://www.usetrava.com/llms.txt
  - status: 404
    url: https://app.usetrava.com/
  - status: 404
    url: https://docs.usetrava.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Trava is an AI compliance platform for US importers. It audits customs entries and product data for correct duty and HTS classification treatment, surfacing overpaid duties, refund opportunities and underpaid duties before they trigger penalties, combining a deterministic rule-based tariff engine with AI-assisted research reviewed by compliance experts. Products are Entry Audits and Classification Copilot (early access) and Tariff Engineering (coming soon); data is connected from a customer's PLM/ERP or by manual upload or secure file transfer. Trava is a Y Combinator-backed software provider, not a customs broker, and publishes no public API or developer documentation.
image: https://framerusercontent.com/images/tLK9IeXjrse7ZRGySufuDfo.png
layout: provider
modified: '2026-12-24'
name: Trava
nav: Providers
network: true
overview: 'Trava is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customs Compliance, Global Trade, Tariffs, and Import Compliance.


  Trava''s developer surface includes signup flow and 5 more developer resources.'
plans:
- name: Trava Plans Pricing
  plan_count: 0
  slug: trava-plans-pricing
random_paper: 22
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trava Domain Security
  slug: trava-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trava
tags:
- Company
- Customs Compliance
- Global Trade
- Tariffs
- Import Compliance
- Artificial Intelligence
- Supply Chain
website: https://www.usetrava.com/
---
