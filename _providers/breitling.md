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
    agentic_commerce: platform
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/breitling/llms/breitling-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/breitling-llms.txt
- group: auth
  href: https://artifacts.apis.io/breitling/well-known/breitling-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/breitling-support-security.txt
- group: auth
  href: https://artifacts.apis.io/breitling/well-known/breitling-press-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/breitling-press-security.txt
- group: agent
  href: https://artifacts.apis.io/breitling/well-known/breitling-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/breitling-well-known.yml
- group: other
  href: https://artifacts.apis.io/breitling/hosts/breitling-hosts.yml
  title: ''
  type: Hosts
  url: hosts/breitling-hosts.yml
- group: other
  href: https://artifacts.apis.io/breitling/vendors/breitling-vendors.yml
  title: ''
  type: Vendors
  url: vendors/breitling-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.breitling.com/us-en/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.breitling.com/us-en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.breitling.com/za-en/news/
- group: start
  title: ''
  type: Login
  url: https://www.breitling.com/us-en/my-account/login/?next=%2Fmy-account%2F
- group: auth
  href: https://artifacts.apis.io/breitling/security/breitling-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/breitling-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://breitling.com
coverage:
  checked: '2026-12-13'
  detail: No public API contract discovered; attempts to fetch OpenAPI spec at api.breitling.com returned no response.
  evidence:
  - status: 0
    url: https://api.breitling.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-12-12'
description: Breitling is a Swiss luxury watchmaker founded in 1884, renowned for precision timepieces designed for aviation, diving, and professional use. The brand emphasizes craftsmanship, innovative chronograph technology, and a heritage of performance-driven design, offering collections such as Navitimer, Chronomat, and Superocean.
image: https://www.breitling.com/images/breitling.svg
layout: provider
modified: '2026-12-12'
name: Breitling
nav: Providers
network: true
overview: Breitling is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Watchmaking, Luxury, Aviation, and Diving.
random_paper: 0
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 13.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 14.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Breitling Domain Security
  slug: breitling-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: breitling
tags:
- Company
- Watchmaking
- Luxury
- Aviation
- Diving
website: https://breitling.com
---
