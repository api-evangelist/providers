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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/origineparis-com/llms/origineparis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/origineparis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/origineparis-com/well-known/origineparis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/origineparis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/origineparis-com/hosts/origineparis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/origineparis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/origineparis-com/vendors/origineparis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/origineparis-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://origineparis.com/pages/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://origineparis.com/pages/politique-de-confidentialite
- group: auth
  href: https://artifacts.apis.io/origineparis-com/security/origineparis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/origineparis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://origineparis.com/
created: '2026-11-20'
description: ORIGINE PARIS is a Paris‑based jewellery brand creating ethically sourced, lab‑grown diamond engagement rings and fine jewellery. Founded by Marie‑Ann Wachtmeister, the house blends traditional craftsmanship with sustainable materials, offering 18‑carat recycled gold and IGI‑certified lab diamonds. The brand emphasizes conscious luxury, transparency, and French design heritage, aiming to provide meaningful, high‑quality pieces while reducing environmental impact.
image: http://origineparis.com/cdn/shop/files/sigle_noir_sur_blanc_a4dd407b-2a4c-43f2-a600-7f637b1fac46_1490x1497.png?v=1774282119
layout: provider
modified: '2026-11-20'
name: ORIGINE PARIS
nav: Providers
network: true
overview: ORIGINE PARIS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Jewellery, Ethical, Lab‑grown Diamonds, Sustainable Luxury, and French Design.
random_paper: 16
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.46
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ORIGINE PARIS Domain Security
  slug: origineparis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: origineparis-com
tags:
- Jewellery
- Ethical
- Lab‑grown Diamonds
- Sustainable Luxury
- French Design
website: https://origineparis.com/
---
