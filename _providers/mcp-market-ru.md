---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Russian construction companies and house projects catalog for AI agents
  name: MCP Market Russia API
  slug: mcp-market-russia-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mcp-market-ru/plans/mcp-market-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcp-market-ru-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mcp-market-ru/security/mcp-market-ru-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mcp-market-ru-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/mcp-market-ru/conformance/mcp-market-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcp-market-ru-conformance.yml
- group: auth
  href: https://artifacts.apis.io/mcp-market-ru/well-known/mcp-market-ru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mcp-market-ru-security.txt
- group: agent
  href: https://artifacts.apis.io/mcp-market-ru/well-known/mcp-market-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcp-market-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcp-market-ru/hosts/mcp-market-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcp-market-ru-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcp-market.ru/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcp-market.ru/pricing
- group: start
  title: ''
  type: Login
  url: https://mcp-market.ru/login
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp-market.ru/quickstart
- group: auth
  href: https://artifacts.apis.io/mcp-market-ru/security/mcp-market-ru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mcp-market-ru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mcp-market-ru/security/mcp-market-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcp-market-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcp-market.ru/
- group: other
  href: https://artifacts.apis.io/mcp-market-ru/privacy/mcp-market-ru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcp-market-ru-privacy-policy.yml
created: '2026-10-30'
description: MCP Market RU is a Russian marketplace platform that aggregates various digital services and products, providing a centralized API for developers to integrate listings, pricing, and transaction capabilities. The company focuses on enabling seamless e‑commerce experiences through standardized RESTful endpoints, comprehensive documentation, and support for multiple authentication methods. It aims to foster a vibrant ecosystem for third‑party developers and partners, offering tools for catalog management, order processing, and analytics.
layout: provider
modified: '2026-10-30'
name: mcp-market-ru
nav: Providers
network: true
overview: 'mcp-market-ru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, E-Commerce, and Russia.


  mcp-market-ru''s developer surface includes pricing, getting-started guide, and 12 more developer resources.'
plans:
- name: mcp-market-ru Plans Pricing
  plan_count: 4
  slug: mcp-market-ru-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.64
      facet: regulatory
      mean: 15.1
      score: 19.4
      weight: 0.15
    base: 22.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 22.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcp-market-ru/mcp-market-ru-2026-11-03T135359.png
security:
- kind: domain-security
  name: mcp-market-ru Domain Security
  slug: mcp-market-ru-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: mcp-market-ru Vulnerability Disclosure
  slug: mcp-market-ru-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mcp-market-ru
tags:
- Company
- Marketplace
- E-Commerce
- Russia
website: https://mcp-market.ru/
---
