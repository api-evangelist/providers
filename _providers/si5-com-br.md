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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Public JSON API for product data, NCM, CEST and images, requiring a Bearer token. Base URL https://global.si5.com.br/api.
  name: SI5 Global API
  slug: si5-global-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/si5-com-br/llms/si5-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/si5-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/si5-com-br/hosts/si5-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/si5-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/si5-com-br/vendors/si5-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/si5-com-br-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.si5.com.br/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.si5.com.br/
- group: auth
  href: https://artifacts.apis.io/si5-com-br/security/si5-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/si5-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://si5.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://global.si5.com.br/documentacao
- group: commercial
  title: ''
  type: Pricing
  url: https://global.si5.com.br/precos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://central.si5.com.br/politica-de-privacidade
coverage:
  checked: '2026-11-24'
  detail: API requires a Bearer token obtained via account login, blocking unauthenticated access.
  evidence:
  - status: 200
    url: https://global.si5.com.br/documentacao
  reason: auth-required
  state: gated
created: '2026-11-24'
description: SI5 provides a suite of cloud-based tools for Brazilian retailers, including the SI5 Central integration platform, SI5 Estoque inventory app, and SI5 Global product catalog API. It enables ERP systems to exchange fiscal XMLs, synchronize stock, and access product data such as NCM, CEST, and images via a public JSON API. The platform also offers audit features for tax compliance and integrates with Brazil’s SEFAZ system. SI5 aims to streamline commercial management for merchants across inventory, finance, and fiscal reporting.
image: https://si5.com.br/assets/si5-v5/og-si5.png
layout: provider
modified: '2026-11-24'
name: SI5
nav: Providers
network: true
overview: 'SI5 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, ERP, Inventory, Tax Compliance, and Brazil.


  SI5''s developer surface includes documentation, pricing, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 16.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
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
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SI5 Domain Security
  slug: si5-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: si5-com-br
tags:
- Retail
- ERP
- Inventory
- Tax Compliance
- Brazil
website: https://si5.com.br/
---
