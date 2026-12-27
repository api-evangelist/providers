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
- group: auth
  href: https://artifacts.apis.io/fixxly/well-known/fixxly-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixxly-www-security.txt
- group: auth
  href: https://artifacts.apis.io/fixxly/security/fixxly-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fixxly-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fixxly/llms/fixxly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixxly-llms.txt
- group: auth
  href: https://artifacts.apis.io/fixxly/well-known/fixxly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixxly-security.txt
- group: auth
  href: https://artifacts.apis.io/fixxly/well-known/fixxly-fixxly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fixxly-fixxly-security.txt
- group: agent
  href: https://artifacts.apis.io/fixxly/well-known/fixxly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixxly-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixxly/hosts/fixxly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixxly-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixxly.in/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixxly.in/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fixxly.in/press
- group: auth
  href: https://artifacts.apis.io/fixxly/security/fixxly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fixxly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fixxly/security/fixxly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixxly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fixxly.in/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.fixxly.in/
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Fixxly is an Indian e‑commerce marketplace that connects consumers with a wide range of trade essentials, including building materials, home décor, and household goods. The platform offers fast delivery, typically within 30 minutes, and features products from brands such as Finolex, Asian Paints, Ashirvad, Jaquar, Havells, and Century Ply. Customers can browse, order, and receive items directly to their site, benefiting from a streamlined online shopping experience tailored for quick fulfillment across India.
image: https://fixxly.in/og-default.png
layout: provider
modified: '2026-12-16'
name: Fixxly
nav: Providers
network: true
overview: Fixxly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, India, and Fast Delivery.
random_paper: 36
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 8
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
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fixxly Domain Security
  slug: fixxly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fixxly Vulnerability Disclosure
  slug: fixxly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fixxly
tags:
- Company
- E-Commerce
- Marketplace
- India
- Fast Delivery
website: https://www.fixxly.in/
---
