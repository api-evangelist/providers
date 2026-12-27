---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: flavored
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/netgrant-ca/a2a/netgrant-ca-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/netgrant-ca-a2a.yml
- group: other
  href: https://artifacts.apis.io/netgrant-ca/hosts/netgrant-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netgrant-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/netgrant-ca/vendors/netgrant-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netgrant-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://netgrant.ca/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netgrant.ca/privacy/
- group: auth
  href: https://artifacts.apis.io/netgrant-ca/security/netgrant-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netgrant-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netgrant.ca/
coverage:
  checked: '2026-11-19'
  detail: NetGrant provides a public data website with no public API or machine‑readable contract.
  evidence:
  - status: 200
    url: https://netgrant.ca
  reason: not-a-software-company
  state: none
created: '2026-11-19'
description: NetGrant provides a free, searchable database of Canadian grants, competitions, accelerators, and tax credits. It aggregates data from over 55 sources, normalizes it, and offers a public MCP server with read‑only tools for searching, detailed view, comparison, eligibility checks, and digest subscriptions. The service is open, requires no accounts or API keys, and updates weekly to keep information current for founders and AI assistants.
image: https://netgrant.ca/assets/og.png
layout: provider
modified: '2026-11-19'
name: NetGrant
nav: Providers
network: true
overview: NetGrant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Funding, Grants, Canada, Open Data, and Free.
random_paper: 28
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.83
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NetGrant Domain Security
  slug: netgrant-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netgrant-ca
tags:
- Funding
- Grants
- Canada
- Open Data
- Free
website: https://netgrant.ca/
---
