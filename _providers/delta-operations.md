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
- description: API reference and documentation for Delta Operations services, including payment reconciliation and tools.
  name: Delta Operations API
  slug: delta-operations-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/delta-operations/hosts/delta-operations-hosts.yml
  title: ''
  type: Hosts
  url: hosts/delta-operations-hosts.yml
- group: other
  href: https://artifacts.apis.io/delta-operations/vendors/delta-operations-vendors.yml
  title: ''
  type: Vendors
  url: vendors/delta-operations-vendors.yml
- group: auth
  href: https://artifacts.apis.io/delta-operations/security/delta-operations-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delta-operations-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deltaoperations.ca
- group: docs
  title: ''
  type: Documentation
  url: https://api.deltaoperations.ca/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://api.deltaoperations.ca/openapi.json
- group: other
  title: ''
  type: Catalog
  url: https://api.deltaoperations.ca/catalog.json
- group: other
  title: ''
  type: Health
  url: https://api.deltaoperations.ca/health
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deltaoperations.ca/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deltaoperations.ca/terms/
coverage:
  checked: '2026-12-05'
  detail: GraphQL endpoint https://api.deltaoperations.ca/graphql returns 429 indicating authentication required.
  evidence:
  - status: 429
    url: https://api.deltaoperations.ca/graphql
  reason: auth-required
  state: gated
created: '2026-12-05'
description: Delta Operations provides business software and payment APIs that enable enterprises to automate workflows, calculate ROI, and integrate payment processing. Based in Montréal, Québec, the company offers tools for digital transformation across sectors such as manufacturing, retail, and health, with a focus on USDC payment reconciliation on Base blockchain.
image: https://www.deltaoperations.ca/delta-triangle-tech.png
layout: provider
modified: '2026-12-05'
name: Delta Operations - Delta Agent Services
nav: Providers
network: true
overview: 'Delta Operations - Delta Agent Services is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Blockchain, and Business Software.


  Delta Operations - Delta Agent Services'' developer surface includes documentation, API reference, and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.88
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Delta Operations - Delta Agent Services Domain Security
  slug: delta-operations-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: delta-operations
tags:
- Company
- Payments
- Blockchain
- Business Software
website: https://www.deltaoperations.ca
---
