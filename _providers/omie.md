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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/omie/llms/omie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/omie-llms.txt
- group: auth
  href: https://artifacts.apis.io/omie/well-known/omie-ajuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/omie-ajuda-security.txt
- group: agent
  href: https://artifacts.apis.io/omie/well-known/omie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/omie-well-known.yml
- group: other
  href: https://artifacts.apis.io/omie/hosts/omie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omie-hosts.yml
- group: other
  href: https://artifacts.apis.io/omie/vendors/omie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/omie-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.omie.com.br/blog/pricing-e-markup-definir-melhor-preco-de-venda-de-servicos/
- group: company
  title: ''
  type: Newsroom
  url: https://www.omie.com.br/news/contabilidade-8-min/
- group: start
  title: ''
  type: Login
  url: https://app.omie.com.br/login/
- group: company
  title: ''
  type: Blog
  url: https://blog.omie.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.omie.com.br/
- group: auth
  href: https://artifacts.apis.io/omie/security/omie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.omie.com.br
coverage:
  checked: '2026-10-14'
  detail: Developer portal pages load content via JavaScript, preventing static retrieval of machine‑readable specifications.
  evidence:
  - status: 200
    url: https://developer.omie.com.br/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-14'
description: Omie is a Brazilian cloud-based ERP and financial management platform for small and medium-sized businesses. It offers integrated modules for accounting, invoicing, inventory, sales, purchasing, and cash flow management, all accessible via a web interface and mobile apps. The service emphasizes automation of tax compliance, real-time reporting, and integration with banking and e‑commerce solutions, helping companies streamline operations and improve financial visibility.
layout: provider
modified: '2026-10-14'
name: Omie
nav: Providers
network: true
overview: 'Omie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include ERP, Finance, Software-as-a-Service, Brazil, and Small Business.


  Omie''s developer surface includes pricing, engineering blog, documentation, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omie/omie-2026-11-03T140523.png
security:
- kind: domain-security
  name: Omie Domain Security
  slug: omie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: omie
tags:
- ERP
- Finance
- Software-as-a-Service
- Brazil
- Small Business
website: https://www.omie.com.br
---
