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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.frete.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.fretebras.com.br/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.fretebras.com.br/feed/
- group: operate
  title: ''
  type: Support
  url: https://fretebras2.zendesk.com/hc/pt-br
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fretebras.com.br/planos-e-precos-para-empresas
- group: start
  title: ''
  type: SignUp
  url: https://www.fretebras.com.br/planos-e-precos-15-dias-gratis
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fretebras.com.br/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fretebras.com.br/politica-de-privacidade
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/frete-com
- group: auth
  href: https://artifacts.apis.io/frete/security/frete-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frete-domain-security.yml
- group: build
  href: https://artifacts.apis.io/frete/packages/frete-packages.yml
  title: ''
  type: Packages
  url: packages/frete-packages.yml
- group: commercial
  href: https://artifacts.apis.io/frete/plans/frete-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frete-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/frete/llms/frete-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frete-llms.txt
- group: commercial
  href: https://artifacts.apis.io/frete/terms/frete-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frete-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/frete/privacy/frete-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/frete-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/frete/data-license/frete-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frete-data-license.yml
coverage:
  checked: '2026-08-16'
  detail: Fretebras' developer portal at developer.fretebras.com.br 301-redirects to a customer Zendesk help center that itself refuses anonymous requests, and the API host api.fretebras.com.br no longer resolves, so the OAuth-based Fretebras integration API that TOTVS Protheus ships a connector for is reachable only under a partner or ERP agreement.
  evidence:
  - status: 301
    url: https://developer.fretebras.com.br/
  - status: 403
    url: https://fretebras2.zendesk.com/hc/pt-br
  - status: 404
    url: https://www.frete.com/.well-known/api-catalog
  - status: 404
    url: https://www.frete.com/openapi.json
  reason: customer-only-docs
  state: gated
created: '2026-08-16'
description: 'Frete.com is the Brazilian road-freight technology group formed in January 2023 when CargoX merged with Fretebras and FretePago, becoming Latin America''s largest freight-matching platform and one of Brazil''s logistics unicorns after a US$200M round led by SoftBank and Tencent. The group operates three consumer-facing brands: Fretebras, the freight marketplace that connects shippers and carriers with autonomous truck drivers; CargoX Brasil, which bundles working-capital credit, cargo insurance, document issuance and truck tracking for trucking companies; and FretePago, a fintech offering a digital account and freight payment rails for drivers and fleets. It also acquired Rotas Brasil for route mapping and toll pricing. The platform applies machine learning to freight matching, fraud and cargo-theft prevention, and pricing intelligence. Frete.com does not currently publish a public developer portal or machine-readable API contract; the Fretebras integration API is reached through
  partner and ERP/TMS channels rather than an open reference.'
image: https://avatars.githubusercontent.com/u/94481101?v=4
layout: provider
modified: '2026-08-16'
name: Frete.com
nav: Providers
network: true
overview: 'Frete.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Freight, Transportation, Trucking, and Marketplace.


  Frete.com''s developer surface includes engineering blog, support, pricing, signup flow, and 12 more developer resources.'
plans:
- name: Frete.com Plans Pricing
  plan_count: 0
  slug: frete-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frete/frete-2026-09-02T145544.png
security:
- kind: domain-security
  name: Frete.com Domain Security
  slug: frete-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: frete
tags:
- Logistics
- Freight
- Transportation
- Trucking
- Marketplace
- Supply Chain
- Fintech
- Brazil
- Latin America
- Machine Learning
website: https://www.frete.com/
---
