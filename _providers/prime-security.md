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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API endpoint for Prime Security Bank services (no public specification found).
  name: Prime Security API
  slug: prime-security-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/prime-security/llms/prime-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prime-security-llms.txt
- group: agent
  href: https://artifacts.apis.io/prime-security/well-known/prime-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prime-security-well-known.yml
- group: other
  href: https://artifacts.apis.io/prime-security/hosts/prime-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prime-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/prime-security/vendors/prime-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prime-security-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prime-security/security/prime-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prime-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.primesecurity.com
- group: start
  title: ''
  type: Login
  url: https://www.primesecurity.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.primesecurity.com
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec is publicly available on the provider’s API host.
  evidence:
  - status: 0
    url: https://api.primesecurity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Prime Security Bank offers personal banking services in the United States, focusing on secure financial solutions for individuals and businesses. The company’s website identifies itself as ‘Personal Banking | Prime Security Bank | United States’, indicating its core focus on banking, security, and customer-centric financial products. This profile expands the stub with a detailed overview of its services, market positioning, and commitment to security and compliance.
layout: provider
modified: '2026-11-30'
name: Prime Security
nav: Providers
network: true
overview: Prime Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Security, Personal Finance, United States, and Fintech.
random_paper: 34
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 9.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.69
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prime Security Domain Security
  slug: prime-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prime-security
tags:
- Banking
- Security
- Personal Finance
- United States
- Fintech
- Company
website: https://www.primesecurity.com
---
