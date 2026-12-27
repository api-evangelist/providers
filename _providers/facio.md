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
- group: agent
  href: https://artifacts.apis.io/facio/llms/facio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/facio-llms.txt
- group: other
  href: https://artifacts.apis.io/facio/hosts/facio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/facio-hosts.yml
- group: build
  href: https://artifacts.apis.io/facio/integrations/facio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/facio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/facio/vendors/facio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/facio-vendors.yml
- group: auth
  href: https://artifacts.apis.io/facio/security/facio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/facio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.facio.com.br/
- group: company
  title: ''
  type: About
  url: https://facio.com.br/sobre-a-facio/
- group: operate
  title: ''
  type: Support
  url: https://ajuda.facio.com/
- group: company
  title: ''
  type: Blog
  url: https://facio.com.br/blog/
- group: company
  title: ''
  type: Press
  url: https://facio.com.br/imprensa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://facio.com.br/contratos/politica-de-privacidade/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/antecipafacio
created: '2026-12-16'
description: 'Facio (FACIO PAGAMENTOS LTDA, CNPJ 31.703.183/0001-35) is a Y Combinator-backed Brazilian consumer fintech offering fast, transparent short-term credit through its mobile app and website: Crédito Fácil, personal loans (empréstimo pessoal), payroll-linked Crédito do Trabalhador, automatic transfers and Open Finance-based income analysis. Facio is not itself a financial institution; it acts as a banking correspondent for QI Tech Sociedade de Crédito Direto S.A. No public developer API or documentation is published on its site.'
image: https://www.facio.com.br/sharing-images/antecipacao-2-min.jpg
layout: provider
modified: '2026-12-16'
name: Facio
nav: Providers
network: true
overview: 'Facio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Consumer Credit, Personal Loans, and Open Finance.


  Facio''s developer surface includes support, engineering blog, and 10 more developer resources.'
plans:
- name: Facio Plans Pricing
  plan_count: 0
  slug: facio-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Facio Rate Limits
  slug: facio-rate-limits
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 20.4
      score: 3.0
      weight: 0.15
    base: 8.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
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
  previous_composite: 5.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Facio Domain Security
  slug: facio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: facio
tags:
- Company
- Fintech
- Consumer Credit
- Personal Loans
- Open Finance
- Brazil
website: https://www.facio.com.br/
---
