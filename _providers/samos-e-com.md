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
    consent_identity: signal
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/samos-e-com/llms/samos-e-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samos-e-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/samos-e-com/well-known/samos-e-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samos-e-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/samos-e-com/hosts/samos-e-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/samos-e-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/samos-e-com/vendors/samos-e-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/samos-e-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samos-e.com/privacy-and-cookie-policy
- group: auth
  href: https://artifacts.apis.io/samos-e-com/security/samos-e-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samos-e-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://samos-e.com/
- group: docs
  title: ''
  type: Documentation
  url: https://samos-e.com/services/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://samos-e.com/pricing/samos-shipping-rates
- group: company
  title: ''
  type: Blog
  url: https://samos-e.com/blog/e-commerce
- group: start
  title: ''
  type: DeveloperPortal
  url: https://connect.samos-e.com/login
coverage:
  checked: '2026-11-23'
  detail: The provider's documentation is markdown pages without any published OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://samos-e.com/services/integrations
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SAMOS e-commerce LTD is a UK‑based logistics company founded in 2018 that simplifies international parcel delivery for online retailers. It offers customs clearance, IOSS registration, duties and taxes handling, tracking, and returns across the EU, USA, Canada, Australia and the Middle East. The service promises no hidden fees, fast 2‑6 day delivery, and integration with major platforms like Shopify, ShipStation, WooCommerce and Magento, helping merchants ship globally with ease.
image: https://fls-a23386ec-a833-4d54-8bab-79a51619651d.laravel.cloud/og-images/7754239f7db6e40c1b67ad77c7b8bd30.jpeg
layout: provider
modified: '2026-11-23'
name: SAMOS e-commerce LTD
nav: Providers
network: true
overview: 'SAMOS e-commerce LTD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Logistics, Shipping, International, and United Kingdom.


  SAMOS e-commerce LTD''s developer surface includes documentation, pricing, engineering blog, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 14.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.65
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - global
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SAMOS e-commerce LTD Domain Security
  slug: samos-e-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: samos-e-com
tags:
- E-Commerce
- Logistics
- Shipping
- International
- United Kingdom
website: https://samos-e.com/
---
