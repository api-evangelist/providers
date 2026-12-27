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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/vault-minerals/hosts/vault-minerals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vault-minerals-hosts.yml
- group: other
  href: https://artifacts.apis.io/vault-minerals/vendors/vault-minerals-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vault-minerals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vault-minerals/security/vault-minerals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vault-minerals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaultminerals.com/
- group: company
  title: ''
  type: About
  url: https://vaultminerals.com/about
- group: operate
  title: ''
  type: Contact
  url: https://vaultminerals.com/contact-us
- group: company
  title: ''
  type: InvestorRelations
  url: https://vaultminerals.com/investors/announcements
- group: company
  title: ''
  type: Careers
  url: https://vaultminerals.com/work-with-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vault-minerals-limited/
- group: other
  title: ''
  type: X
  url: https://x.com/VaultMinerals
created: '2026-10-22'
description: Vault Minerals is a Perth, Western Australia-based intermediate gold producer. Its own site says the company is a financially disciplined, returns-focused gold business anchored by a long-life asset in the Leonora district. It runs the Leonora Operations, the Mount Monger Gold Operations near Kalgoorlie and the Deflector Gold-Copper Operations in the Midwest Region of Western Australia, along with the Sugar Zone Gold Project in Ontario, Canada. The site publishes investor announcements, presentations, reports and Genesis Scheme of Arrangement information. It does not publish a developer portal, API documentation or a public API.
layout: provider
modified: '2026-10-22'
name: Vault Minerals
nav: Providers
network: true
overview: Vault Minerals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Gold, Natural Resources, and Australia.
random_paper: 20
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vault-minerals/vault-minerals-2026-11-03T145621.png
security:
- kind: domain-security
  name: Vault Minerals Domain Security
  slug: vault-minerals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vault-minerals
tags:
- Company
- Mining
- Gold
- Natural Resources
- Australia
- Investor Relations
website: https://vaultminerals.com/
---
