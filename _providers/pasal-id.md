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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Metadata discovery API for Indonesian laws and regulations, providing search and law metadata. Requires a free access token.
  name: Pasal.id Discovery API
  slug: pasalid-discovery-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/pasal-id/llms/pasal-id-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pasal-id-llms.txt
- group: other
  href: https://artifacts.apis.io/pasal-id/hosts/pasal-id-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pasal-id-hosts.yml
- group: other
  href: https://artifacts.apis.io/pasal-id/vendors/pasal-id-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pasal-id-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pasal-id/security/pasal-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pasal-id-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pasal.id/
created: '2026-11-20'
description: Pasal.id is an Indonesian legal research platform that provides free, structured access to over 100,000 Indonesian laws and regulations. Users can search by article and clause, view full texts, and follow links to official sources. The service offers an API for programmatic access to legal documents, supporting developers building compliance, research, and civic tech applications.
image: https://pasal.id/api/og
layout: provider
modified: '2026-11-20'
name: Pasal.id
nav: Providers
network: true
overview: Pasal.id is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Indonesia, Open Data, and Government.
random_paper: 19
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.5
      facet: regulatory
      mean: 13.3
      score: 3.3
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.93
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pasal.id Domain Security
  slug: pasal-id-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pasal-id
tags:
- Legal Tech
- Indonesia
- Open Data
- Government
website: https://pasal.id/
---
