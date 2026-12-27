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
api_count: 1
apis:
- description: Dental lab and software platform API documented at Futura Academy.
  name: Futura API
  slug: futura-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/futura/llms/futura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/futura-llms.txt
- group: other
  href: https://artifacts.apis.io/futura/hosts/futura-hosts.yml
  title: ''
  type: Hosts
  url: hosts/futura-hosts.yml
- group: other
  href: https://artifacts.apis.io/futura/vendors/futura-vendors.yml
  title: ''
  type: Vendors
  url: vendors/futura-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://futuralabs.io/terminos-y-condiciones
- group: docs
  title: ''
  type: Documentation
  url: https://futuralabs.io/futura-academy/docs/casos-de-exito
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.futuralabs.io/
- group: company
  title: ''
  type: Blog
  url: https://futuralabs.io/blog
- group: auth
  href: https://artifacts.apis.io/futura/security/futura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/futura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://futuralabs.io/
coverage:
  checked: '2026-12-16'
  detail: Provider documents API but no machine‑readable spec was found; GraphQL endpoint returned an error and no OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://portal.futuralabs.io/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Futura Labs is a dental laboratory and software platform based in Mexico, offering intra‑oral scanners, invisible aligners, orthodontic and restorative treatments, and a free clinic management system for dental practices. The company provides digital workflow tools, training, and ROI calculators to help dentists grow their clinics, serving over a thousand doctors nationwide.
image: https://futuralabs.io/images/cdn/663bb586e01e61d5fa0595f4_lp-scanner-price-hero1.webp
layout: provider
modified: '2026-12-16'
name: Futura Labs
nav: Providers
network: true
overview: 'Futura Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Software, Healthcare, Mexico, and Lab.


  Futura Labs'' developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 12.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Futura Labs Domain Security
  slug: futura-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: futura
tags:
- Dental
- Software
- Healthcare
- Mexico
- Lab
website: https://futuralabs.io/
---
