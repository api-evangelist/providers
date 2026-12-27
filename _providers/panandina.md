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
  href: https://artifacts.apis.io/panandina/hosts/panandina-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/panandina-hosts.yml
- group: other
  href: https://artifacts.apis.io/panandina/vendors/panandina-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/panandina-vendors.yml
- group: auth
  href: https://artifacts.apis.io/panandina/security/panandina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/panandina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.panandina.org/
coverage:
  checked: '2026-12-23'
  detail: panandina.org is a single-page Next.js landing site (sitemap lists only the homepage) whose only non-public area is an investor/lender/partner login; no docs host, API host or machine-readable contract exists (api.panandina.org does not resolve).
  evidence:
  - status: 200
    url: https://www.panandina.org/
  - status: 200
    url: https://www.panandina.org/sitemap.xml
  - status: 0
    url: https://api.panandina.org/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Panandina (legal entity Autoridad Panandina, Inc.) is an energy infrastructure company developing large-scale compute in regions of energy abundance, per its own website. Its public site is a single bilingual (EN/ES) landing page with a contact address and a login area for investors, lenders, offtakers and partners; it publishes no developer program, API documentation or machine-readable contract. Backed by Ribbit Capital, Lowercarbon, USV, Kaszek and others, as stated on its site.
image: https://www.panandina.org/og.jpg
layout: provider
modified: '2026-12-23'
name: Panandina
nav: Providers
network: true
overview: Panandina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Infrastructure, Data Center, and Compute.
random_paper: 18
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Panandina Domain Security
  slug: panandina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: panandina
tags:
- Company
- Energy
- Energy Infrastructure
- Data Center
- Compute
- Latin America
website: https://www.panandina.org/
---
