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
  href: https://artifacts.apis.io/loantap/hosts/loantap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loantap-hosts.yml
- group: other
  href: https://artifacts.apis.io/loantap/vendors/loantap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loantap-vendors.yml
- group: auth
  href: https://artifacts.apis.io/loantap/security/loantap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loantap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loantap.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loantap.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loantap.io/terms-of-use
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: 404
    url: https://api.loantap.io/openapi.json
  - status: 404
    url: https://api.loantap.io/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Loantap provides fast, flexible financing solutions for real estate investors, offering bridge loans, fast‑tap loans, DSCR‑elite, rapid‑rescue, fix‑and‑flip, and other loan products. The platform enables investors to secure capital quickly with minimal documentation, flexible terms, and competitive rates, supporting a range of property types and investment strategies.
image: https://assets.cdn.filesafe.space/NDpKVns7R9rEv9hXGHOj/media/6895eaca6493721143d085e1.png
layout: provider
modified: '2026-12-06'
name: Loantap
nav: Providers
network: true
overview: Loantap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Financing, Loans, and Investment.
random_paper: 31
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loantap/loantap-2026-12-08T225105.png
security:
- kind: domain-security
  name: Loantap Domain Security
  slug: loantap-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loantap
tags:
- Company
- Real Estate
- Financing
- Loans
- Investment
website: https://loantap.io
---
