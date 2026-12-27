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
  href: https://artifacts.apis.io/tranqui-finanzas/hosts/tranqui-finanzas-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tranqui-finanzas-hosts.yml
- group: other
  href: https://artifacts.apis.io/tranqui-finanzas/vendors/tranqui-finanzas-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tranqui-finanzas-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tranqui-finanzas/security/tranqui-finanzas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tranqui-finanzas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tranquifinanzas.com/
- group: company
  title: ''
  type: Blog
  url: https://tranquifinanzas.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://tranquifinanzas.com/contacto-telefono/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tranquifinanzas.com/terminos-y-condiciones-de-uso/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tranquifinanzas.com/politica-privacidad/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tranquifinanzas.com/politica-privacidad/
coverage:
  checked: '2026-12-24'
  detail: Tranqui Finanzas runs a consumer debt-negotiation website (WordPress on tranquifinanzas.com) whose pages, footer and legal policies name no API, developer docs or SDK; its GitHub org has no public repositories and api.tranquifinanzas.com answers its root with an empty body and is not documented anywhere.
  evidence:
  - status: 200
    url: https://tranquifinanzas.com/
  - status: 404
    url: https://tranquifinanzas.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/tranquifinanzas/repos
  - status: 200
    url: https://api.tranquifinanzas.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tranqui Finanzas (legal entity TERANOVA LABS S.A.S., Cali, Colombia; Tranqui Intermediate Holdings, LLC) is a Y Combinator-backed consumer fintech that lets people monitor and negotiate their delinquent debts online, with products for debt negotiation (Tranqui Negociador), financial coaching (Tranqui Guia) and credit-bureau diagnostics (Tranqui Diagnostico). It is an end-user web service and publishes no public developer API, SDK or documentation.
layout: provider
modified: '2026-12-24'
name: Tranqui Finanzas
nav: Providers
network: true
overview: 'Tranqui Finanzas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Debt Management, Personal Finance, and Colombia.


  Tranqui Finanzas'' developer surface includes engineering blog, support, and 7 more developer resources.'
plans:
- name: Tranqui Finanzas Plans Pricing
  plan_count: 0
  slug: tranqui-finanzas-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Tranqui Finanzas Rate Limits
  slug: tranqui-finanzas-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tranqui Finanzas Domain Security
  slug: tranqui-finanzas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tranqui-finanzas
tags:
- Company
- Fintech
- Debt Management
- Personal Finance
- Colombia
- Consumer Credit
website: https://tranquifinanzas.com/
---
