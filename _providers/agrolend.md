---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
- group: company
  title: Agrolend (site root 301-loops; this is the live About page)
  type: Website
  url: https://agrolend.agr.br/quem-somos/
- group: operate
  title: Contato
  type: Support
  url: https://agrolend.agr.br/contato/
- group: build
  title: Agrolend on GitHub (0 public repositories)
  type: GitHubOrganization
  url: https://github.com/Agrolend
- group: company
  title: Informativo Agrolend - monthly market newsletter, PDF archive (last issue November 2024)
  type: Blog
  url: https://agrolend.agr.br/informativo-agrolend/
- group: auth
  title: Relatorios e Politicas - audited financial statements, AML/PLD, conduct, PRSAC, cybersecurity
  type: Compliance
  url: https://agrolend.agr.br/relatorios/
- group: auth
  title: Politica de Seguranca Cibernetica e Tratamento de Dados (February 2026)
  type: Security
  url: https://agrolend.agr.br/wp-content/uploads/2026/07/AGROLEND-CIBERSEGURANCA_FEV26.pdf
- group: design
  href: https://artifacts.apis.io/agrolend/conformance/agrolend-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agrolend-conformance.yml
- group: auth
  href: https://artifacts.apis.io/agrolend/security/agrolend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrolend-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/agrolend/llms/agrolend-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agrolend-llms.txt
- group: commercial
  href: https://artifacts.apis.io/agrolend/plans/agrolend-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agrolend-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agrolend/rate-limits/agrolend-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agrolend-rate-limits.yml
coverage:
  checked: '2026-09-13'
  detail: 'The only Agrolend API host, parceiro.agrolend.agr.br, sits behind blanket HTTP Basic auth and returns 401 with WWW-Authenticate: Basic on every path including /v3/api-docs and /openapi.json, while the docs.agrolend.agr.br and portal.agrolend.agr.br subdomains that would have carried the reference have been dead since their wildcard certificate expired on 2025-03-06 and now return 504 from an empty load balancer.'
  evidence:
  - status: 401
    url: https://parceiro.agrolend.agr.br/
  - status: 401
    url: https://parceiro.agrolend.agr.br/v3/api-docs.yaml
  - status: 504
    url: https://docs.agrolend.agr.br/
  - status: 504
    url: https://portal.agrolend.agr.br/
  - status: 404
    url: https://agrolend.agr.br/.well-known/api-catalog
  - status: 200
    url: https://data.directory.openbankingbrasil.org.br/participants
  reason: partner-login
  state: gated
created: '2026-09-13'
description: Agrolend is a Brazilian agricultural-credit fintech — legally Agrolend Sociedade de Credito, Financiamento e Investimento S/A (CNPJ 43.774.196/0001-84), a Banco Central do Brasil regulated SCFI headquartered in Sao Paulo. Founded in 2020, it originates working capital, receivables discount, liability-extension and inter-chain credit for small and mid-sized rural producers, distributing through agricultural retailers, cooperatives and input industries rather than direct to farm, and funds the book partly through FGC-covered LCA notes sold on third-party investment platforms. Its stated differentiator is a cloud-native, AI-assisted credit engine that underwrites without requiring farm or grain collateral. Agrolend publishes no developer portal, no API reference and no machine-readable contract; the only API surface reachable from the public internet is the partner-area backend at parceiro.agrolend.agr.br, which answers HTTP Basic 401 on every path.
image: https://agrolend.agr.br/wp-content/uploads/2023/05/Logo-Agrolend.png
layout: provider
modified: '2026-09-13'
name: Agrolend
nav: Providers
network: true
overview: 'Agrolend is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Financial Services, and Lending.


  Agrolend''s developer surface includes support, engineering blog, and 9 more developer resources.'
plans:
- name: Agrolend Plans Pricing
  plan_count: 0
  slug: agrolend-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Agrolend Rate Limits
  slug: agrolend-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.12
      facet: regulatory
      mean: 20.4
      score: 12.9
      weight: 0.15
    base: 12.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agrolend/agrolend-2026-10-11T140045.png
security:
- kind: domain-security
  name: Agrolend Domain Security
  slug: agrolend-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: agrolend
tags:
- Company
- Agriculture
- AgTech
- Financial Services
- Lending
- Credit
- Fintech
- Brazil
- Rural Finance
- Banking
website: https://agrolend.agr.br/quem-somos/
---
