---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/pide-directo/plans/pide-directo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pide-directo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pide-directo/hosts/pide-directo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pide-directo-hosts.yml
- group: build
  href: https://artifacts.apis.io/pide-directo/integrations/pide-directo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pide-directo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pide-directo/vendors/pide-directo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pide-directo-vendors.yml
- group: build
  href: https://artifacts.apis.io/pide-directo/packages/pide-directo-packages.yml
  title: ''
  type: SDKs
  url: packages/pide-directo-packages.yml
- group: build
  href: https://artifacts.apis.io/pide-directo/packages/pide-directo-packages.yml
  title: ''
  type: Packages
  url: packages/pide-directo-packages.yml
- group: company
  title: ''
  type: Website
  url: https://pidedirecto.mx/
- group: auth
  href: https://artifacts.apis.io/pide-directo/security/pide-directo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pide-directo-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://pidedirecto.mx/precios
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pidedirecto.mx/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pidedirecto.mx/politicas
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pidedirecto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/74821107/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/pidedirecto.mx
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/pidedirectolatam/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pidedirecto.mx/terminos-y-condiciones
coverage:
  checked: '2026-12-23'
  detail: pidedirecto.mx is a Webflow marketing site (home, precios, politicas, terminos-y-condiciones, a demo form) with no developer docs, API reference or published contract; api.pidedirecto.mx is an undocumented private backend that answers 404 InvalidApiEndpointError at its root.
  evidence:
  - status: 200
    url: https://pidedirecto.mx/sitemap.xml
  - status: 404
    url: https://pidedirecto.mx/developers
  - status: 404
    url: https://pidedirecto.mx/llms.txt
  - status: 404
    url: https://api.pidedirecto.mx/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Pide Directo (PideDirecto) is a Mexican delivery-orchestration platform for restaurants: it requests a courier once and searches the integrated last-mile fleets (Rappi, Uber, Didi) or the business''s own drivers, with real-time order tracking for the restaurant and its customers. It is sold as a cloud subscription by Swedish Technologies S.A.P.I. de C.V. / Abit technology sa de cv and is backed by Y Combinator. No public developer program, API documentation or published contract was found.'
image: https://cdn.prod.website-files.com/65aecc3906f35f6a86ca9f9d/66e09870d2780c2415166301_Thumbnail%20web-PD.webp
layout: provider
modified: '2026-12-23'
name: Pide Directo
nav: Providers
network: true
overview: 'Pide Directo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Delivery, Logistics, Restaurant, and Last Mile Delivery.


  Pide Directo''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: Pide Directo Plans Pricing
  plan_count: 3
  slug: pide-directo-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pide Directo Domain Security
  slug: pide-directo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pide-directo
tags:
- Company
- Delivery
- Logistics
- Restaurant
- Last Mile Delivery
- Mexico
- Order Management
website: https://pidedirecto.mx/
---
