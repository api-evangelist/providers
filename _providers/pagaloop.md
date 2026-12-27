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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pagaloop/plans/pagaloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagaloop-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagaloop/conformance/pagaloop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagaloop-conformance.yml
- group: other
  href: https://artifacts.apis.io/pagaloop/hosts/pagaloop-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pagaloop-hosts.yml
- group: build
  href: https://artifacts.apis.io/pagaloop/integrations/pagaloop-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pagaloop-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pagaloop/vendors/pagaloop-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pagaloop-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pagaloop/security/pagaloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagaloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pagaloop.com
- group: company
  title: ''
  type: Blog
  url: https://www.pagaloop.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pagaloop.com/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pagaloop.com/aviso-de-privacidad
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.pagaloop.com/pregunta
- group: start
  title: ''
  type: Login
  url: https://pagos.pagaloop.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pagaloop
coverage:
  checked: '2026-12-23'
  detail: Pagaloop's 'Desarrolladores / SDK' nav item publishes no reference; its only route is a 'Solicitar acceso al SDK' button into the pagos.pagaloop.com app login, and no OpenAPI, docs host or public repo exists (api.pagaloop.com answers 403).
  evidence:
  - status: 200
    url: https://www.pagaloop.com/
  - status: 200
    url: https://pagos.pagaloop.com/
  - status: 403
    url: https://api.pagaloop.com/
  reason: sales-gate
  state: gated
created: '2026-12-23'
description: Pagaloop is a Mexican fintech, operated by UKU, S.A.P.I. de C.V., whose web and mobile app lets people and businesses pay suppliers, rent, payroll and taxes with a credit card, even when the payee does not accept cards, with the beneficiary paid by SPEI bank transfer and an option to defer the charge to 3, 6, 9 or 12 monthly installments. It is a certified ally of the Mexico City Treasury for paying CDMX taxes and duties by card, runs a points rewards program, and offers an SDK to businesses by request through its app. Backed by Y Combinator.
image: https://framerusercontent.com/images/22oxwDeFWAgOtghnJuBiKP1LMk.png
layout: provider
modified: '2026-12-23'
name: Pagaloop
nav: Providers
network: true
overview: 'Pagaloop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Credit Cards, and Mexico.


  Pagaloop''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Pagaloop Plans Pricing
  plan_count: 1
  slug: pagaloop-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Pagaloop Rate Limits
  slug: pagaloop-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 15.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pagaloop Domain Security
  slug: pagaloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pagaloop
tags:
- Company
- Payments
- Fintech
- Credit Cards
- Mexico
- Bill Payments
- Government Payments
- B2B Payments
website: https://www.pagaloop.com
---
