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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/uala-abc-com-mx/hosts/uala-abc-com-mx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uala-abc-com-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/uala-abc-com-mx/vendors/uala-abc-com-mx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uala-abc-com-mx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uala-abc-com-mx/security/uala-abc-com-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uala-abc-com-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.uala.mx/
- group: company
  title: ''
  type: Blog
  url: https://www.uala.mx/aula-uala/blog
- group: operate
  title: ''
  type: Support
  url: https://www.uala.mx/contacto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uala.mx/aviso-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uala.mx/terminos-y-condiciones-app
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.uala.mx/aviso-privacidad
coverage:
  checked: '2026-12-24'
  detail: Ualá México's site (uala.mx, Ualá S.A. Institución de Banca Múltiple, ex-ABC Capital) is a consumer digital-bank front end whose homepage, sitemap and footer link no developer portal, API reference or contract, and the harvested uala-abc.com.mx domain does not resolve.
  evidence:
  - status: 200
    url: https://www.uala.mx/
  - status: 200
    url: https://www.uala.mx/sitemap.xml
  - status: 200
    url: https://www.uala.com.mx/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Ualá México is the Mexican digital bank of the Argentine fintech Ualá, operating as Ualá, S.A., Institución de Banca Múltiple after Ualá acquired the Mexican bank ABC Capital and obtained authorization from the Comisión Nacional Bancaria y de Valores (CNBV). It offers mobile-first consumer banking in Mexico: debit and credit cards (including a secured credit card), a yield-bearing account and term deposits (Reserva a plazo), personal and small-business loans, payroll portability, international money transfers and bill payments, with deposits guaranteed by IPAB. It publishes no public developer program or API.'
image: https://images.ctfassets.net/6n252fx9hkkr/7f1DlGetf6KLzcvWrsxTE3/99eec89b8e2d0467610b7adc9dec8fe9/MX_Brand_open-graph_junio2026__1_.webp
layout: provider
modified: '2026-12-24'
name: Ualá México
nav: Providers
network: true
overview: 'Ualá México is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Digital Bank, Fintech, and Mexico.


  Ualá México''s developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: Ualá México Plans Pricing
  plan_count: 0
  slug: uala-abc-com-mx-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Ualá México Rate Limits
  slug: uala-abc-com-mx-rate-limits
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.4
      score: 11.7
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ualá México Domain Security
  slug: uala-abc-com-mx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uala-abc-com-mx
tags:
- Company
- Banking
- Digital Bank
- Fintech
- Mexico
- Credit Cards
- Lending
- Consumer Finance
website: https://www.uala.mx/
---
