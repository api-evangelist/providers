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
  href: https://artifacts.apis.io/ekwateur/security/ekwateur-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ekwateur-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ekwateur/well-known/ekwateur-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ekwateur-security.txt
- group: agent
  href: https://artifacts.apis.io/ekwateur/well-known/ekwateur-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ekwateur-well-known.yml
- group: other
  href: https://artifacts.apis.io/ekwateur/hosts/ekwateur-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ekwateur-hosts.yml
- group: other
  href: https://artifacts.apis.io/ekwateur/vendors/ekwateur-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ekwateur-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ekwateur.fr/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ekwateur.fr/politique-de-confidentialite/
- group: auth
  href: https://artifacts.apis.io/ekwateur/security/ekwateur-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ekwateur-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ekwateur/security/ekwateur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ekwateur-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ekwateur.fr/
- group: company
  title: ''
  type: Blog
  url: https://ekwateur.fr/blog/
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract found at the provider's API host.
  evidence:
  - status: 404
    url: https://api.ekwateur.fr/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: EkWateur is a French renewable energy supplier offering electricity and gas sourced from wind, solar, water and organic waste. It provides residential, business and collective customers with green energy solutions, installation of charging stations, solar panels, and energy‑saving services. The company emphasizes climate action, transparency and customer support, aiming to reduce carbon footprints while ensuring reliable supply.
image: https://images.prismic.io/ekwateur-edito/20lnV5HjrQwFDnYW_ekwateur.png?auto=format,compress
layout: provider
modified: '2026-11-30'
name: EkWateur
nav: Providers
network: true
overview: 'EkWateur is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Renewables, Green Power, France, and Utilities.


  EkWateur''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 10.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.77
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
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EkWateur Domain Security
  slug: ekwateur-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EkWateur Vulnerability Disclosure
  slug: ekwateur-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ekwateur
tags:
- Energy
- Renewables
- Green Power
- France
- Utilities
website: https://ekwateur.fr/
---
