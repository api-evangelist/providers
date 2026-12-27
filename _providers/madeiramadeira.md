---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://marketplace.madeiramadeira.com.br
  baseurl_source: declared
  description: The Callbacks API from Madeiramadeira — 2 operation(s) for callbacks.
  name: Madeiramadeira Callbacks API
  slug: madeiramadeira-callbacks-api
- baseURL: https://marketplace.madeiramadeira.com.br
  baseurl_source: declared
  description: The Categorias API from Madeiramadeira — 1 operation(s) for categorias.
  name: Madeiramadeira Categorias API
  slug: madeiramadeira-categorias-api
- baseURL: https://marketplace.madeiramadeira.com.br
  baseurl_source: declared
  description: The Financeiro API from Madeiramadeira — 1 operation(s) for financeiro.
  name: Madeiramadeira Financeiro API
  slug: madeiramadeira-financeiro-api
- baseURL: https://marketplace.madeiramadeira.com.br
  baseurl_source: declared
  description: The Frete API from Madeiramadeira — 1 operation(s) for frete.
  name: Madeiramadeira Frete API
  slug: madeiramadeira-frete-api
- baseURL: https://marketplace.madeiramadeira.com.br
  baseurl_source: declared
  description: The Mensageria API from Madeiramadeira — 12 operation(s) for mensageria.
  name: Madeiramadeira Mensageria API
  slug: madeiramadeira-mensageria-api
- baseURL: https://marketplace.madeiramadeira.com.br
  baseurl_source: declared
  description: The Pedido API from Madeiramadeira — 9 operation(s) for pedido.
  name: Madeiramadeira Pedido API
  slug: madeiramadeira-pedido-api
- baseURL: https://marketplace.madeiramadeira.com.br
  baseurl_source: declared
  description: The Produtos API from Madeiramadeira — 38 operation(s) for produtos.
  name: Madeiramadeira Produtos API
  slug: madeiramadeira-produtos-api
artifact_total: 17
asyncapis:
- description: ''
  name: Madeiramadeira Marketplace Webhooks
  slug: madeiramadeira-marketplace-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/madeiramadeira/rate-limits/madeiramadeira-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/madeiramadeira-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/madeiramadeira/capabilities/madeiramadeira-capability-edges.yml
  title: Madeiramadeira Business Capability Map
  type: CapabilityMap
  url: capabilities/madeiramadeira-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/madeiramadeira/overlays/madeiramadeira-marketplace-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/madeiramadeira-marketplace-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/madeiramadeira/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.madeiramadeira.com.br/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documenter.getpostman.com/view/3341659/RztmqU19
- group: docs
  title: ''
  type: Documentation
  url: https://documenter.getpostman.com/view/3341659/RztmqU19
- group: docs
  title: ''
  type: APIReference
  url: https://documenter.getpostman.com/view/3341659/RztmqU19
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/3341659/RztmqU19
- group: start
  title: ''
  type: GettingStarted
  url: https://www.madeiramadeira.com.br/marketplace
- group: start
  title: ''
  type: SignUp
  url: https://www.madeiramadeira.com.br/verificar
- group: operate
  title: ''
  type: Support
  url: https://madeiramadeira.zendesk.com/hc/pt-br
- group: company
  title: ''
  type: Blog
  url: https://parceiros.madeiramadeira.com.br/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/madeiramadeirabr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.madeiramadeira.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.madeiramadeira.com.br/termos-e-privacidade
- group: commercial
  href: https://artifacts.apis.io/madeiramadeira/plans/madeiramadeira-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/madeiramadeira-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/madeiramadeira/lifecycle/madeiramadeira-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/madeiramadeira-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/madeiramadeira/lifecycle/madeiramadeira-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/madeiramadeira-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/madeiramadeira/conformance/madeiramadeira-conformance.yml
  title: ''
  type: Conformance
  url: conformance/madeiramadeira-conformance.yml
- group: auth
  href: https://artifacts.apis.io/madeiramadeira/security/madeiramadeira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/madeiramadeira-domain-security.yml
- group: build
  href: https://artifacts.apis.io/madeiramadeira/packages/madeiramadeira-packages.yml
  title: ''
  type: Packages
  url: packages/madeiramadeira-packages.yml
- group: agent
  href: https://artifacts.apis.io/madeiramadeira/llms/madeiramadeira-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/madeiramadeira-llms.txt
- group: commercial
  href: https://artifacts.apis.io/madeiramadeira/terms/madeiramadeira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/madeiramadeira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/madeiramadeira/eligibility/madeiramadeira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/madeiramadeira-eligibility.yml
created: '2026-08-25'
description: 'MadeiraMadeira (MadeiraMadeira Comercio Eletronico S/A, Curitiba, Parana) is one of Brazil''s largest online retailers and marketplaces for home goods - furniture, decor, appliances, building materials, bathroom and kitchen fixtures, and planned furniture - selling direct and through a third-party seller marketplace. Its developer surface is the seller-facing Marketplace MadeiraMadeira API: a versioned REST API over HTTPS at marketplace.madeiramadeira.com.br with a matching sandbox host, authenticated with a seller-bound TOKENMM header token issued in the Portal Marketplace. It covers product catalog submission and enrichment lifecycle, the category tree, price, stock and status updates, shipping (frete) tables plus a seller-hosted shipping-quote callback, the full order lifecycle from new through invoiced, shipped and delivered, financial ledger entries, and a JWT-authenticated Mensageria surface for buyer-seller messaging, attachments and tracking updates. Order and product
  events are delivered to seller-registered callback URLs.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-08-25'
name: Madeiramadeira
nav: Providers
network: true
overview: 'Madeiramadeira is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Callbacks API, Categorias API, Financeiro API, and 4 more. Tagged areas include Company, E-Commerce, Marketplace, Retail, and Home Goods.


  The Madeiramadeira catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Madeiramadeira''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 19 more developer resources.'
plans:
- name: Madeiramadeira Plans Pricing
  plan_count: 0
  slug: madeiramadeira-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Madeiramadeira Rate Limits
  slug: madeiramadeira-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Madeiramadeira API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 3
  slug: madeiramadeira-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.57
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 25.0
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 39.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/madeiramadeira/madeiramadeira-2026-09-02T150356.png
security:
- kind: authentication
  name: Madeiramadeira Authentication
  slug: madeiramadeira-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Madeiramadeira Domain Security
  slug: madeiramadeira-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: madeiramadeira-fulfill-order
  slug: madeiramadeira-fulfill-order
  url: https://artifacts.apis.io/madeiramadeira/skills/madeiramadeira-fulfill-order.md
- name: madeiramadeira-manage-callbacks
  slug: madeiramadeira-manage-callbacks
  url: https://artifacts.apis.io/madeiramadeira/skills/madeiramadeira-manage-callbacks.md
- name: madeiramadeira-publish-product
  slug: madeiramadeira-publish-product
  url: https://artifacts.apis.io/madeiramadeira/skills/madeiramadeira-publish-product.md
- name: madeiramadeira-sync-price-stock
  slug: madeiramadeira-sync-price-stock
  url: https://artifacts.apis.io/madeiramadeira/skills/madeiramadeira-sync-price-stock.md
slug: madeiramadeira
tags:
- Company
- E-Commerce
- Marketplace
- Retail
- Home Goods
- Furniture
- Brazil
- Seller Integration
- Product Catalog
- Order
- Shipping
- Logistics
website: https://www.madeiramadeira.com.br/
---
