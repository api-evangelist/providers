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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    mcp_server: documented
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
  score: 5.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server exposing tools for All4Clinic.
  name: All4Clinic MCP Server
  slug: all4clinic-mcp
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/all4clinic-com-br/llms/all4clinic-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/all4clinic-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/all4clinic-com-br/hosts/all4clinic-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/all4clinic-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/all4clinic-com-br/vendors/all4clinic-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/all4clinic-com-br-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.all4clinic.com.br/admin/login
- group: auth
  href: https://artifacts.apis.io/all4clinic-com-br/security/all4clinic-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/all4clinic-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://all4clinic.com.br/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://all4clinic.com.br/termos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://all4clinic.com.br/privacidade/
- group: commercial
  title: ''
  type: Pricing
  url: https://all4clinic.com.br/planos/
- group: commercial
  href: https://artifacts.apis.io/all4clinic-com-br/terms/all4clinic-com-br-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/all4clinic-com-br-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/all4clinic-com-br/privacy/all4clinic-com-br-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/all4clinic-com-br-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/all4clinic-com-br/eligibility/all4clinic-com-br-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/all4clinic-com-br-eligibility.yml
created: '2026-11-01'
description: 'Sistema de gestão para clínicas com IA de verdade: agenda multi-profissional, prontuário com transcrição da consulta, documentos com assinatura digital ICP-Brasil, cobrança do paciente por Pix, boleto e cartão, estoque com lote e validade, CRM e oito automações de WhatsApp. Dados no Brasil, conformidade com a LGPD.'
image: https://all4clinic.com.br/brand/logo-medsystem.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.all4clinic.com.br.
  name: All4Clinic MCP Server
  slug: all4clinic-com-br-mcp-yml
modified: '2026-11-01'
name: All4Clinic
nav: Providers
network: true
overview: 'All4Clinic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Clinic Management, Artificial Intelligence, Brazil, and Software-as-a-Service.


  All4Clinic''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: All4Clinic Plans Pricing
  plan_count: 0
  slug: all4clinic-com-br-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: All4Clinic Rate Limits
  slug: all4clinic-com-br-rate-limits
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 25
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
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
  previous_composite: 16.1
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/all4clinic-com-br/all4clinic-com-br-2026-12-08T191948.png
security:
- kind: authentication
  name: All4Clinic Authentication
  slug: all4clinic-com-br-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: All4Clinic Domain Security
  slug: all4clinic-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: all4clinic-com-br
tags:
- Healthcare
- Clinic Management
- Artificial Intelligence
- Brazil
- Software-as-a-Service
website: https://all4clinic.com.br/
---
