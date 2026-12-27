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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.vixtra.com/
- group: company
  title: ''
  type: Blog
  url: https://vixtra.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vixtra.com/politica-de-privacidade/
- group: start
  title: ''
  type: SignUp
  url: https://portal.vixtra.com/cadastro
- group: start
  title: ''
  type: Login
  url: https://portal.vixtra.com/login
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vixtra
- group: agent
  href: https://artifacts.apis.io/vixtra/llms/vixtra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vixtra-llms.txt
- group: auth
  href: https://artifacts.apis.io/vixtra/security/vixtra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vixtra-domain-security.yml
- group: other
  href: https://artifacts.apis.io/vixtra/privacy/vixtra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vixtra-privacy-policy.yml
created: '2026-07-17'
description: Vixtra (VIXTRA Tecnologia e Serviços Financeiros LTDA., CNPJ 43.443.444/0001-04) is a Brazilian trade-finance fintech founded in July 2021 and headquartered in São Paulo, positioning itself as "the Trade Banking of the Brazilian importer." It pioneers financing for importers using in-transit maritime cargo as collateral, and delivers credit, foreign exchange, guarantees, and cash-flow management for foreign trade from a single digital platform. Its products include Crédito Flex (revolving working-capital credit), Crédito Pré (pre-shipment import financing), Câmbio Fácil (100% digital commercial FX), Trade Banking (the unified operations platform), and a Vixtra stablecoin for cross-border payments. Vixtra operates as a banking correspondent of BMP Money Plus SCD and an FX correspondent of Ebury Banco de Câmbio, has raised roughly US$36M (US$30M debt + US$6M seed extension) led by QED Investors with Valor Capital Group, Endeavor Promessas, NXTP Ventures, Actyus, and BluStone,
  and processes data in compliance with Brazil's LGPD. No public developer portal or API is currently published; the api.vixtra.com host backs the customer application and returns 403 to anonymous callers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vixtra.png
layout: provider
modified: '2026-07-21'
name: Vixtra
nav: Providers
network: true
overview: 'Vixtra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Trade Finance, Fintech, and Brazil.


  Vixtra''s developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 19.5
      score: 7.5
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vixtra/vixtra-2026-09-02T170144.png
security:
- kind: domain-security
  name: Vixtra Domain Security
  slug: vixtra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vixtra
tags:
- Company
- Payments
- Trade Finance
- Fintech
- Brazil
- Foreign Exchange
- Import Financing
- Credit
- Stablecoins
website: https://www.vixtra.com/
---
